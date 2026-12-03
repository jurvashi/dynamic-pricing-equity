"""Placebo (fake) events for the RQ1 placebo test (D16).

Each real event gets one fake twin: same type, local clock span, duration, day type (date by date) and
season, on the event-free date whose **Std-group** daily demand is closest to the real event day's.
Std households pay a flat price, so their demand reflects weather and grid conditions but not prices;
ToU consumption is never used to choose dates. A fake window may not touch any real event's ±6 h window
or another fake window. Fake events then get control days with the same rules as real ones (D8, D12),
also avoiding real and fake windows.

Outputs
  data/processed/placebo_events.parquet        one row per placebo event (with its real twin)
  data/processed/placebo_control_days.parquet
  data/processed/placebo_window_slots.parquet  slot-level windows; `fake_tariff` = High/Low/Normal
  data/processed/placebo_req_{events,control_days,window_slots}.parquet
      sensitivity set (D17): same rules, but a twin is accepted only if it gets >= 1 control day
  outputs/logs/placebo.md
"""
from __future__ import annotations

import duckdb
import pandas as pd

from src.common import StageLog, duck, load_config, out_path
from src.events import HALF, build_window_slots, event_window, select_control_days


def daily_std_demand(con: duckdb.DuckDBPyConnection, panel_path, min_coverage: float) -> pd.Series:
    """Mean kWh per household-half-hour of the Std (flat-tariff) group, by local date."""
    return con.execute(f"""SELECT date_local, avg(kwh) AS demand FROM read_parquet('{panel_path}')
                           WHERE tariff_group = 'Std' AND coverage >= {min_coverage}
                           GROUP BY 1 ORDER BY 1""").df().set_index("date_local")["demand"]


def real_windows(ev: pd.DataFrame, cal: pd.DataFrame, window_hours: float) -> pd.Index:
    cal_utc = pd.Index(cal["ts_start_utc"])
    return pd.Index(pd.concat([event_window(e, cal_utc, window_hours)["ts_start_utc"]
                               for _, e in ev.iterrows()]).unique())


def select_placebo_dates(ev: pd.DataFrame, cal: pd.DataFrame, demand: pd.Series, window_hours: float,
                         exclude_dates: list[str], require_control: bool = False,
                         max_control_days: int = 28) -> pd.DataFrame:
    """One demand-matched fake twin per real event (events processed in start order).

    Candidate date c for real event e (start date d0) is eligible if, after shifting e's whole ±window by
    (c - d0) days on the LOCAL clock: every slot exists (no DST gap/repeat) and is not on an excluded date;
    each date has the same day type as the matching real-window date; c has the same season as d0; no slot
    lies in any real event's ±window; and no slot overlaps a fake window chosen earlier.
    Among eligible dates: smallest |demand(c) - demand(d0)|, ties -> earlier date.

    require_control (sensitivity D17): a date is eligible only if the fake event would get at least one
    control day under the D8/D12 rules (within `max_control_days`), avoiding real windows, earlier fake
    windows and controls already reserved. The nearest such control is then reserved, so later fake windows
    cannot take it and every accepted twin keeps at least one control day.
    """
    excl = {pd.Timestamp(x) for x in exclude_dates}
    cal_utc = pd.Index(cal["ts_start_utc"])
    local_unique = cal.drop_duplicates("ts_start_local", keep=False).set_index("ts_start_local")
    cal_by_utc = cal.set_index("ts_start_utc")
    by_date = cal.drop_duplicates("date_local").set_index("date_local")
    blocked = set(real_windows(ev, cal, window_hours))
    used: set = set()
    dates = by_date.index
    rows = []
    for _, e in ev.sort_values("start_utc").iterrows():
        win = event_window(e, cal_utc, window_hours)
        win_local = pd.DatetimeIndex(cal_by_utc.loc[win["ts_start_utc"], "ts_start_local"].to_numpy())
        win_dtype = by_date["day_type"].reindex(win_local.normalize()).to_numpy()
        d0 = e["start_local"].normalize()
        cands = []
        for c in dates:
            if c == d0 or c in excl or by_date.at[c, "season"] != e["season"] or c not in demand.index:
                continue
            k = c - d0
            matched = win_local + k
            if not matched.isin(local_unique.index).all() or matched.normalize().isin(list(excl)).any():
                continue
            if (by_date["day_type"].reindex(matched.normalize()).to_numpy() != win_dtype).any():
                continue
            utc = local_unique.loc[matched, "ts_start_utc"]
            if utc.isin(blocked).any() or utc.isin(used).any():
                continue
            cands.append((abs(demand[c] - demand[d0]), c, k, utc))
        cands.sort(key=lambda t: (t[0], t[1]))                    # smallest gap; ties -> earlier date
        chosen = None
        for gap, c, k, utc in cands:
            start_utc = local_unique.at[e["start_local"] + k, "ts_start_utc"]
            row = {"event_id": "P" + e["event_id"], "real_event_id": e["event_id"], "type": e["type"],
                   "start_local": e["start_local"] + k, "end_local": e["end_local"] + k,
                   "start_utc": start_utc, "end_utc": start_utc + e["n_slots"] * HALF, "n_slots": e["n_slots"],
                   "date_local": c, "day_type": by_date.at[c, "day_type"], "season": by_date.at[c, "season"],
                   "crosses_midnight": e["crosses_midnight"], "delta_days": int(k.days),
                   "demand_real": float(demand[d0]), "demand_placebo": float(demand[c]), "demand_gap": float(gap)}
            if require_control:
                _, cs = select_control_days(pd.DataFrame([row]), cal, window_hours, 1, max_control_days,
                                            exclude_dates, extra_blocked=pd.Index(list(blocked | used)))
                if cs.empty:
                    continue
                used.update(cs["ts_start_utc"])                    # reserve this twin's nearest control
            chosen = (row, utc)
            break
        if chosen is None:
            continue
        row, utc = chosen
        used.update(utc)
        rows.append(row)
    return pd.DataFrame(rows)


