import pandas as pd
import pytest

from src.clean import attach_tariff, build_slot_calendar
from src.events import build_window_slots, event_window, find_events, flag_clean_windows, select_control_days

T = pd.Timestamp
TZ = "Europe/London"
EXCL = ["2013-03-31", "2013-10-27"]


def make_cal(events=()):
    """Full 2013 slot calendar with a synthetic tariff; events = [(local start, n_slots, label)]."""
    cal = build_slot_calendar(2013, TZ, ["2013-01-01", "2013-12-25", "2013-12-26"])
    ts = pd.Series(pd.date_range("2013-01-01", "2014-01-01", freq="30min", inclusive="left"), dtype="datetime64[us]")
    t = pd.DataFrame({"ts_local": ts, "tariff": "Normal"})
    for s, n, lab in events:
        i = t.index[t.ts_local == T(s)][0]
        t.loc[i:i + n - 1, "tariff"] = lab
    t["price_dyn"] = 0.0
    out, _ = attach_tariff(cal, t)
    return out


def test_find_events_grouping():
    cal = make_cal([("2013-01-15 17:00", 1, "High"),                 # single slot
                    ("2013-02-12 14:00", 6, "High"), ("2013-02-12 17:00", 4, "Low"),  # back-to-back
                    ("2013-07-10 23:00", 12, "Low"),                 # crosses midnight, BST
                    ("2013-01-01 00:00", 4, "Low")])                 # at the year start
    ev = find_events(cal, TZ)
    assert len(ev) == 5
    assert ev.type.tolist() == ["Low", "High", "High", "Low", "Low"]
    assert ev.event_id.tolist() == ["L001", "H001", "H002", "L002", "L003"]
    b2b_high, b2b_low = ev.iloc[2], ev.iloc[3]
    assert b2b_high.n_slots == 6 and b2b_low.n_slots == 4 and b2b_high.end_local == b2b_low.start_local
    single = ev.iloc[1]
    assert single.n_slots == 1 and single.end_local == T("2013-01-15 17:30")
    mid = ev.iloc[4]
    assert mid.crosses_midnight and not ev.iloc[:4].crosses_midnight.any()
    assert mid.season == "BST"
    assert mid.start_utc == T("2013-07-10 22:00") and mid.end_utc == T("2013-07-11 04:00")
    assert ev.iloc[1].start_utc == T("2013-01-15 17:00")             # GMT: UTC = local


def test_flag_clean_windows():
    cal = make_cal([("2013-02-12 08:00", 2, "High"),
                    ("2013-02-12 19:00", 2, "Low"),     # starts 10 h after the High ends
                    ("2013-05-15 11:00", 2, "High")])
    ev = flag_clean_windows(find_events(cal, TZ), 6)
    # H001 ends 09:00, L001 starts 19:00: gap 10 h >= 6 h -> neither is inside the other's window
    assert ev.clean_window.tolist() == [True, True, True]
    cal_6h = make_cal([("2013-02-12 08:00", 2, "High"), ("2013-02-12 15:00", 2, "Low")])  # gap exactly 6 h
    assert flag_clean_windows(find_events(cal_6h, TZ), 6).clean_window.tolist() == [True, True]
    cal2 = make_cal([("2013-02-12 08:00", 2, "High"), ("2013-02-12 14:30", 2, "Low")])  # gap 5.5 h
    assert flag_clean_windows(find_events(cal2, TZ), 6).clean_window.tolist() == [False, False]


def test_event_window_relative_time():
    cal = make_cal([("2013-02-12 17:00", 4, "High")])
    e = find_events(cal, TZ).iloc[0]
    w = event_window(e, pd.Index(cal.ts_start_utc), 6)
    assert len(w) == 12 + 4 + 12
    assert w.ts_start_utc.iloc[0] == T("2013-02-12 11:00")
    assert w.rel_slot_start.iloc[0] == -12 and w.rel_slot_start.iloc[12] == 0
    assert w.rel_slot_end.iloc[16] == 0 and w.phase.iloc[16] == "post"
    assert w.phase.value_counts().to_dict() == {"pre": 12, "event": 4, "post": 12}


