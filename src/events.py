"""Stage 5.2b — events, event windows and control days (tariff-only; no household data).

Event   = maximal run of consecutive High (or Low) half-hours in the tariff (local clock).
Window  = [start - 6 h, end + 6 h) in elapsed time (D9), truncated at the year edges.
Control = for each event, the 4 nearest dates whose matched local clock-hours over the whole window
          have the same day type date by date and lie outside every event's ±6 h window (D4, D8, D12);
          DST dates excluded; ties -> earlier.

Outputs
  data/processed/events.parquet        one row per event
  data/processed/control_days.parquet  event_id, control_date, delta_days, rank
  data/processed/window_slots.parquet  slot-level event and control windows with relative time
  outputs/logs/events.md
"""
from __future__ import annotations

import pandas as pd

from src.common import ROOT, StageLog, load_config, out_path

HALF = pd.Timedelta(minutes=30)


def find_events(cal: pd.DataFrame, tz: str = "Europe/London") -> pd.DataFrame:
    """Runs of identical non-Normal tariff labels in local time order.

    `cal` needs ts_start_local, tariff, day_type, date_local, season (from the slot calendar).
    Times: *_local = London wall clock; *_utc = naive UTC. end_* is the first slot AFTER the event.
    """
    t = (cal.drop_duplicates("ts_start_local")
            .sort_values("ts_start_local")[["ts_start_local", "tariff", "date_local", "day_type", "season"]]
            .reset_index(drop=True))
    run_id = (t["tariff"] != t["tariff"].shift()).cumsum()
    nz = t[t["tariff"] != "Normal"]
    ev = (nz.groupby(run_id[nz.index])
            .agg(type=("tariff", "first"), start_local=("ts_start_local", "min"), last_local=("ts_start_local", "max"),
                 n_slots=("ts_start_local", "size"), date_local=("date_local", "first"),
                 day_type=("day_type", "first"), season=("season", "first"))
            .reset_index(drop=True).sort_values("start_local").reset_index(drop=True))
    assert ((ev["last_local"] - ev["start_local"]) / HALF + 1 == ev["n_slots"]).all(), "non-contiguous run"
    ev["end_local"] = ev["last_local"] + HALF
    loc = lambda s: s.dt.tz_localize(tz, ambiguous="raise", nonexistent="raise").dt.tz_convert("UTC").dt.tz_localize(None)
    ev["start_utc"] = loc(ev["start_local"])
    ev["end_utc"] = loc(ev["end_local"])
    ev["crosses_midnight"] = ev["last_local"].dt.normalize() != ev["start_local"].dt.normalize()
    ev["event_id"] = [f"{t[0]}{i:03d}" for t, i in zip(ev["type"], ev.groupby("type").cumcount() + 1)]
    cols = ["event_id", "type", "start_local", "end_local", "start_utc", "end_utc", "n_slots",
            "date_local", "day_type", "season", "crosses_midnight"]
    return ev[cols]


def flag_clean_windows(ev: pd.DataFrame, window_hours: float) -> pd.DataFrame:
    """clean_window = no other event overlaps [start - h, end + h) (D4 robustness sample)."""
    w = pd.Timedelta(hours=window_hours)
    out = ev.copy()
    clean = []
    for i, r in ev.iterrows():
        o = ev.drop(index=i)
        clean.append(not ((o["start_utc"] < r["end_utc"] + w) & (o["end_utc"] > r["start_utc"] - w)).any())
    out["clean_window"] = clean
    return out


def event_window(ev_row: pd.Series, cal_utc: pd.Index, window_hours: float) -> pd.DataFrame:
    """Window slots of one event (UTC elapsed time) with relative time; truncated to slots in `cal_utc`."""
    w = pd.Timedelta(hours=window_hours)
    ts = pd.Series(pd.date_range(ev_row["start_utc"] - w, ev_row["end_utc"] + w, freq="30min", inclusive="left"),
                   dtype="datetime64[us]")
    ts = ts[ts.isin(cal_utc)].reset_index(drop=True)
    df = pd.DataFrame({"ts_start_utc": ts})
    df["rel_slot_start"] = ((df["ts_start_utc"] - ev_row["start_utc"]) / HALF).astype(int)
    df["rel_slot_end"] = ((df["ts_start_utc"] - ev_row["end_utc"]) / HALF).astype(int)
    df["phase"] = "event"
    df.loc[df["rel_slot_start"] < 0, "phase"] = "pre"
    df.loc[df["rel_slot_end"] >= 0, "phase"] = "post"
    return df


