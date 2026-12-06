"""Build the bundled demonstration sample in data/sample/ (run once, on the full data: `make sample_data`).

The sample lets anyone run the whole pipeline (`make sample`) without the 8 GB raw download.
It is for demonstration only: results computed from it are NOT the study's findings.

What it does
  1. Picks n households per tariff group (config `sample.n_households_per_group`) among those with
     2013 coverage >= `sample.coverage_min` (D7), with a seeded, deterministic draw.
  2. Copies their raw CSV lines whose stamp falls in 2013 under D1 (2013-01-01 00:30 ... 2014-01-01 00:00 UTC,
     i.e. interval starts in 2013) byte for byte -- `Null` rows, duplicates, padding and CRLF are kept, so the
     cleaning stage has the same kinds of problems to handle as on the full data.
  3. Writes data/sample/LCL-sample-2013.csv.gz (same header as the raw files) and copies Tariffs.xlsx unchanged.

Inputs   data/raw/LCL-June2015v2_*.csv, data/raw/Tariffs.xlsx, data/processed/households.parquet (full run)
Outputs  data/sample/LCL-sample-2013.csv.gz, data/sample/Tariffs.xlsx, outputs/logs/sample_data.md
"""
from __future__ import annotations

import glob
import gzip
import random
import shutil
from pathlib import Path

import pandas as pd

from src.common import ROOT, StageLog, load_config

SAMPLE_DIR = ROOT / "data" / "sample"


def pick_households(hh: pd.DataFrame, n_per_group: int, coverage_min: float, seed: int) -> list[str]:
    """Seeded draw of n households per tariff group among those with coverage >= coverage_min."""
    rng = random.Random(seed)
    out: list[str] = []
    for g in sorted(hh["tariff_group"].unique()):
        ids = sorted(hh.loc[(hh["tariff_group"] == g) & (hh["coverage"] >= coverage_min), "lclid"])
        assert len(ids) >= n_per_group, f"only {len(ids)} eligible {g} households"
        out += rng.sample(ids, n_per_group)
    return sorted(out)


def in_year(stamp19: str, year: int) -> bool:
    """D1: a reading stamped ts covers [ts - 30 min, ts); keep stamps in (year-01-01 00:00, year+1-01-01 00:00]."""
    return f"{year}-01-01 00:00:00" < stamp19 <= f"{year + 1}-01-01 00:00:00"


def filter_lines(lines, ids: set[str], year: int):
    """Yield raw data lines (bytes, unchanged) of the chosen households with a stamp in `year`."""
    for line in lines:
        parts = line.split(b",", 3)
        if len(parts) < 3 or parts[0].decode() not in ids:
            continue
        if in_year(parts[2][:19].decode(), year):
            yield line


def run(cfg: dict) -> None:
    assert not cfg["dev"]["enabled"] and not cfg["sample"]["enabled"], "build the sample from the full data"
    log = StageLog("sample_data", cfg)
    sc, year = cfg["sample"], int(cfg["year"])
    hh = pd.read_parquet(ROOT / cfg["paths"]["processed"] / "households.parquet")
    ids = pick_households(hh, int(sc["n_households_per_group"]), float(sc["coverage_min"]), int(sc["seed"]))
    idset = set(ids)
    SAMPLE_DIR.mkdir(parents=True, exist_ok=True)
    dst = ROOT / sc["raw_glob"]
    header = (cfg["raw"]["expected_header"] + "\r\n").encode()
    n = 0
    with gzip.GzipFile(dst, "wb", mtime=0) as out:  # mtime=0: byte-identical output on re-runs
        out.write(header)
        for p in sorted(glob.glob(str(ROOT / cfg["paths"]["raw_glob"])),
                        key=lambda s: int(Path(s).stem.rsplit("_", 1)[1])):
            with open(p, "rb") as f:
                assert f.readline() == header, p
                for line in filter_lines(f, idset, year):
                    out.write(line)
                    n += 1
    shutil.copyfile(ROOT / cfg["paths"]["tariff_xlsx"], SAMPLE_DIR / "Tariffs.xlsx")

    g = hh[hh.lclid.isin(idset)].groupby("tariff_group").agg(households=("lclid", "size"),
                                                               min_coverage=("coverage", "min"))
    log.h("Demonstration sample (not the study's findings)")
    log.kv("households", len(ids))
    log.table(g.reset_index())
    log.kv("raw lines copied (2013 stamps under D1)", n)
    log.kv("file", str(dst.relative_to(ROOT)))
    log.kv("file size (MB)", round(dst.stat().st_size / 1e6, 1))
    log.note("- Tariffs.xlsx copied unchanged to data/sample/.")
    log.write()


if __name__ == "__main__":
    run(load_config())