def test_event_window_truncated_at_year_start():
    cal = make_cal([("2013-01-01 00:00", 4, "Low")])
    e = find_events(cal, TZ).iloc[0]
    w = event_window(e, pd.Index(cal.ts_start_utc), 6)
    assert w.rel_slot_start.min() == 0 and len(w) == 4 + 12


def ctl(cal, **kw):
    args = dict(window_hours=6, n_controls=4, max_days=28, exclude_dates=EXCL) | kw
    ev = find_events(cal, TZ)
    return ev, *select_control_days(ev, cal, **args)


def test_controls_nearest_same_daytype_tiebreak():
    # Wednesday 2013-02-13 event 17:00-19:00; window 11:00 Wed -> 01:00 Thu, i.e. spans two weekdays.
    # Nearest: Tue 12, Thu 14 (tie -> earlier first), Mon 11. Fri 15 is rejected (D12a): its window
    # spills into Sat 16 00:00-01:00, a weekend, where the event window has Thu 14, a weekday.
    # Fri 8 is rejected for the same reason; Mon 18 is next.
    ev, cd, cs = ctl(make_cal([("2013-02-13 17:00", 4, "High")]))
    assert cd.control_date.dt.strftime("%m-%d").tolist() == ["02-12", "02-14", "02-11", "02-18"]
    assert cd.delta_days.tolist() == [-1, 1, -2, 5]
    assert cd["rank"].tolist() == [1, 2, 3, 4]
    # control slots are the same LOCAL clock hours on the control date
    first = cs[cs.control_date == T("2013-02-12")]
    assert first.ts_start_utc.min() == T("2013-02-12 11:00") and len(first) == 28


def test_controls_weekend_and_bank_holiday():
    # Saturday 2013-12-28 event; Wed 25 / Thu 26 Dec are bank holidays -> weekend type
    ev, cd, _ = ctl(make_cal([("2013-12-28 17:00", 2, "High")]))
    assert cd.control_date.dt.strftime("%m-%d").tolist() == ["12-29", "12-26", "12-25", "12-22"]


def test_controls_skip_days_with_event_in_matched_hours():
    # Event Wed 13 Feb 17:00-19:00 (matched hours 11:00 -> 01:00 next day).
    # Tue 12 Feb has a Low at 21:00, inside the matched hours -> skip Tue 12.
    # Thu 14 Feb has a High at 04:00-05:00; its ±6 h window ends at 11:00, exactly where the
    # matched hours begin -> Thu 14 allowed.
    ev, cd, _ = ctl(make_cal([("2013-02-13 17:00", 4, "High"), ("2013-02-12 21:00", 2, "Low"),
                              ("2013-02-14 04:00", 2, "High")]))
    c = cd[cd.event_id == "H001"].control_date.dt.strftime("%m-%d").tolist()
    assert "02-12" not in c and c[0] == "02-14"


def test_controls_skip_other_events_windows():
    # D12b: Thu 14 Feb has a High at 06:00-07:00. It is outside the matched hours (11:00 -> 01:00),
    # but its ±6 h window [00:00, 13:00) overlaps them -> Thu 14 rejected.
    ev, cd, _ = ctl(make_cal([("2013-02-13 17:00", 4, "High"), ("2013-02-14 06:00", 2, "High")]))
    c = cd[cd.event_id == "H001"].control_date.dt.strftime("%m-%d").tolist()
    assert "02-14" not in c and c[0] == "02-12"


def test_controls_never_use_own_window():
    # D12b: a 30-slot Low event (Wed 13 Feb 10:00 -> Thu 14 01:00) has a window 04:00 Wed -> 07:00 Thu.
    # Control date Thu 14 would match 04:00 Thu -> 07:00 Fri, overlapping the event's own window.
    ev, cd, cs = ctl(make_cal([("2013-02-13 10:00", 30, "Low")]))
    assert "02-14" not in cd.control_date.dt.strftime("%m-%d").tolist()
    own = set(cs.ts_start_utc) & set(build_window_slots(ev, make_cal([("2013-02-13 10:00", 30, "Low")]), cs, 6)
                                     .query("not is_control").ts_start_utc)
    assert not own


