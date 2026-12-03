import pandas as pd

from src.events import find_events, select_control_days
from src.placebo import placebo_window_slots, real_windows, select_placebo_dates
from tests.test_events import EXCL, TZ, make_cal

T = pd.Timestamp


def demand_for(cal, special: dict, base: float = 1.0) -> pd.Series:
    d = pd.Series(base, index=pd.DatetimeIndex(sorted(cal.date_local.unique())))
    for k, v in special.items():
        d[T(k)] = v
    return d


def run_placebo(events, special):
    cal = make_cal(events)
    ev = find_events(cal, TZ)
    pev = select_placebo_dates(ev, cal, demand_for(cal, special), 6, EXCL)
    return cal, ev, pev


def test_closest_demand_and_tiebreak():
    # Real event Wed 13 Feb (demand 2.0). Thu 21 Feb = 2.5 and Tue 5 Mar = 1.5: equal gap 0.5 -> earlier (21 Feb).
    # Everything else has demand 1.0 (gap 1.0).
    _, _, pev = run_placebo([("2013-02-13 17:00", 4, "High")],
                            {"2013-02-13": 2.0, "2013-02-21": 2.5, "2013-03-05": 1.5})
    assert len(pev) == 1
    p = pev.iloc[0]
    assert p.date_local == T("2013-02-21") and p.delta_days == 8 and p.demand_gap == 0.5
    assert p.start_local == T("2013-02-21 17:00") and p.start_utc == T("2013-02-21 17:00")
    assert p.end_utc - p.start_utc == pd.Timedelta(hours=2) and p.event_id == "PH001"


def test_same_season_only():
    # The best-demand date is in summer (BST) -> not allowed for a winter (GMT) event.
    _, _, pev = run_placebo([("2013-02-13 17:00", 4, "High")],
                            {"2013-02-13": 2.0, "2013-07-10": 2.0, "2013-02-20": 1.8})
    assert pev.iloc[0].date_local == T("2013-02-20")


def test_day_type_date_by_date():
    # Wed 17:00 event; window spills into Thu. Fri 15 Feb has the best demand, but its window would
    # spill into Saturday (weekend) -> rejected; next best Mon 18 Feb.
    _, _, pev = run_placebo([("2013-02-13 17:00", 4, "High")],
                            {"2013-02-13": 2.0, "2013-02-15": 2.0, "2013-02-18": 1.9})
    assert pev.iloc[0].date_local == T("2013-02-18")


def test_bst_placebo_maps_to_utc():
    _, _, pev = run_placebo([("2013-07-10 17:00", 4, "High")], {"2013-07-10": 2.0, "2013-07-17": 2.0})
    p = pev.iloc[0]
    assert p.date_local == T("2013-07-17") and p.start_utc == T("2013-07-17 16:00")


def test_avoids_real_windows_and_other_placebos():
    # Two real events at the same clock time; the single best-demand date (Wed 20 Feb) can host only one
    # fake window. Fri 22 Feb also has high demand but holds a real Low event at 18:00 -> never used.
    cal, ev, pev = run_placebo([("2013-02-13 17:00", 4, "High"), ("2013-02-27 17:00", 4, "High"),
                                ("2013-02-22 18:00", 2, "Low")],
                               {"2013-02-13": 2.0, "2013-02-27": 2.0, "2013-02-20": 2.0,
                                "2013-02-22": 2.0, "2013-02-19": 1.9})
    real_ids = set(ev.query("type == 'High'").event_id)
    hp = pev[pev.real_event_id.isin(real_ids)].set_index("real_event_id")
    assert hp.loc["H001", "date_local"] == T("2013-02-20")
    assert hp.loc["H002", "date_local"] == T("2013-02-19")
    assert T("2013-02-22") not in set(pev.date_local)
    blocked = set(real_windows(ev, cal, 6))
    cal_utc = pd.Index(cal.ts_start_utc)
    from src.events import event_window
    seen = set()
    for _, p in pev.iterrows():
        s = set(event_window(p, cal_utc, 6).ts_start_utc)
        assert not (s & blocked) and not (s & seen)
        seen |= s