def select_control_days(ev: pd.DataFrame, cal: pd.DataFrame, window_hours: float, n_controls: int,
                        max_days: int, exclude_dates: list[str],
                        extra_blocked: pd.Index | None = None) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Control dates and their matched window slots.

    For an event starting on local date d0, a candidate date c (1..max_days away, not excluded) is valid
    if every window slot, shifted by (c - d0) days on the LOCAL clock:
      - exists in the calendar and falls on a non-excluded date (D8);
      - falls on a date with the same day type as the matching event-window date, date by date (D12a);
      - lies outside every event's ±window, the event's own included (D12b), hence is also Normal;
      - is not in `extra_blocked` (UTC slots; used for placebo events, whose controls must also avoid
        the real events' windows).
    Nearest first; ties -> earlier date. Returns (control_days, control_slots).
    """
    excl = {pd.Timestamp(x) for x in exclude_dates}
    cal_utc = pd.Index(cal["ts_start_utc"])
    local_unique = cal.drop_duplicates("ts_start_local", keep=False).set_index("ts_start_local")
    cal_by_utc = cal.set_index("ts_start_utc")
    dtype_by_date = cal.drop_duplicates("date_local").set_index("date_local")["day_type"]
    in_any_window = pd.Index(pd.concat([event_window(e, cal_utc, window_hours)["ts_start_utc"]
                                        for _, e in ev.iterrows()]).unique()) if len(ev) else pd.Index([])
    if extra_blocked is not None:
        in_any_window = in_any_window.union(pd.Index(extra_blocked))
    days, slots = [], []
    for _, e in ev.iterrows():
        win = event_window(e, cal_utc, window_hours)
        win_local = cal_by_utc.loc[win["ts_start_utc"], "ts_start_local"].to_numpy()
        win_dtype = dtype_by_date.loc[pd.DatetimeIndex(win_local).normalize()].to_numpy()
        d0 = e["start_local"].normalize()
        cands = sorted([k for k in range(-max_days, max_days + 1) if k != 0], key=lambda k: (abs(k), k))
        rank = 0
        for k in cands:
            c = d0 + pd.Timedelta(days=k)
            if c not in dtype_by_date.index or dtype_by_date[c] != e["day_type"] or c in excl:
                continue
            matched = pd.DatetimeIndex(win_local) + pd.Timedelta(days=k)
            if not matched.isin(local_unique.index).all():
                continue
            if matched.normalize().isin(list(excl)).any():
                continue
            if (dtype_by_date.reindex(matched.normalize()).to_numpy() != win_dtype).any():   # D12a
                continue
            m = local_unique.loc[matched]
            if m["ts_start_utc"].isin(in_any_window).any():                                   # D12b
                continue
            assert (m["tariff"] == "Normal").all()
            rank += 1
            days.append({"event_id": e["event_id"], "control_date": c, "delta_days": k, "rank": rank})
            s = win.copy()
            s["ts_start_utc"] = m["ts_start_utc"].to_numpy()
            s["control_date"] = c
            slots.append(s.assign(event_id=e["event_id"]))
            if rank == n_controls:
                break
    cd = pd.DataFrame(days, columns=["event_id", "control_date", "delta_days", "rank"])
    cs = pd.concat(slots, ignore_index=True) if slots else pd.DataFrame()
    return cd, cs


def build_window_slots(ev: pd.DataFrame, cal: pd.DataFrame, control_slots: pd.DataFrame,
                       window_hours: float) -> pd.DataFrame:
    """Slot-level table: event windows (is_control=False) + matched control windows (is_control=True)."""
    cal_utc = pd.Index(cal["ts_start_utc"])
    parts = []
    for _, e in ev.iterrows():
        parts.append(event_window(e, cal_utc, window_hours).assign(event_id=e["event_id"], control_date=pd.NaT))
    evs = pd.concat(parts, ignore_index=True).assign(is_control=False)
    ctl = control_slots.assign(is_control=True)
    out = pd.concat([evs, ctl], ignore_index=True)
    out = out.merge(ev[["event_id", "type"]], on="event_id", how="left")
    out = out.merge(cal[["ts_start_utc", "ts_start_local", "tariff"]], on="ts_start_utc", how="left")
    assert out["tariff"].notna().all()
    assert (out.loc[out.is_control, "tariff"] == "Normal").all(), "control slot with a price event"
    cols = ["event_id", "type", "is_control", "control_date", "ts_start_utc", "ts_start_local",
            "rel_slot_start", "rel_slot_end", "phase", "tariff"]
    return out[cols].sort_values(["event_id", "is_control", "control_date", "ts_start_utc"]).reset_index(drop=True)


def run(cfg: dict, window_hours: float | None = None) -> None:
    """Main run uses config events.window_hours. A robustness run (D30) passes another window size; its outputs get
    the suffix `_w<hours>` (e.g. window_slots_w3.parquet, logs/events_w3.md) and the main files are not touched."""
    ec = dict(cfg["events"])
    sfx = ""
    if window_hours is not None and window_hours != ec["window_hours"]:
        ec["window_hours"] = window_hours
        sfx = f"_w{window_hours:g}"
    log = StageLog("events" + sfx, cfg)
    cal = pd.read_parquet(out_path(cfg, "processed", "slot_calendar.parquet"))
    ev = flag_clean_windows(find_events(cal, cfg["timezone"]), ec["window_hours"])
    cd, cs = select_control_days(ev, cal, ec["window_hours"], ec["n_control_days"],
                                 ec["control_search_max_days"], ec["exclude_control_dates"])
    ws = build_window_slots(ev, cal, cs, ec["window_hours"])
    ev = ev.merge(cd.groupby("event_id").size().rename("n_controls").reset_index(), on="event_id", how="left")
    ev["n_controls"] = ev["n_controls"].fillna(0).astype(int)

    ev.to_parquet(out_path(cfg, "processed", f"events{sfx}.parquet"), index=False)
    cd.to_parquet(out_path(cfg, "processed", f"control_days{sfx}.parquet"), index=False)
    ws.to_parquet(out_path(cfg, "processed", f"window_slots{sfx}.parquet"), index=False)

    log.h("Events")
    summ = ev.groupby("type").agg(events=("event_id", "size"), event_days=("date_local", "nunique"),
                                  min_slots=("n_slots", "min"), median_slots=("n_slots", "median"),
                                  max_slots=("n_slots", "max"), crosses_midnight=("crosses_midnight", "sum"),
                                  weekend=("day_type", lambda s: int((s == "weekend").sum())),
                                  bst=("season", lambda s: int((s == "BST").sum())),
                                  clean_window=("clean_window", "sum")).reset_index()
    log.table(summ)
    back_to_back = int(ev["start_utc"].isin(ev["end_utc"]).sum())
    log.kv("back-to-back event pairs (no Normal slot between)", back_to_back)
    log.kv("events overlapping another event's ±%gh window" % ec["window_hours"], int((~ev.clean_window).sum()))
    trunc = ws[~ws.is_control].groupby("event_id").size()
    slots_per_hour = 60 // cfg["slot_minutes"]
    full = ((ev.set_index("event_id")["n_slots"]) + 2 * slots_per_hour * ec["window_hours"]).reindex(trunc.index)
    log.kv("event windows truncated at year edge", int((trunc < full).sum()))

    log.h(f"Control days ({ec['n_control_days']} nearest within ±{ec['control_search_max_days']} d; same day type on "
          "every date of the window; outside every event's ±window; DST dates excluded)")
    log.table(ev.groupby(["type", "n_controls"]).size().rename("events").reset_index())
    log.kv("mean |delta_days|", float(cd["delta_days"].abs().mean()))
    log.kv("max |delta_days|", int(cd["delta_days"].abs().max()))
    log.kv("events with fewer than %d controls" % ec["n_control_days"], int((ev.n_controls < ec["n_control_days"]).sum()))
    log.h("Window slots")
    log.table(ws.groupby(["type", "is_control", "phase"]).size().rename("slots").reset_index())
    log.kv("window hours", ec["window_hours"])
    log.kv("event-window half-hours (union)", int(ws.loc[~ws.is_control, "ts_start_utc"].nunique()))
    log.note(f"- Outputs: `events{sfx}.parquet`, `control_days{sfx}.parquet`, `window_slots{sfx}.parquet` "
             "(slot level; join to panel on ts_start_utc).")
    log.write()


if __name__ == "__main__":
    import argparse

    ap = argparse.ArgumentParser()
    ap.add_argument("--window-hours", type=float, default=None, help="robustness window (D30); default: config")
    run(load_config(), ap.parse_args().window_hours)
