import gzip

import pandas as pd

from src.common import load_config, mode_dir, out_path
from src.ingest import check_headers, count_raw_lines
from src.sample import filter_lines, in_year, pick_households

HEADER = "LCLid,stdorToU,DateTime,KWH/hh (per half hour) "


def test_pick_households_eligible_both_groups_deterministic():
    hh = pd.DataFrame({
        "lclid": [f"MAC{i:06d}" for i in range(20)],
        "tariff_group": ["ToU"] * 10 + ["Std"] * 10,
        "coverage": [0.95, 0.85] * 10,
    })
    a = pick_households(hh, 3, 0.90, seed=1)
    assert a == pick_households(hh, 3, 0.90, seed=1)
    chosen = hh.set_index("lclid").loc[a]
    assert (chosen.coverage >= 0.90).all()
    assert chosen.tariff_group.value_counts().to_dict() == {"ToU": 3, "Std": 3}
    assert a == sorted(a)


def test_in_year_follows_d1_end_stamp():
    assert not in_year("2013-01-01 00:00:00", 2013)   # covers 2012-12-31 23:30
    assert in_year("2013-01-01 00:30:00", 2013)       # first 2013 interval
    assert in_year("2014-01-01 00:00:00", 2013)       # last 2013 interval
    assert not in_year("2014-01-01 00:30:00", 2013)


def test_filter_lines_keeps_bytes_verbatim():
    lines = [
        b"MAC000001,ToU,2013-05-01 10:00:00.0000000, 0.073 \r\n",
        b"MAC000002,Std,2013-05-01 10:00:00.0000000, 0.1 \r\n",
        b"MAC000001,ToU,2012-05-01 10:00:00.0000000, 0.2 \r\n",
        b"MAC000001,ToU,2013-07-03 12:32:41.0000000,Null\r\n",
    ]
    assert list(filter_lines(lines, {"MAC000001"}, 2013)) == [lines[0], lines[3]]


def test_gzip_header_and_line_count(tmp_path):
    p = tmp_path / "s.csv.gz"
    with gzip.open(p, "wb") as f:
        f.write((HEADER + "\r\nA,ToU,2013-01-01 00:30:00.0000000, 1 \r\nA,ToU,2013-01-01 01:00:00.0000000, 2 \r\n").encode())
    check_headers([p], HEADER)
    assert count_raw_lines(p) == 2


def test_sample_mode_routes_every_key(monkeypatch):
    monkeypatch.setenv("SAMPLE", "1")
    monkeypatch.delenv("DEV", raising=False)
    cfg = load_config()
    assert mode_dir(cfg) == "sample"
    assert cfg["paths"]["raw_glob"].startswith("data/sample/")
    for key in ("interim", "processed", "logs"):
        assert out_path(cfg, key, "x").parent.name == "sample"
