"""Stage 5.2a — clean: drop invalid rows, dedupe, align to the tariff clock, price, coverage.

D1 alignment: a reading stamped ts (UTC) covers [ts - 30 min, ts). Its start is converted from UTC
to Europe/London wall-clock time and joined to the tariff slot with that local start.
UTC slot start (`ts_start_utc`) is the canonical key.

Outputs
  data/processed/slot_calendar.parquet  one row per 2013 UTC half-hour: local clock, day type, tariff
  data/processed/households.parquet     per-household coverage (internal; never reported individually)
  data/processed/panel_2013.parquet     households with coverage >= min threshold (0.80)
  outputs/logs/clean.md
"""
from __future__ import annotations

import duckdb
import pandas as pd

from src.common import ROOT, StageLog, day_type, dev_households, duck, load_config, out_path

TARIFF_LABELS = ("High", "Normal", "Low")


# ---------------------------------------------------------------- time alignment (pure)
def to_interval_start(ts_stamp: pd.Series, slot_minutes: int = 30, convention: str = "end") -> pd.Series:
    """Interval start of a reading. `end` convention: stamp marks the end of the half-hour."""
    if convention == "end":
        return ts_stamp - pd.Timedelta(minutes=slot_minutes)
    if convention == "start":
        return ts_stamp
    raise ValueError(convention)


def utc_to_local(ts_utc: pd.Series, tz: str) -> pd.Series:
    """Naive UTC -> naive local wall-clock time. In the repeated autumn hour two UTC slots share a label."""
    return ts_utc.dt.tz_localize("UTC").dt.tz_convert(tz).dt.tz_localize(None)


def build_slot_calendar(year: int, tz: str, bank_holidays: list[str], slot_minutes: int = 30,
                        convention: str = "end") -> pd.DataFrame:
    """One row per UTC half-hour whose interval starts in the local calendar year.

    In the UK, Jan and Dec are on GMT, so the local year = the UTC year [Y-01-01, Y+1-01-01).
    """
    start = pd.Timestamp(f"{year}-01-01")
    end = pd.Timestamp(f"{year + 1}-01-01")
    ts_start_utc = pd.Series(pd.date_range(start, end, freq=f"{slot_minutes}min", inclusive="left"),
                             dtype="datetime64[us]")
    cal = pd.DataFrame({"ts_start_utc": ts_start_utc})
    stamp_offset = pd.Timedelta(minutes=slot_minutes) if convention == "end" else pd.Timedelta(0)
    cal["ts_stamp_utc"] = cal["ts_start_utc"] + stamp_offset
    assert (to_interval_start(cal["ts_stamp_utc"], slot_minutes, convention) == cal["ts_start_utc"]).all()
    cal["ts_start_local"] = utc_to_local(cal["ts_start_utc"], tz)
    cal["date_local"] = cal["ts_start_local"].dt.normalize()
    cal["slot_local"] = (cal["ts_start_local"].dt.hour * 60 + cal["ts_start_local"].dt.minute) // slot_minutes
    cal["hour_local"] = cal["ts_start_local"].dt.hour
    cal["day_type"] = day_type(cal["date_local"], bank_holidays)
    offset = cal["ts_start_local"] - cal["ts_start_utc"]
    cal["season"] = offset.map(lambda x: "BST" if x == pd.Timedelta(hours=1) else "GMT").astype("str")
    assert set(offset.unique()) <= {pd.Timedelta(0), pd.Timedelta(hours=1)}
    assert cal["ts_start_local"].iloc[0] == start and cal["ts_start_local"].iloc[-1].year == year
    return cal


def dst_dates(cal: pd.DataFrame) -> list[pd.Timestamp]:
    """Local dates on which the UTC offset changes (23- or 25-hour days)."""
    n = cal.groupby("date_local").size()
    return sorted(n[n != n.mode().iloc[0]].index)


