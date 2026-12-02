import duckdb
import pandas as pd
import pytest

from src.clean import (assert_panel_invariants, attach_tariff, build_slot_calendar, classify_rows, dedupe_sql,
                       dedupe_stats, dst_dates, household_coverage_sql, to_interval_start, utc_to_local, valid_rows_sql)

TZ = "Europe/London"
T = pd.Timestamp


@pytest.fixture(scope="module")
def cal():
    return build_slot_calendar(2013, TZ, ["2013-01-01", "2013-12-25"])


def full_tariff(events=()):
    """Naive local 48-slot-per-day tariff for 2013, like the real file; `events` = (start, n, label)."""
    ts = pd.Series(pd.date_range("2013-01-01", "2014-01-01", freq="30min", inclusive="left"), dtype="datetime64[us]")
    t = pd.DataFrame({"ts_local": ts, "tariff": "Normal"})
    for s, n, lab in events:
        i = t.index[t.ts_local == T(s)][0]
        t.loc[i:i + n - 1, "tariff"] = lab
    t["price_dyn"] = t.tariff.map({"High": 67.2, "Normal": 11.76, "Low": 3.99})
    return t


def test_interval_start_and_local():
    s = pd.Series([T("2013-01-15 17:30"), T("2013-07-15 16:30")])
    start = to_interval_start(s)
    assert start.tolist() == [T("2013-01-15 17:00"), T("2013-07-15 16:00")]
    # Jan: GMT, unchanged. Jul: BST, 16:00 UTC -> 17:00 local (matches a tariff slot starting 17:00).
    assert utc_to_local(start, TZ).tolist() == [T("2013-01-15 17:00"), T("2013-07-15 17:00")]


def test_calendar_shape_and_year_edges(cal):
    assert len(cal) == 17520
    assert cal.ts_start_utc.is_unique
    # stamp 2013-01-01 00:00 is the 2012 interval -> excluded; stamp 2014-01-01 00:00 -> included
    assert T("2013-01-01 00:00") not in set(cal.ts_stamp_utc)
    assert T("2014-01-01 00:00") in set(cal.ts_stamp_utc)
    assert cal.ts_start_local.iloc[0] == T("2013-01-01 00:00")
    assert cal.ts_start_local.iloc[-1] == T("2013-12-31 23:30")
    assert [d.date().isoformat() for d in dst_dates(cal)] == ["2013-03-31", "2013-10-27"]


def test_dst_spring(cal):
    d = cal[cal.date_local == T("2013-03-31")]
    assert len(d) == 46
    loc = d.ts_start_local.dt.strftime("%H:%M").tolist()
    assert "01:00" not in loc and "01:30" not in loc
    # 00:30 UTC -> 00:30 GMT; 01:00 UTC -> 02:00 BST
    r = cal.set_index("ts_start_utc").ts_start_local
    assert r[T("2013-03-31 00:30")] == T("2013-03-31 00:30")
    assert r[T("2013-03-31 01:00")] == T("2013-03-31 02:00")


def test_dst_autumn(cal):
    d = cal[cal.date_local == T("2013-10-27")]
    assert len(d) == 50
    r = cal.set_index("ts_start_utc").ts_start_local
    # 00:00 UTC = 01:00 BST and 01:00 UTC = 01:00 GMT -> same local label twice
    assert r[T("2013-10-27 00:00")] == r[T("2013-10-27 01:00")] == T("2013-10-27 01:00")
    assert cal.ts_start_local.duplicated().sum() == 2


def test_season_and_day_type(cal):
    r = cal.set_index("ts_start_utc")
    assert r.loc[T("2013-07-01 12:00"), "season"] == "BST"
    assert r.loc[T("2013-01-02 12:00"), "season"] == "GMT"
    assert r.loc[T("2013-01-01 12:00"), "day_type"] == "weekend"   # bank holiday
    assert r.loc[T("2013-01-05 12:00"), "day_type"] == "weekend"   # Saturday
    assert r.loc[T("2013-01-07 12:00"), "day_type"] == "weekday"


def test_attach_tariff_bst_event_alignment(cal):
    t = full_tariff([("2013-07-15 17:00", 6, "High")])
    out, unused = attach_tariff(cal, t)
    assert out.tariff.notna().all()
    r = out.set_index("ts_start_utc").tariff
    # local 17:00-20:00 BST = 16:00-19:00 UTC
    assert r[T("2013-07-15 15:30")] == "Normal"
    assert r[T("2013-07-15 16:00")] == "High"
    assert r[T("2013-07-15 18:30")] == "High"
    assert r[T("2013-07-15 19:00")] == "Normal"
    # the two non-existent spring local times are the only unused tariff rows
    assert unused.ts_local.tolist() == [T("2013-03-31 01:00"), T("2013-03-31 01:30")]


