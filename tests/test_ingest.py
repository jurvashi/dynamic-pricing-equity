import duckdb
import openpyxl
import pandas as pd
import pytest

from src.ingest import check_headers, count_raw_lines, parse_consumption, read_raw_consumption, read_tariff, validate_tariff

HEADER = "LCLid,stdorToU,DateTime,KWH/hh (per half hour) "
PRICES = {"High": 67.20, "Normal": 11.76, "Low": 3.99, "flat": 14.228}


@pytest.fixture
def csvs(tmp_path):
    a = tmp_path / "LCL-June2015v2_0.csv"
    a.write_bytes((HEADER + "\r\n"
                   "MAC000002,Std,2012-10-12 00:30:00.0000000, 0 \r\n"
                   "MAC000002,Std,2012-10-12 01:00:00.0000000, 0.073 \r\n"
                   "MAC000002,Std,2012-12-19 12:32:41.0000000,Null\r\n").encode())
    b = tmp_path / "LCL-June2015v2_1.csv"
    b.write_bytes((HEADER + "\r\n"
                   "MAC000003,ToU,2013-01-01 00:30:00.0000000, 1.25 \r\n"
                   "MAC000003,ToU,2013-01-01 01:00:00.0000000, abc ").encode())  # no trailing newline
    return tmp_path, [a, b]


def test_headers_and_line_count(csvs):
    _, paths = csvs
    check_headers(paths, HEADER)
    assert [count_raw_lines(p) for p in paths] == [3, 2]
    with pytest.raises(AssertionError):
        check_headers(paths, HEADER.rstrip())  # trailing space matters


def test_parse_consumption(csvs):
    d, _ = csvs
    con = duckdb.connect()
    df = parse_consumption(read_raw_consumption(con, str(d / "LCL-June2015v2_*.csv"))).df()
    df = df.sort_values(["lclid", "ts_stamp_utc"]).reset_index(drop=True)
    assert len(df) == 5
    assert list(df.columns) == ["lclid", "tariff_group", "ts_stamp_utc", "ts_frac", "kwh", "is_null_str",
                                "kwh_parse_failed", "source_file"]
    assert (df.ts_frac == ".0000000").all()
    assert df.ts_stamp_utc.iloc[0] == pd.Timestamp("2012-10-12 00:30")
    assert df.kwh.iloc[1] == pytest.approx(0.073)           # padded value trimmed
    nul = df[df.is_null_str]
    assert len(nul) == 1 and pd.isna(nul.kwh.iloc[0]) and nul.ts_stamp_utc.iloc[0].second == 41
    bad = df[df.kwh_parse_failed]
    assert len(bad) == 1 and bad.lclid.iloc[0] == "MAC000003"
    assert set(df.source_file) == {"LCL-June2015v2_0.csv", "LCL-June2015v2_1.csv"}


def _tariff(n=96):
    ts = pd.Series(pd.date_range("2013-01-01", periods=n, freq="30min"), dtype="datetime64[us]")
    return pd.DataFrame({"ts_local": ts, "tariff": ["Normal"] * (n - 2) + ["High", "Low"]})


def test_validate_tariff_accepts_good():
    validate_tariff(_tariff(), 96, 2013)


@pytest.mark.parametrize("breakit", ["label", "gap", "dup", "count"])
def test_validate_tariff_rejects(breakit):
    t = _tariff()
    if breakit == "label":
        t.loc[5, "tariff"] = "Peak"
    elif breakit == "gap":
        t = t.drop(index=10)
    elif breakit == "dup":
        t.loc[10, "ts_local"] = t.loc[9, "ts_local"]
    with pytest.raises(AssertionError):
        validate_tariff(t, 95 if breakit == "count" else len(t), 2013)


def test_read_tariff_xlsx(tmp_path):
    p = tmp_path / "Tariffs.xlsx"
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.append(["TariffDateTime", "Tariff"])
    for r in _tariff().itertuples():
        ws.append([r.ts_local.to_pydatetime(), r.tariff])
    wb.create_sheet("Sheet2")
    wb.save(p)
    t = read_tariff(p, PRICES, 96, 2013)
    assert list(t.columns) == ["ts_local", "tariff", "price_dyn"]
    assert t.price_dyn.tolist()[-3:] == [11.76, 67.20, 3.99]
    wb["Sheet2"]["A1"] = "junk"
    wb.save(p)
    with pytest.raises(AssertionError):
        read_tariff(p, PRICES, 96, 2013)
