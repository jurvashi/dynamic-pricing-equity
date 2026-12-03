"""Stage 5.3 — exploratory analysis. Descriptive only; aggregates only (no household-level output).

Runs on the main analysis sample (coverage >= coverage.main), per D10.

Outputs
  outputs/figures/eda_daily_load.png, eda_event_calendar.png, eda_coverage.png, eda_alignment_check.png
  outputs/tables/eda_group_comparison.csv, eda_alignment_check.csv
  outputs/logs/eda.md
"""
from __future__ import annotations

import matplotlib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from src.common import ROOT, StageLog, duck, load_config, out_path

# Validated reference palette (dataviz skill, references/palette.md), categorical slots 1-2.
BLUE, ORANGE = "#257de0", "#f47230"
GROUP_COLOR = {"Std": BLUE, "ToU": ORANGE}
TEXT, TEXT2, GRID = "#191919", "#666666", "#e6e6e6"

plt.rcParams.update({
    "font.size": 9, "axes.edgecolor": TEXT2, "axes.labelcolor": TEXT, "xtick.color": TEXT2, "ytick.color": TEXT2,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6, "axes.spines.top": False,
    "axes.spines.right": False, "lines.linewidth": 2, "figure.dpi": 150, "savefig.bbox": "tight",
})


# ---------------------------------------------------------------- alignment check (pure)
def ratio_by_offset(agg: pd.DataFrame, events: pd.DataFrame, offsets: range) -> pd.DataFrame:
    """Mean ToU/Std kWh ratio at each half-hour offset from event start and end, by type and season.

    agg: ts_start_utc, tou, std (group means per slot). End offset 0 = first slot after the event.
    """
    a = agg.set_index("ts_start_utc")
    rows = []
    for _, e in events.iterrows():
        for edge, anchor in (("start", e["start_utc"]), ("end", e["end_utc"])):
            for k in offsets:
                ts = anchor + pd.Timedelta(minutes=30 * k)
                if ts in a.index:
                    rows.append((e["type"], e["season"], edge, k, a.at[ts, "tou"] / a.at[ts, "std"]))
    df = pd.DataFrame(rows, columns=["type", "season", "edge", "offset", "ratio"])
    return df.groupby(["type", "season", "edge", "offset"], as_index=False)["ratio"].mean()


def locate_step(offsets: list[int], ratios: list[float]) -> int:
    """Offset k with the largest |r_k - r_{k-1}| (the slot at which the response switches)."""
    r = np.asarray(ratios, dtype=float)
    jumps = np.abs(np.diff(r))
    return int(offsets[int(np.argmax(jumps)) + 1])


def alignment_verdict(rb: pd.DataFrame) -> pd.DataFrame:
    """Step location per (type, season, edge); PASS if it is at offset 0 everywhere."""
    out = []
    for (t, s, edge), g in rb.groupby(["type", "season", "edge"]):
        g = g.sort_values("offset")
        k = locate_step(g["offset"].tolist(), g["ratio"].tolist())
        out.append({"type": t, "season": s, "edge": edge, "step_at_offset": k, "pass": k == 0})
    return pd.DataFrame(out)


# ---------------------------------------------------------------- figures / tables
def _finish(fig, path):
    """Save and close when a path is given (pipeline); otherwise return the figure (notebook)."""
    if path is None:
        return fig
    fig.savefig(path)
    plt.close(fig)
    return None


def fig_daily_load(con, panel: str, path=None) -> pd.DataFrame:
    d = con.execute(f"""SELECT tariff_group, season, day_type, slot_local, 2 * avg(kwh) AS mean_kw
                        FROM {panel} GROUP BY ALL ORDER BY ALL""").df()
    fig, axes = plt.subplots(2, 2, figsize=(9, 5.5), sharex=True, sharey=True)
    for i, season in enumerate(["GMT", "BST"]):
        for j, dt in enumerate(["weekday", "weekend"]):
            ax = axes[i, j]
            for g in ["Std", "ToU"]:
                s = d[(d.season == season) & (d.day_type == dt) & (d.tariff_group == g)]
                ax.plot(s.slot_local / 2, s.mean_kw, color=GROUP_COLOR[g], label=g)
            ax.set_title(f"{'Winter (GMT)' if season == 'GMT' else 'Summer (BST)'}, {dt}", fontsize=9, color=TEXT)
            ax.set_xticks(range(0, 25, 4))
            ax.set_ylim(bottom=0)
    for ax in axes[-1]:
        ax.set_xlabel("Local time of day (h)")
    for ax in axes[:, 0]:
        ax.set_ylabel("Mean power per household (kW)")
    axes[0, 0].legend(frameon=False, title="Tariff group")
    fig.suptitle("Average daily load profile, 2013 (analysis sample)", x=0.01, ha="left", color=TEXT)
    _finish(fig, path)
    return d


