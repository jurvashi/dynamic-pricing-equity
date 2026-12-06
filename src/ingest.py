"""Stage 5.1 — ingest: faithful typed copy of the raw files. No rows are dropped here.

Outputs
  data/interim/readings_raw.parquet  all years, every CSV row, typed
  data/interim/tariff_2013.parquet   validated tariff schedule (London local time, slot start)
  outputs/logs/ingest.md
"""
from __future__ import annotations

import glob
import gzip
from pathlib import Path

import duckdb
import openpyxl
import pandas as pd

from src.common import ROOT, StageLog, duck, load_config, out_path

TARIFF_LABELS = {"High", "Normal", "Low"}


# ---------------------------------------------------------------- consumption
def _open_raw(path: Path):
    """Binary handle on a raw CSV; `.gz` files (the bundled sample) are decompressed on the fly."""
    return gzip.open(path, "rb") if str(path).endswith(".gz") else open(path, "rb")


def check_headers(paths: list[Path], expected: str) -> None:
    """Every CSV must have exactly the expected header (incl. the trailing space)."""
    for p in paths:
        with _open_raw(p) as f:
            first = f.readline().decode("utf-8").rstrip("\r\n")
        assert first == expected, f"{p.name}: unexpected header {first!r}"


def count_raw_lines(path: Path, chunk: int = 1 << 26) -> int:
    """Number of data lines (excluding header), counted independently of DuckDB."""
    n_nl, last = 0, b""
    with _open_raw(path) as f:
        while block := f.read(chunk):
            n_nl += block.count(b"\n")
            last = block[-1:]
    lines = n_nl + (1 if last not in (b"\n", b"") else 0)
    return lines - 1


def read_raw_consumption(con: duckdb.DuckDBPyConnection, pattern: str) -> duckdb.DuckDBPyRelation:
    """All CSVs as VARCHAR with standard column names (the header row is skipped)."""
    return con.sql(
        f"""SELECT * FROM read_csv('{pattern}', header=true, all_varchar=true, filename=true,
              columns={{'lclid':'VARCHAR','tariff_group':'VARCHAR','datetime_txt':'VARCHAR','kwh_txt':'VARCHAR'}})"""
    )


def parse_consumption(rel: duckdb.DuckDBPyRelation) -> duckdb.DuckDBPyRelation:
    """Type the raw text columns. `DateTime` is 'YYYY-MM-DD HH:MM:SS.0000000' (7 fractional digits).

    Columns: lclid, tariff_group, ts_stamp_utc, ts_frac, kwh, is_null_str, kwh_parse_failed, source_file.
    """
    return rel.project(
        """lclid,
           tariff_group,
           strptime(left(datetime_txt, 19), '%Y-%m-%d %H:%M:%S') AS ts_stamp_utc,
           substr(datetime_txt, 20) AS ts_frac,
           TRY_CAST(trim(kwh_txt) AS DOUBLE) AS kwh,
           trim(kwh_txt) = 'Null' AS is_null_str,
           (TRY_CAST(trim(kwh_txt) AS DOUBLE) IS NULL AND trim(kwh_txt) <> 'Null') AS kwh_parse_failed,
           regexp_extract(filename, '[^/]+$') AS source_file"""
    )


# ---------------------------------------------------------------- tariff
def validate_tariff(df: pd.DataFrame, expected_rows: int, year: int) -> None:
    assert list(df.columns) == ["ts_local", "tariff"], df.columns
    assert len(df) == expected_rows, f"tariff rows {len(df)} != {expected_rows}"
    assert df["ts_local"].is_unique, "duplicate tariff timestamps"
    assert set(df["tariff"].unique()) <= TARIFF_LABELS, set(df["tariff"].unique())
    ts = df["ts_local"].sort_values()
    assert (ts.diff().dropna() == pd.Timedelta(minutes=30)).all(), "tariff grid has gaps"
    assert ts.iloc[0] == pd.Timestamp(f"{year}-01-01 00:00"), ts.iloc[0]
    assert ((ts.dt.minute % 30 == 0) & (ts.dt.second == 0)).all()