def placebo_window_slots(pev: pd.DataFrame, cal: pd.DataFrame, control_slots: pd.DataFrame,
                         window_hours: float) -> pd.DataFrame:
    """Slot table for placebo windows + their controls, with `fake_tariff` (High/Low inside fake events)."""
    ws = build_window_slots(pev, cal, control_slots, window_hours)
    assert (ws["tariff"] == "Normal").all(), "a placebo or placebo-control slot has a real price event"
    ws["fake_tariff"] = "Normal"
    inside = (~ws["is_control"]) & (ws["phase"] == "event")
    ws.loc[inside, "fake_tariff"] = ws.loc[inside, "type"]
    return ws


def build_placebo_set(ev, cal, demand, ec, require_control: bool):
    """Placebo events, their control days and slot table (primary D16 set, or the D17 sensitivity set)."""
    pev = select_placebo_dates(ev, cal, demand, ec["window_hours"], ec["exclude_control_dates"],
                               require_control=require_control, max_control_days=ec["control_search_max_days"])
    blocked = real_windows(ev, cal, ec["window_hours"])
    pcd, pcs = select_control_days(pev, cal, ec["window_hours"], ec["n_control_days"],
                                   ec["control_search_max_days"], ec["exclude_control_dates"], extra_blocked=blocked)
    pws = placebo_window_slots(pev, cal, pcs, ec["window_hours"])
    pev = pev.merge(pcd.groupby("event_id").size().rename("n_controls").reset_index(), on="event_id", how="left")
    pev["n_controls"] = pev["n_controls"].fillna(0).astype(int)
    assert not pws["ts_start_utc"].isin(blocked).any()
    if require_control:
        assert (pev["n_controls"] >= 1).all(), "a D17 placebo twin has no control day"
    return pev, pcd, pws


def log_placebo_set(log: StageLog, ev, pev, pws) -> None:
    found = ev.groupby("type").size().rename("real_events").to_frame().join(
        pev.groupby("type").agg(placebo_events=("event_id", "size"), mean_abs_delta_days=("delta_days", lambda s: s.abs().mean()),
                                mean_demand_gap_kwh=("demand_gap", "mean"),
                                mean_demand_real=("demand_real", "mean"), mean_demand_placebo=("demand_placebo", "mean")))
    log.table(found.reset_index())
    log.kv("real events without a placebo twin", len(ev) - len(pev))
    log.note("\n**Control days per placebo event** (same rules as real events, also avoiding real and fake windows)")
    log.table(pev.groupby(["type", "n_controls"]).size().rename("events").reset_index())
    log.note("\n**Placebo window slots**")
    log.table(pws.groupby(["type", "is_control", "fake_tariff"]).size().rename("slots").reset_index())


def run(cfg: dict) -> None:
    log = StageLog("placebo", cfg)
    ec = cfg["events"]
    con = duck(cfg)
    cal = pd.read_parquet(out_path(cfg, "processed", "slot_calendar.parquet"))
    ev = pd.read_parquet(out_path(cfg, "processed", "events.parquet"))
    panel = out_path(cfg, "processed", "panel_2013.parquet")
    demand = daily_std_demand(con, panel, cfg["coverage"]["main"])

    for require, prefix, title in [
            (False, "placebo", "Primary placebo set (D16: one demand-matched fake twin per real event)"),
            (True, "placebo_req", "Sensitivity set (D17: twin must have at least one control day)")]:
        pev, pcd, pws = build_placebo_set(ev, cal, demand, ec, require)
        pev.to_parquet(out_path(cfg, "processed", f"{prefix}_events.parquet"), index=False)
        pcd.to_parquet(out_path(cfg, "processed", f"{prefix}_control_days.parquet"), index=False)
        pws.to_parquet(out_path(cfg, "processed", f"{prefix}_window_slots.parquet"), index=False)
        log.h(f"{title} -> {prefix}_*.parquet")
        log_placebo_set(log, ev, pev, pws)

    ev_days = set(ev["date_local"])
    other = demand[~demand.index.isin(ev_days)]
    log.h("Notes")
    log.kv("mean Std demand on all days without an event start (kWh/hh-half-hour)", float(other.mean()))
    log.note("- Demand = mean kWh per household-half-hour, Std group (flat tariff), main sample.")
    log.note("- Control days follow D8/D12 and also avoid real windows and all fake windows of the same set.")
    log.note("- Checked: no placebo or placebo-control slot lies in a real event's ±window; all have real tariff Normal.")
    log.note("- D17 set: each accepted twin reserves its nearest control during selection; asserted n_controls >= 1.")
    log.write()


if __name__ == "__main__":
    run(load_config())