def fig_event_calendar(cal: pd.DataFrame, prices: dict, path=None):
    c = cal.drop_duplicates("ts_start_local")
    dates = pd.date_range(c.date_local.min(), c.date_local.max(), freq="D")
    grid = np.zeros((48, len(dates)))
    code = {"Normal": 0, "Low": 1, "High": 2}
    di = {d: i for i, d in enumerate(dates)}
    for r in c.itertuples():
        grid[r.slot_local, di[r.date_local]] = code[r.tariff]
    cmap = matplotlib.colors.ListedColormap(["#f4f4f4", BLUE, ORANGE])
    fig, ax = plt.subplots(figsize=(10, 3.4))
    ax.imshow(grid, aspect="auto", cmap=cmap, vmin=0, vmax=2, interpolation="nearest", origin="lower",
              extent=[0, len(dates), 0, 24])
    ax.grid(False)
    months = pd.date_range(dates[0], dates[-1], freq="MS")
    ax.set_xticks([di[m] for m in months], [m.strftime("%b") for m in months])
    ax.set_yticks(range(0, 25, 6))
    ax.set_ylabel("Local time of day (h)")
    handles = [matplotlib.patches.Patch(color=ORANGE, label=f"High ({prices['High']:.2f} p/kWh)"),
               matplotlib.patches.Patch(color=BLUE, label=f"Low ({prices['Low']:.2f} p/kWh)"),
               matplotlib.patches.Patch(facecolor="#f4f4f4", edgecolor=GRID, label=f"Normal ({prices['Normal']:.2f} p/kWh)")]
    ax.legend(handles=handles, frameon=False, ncol=3, loc="upper left", bbox_to_anchor=(0, -0.12))
    ax.set_title("Dynamic-tariff price events, 2013 (one column per day)", loc="left", color=TEXT)
    return _finish(fig, path)


def table_group_comparison(con, panel: str, cfg: dict) -> pd.DataFrame:
    ep0, ep1 = cfg["eda"]["evening_peak_hours"]
    n0, n1 = cfg["eda"]["night_hours"]
    hh = con.execute(f"""SELECT lclid, tariff_group, any_value(coverage) AS coverage, 48 * avg(kwh) AS kwh_per_day,
               sum(kwh) FILTER (WHERE hour_local >= {ep0} AND hour_local < {ep1}) / nullif(sum(kwh), 0) AS evening_peak_share,
               sum(kwh) FILTER (WHERE hour_local >= {n0} AND hour_local < {n1}) / nullif(sum(kwh), 0) AS night_share,
               avg((kwh = 0)::DOUBLE) AS zero_share
        FROM {panel} GROUP BY 1, 2""").df()
    metrics = ["kwh_per_day", "evening_peak_share", "night_share", "zero_share", "coverage"]
    rows = []
    for g, d in hh.groupby("tariff_group"):
        for m in metrics:
            x = d[m].dropna()
            rows.append({"tariff_group": g, "metric": m, "households": len(x), "mean": x.mean(),
                         "p10": x.quantile(0.1), "median": x.median(), "p90": x.quantile(0.9)})
    return pd.DataFrame(rows)


def fig_coverage(hh: pd.DataFrame, cfg: dict, path=None):
    """ECDF of 2013 coverage by group (households with any 2013 reading)."""
    fig, ax = plt.subplots(figsize=(7, 3.2))
    for g in ["Std", "ToU"]:
        x = np.sort(hh.loc[hh.tariff_group == g, "coverage"].to_numpy())
        y = np.arange(1, len(x) + 1) / len(x)
        ax.step(x, y, where="post", color=GROUP_COLOR[g], label=f"{g} (n = {len(x):,})")
    main = cfg["coverage"]["main"]
    ths = sorted({main, *cfg["coverage"]["robustness"]})
    for t in ths:
        ax.axvline(t, color=TEXT2, linewidth=1, linestyle="-" if t == main else "--")
    ax.set_xlabel("Share of 2013 half-hours with a valid reading")
    ax.set_ylabel("Cumulative share of households")
    ax.set_ylim(0, 1)
    ax.legend(frameon=False, loc="upper left")
    ax.set_title(f"Data coverage in 2013 (lines at {' / '.join(f'{t:.0%}' for t in ths)}; solid = main {main:.0%} rule)",
                 loc="left", color=TEXT)
    return _finish(fig, path)