def test_controls_cross_midnight_needs_both_days():
    # Event Wed 13 Feb 23:00 -> 02:00 (window 17:00 -> 08:00 next day).
    # Low on Fri 15 Feb 03:00 falls in the matched next-day hours of control date Thu 14 -> skip Thu 14.
    ev, cd, _ = ctl(make_cal([("2013-02-13 23:00", 6, "High"), ("2013-02-15 03:00", 2, "Low")]))
    c = cd[cd.event_id == "H001"].control_date.dt.strftime("%m-%d").tolist()
    assert "02-14" not in c and c[0] == "02-12"


def test_controls_exclude_dst_dates_and_cap():
    # Sunday 2013-03-24 event: the next Sunday (31 Mar, DST) must never be chosen
    ev, cd, _ = ctl(make_cal([("2013-03-24 17:00", 2, "High")]))
    assert T("2013-03-31") not in set(cd.control_date)
    # with a 3-day cap the only weekend date within ±3 d is Sat 23 Mar -> fewer than 4 kept
    ev, cd, _ = ctl(make_cal([("2013-03-24 17:00", 2, "High")]), max_days=3)
    assert cd.control_date.dt.strftime("%m-%d").tolist() == ["03-23"]


def test_build_window_slots():
    cal = make_cal([("2013-02-13 17:00", 4, "High")])
    ev, cd, cs = ctl(cal)
    ws = build_window_slots(ev, cal, cs, 6)
    assert len(ws) == 28 * 5
    assert ws[~ws.is_control].tariff.value_counts().to_dict() == {"Normal": 24, "High": 4}
    assert (ws[ws.is_control].tariff == "Normal").all()
    # each control window has the same relative-time grid as the event window
    grid = ws[~ws.is_control].rel_slot_start.tolist()
    for _, g in ws[ws.is_control].groupby("control_date"):
        assert g.rel_slot_start.tolist() == grid


def test_window_3h_is_6h_minus_outer_hours():
    # D30 win3: same event, the 3 h window is the 6 h window without its first and last 3 h
    cal = make_cal([("2013-07-10 17:00", 6, "High")])
    e = find_events(cal, TZ).iloc[0]
    w6 = event_window(e, pd.Index(cal.ts_start_utc), 6)
    w3 = event_window(e, pd.Index(cal.ts_start_utc), 3)
    assert len(w3) == 6 + 6 + 6
    assert w3.ts_start_utc.tolist() == w6.ts_start_utc.iloc[6:-6].tolist()
    assert w3.rel_slot_start.min() == -6 and w3.rel_slot_end.max() == 5


def test_controls_window_size_flows_through_d12b():
    # Same layout as test_controls_skip_other_events_windows: Thu 14 Feb High 06:00-07:00.
    # 6 h: its window [00:00, 13:00) overlaps the matched hours 11:00 -> 01:00 -> Thu 14 rejected.
    # 3 h: its window [03:00, 10:00) and the matched hours 14:00 -> 22:00 do not overlap -> Thu 14 allowed.
    cal = make_cal([("2013-02-13 17:00", 4, "High"), ("2013-02-14 06:00", 2, "High")])
    _, cd6, _ = ctl(cal)
    _, cd3, cs3 = ctl(cal, window_hours=3)
    c6 = cd6[cd6.event_id == "H001"].control_date.dt.strftime("%m-%d").tolist()
    c3 = cd3[cd3.event_id == "H001"].control_date.dt.strftime("%m-%d").tolist()
    assert "02-14" not in c6 and c3[:2] == ["02-12", "02-14"]
    first = cs3[(cs3.event_id == "H001") & (cs3.control_date == T("2013-02-12"))]
    assert first.ts_start_utc.min() == T("2013-02-12 14:00") and len(first) == 6 + 4 + 6
