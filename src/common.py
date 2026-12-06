"""Shared helpers: config, paths, DuckDB connection, stage logs, dev sample, day type."""
from __future__ import annotations

import datetime as dt
import os
import random
import time
from pathlib import Path

import duckdb
import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[1]


def load_config(path: Path | None = None) -> dict:
    with open(path or ROOT / "config.yaml") as f:
        cfg = yaml.safe_load(f)
    if os.environ.get("DEV") == "1":
        cfg["dev"]["enabled"] = True
    cfg.setdefault("sample", {"enabled": False})
    if os.environ.get("SAMPLE") == "1":
        cfg["sample"]["enabled"] = True
    if cfg["sample"]["enabled"]:
        if cfg["dev"]["enabled"]:
            raise ValueError("SAMPLE=1 and DEV=1 cannot be combined")
        # The bundled demonstration sample (data/sample/) replaces the raw files.
        cfg["paths"]["raw_glob"] = cfg["sample"]["raw_glob"]
        cfg["paths"]["tariff_xlsx"] = cfg["sample"]["tariff_xlsx"]
    return cfg


def mode_dir(cfg: dict) -> str:
    """Output subfolder for the run mode: '' (full data), 'dev' or 'sample'."""
    if cfg.get("sample", {}).get("enabled"):
        return "sample"
    return "dev" if cfg["dev"]["enabled"] else ""


def out_path(cfg: dict, key: str, name: str) -> Path:
    """Output path for `name` under paths[key].

    Dev runs go to a `dev/` subfolder; `interim` (the faithful raw copy) is shared between dev
    and full runs. Sample runs (SAMPLE=1) put *every* key, interim included, under `sample/`,
    so they never touch full-data files.
    """
    base = ROOT / cfg["paths"][key]
    if cfg.get("sample", {}).get("enabled"):
        base = base / "sample"
    elif cfg["dev"]["enabled"] and key != "interim":
        base = base / "dev"
    base.mkdir(parents=True, exist_ok=True)
    return base / name


def duck(cfg: dict) -> duckdb.DuckDBPyConnection:
    con = duckdb.connect()
    tmp = ROOT / cfg["paths"]["duckdb_tmp"]
    tmp.mkdir(parents=True, exist_ok=True)
    con.execute(f"SET threads={int(cfg['duckdb']['threads'])}")
    con.execute(f"SET memory_limit='{cfg['duckdb']['memory_limit']}'")
    con.execute(f"SET temp_directory='{tmp}'")
    con.execute("SET preserve_insertion_order=false")
    return con


def day_type(dates: pd.Series, bank_holidays: list[str]) -> pd.Series:
    """'weekend' for Sat/Sun and bank holidays (D5), else 'weekday'."""
    d = pd.to_datetime(dates)
    hol = {dt.date.fromisoformat(x) for x in bank_holidays}
    is_off = (d.dt.day_of_week >= 5) | d.dt.date.isin(hol)
    return pd.Series(["weekend" if x else "weekday" for x in is_off], index=dates.index, dtype="str")


def dev_households(lclid_group: pd.DataFrame, n_per_group: int, seed: int) -> list[str]:
    """Seeded sample of n households per tariff group (deterministic given the input set)."""
    rng = random.Random(seed)
    out: list[str] = []
    for g in sorted(lclid_group["tariff_group"].unique()):
        ids = sorted(lclid_group.loc[lclid_group["tariff_group"] == g, "lclid"])
        out += rng.sample(ids, min(n_per_group, len(ids)))
    return sorted(out)


def _fmt(v) -> str:
    if isinstance(v, bool):
        return str(v)
    if isinstance(v, int) or (hasattr(v, "is_integer") and isinstance(v, float) and v.is_integer() and abs(v) > 1000):
        return f"{int(v):,}"
    if isinstance(v, float):
        return f"{v:,.6g}" if abs(v) < 1000 else f"{v:,.1f}"
    return str(v)


def md_table(df: pd.DataFrame) -> str:
    cols = [str(c) for c in df.columns]
    rows = ["| " + " | ".join(cols) + " |", "|" + "|".join("---" for _ in cols) + "|"]
    for r in df.itertuples(index=False):
        rows.append("| " + " | ".join(_fmt(v) for v in r) + " |")
    return "\n".join(rows)


class StageLog:
    """Collects counts and notes for one stage; writes outputs/logs/<stage>.md."""

    def __init__(self, stage: str, cfg: dict):
        self.stage, self.cfg, self.t0 = stage, cfg, time.time()
        self.lines: list[str] = []

    def h(self, text: str) -> None:
        self.lines.append(f"\n## {text}\n")

    def kv(self, key: str, value) -> None:
        self.lines.append(f"- **{key}**: {_fmt(value)}")
        print(f"[{self.stage}] {key}: {_fmt(value)}", flush=True)

    def note(self, text: str) -> None:
        self.lines.append(text)
        print(f"[{self.stage}] {text}", flush=True)

    def table(self, df: pd.DataFrame) -> None:
        self.lines.append("\n" + md_table(df) + "\n")
        print(df.to_string(index=False), flush=True)

    def write(self) -> Path:
        mode = {"sample": "SAMPLE (demonstration only, not the study's findings)", "dev": "DEV sample",
                "": "full data"}[mode_dir(self.cfg)]
        head = [
            f"# Stage log: {self.stage}",
            "",
            f"- Run: {dt.datetime.now().isoformat(timespec='seconds')} ({mode})",
            f"- Runtime: {time.time() - self.t0:,.0f} s",
        ]
        path = out_path(self.cfg, "logs", f"{self.stage}.md")
        path.write_text("\n".join(head + self.lines) + "\n")
        print(f"[{self.stage}] log written to {path.relative_to(ROOT)}", flush=True)
        return path