def test_attach_tariff_gmt_event_alignment(cal):
    out, _ = attach_tariff(cal, full_tariff([("2013-01-15 17:00", 2, "Low")]))
    r = out.set_index("ts_start_utc").tariff
    assert r[T("2013-01-15 17:00")] == "Low" and r[T("2013-01-15 17:30")] == "Low"
    assert r[T("2013-01-15 18:00")] == "Normal"


def test_attach_tariff_rejects_event_at_nonexistent_spring_time(cal):
    # 31 Mar 01:00-01:59 local does not exist; a High there would otherwise be silently dropped
    with pytest.raises(AssertionError):
        attach_tariff(cal, full_tariff([("2013-03-31 01:00", 2, "High")]))


def test_attach_tariff_rejects_event_on_dst_day(cal):
    with pytest.raises(AssertionError):
        attach_tariff(cal, full_tariff([("2013-10-27 01:00", 2, "High")]))


@pytest.fixture
def readings():
    rows = [
        ("A", "Std", "2013-01-01 00:30", 0.1, False, False),
        ("A", "Std", "2013-01-01 00:30", 0.1, False, False),   # exact duplicate -> keep one
        ("A", "Std", "2013-01-01 01:00", 0.0, False, False),   # zero -> kept
        ("A", "Std", "2013-01-01 01:30", 0.2, False, False),
        ("A", "Std", "2013-01-01 01:30", 0.3, False, False),   # conflicting -> drop both
        ("A", "Std", "2013-01-01 02:00", -0.1, False, False),  # negative -> drop
        ("A", "Std", "2013-01-01 02:12", 0.4, False, False),   # off-grid -> drop
        ("A", "Std", "2013-01-01 03:13", None, True, False),   # 'Null' -> drop
        ("A", "Std", "2013-01-01 03:30", None, False, True),   # non-numeric -> drop
    ]
    df = pd.DataFrame(rows, columns=["lclid", "tariff_group", "ts_stamp_utc", "kwh", "is_null_str", "kwh_parse_failed"])
    df["ts_stamp_utc"] = pd.to_datetime(df.ts_stamp_utc)
    con = duckdb.connect()
    con.register("r", df)
    return con


def test_classify_and_dedupe(readings):
    reasons = classify_rows(readings, "r").set_index("reason")["rows"].to_dict()
    assert reasons == {"valid": 5, "negative": 1, "off_grid": 1, "null_string": 1, "non_numeric": 1}
    st = dedupe_stats(readings, dedupe_sql(valid_rows_sql("r")))
    assert st == {"exact_dup_keys": 1, "exact_dup_rows_removed": 1, "conflicting_keys": 1,
                  "conflicting_rows_dropped": 2, "unique_rows_kept": 2}


def test_panel_invariants():
    con = duckdb.connect()
    good = pd.DataFrame({"lclid": ["A", "A"], "tariff_group": ["Std", "Std"],
                         "ts_start_utc": [T("2013-01-01 00:00"), T("2013-01-01 00:30")],
                         "kwh": [0.0, 1.0], "tariff": ["Normal", "High"], "price_dyn": [11.76, 67.2],
                         "price_flat": [14.228, 14.228]})
    con.register("good", good)
    assert_panel_invariants(con, "good")
    for bad in [good.assign(ts_start_utc=T("2013-01-01")), good.assign(kwh=[-1.0, 1.0]),
                good.assign(tariff=["Normal", "Peak"]), good.assign(price_dyn=[None, 1.0]),
                good.assign(tariff_group=["Std", "ToU"])]:
        con.register("bad", bad)
        with pytest.raises(AssertionError):
            assert_panel_invariants(con, "bad")


def test_household_coverage_boundary():
    # 20 slots in the "year"; A has 18 (= exactly 90 %, incl. zeros), B has 17 (85 %), C has 20 (100 %)
    rows = [("A", 0.0 if i < 5 else 0.1) for i in range(18)] + [("B", 0.1)] * 17 + [("C", 0.2)] * 20
    df = pd.DataFrame(rows, columns=["lclid", "kwh"]).assign(tariff_group="Std")
    con = duckdb.connect()
    con.register("x", df)
    out = con.execute(household_coverage_sql("SELECT * FROM x", 20, [0.80, 0.90, 0.95])).df().set_index("lclid")
    assert out.loc["A", "coverage"] == pytest.approx(0.90)
    assert out.loc["A", "n_zero"] == 5
    assert out.keep_90.to_dict() == {"A": True, "B": False, "C": True}
    assert out.keep_80.to_dict() == {"A": True, "B": True, "C": True}
    assert out.keep_95.to_dict() == {"A": False, "B": False, "C": True}