def read_tariff(path: Path, prices: dict, expected_rows: int, year: int) -> pd.DataFrame:
    """Sheet1 of Tariffs.xlsx -> ts_local (London local, slot start), tariff, price_dyn (p/kWh)."""
    wb = openpyxl.load_workbook(path, read_only=True)
    for ws in wb.worksheets[1:]:
        vals = [v for row in ws.iter_rows(values_only=True) for v in row if v is not None]
        assert not vals, f"sheet {ws.title} is not empty"
    wb.close()
    raw = pd.read_excel(path, sheet_name=0)
    assert list(raw.columns) == ["TariffDateTime", "Tariff"], list(raw.columns)
    df = pd.DataFrame({"ts_local": pd.to_datetime(raw["TariffDateTime"]).astype("datetime64[us]"),
                       "tariff": raw["Tariff"].astype("str")})
    validate_tariff(df, expected_rows, year)
    df = df.sort_values("ts_local").reset_index(drop=True)
    df["price_dyn"] = df["tariff"].map({k: float(prices[k]) for k in TARIFF_LABELS})
    return df


# ---------------------------------------------------------------- run
def run(cfg: dict) -> None:
    log = StageLog("ingest", cfg)
    con = duck(cfg)
    pattern = str(ROOT / cfg["paths"]["raw_glob"])
    paths = sorted(Path(p) for p in glob.glob(pattern))
    log.h("Consumption CSVs")
    log.kv("files", len(paths))
    check_headers(paths, cfg["raw"]["expected_header"])
    log.note("- Header identical in every file (incl. trailing space in the kWh column name).")
    n_lines = sum(count_raw_lines(p) for p in paths)
    log.kv("data lines in files (independent count)", n_lines)

    dst = out_path(cfg, "interim", "readings_raw.parquet")
    parsed = parse_consumption(read_raw_consumption(con, pattern))
    parsed.create_view("parsed")
    con.execute(f"COPY (SELECT * FROM parsed) TO '{dst}' (FORMAT parquet, COMPRESSION zstd)")
    r = f"read_parquet('{dst}')"

    n_rows = con.execute(f"SELECT count(*) FROM {r}").fetchall()[0][0]
    log.kv("rows written", n_rows)
    assert n_rows == n_lines, f"rows read {n_rows} != data lines {n_lines}"
    bad_frac = con.execute(f"SELECT count(*) FROM {r} WHERE ts_frac <> '.0000000'").fetchall()[0][0]
    assert bad_frac == 0, f"{bad_frac} timestamps with non-zero fractional seconds"
    log.note("- All timestamps have fractional part `.0000000`.")

    groups = con.execute(
        f"SELECT tariff_group, count(*) AS rows, count(DISTINCT lclid) AS households FROM {r} GROUP BY 1 ORDER BY 1"
    ).df()
    assert set(groups["tariff_group"]) == set(cfg["raw"]["groups"]), groups
    log.table(groups)
    n_hh = con.execute(f"SELECT count(DISTINCT lclid) FROM {r}").fetchall()[0][0]
    n_switch = con.execute(f"SELECT count(*) FROM (SELECT lclid FROM {r} GROUP BY 1 HAVING count(DISTINCT tariff_group) > 1)").fetchall()[0][0]
    log.kv("households", n_hh)
    log.kv("households with more than one tariff_group", n_switch)
    s = con.execute(
        f"""SELECT min(ts_stamp_utc), max(ts_stamp_utc), sum(is_null_str::INT), sum(kwh_parse_failed::INT),
                   sum((NOT (second(ts_stamp_utc) = 0 AND minute(ts_stamp_utc) IN (0, 30)))::INT),
                   min(kwh), max(kwh)
            FROM {r}"""
    ).fetchall()[0]
    log.kv("first timestamp", s[0])
    log.kv("last timestamp", s[1])
    log.kv("kWh = 'Null' string", s[2])
    log.kv("kWh non-numeric (other than 'Null')", s[3])
    log.kv("off-grid timestamps (not :00/:30)", s[4])
    log.kv("min kWh", s[5])
    log.kv("max kWh", s[6])
    log.note(f"- Output: `{dst.relative_to(ROOT)}` (no rows dropped at this stage).")

    log.h("Tariff schedule")
    tariff = read_tariff(ROOT / cfg["paths"]["tariff_xlsx"], cfg["prices_p_per_kwh"], cfg["slots_per_year"], cfg["year"])
    tdst = out_path(cfg, "interim", "tariff_2013.parquet")
    tariff.to_parquet(tdst, index=False)
    shares = tariff["tariff"].value_counts().rename_axis("tariff").reset_index(name="slots")
    shares["share"] = shares["slots"] / len(tariff)
    log.kv("rows", len(tariff))
    log.kv("range", f"{tariff.ts_local.min()} → {tariff.ts_local.max()} (London local, slot start)")
    log.table(shares)
    log.note("- Sheet2/Sheet3 empty; grid complete at 30 min; labels exactly {High, Normal, Low}.")
    log.note(f"- Output: `{tdst.relative_to(ROOT)}`.")
    log.write()


if __name__ == "__main__":
    run(load_config())