def attach_tariff(cal: pd.DataFrame, tariff: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Join each slot to the tariff on local slot start. Returns (calendar with tariff, unused tariff rows).

    Asserts: every slot is priced, labels are valid, every slot on a DST day is Normal, and every
    tariff row that matches no slot (non-existent spring local times) is Normal
    (the tariff file has a naive 48-slot day there, so DST-day slots are only safe if Normal).
    """
    out = cal.merge(tariff, left_on="ts_start_local", right_on="ts_local", how="left", validate="many_to_one")
    out = out.drop(columns="ts_local")
    assert len(out) == len(cal)
    assert out["tariff"].notna().all(), f"{out['tariff'].isna().sum()} slots without a tariff"
    assert out["tariff"].isin(TARIFF_LABELS).all()
    on_dst = out["date_local"].isin(dst_dates(cal))
    assert (out.loc[on_dst, "tariff"] == "Normal").all(), "non-Normal tariff on a DST day"
    unused = tariff[~tariff["ts_local"].isin(out["ts_start_local"])]
    assert (unused["tariff"] == "Normal").all(), "non-Normal tariff at a local time that does not exist"
    return out, unused


# ---------------------------------------------------------------- SQL steps
VALID_CLASS = """CASE
    WHEN is_null_str THEN 'null_string'
    WHEN kwh_parse_failed OR kwh IS NULL THEN 'non_numeric'
    WHEN kwh < 0 THEN 'negative'
    WHEN NOT (second(ts_stamp_utc) = 0 AND minute(ts_stamp_utc) IN (0, 30)) THEN 'off_grid'
    ELSE 'valid' END"""


def classify_rows(con: duckdb.DuckDBPyConnection, src: str) -> pd.DataFrame:
    """Row counts by drop reason (D3). Priority: null string > non-numeric > negative > off-grid."""
    return con.execute(f"SELECT {VALID_CLASS} AS reason, count(*) AS rows FROM {src} GROUP BY 1 ORDER BY 1").df()


def valid_rows_sql(src: str) -> str:
    return f"SELECT lclid, tariff_group, ts_stamp_utc, kwh FROM {src} WHERE {VALID_CLASS} = 'valid'"


def dedupe_sql(src: str) -> str:
    """D2: one row per (lclid, ts_stamp_utc). Exact duplicates collapse to one copy; keys with
    conflicting kWh are kept here with n_vals > 1 so they can be counted and then dropped."""
    return f"""SELECT lclid, any_value(tariff_group) AS tariff_group, ts_stamp_utc, min(kwh) AS kwh,
                      count(*) AS n_copies, count(DISTINCT kwh) AS n_vals
               FROM ({src}) GROUP BY lclid, ts_stamp_utc"""


def dedupe_stats(con: duckdb.DuckDBPyConnection, grouped_sql: str) -> dict:
    r = con.execute(f"""SELECT count(*) FILTER (WHERE n_copies > 1 AND n_vals = 1),
                           coalesce(sum(n_copies - 1) FILTER (WHERE n_vals = 1), 0),
                           count(*) FILTER (WHERE n_vals > 1),
                           coalesce(sum(n_copies) FILTER (WHERE n_vals > 1), 0),
                           count(*) FILTER (WHERE n_vals = 1)
                    FROM ({grouped_sql})""").fetchall()[0]
    return {"exact_dup_keys": int(r[0]), "exact_dup_rows_removed": int(r[1]),
            "conflicting_keys": int(r[2]), "conflicting_rows_dropped": int(r[3]), "unique_rows_kept": int(r[4])}


def household_coverage_sql(src: str, n_slots: int, thresholds: list[float]) -> str:
    """D7: coverage = valid unique readings (zeros count as present) / slots in the year.
    `src` must already be one row per (lclid, slot)."""
    flags = ", ".join(f"(count(*) >= {t} * {n_slots}) AS keep_{int(round(t * 100))}" for t in thresholds)
    return f"""SELECT lclid, any_value(tariff_group) AS tariff_group, count(*) AS n_valid,
                      count(*) / {n_slots} AS coverage, sum((kwh = 0)::INT) AS n_zero, max(kwh) AS max_kwh, {flags}
               FROM ({src}) GROUP BY lclid"""


def assert_panel_invariants(con: duckdb.DuckDBPyConnection, table: str) -> None:
    r = con.execute(f"""SELECT count(*), count(DISTINCT (lclid, ts_start_utc)), min(kwh),
                           count(*) FILTER (WHERE tariff NOT IN ('High','Normal','Low') OR tariff IS NULL),
                           count(*) FILTER (WHERE price_dyn IS NULL OR price_flat IS NULL OR kwh IS NULL)
                    FROM {table}""").fetchall()[0]
    assert r[0] == r[1], f"duplicate (lclid, ts_start_utc): {r[0] - r[1]}"
    assert r[0] == 0 or r[2] >= 0, f"negative kWh: {r[2]}"
    assert r[3] == 0, f"{r[3]} rows with invalid tariff"
    assert r[4] == 0, f"{r[4]} rows with null price/kWh"
    multi = con.execute(f"SELECT count(*) FROM (SELECT lclid FROM {table} GROUP BY 1 HAVING count(DISTINCT tariff_group) > 1)").fetchall()[0][0]
    assert multi == 0, f"{multi} households with more than one tariff_group"


# ---------------------------------------------------------------- run
def run(cfg: dict) -> None:
    log = StageLog("clean", cfg)
    con = duck(cfg)
    raw_path = out_path(cfg, "interim", "readings_raw.parquet")
    tariff = pd.read_parquet(out_path(cfg, "interim", "tariff_2013.parquet"))
    year, n_slots = cfg["year"], cfg["slots_per_year"]
    thresholds = sorted({cfg["coverage"]["main"], *cfg["coverage"]["robustness"]})
    keep_min = thresholds[0]

    # -- slot calendar
    cal = build_slot_calendar(year, cfg["timezone"], cfg["bank_holidays"], cfg["slot_minutes"], cfg["stamp_convention"])
    assert len(cal) == n_slots, f"calendar has {len(cal)} slots, config says {n_slots}"
    cal, unused = attach_tariff(cal, tariff)
    cal["price_dyn"] = cal["price_dyn"].astype(float)
    cal["price_flat"] = float(cfg["prices_p_per_kwh"]["flat"])
    cal.to_parquet(out_path(cfg, "processed", "slot_calendar.parquet"), index=False)
    log.h("Slot calendar and tariff alignment (D1)")
    log.kv("UTC half-hour slots in year", len(cal))
    log.kv("DST dates (local)", ", ".join(str(d.date()) for d in dst_dates(cal)))
    log.kv("slots per DST date", ", ".join(str(n) for n in cal[cal.date_local.isin(dst_dates(cal))].groupby("date_local").size()))
    log.kv("slots in BST", int((cal.season == "BST").sum()))
    log.kv("tariff rows never matched (non-existent local times)",
           ", ".join(str(t) for t in unused.ts_local) or "none")
    log.kv("tariff rows matched twice (repeated local hour)",
           int(cal.ts_start_local.duplicated().sum()))
    log.table(cal.groupby(["tariff"]).size().rename("slots").reset_index())

    # -- source (optionally the dev sample)
    src = f"read_parquet('{raw_path}')"
    if cfg["dev"]["enabled"]:
        hh = con.execute(f"""SELECT DISTINCT lclid, tariff_group FROM {src}
                         WHERE ts_stamp_utc > TIMESTAMP '{year}-01-01' AND ts_stamp_utc <= TIMESTAMP '{year + 1}-01-01'""").df()
        sample = dev_households(hh, cfg["dev"]["n_households_per_group"], cfg["dev"]["seed"])
        con.register("dev_ids", pd.DataFrame({"lclid": sample}))
        src = f"(SELECT * FROM {src} WHERE lclid IN (SELECT lclid FROM dev_ids))"
        log.h("DEV sample")
        log.kv("households sampled", len(sample))

    # -- all-years funnel
    log.h("Row funnel, all years")
    reasons = classify_rows(con, src)
    log.table(reasons)
    log.kv("rows in", int(reasons["rows"].sum()))
    st_all = dedupe_stats(con, dedupe_sql(valid_rows_sql(src)))
    for k, v in st_all.items():
        log.kv(k, v)

    # -- 2013 panel
    con.register("cal_df", cal)
    con.execute("CREATE TEMP TABLE cal AS SELECT * FROM cal_df")
    in_year = f"""SELECT v.* FROM ({valid_rows_sql(src)}) v SEMI JOIN cal c ON v.ts_stamp_utc = c.ts_stamp_utc"""
    con.execute(f"CREATE TEMP TABLE g13 AS {dedupe_sql(in_year)}")
    st13 = dedupe_stats(con, "SELECT * FROM g13")
    log.h(f"Row funnel, {year} (reading intervals starting in local {year})")
    log.kv(f"valid rows in {year} before dedupe", st13["unique_rows_kept"] + st13["exact_dup_rows_removed"] + st13["conflicting_rows_dropped"])
    for k, v in st13.items():
        log.kv(k, v)

    # -- coverage (D7: valid unique readings after cleaning, zeros count as present, / 17,520)
    con.execute(f"CREATE TEMP TABLE hh AS {household_coverage_sql('SELECT * FROM g13 WHERE n_vals = 1', n_slots, thresholds)}")
    hh = con.execute("SELECT * FROM hh ORDER BY lclid").df()
    all_hh = con.execute(f"SELECT tariff_group, count(DISTINCT lclid) AS n FROM {src} GROUP BY 1").df().set_index("tariff_group")["n"]
    log.h("Households")
    keep_cols = [f"keep_{int(round(t * 100))}" for t in thresholds]
    hh["all_zero"] = hh["n_zero"] == hh["n_valid"]
    summ = hh.groupby("tariff_group").agg(with_2013_data=("lclid", "size"), **{c: (c, "sum") for c in keep_cols},
                                          all_zero=("all_zero", "sum"))
    summ.insert(0, "in_raw_files", all_hh.reindex(summ.index).fillna(0).astype(int))
    summ["no_2013_data"] = summ["in_raw_files"] - summ["with_2013_data"]
    summ[f"dropped_below_{int(round(cfg['coverage']['main'] * 100))}"] = summ["with_2013_data"] - summ[f"keep_{int(round(cfg['coverage']['main'] * 100))}"]
    log.table(summ.reset_index())
    hh.to_parquet(out_path(cfg, "processed", "households.parquet"), index=False)
    log.note(f"- Main sample = keep_{int(round(cfg['coverage']['main'] * 100))}. Panel file keeps coverage ≥ {keep_min} for robustness runs.")
    main = hh[hh[f"keep_{int(round(cfg['coverage']['main'] * 100))}"]]
    zs = main.assign(gt10=main.n_zero > 0.1 * main.n_valid).groupby("tariff_group").agg(
        households=("lclid", "size"), zero_readings=("n_zero", "sum"), households_gt10pct_zero=("gt10", "sum"),
        all_zero_households=("all_zero", "sum")).reset_index()
    log.note("- Main sample, zero readings (kept, D3):")
    log.table(zs)
    log.kv("main sample: max kWh in a half-hour", float(main.max_kwh.max()))

    # -- write panel
    con.execute(f"""CREATE TEMP TABLE panel AS
        SELECT g.lclid, g.tariff_group, c.ts_start_utc, c.ts_start_local, c.date_local, c.slot_local, c.hour_local,
               c.day_type, c.season, c.tariff, c.price_dyn, c.price_flat, g.kwh, h.coverage
        FROM g13 g JOIN cal c ON g.ts_stamp_utc = c.ts_stamp_utc JOIN hh h USING (lclid)
        WHERE g.n_vals = 1 AND h.coverage >= {keep_min}""")
    assert_panel_invariants(con, "panel")
    dst = out_path(cfg, "processed", "panel_2013.parquet")
    con.execute(f"COPY (SELECT * FROM panel ORDER BY lclid, ts_start_utc) TO '{dst}' (FORMAT parquet, COMPRESSION zstd)")
    n_panel, n_panel_hh = con.execute("SELECT count(*), count(DISTINCT lclid) FROM panel").fetchall()[0]
    log.h("Output")
    log.kv("panel rows", n_panel)
    log.kv("panel households (coverage ≥ %.2f)" % keep_min, n_panel_hh)
    log.note("- Invariants checked: unique (lclid, ts_start_utc); kWh ≥ 0; tariff ∈ {High, Normal, Low}; "
             "no null price; one tariff group per household; every slot priced; DST-day slots Normal.")
    log.note(f"- Output: `{dst.relative_to(ROOT)}`, `households.parquet`, `slot_calendar.parquet`.")
    log.write()


if __name__ == "__main__":
    run(load_config())