def test_placebo_controls_avoid_real_and_placebo_windows():
    cal, ev, pev = run_placebo([("2013-02-13 17:00", 4, "High"), ("2013-02-19 17:00", 2, "Low")],
                               {"2013-02-13": 2.0, "2013-02-20": 2.0})
    blocked = real_windows(ev, cal, 6)
    pcd, pcs = select_control_days(pev, cal, 6, 4, 28, EXCL, extra_blocked=blocked)
    pws = placebo_window_slots(pev, cal, pcs, 6)
    placebo_win = set(pws.loc[~pws.is_control, "ts_start_utc"])
    ctl = set(pws.loc[pws.is_control, "ts_start_utc"])
    assert not (ctl & set(blocked)) and not (ctl & placebo_win)
    assert (pws.tariff == "Normal").all()
    fake = pws[~pws.is_control]
    assert set(fake.loc[fake.phase == "event", "fake_tariff"]) <= {"High", "Low"}
    assert (pws.loc[pws.is_control | (pws.phase != "event"), "fake_tariff"] == "Normal").all()
    assert (fake.groupby("event_id").fake_tariff.apply(lambda s: (s != "Normal").sum())
            == pev.set_index("event_id").n_slots.reindex(fake.event_id.unique())).all()


# --- D17 sensitivity: twins must have at least one control day -------------------------------------------

def test_require_control_skips_date_without_controls():
    # Best-demand date Wed 20 Feb; with a 1-day control search its only same-type neighbours (Tue 19, Thu 21)
    # hold real Low events at the same clock time, so 20 Feb has no control. Default mode still picks it;
    # require_control moves to the next-best date, Tue 26 Feb, which has a free neighbour.
    events = [("2013-02-13 17:00", 4, "High"), ("2013-02-19 17:00", 2, "Low"), ("2013-02-21 17:00", 2, "Low")]
    special = {"2013-02-13": 2.0, "2013-02-20": 2.0, "2013-02-26": 1.9}
    cal = make_cal(events)
    ev = find_events(cal, TZ)
    d = demand_for(cal, special)
    plain = select_placebo_dates(ev, cal, d, 6, EXCL).set_index("real_event_id")
    req = select_placebo_dates(ev, cal, d, 6, EXCL, require_control=True, max_control_days=1).set_index("real_event_id")
    assert plain.loc["H001", "date_local"] == T("2013-02-20")
    assert req.loc["H001", "date_local"] == T("2013-02-26")
    blocked = real_windows(ev, cal, 6)
    pcd, _ = select_control_days(req.reset_index(), cal, 6, 4, 1, EXCL, extra_blocked=blocked)
    assert set(pcd.event_id) == set(req.event_id)          # every twin has >= 1 control


def test_require_control_reserves_control_for_earlier_twin():
    # Two real High events at 17:00; best-demand dates Tue 19 and Wed 20 Feb (tie -> 19 Feb for H001).
    # Mon 18 Feb holds a real Low event at 17:00, so with a 1-day search H001's twin can only use Wed 20 Feb
    # as control, and reserves it. H002's twin would otherwise take 20 Feb; with reservation it cannot.
    events = [("2013-02-13 17:00", 4, "High"), ("2013-02-27 17:00", 4, "High"), ("2013-02-18 17:00", 2, "Low")]
    special = {"2013-02-13": 2.0, "2013-02-27": 2.0, "2013-02-19": 2.0, "2013-02-20": 2.0}
    cal = make_cal(events)
    ev = find_events(cal, TZ)
    d = demand_for(cal, special)
    plain = select_placebo_dates(ev, cal, d, 6, EXCL).set_index("real_event_id")
    req = select_placebo_dates(ev, cal, d, 6, EXCL, require_control=True, max_control_days=1).set_index("real_event_id")
    assert plain.loc["H001", "date_local"] == T("2013-02-19") and plain.loc["H002", "date_local"] == T("2013-02-20")
    assert req.loc["H001", "date_local"] == T("2013-02-19")
    assert req.loc["H002", "date_local"] != T("2013-02-20")
    blocked = real_windows(ev, cal, 6)
    pcd, _ = select_control_days(req.reset_index(), cal, 6, 4, 1, EXCL, extra_blocked=blocked)
    assert set(pcd.event_id) == set(req.event_id)
    assert T("2013-02-20") in set(pcd.loc[pcd.event_id == req.loc["H001", "event_id"], "control_date"])