def fig_alignment(rb: pd.DataFrame, path=None):
    fig, axes = plt.subplots(2, 2, figsize=(9, 5.5), sharex=True)
    season_color = {"GMT": BLUE, "BST": ORANGE}
    for i, t in enumerate(["High", "Low"]):
        for j, edge in enumerate(["start", "end"]):
            ax = axes[i, j]
            for s in ["GMT", "BST"]:
                g = rb[(rb.type == t) & (rb.edge == edge) & (rb.season == s)].sort_values("offset")
                ax.plot(g.offset, g.ratio, color=season_color[s], marker="o", markersize=4, label=s)
            ax.axvline(-0.5, color=TEXT2, linewidth=1, linestyle="--")
            ax.set_title(f"{t} event {edge}", fontsize=9, color=TEXT)
    for ax in axes[-1]:
        ax.set_xlabel("Half-hours from the edge (0 = first slot after the change)")
    for ax in axes[:, 0]:
        ax.set_ylabel("Mean kWh ratio, ToU / Std")
    axes[0, 0].legend(frameon=False, title="Season")
    fig.suptitle("Alignment check: the response should switch exactly at the dashed line in both seasons",
                 x=0.01, ha="left", color=TEXT)
    return _finish(fig, path)


# ---------------------------------------------------------------- run
def run(cfg: dict) -> None:
    log = StageLog("eda", cfg)
    con = duck(cfg)
    main = cfg["coverage"]["main"]
    ppath = out_path(cfg, "processed", "panel_2013.parquet")
    con.execute(f"CREATE TEMP VIEW p AS SELECT * FROM read_parquet('{ppath}') WHERE coverage >= {main}")
    cal = pd.read_parquet(out_path(cfg, "processed", "slot_calendar.parquet"))
    ev = pd.read_parquet(out_path(cfg, "processed", "events.parquet"))
    hh = pd.read_parquet(out_path(cfg, "processed", "households.parquet"))
    fig = lambda n: out_path(cfg, "figures", n)
    tab = lambda n: out_path(cfg, "tables", n)

    n = con.execute("SELECT tariff_group, count(DISTINCT lclid) AS households, count(*) AS readings FROM p GROUP BY 1 ORDER BY 1").df()
    log.h(f"Analysis sample (coverage ≥ {main})")
    log.table(n)

    log.h("Group comparison (household-level metrics summarised by group)")
    gc = table_group_comparison(con, "p", cfg)
    gc.to_csv(tab("eda_group_comparison.csv"), index=False, float_format="%.10g")
    log.table(gc.round(4))
    log.note("- Descriptive only. Groups self-selected into the tariff; differences are not effects of the tariff.")

    log.h("Daily load profile")
    d = fig_daily_load(con, "p", fig("eda_daily_load.png"))
    pk = d.loc[d.groupby(["tariff_group", "season", "day_type"]).mean_kw.idxmax()]
    pk = pk.assign(peak_local_time=(pk.slot_local / 2).map(lambda h: f"{int(h):02d}:{int(h % 1 * 60):02d}"))
    log.table(pk[["tariff_group", "season", "day_type", "peak_local_time", "mean_kw"]].round(3))

    fig_event_calendar(cal, cfg["prices_p_per_kwh"], fig("eda_event_calendar.png"))
    fig_coverage(hh, cfg, fig("eda_coverage.png"))

    log.h("Alignment check (D1)")
    agg = con.execute("""SELECT ts_start_utc, avg(kwh) FILTER (WHERE tariff_group = 'ToU') AS tou,
                                avg(kwh) FILTER (WHERE tariff_group = 'Std') AS std FROM p GROUP BY 1""").df()
    lo, hi = cfg["eda"]["alignment_offsets"]
    rb = ratio_by_offset(agg, ev, range(lo, hi + 1))
    rb.to_csv(tab("eda_alignment_check.csv"), index=False, float_format="%.10g")
    fig_alignment(rb, fig("eda_alignment_check.png"))
    v = alignment_verdict(rb)
    log.table(v)
    verdict = "PASS" if v["pass"].all() else "FAIL"
    log.kv("alignment verdict", verdict)
    if verdict == "FAIL":
        log.note("- **The aligned ToU response does not switch at offset 0 for every type/season/edge. "
                 "Reported as is; nothing was tuned.**")
    log.note("- Figures: `eda_daily_load.png`, `eda_event_calendar.png`, `eda_coverage.png`, `eda_alignment_check.png`.")
    log.write()


if __name__ == "__main__":
    matplotlib.use("Agg")
    run(load_config())
