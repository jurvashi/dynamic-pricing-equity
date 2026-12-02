import numpy as np
import pandas as pd

from src.eda import alignment_verdict, locate_step, ratio_by_offset

T = pd.Timestamp


def test_locate_step():
    assert locate_step([-3, -2, -1, 0, 1, 2, 3], [1, 1, 1, 0.8, 0.8, 0.81, 0.8]) == 0
    assert locate_step([-3, -2, -1, 0, 1, 2, 3], [1, 1, 1, 1, 0.8, 0.8, 0.8]) == 1


def synthetic(shift_slots: int):
    """Std flat at 1.0; ToU 0.8 during the event, shifted by `shift_slots` (a mis-alignment)."""
    ts = pd.Series(pd.date_range("2013-01-01", periods=48 * 10, freq="30min"), dtype="datetime64[us]")
    ev = pd.DataFrame({"type": ["High", "High"], "season": ["GMT", "BST"],
                       "start_utc": [T("2013-01-03 17:00"), T("2013-01-06 11:00")],
                       "end_utc": [T("2013-01-03 20:00"), T("2013-01-06 14:00")]})
    tou = np.ones(len(ts))
    for e in ev.itertuples():
        on = (ts >= e.start_utc + pd.Timedelta(minutes=30 * shift_slots)) & \
             (ts < e.end_utc + pd.Timedelta(minutes=30 * shift_slots))
        tou[on.to_numpy()] = 0.8
    return pd.DataFrame({"ts_start_utc": ts, "tou": tou, "std": 1.0}), ev


def test_alignment_check_recovers_known_shift():
    agg, ev = synthetic(0)
    v = alignment_verdict(ratio_by_offset(agg, ev, range(-3, 4)))
    assert v["pass"].all() and len(v) == 4
    agg, ev = synthetic(1)
    v = alignment_verdict(ratio_by_offset(agg, ev, range(-3, 4)))
    assert (v.step_at_offset == 1).all() and not v["pass"].any()
