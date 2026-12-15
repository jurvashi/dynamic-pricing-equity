"""Graphical abstract for the README: data -> response (RQ1) -> bill change (RQ2) -> who gains.

Every number is read from outputs/tables/ (full-data results), so the figure cannot drift from the report.
Run:  make abstract   (or .venv/bin/python graphical_abstract.py)
Writes outputs/figures/graphical_abstract.png.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402
import yaml  # noqa: E402

ROOT = Path(__file__).resolve().parent
TAB = ROOT / "outputs" / "tables"
OUT = ROOT / "outputs" / "figures" / "graphical_abstract.png"

# Same colours as the report: blue = price schedule, orange = estimated behavioural component (reference palette slots 1 and 2).
BLUE, ORANGE, TEXT, TEXT2, GRID, NEUTRAL = "#257de0", "#f47230", "#191919", "#666666", "#e6e6e6", "#8c8c8c"
plt.rcParams.update({"font.family": "sans-serif", "font.size": 9, "axes.edgecolor": GRID, "axes.labelcolor": TEXT2,
                     "xtick.color": TEXT2, "ytick.color": TEXT2, "axes.spines.top": False,
                     "axes.spines.right": False, "text.color": TEXT})

cfg = yaml.safe_load(open(ROOT / "config.yaml"))
did = pd.read_csv(TAB / "rq1_did.csv").set_index("term")
shift = pd.read_csv(TAB / "rq1_shifting.csv")
bills = pd.read_csv(TAB / "rq2_bills_summary.csv").set_index("quantity")
quint = pd.read_csv(TAB / "rq2_quintiles.csv")
quint = quint[quint.feature == "evening-peak share of usual use"]
n = pd.read_csv(TAB / "rq2_noise_benchmark.csv").set_index("statistic").loc["households"]

fig = plt.figure(figsize=(13, 5.1), dpi=200)
gs = fig.add_gridspec(1, 4, width_ratios=[0.95, 1, 1, 1.15], wspace=0.42, left=0.02, right=0.985, top=0.80,
                      bottom=0.33)
NOTE_Y = 0.20      # figure y of the one-line notes under each panel


def mn(x, nd, sign=False):
    """Number with a true minus sign (and + if sign)."""
    t = f"{abs(x):.{nd}f}"
    return ("−" if x < 0 else "+" if sign else "") + t


def note(ax, txt):
    fig.text(ax.get_position().x0, NOTE_Y, txt, fontsize=8, color=TEXT2, va="top")


def title(ax, k, head, sub):
    ax.set_title(f"{k}  {head}", loc="left", fontsize=11, fontweight="bold", color=TEXT, pad=22)
    ax.text(0, 1.035, sub, transform=ax.transAxes, fontsize=8.5, color=TEXT2, va="bottom")


# ---- 1. Data and prices ------------------------------------------------------------------------------------------
ax = fig.add_subplot(gs[0])
pr = cfg["prices_p_per_kwh"]
prices = {"High": pr["High"], "Normal": pr["Normal"], "Low": pr["Low"], "Flat": pr["flat"]}   # p/kWh, 2013
labels = list(prices)
y = range(len(labels))[::-1]
ax.barh(list(y), list(prices.values()), height=0.55, color=[NEUTRAL] * 3 + ["#bdbdbd"])
for yi, (k, v) in zip(y, prices.items()):
    ax.text(v + 1.5, yi, f"{v:.2f} p" if k != "Flat" else f"{v:.2f} p (flat tariff)", va="center", fontsize=8.5)
ax.set_yticks(list(y), ["High", "Normal", "Low", "Flat"])
ax.set_xlim(0, 105)
ax.set_xticks([])
ax.spines["bottom"].set_visible(False)
ax.tick_params(axis="y", length=0)
title(ax, "1", "Data", "Low Carbon London smart meters, 2013")
note(ax, f"{int(n['ToU']):,} dynamic-tariff (ToU) and\n{int(n['Std (model noise only)']):,} flat-tariff households;\n"
        "half-hourly readings, price per kWh above")

# ---- 2. RQ1: response during price events ------------------------------------------------------------------------
ax = fig.add_subplot(gs[1])
rows = [("High price", "tou_high"), ("Low price", "tou_low")]
bench = cfg["rq1"]["benchmark_pct"]
for i, (lab, term) in enumerate(rows):
    r = did.loc[term]
    ax.plot([r.ci_low_pct, r.ci_high_pct], [i, i], color=BLUE, lw=2, solid_capstyle="round")
    ax.plot(r.beta_pct, i, "o", color=BLUE, ms=9, mec="white", mew=2)
    ax.text(r.beta_pct, i + 0.22, f"{mn(r.beta_pct, 1, sign=True)} %", ha="center", fontsize=10, fontweight="bold")
    b = bench[r.type]
    ax.plot(b, i - 0.22, marker="D", ms=6, mfc="white", mec=TEXT2, mew=1.3, ls="none")
ax.text(bench["Low"] + 0.8, 1 - 0.22, "earlier study", fontsize=7.5, color=TEXT2, va="center")
ax.axvline(0, color=TEXT2, lw=0.8)
ax.set_yticks([0, 1], [r[0] for r in rows])
ax.set_ylim(-0.6, 1.6)
ax.set_xlim(-10, 10)
ax.set_xlabel("change in ToU use vs own routine and flat-tariff group (%)")
ax.tick_params(axis="y", length=0)
ax.grid(axis="x", color=GRID, lw=0.6)
ax.set_axisbelow(True)
ba = shift[(shift.spec == "distributed lag, all events") & (shift.type == "High") & (shift.quantity == "before + after")].iloc[0]
title(ax, "2", "Response to price events", "difference-in-differences, 95 % CI  (◇ Bañales et al.)")
note(ax, "No sign that High-price use moved\ninto the 6 h around events\n"
        f"(before + after {mn(ba.estimate, 3)} kWh, CI {mn(ba.ci_low, 3)} to {abs(ba.ci_high):.3f})")

# ---- 3. RQ2: the bill change, split -----------------------------------------------------------------------------
ax = fig.add_subplot(gs[2])
q = {"schedule": "B − A: price-schedule effect (mean)", "behaviour": "C − B: behavioural component (mean)",
     "total": "C − A: total change (mean)"}
s, b, t = (bills.loc[q[k]] for k in ("schedule", "behaviour", "total"))
bars = [("Price\nschedule", 0, s.estimate, BLUE, s), ("Behavioural\ncomponent\n(estimated)", s.estimate, b.estimate, ORANGE, b),
        ("Total", 0, t.estimate, "#4d4d4d", t)]
for i, (lab, base, v, col, r) in enumerate(bars):
    ax.bar(i, v, bottom=base, width=0.6, color=col)
    lo, hi = base + (r.ci_low - r.estimate) + v, base + (r.ci_high - r.estimate) + v
    ax.plot([i, i], [lo, hi], color=TEXT2, lw=1.2)
    ax.text(i, lo - 0.35, f"−£{abs(v):.2f}", ha="center", va="top", fontsize=10, fontweight="bold")
ax.plot([0.3, 0.7], [s.estimate] * 2, color=TEXT2, lw=0.8, ls=":")
ax.axhline(0, color=TEXT2, lw=0.8)
ax.set_xticks(range(3), [x[0] for x in bars])
ax.set_ylim(t.ci_low - 3.2, 2.5)
ax.set_ylabel("£ per household per year (vs flat tariff)")
ax.tick_params(axis="x", length=0)
ax.grid(axis="y", color=GRID, lw=0.6)
ax.set_axisbelow(True)
share = bills.loc["H2a: share paying less (C − A < 0)"].estimate
title(ax, "3", "Bill change, split in two", "mean across all ToU households, 95 % CI")
note(ax, f"{share * 100:.0f} % of ToU households paid less than\non the flat tariff. About half of the mean\n"
        "saving came from the schedule itself")

# ---- 4. Who gains: by evening-peak share -------------------------------------------------------------------------
ax = fig.add_subplot(gs[3])
w = 0.36
for comp, col, dx, lab in [("B − A", BLUE, -w / 2, "price schedule"), ("C − B", ORANGE, w / 2, "behavioural (estimated)")]:
    d = quint[quint.component == comp].sort_values("quintile")
    ax.bar(d.quintile + dx, d.mean_gbp_year, width=w - 0.04, color=col, label=lab)
tot = quint[quint.component == "C − A"].sort_values("quintile")
ax.plot(tot.quintile, tot.mean_gbp_year, "o", color=TEXT, ms=5, mec="white", mew=1.2, label="total", zorder=3)
q5 = quint[(quint.component == "B − A") & (quint.quintile == 5)].iloc[0]
ax.annotate(f"schedule alone\nraises the bill\n(+£{q5.mean_gbp_year:.2f})", xy=(5 - w / 2, q5.mean_gbp_year),
            xytext=(3.55, 5.0), fontsize=8, color=TEXT, ha="center",
            arrowprops=dict(arrowstyle="-", color=TEXT2, lw=0.8))
ax.axhline(0, color=TEXT2, lw=0.8)
ax.set_xticks(range(1, 6), ["1\nleast", "2", "3", "4", "5\nmost"])
ax.set_xlabel("fifth of ToU households by share of usual use in the evening peak")
ax.set_ylabel("£ per household per year")
ax.set_ylim(-24, 9)
ax.tick_params(axis="x", length=0)
ax.grid(axis="y", color=GRID, lw=0.6)
ax.set_axisbelow(True)
ax.legend(loc="lower right", fontsize=7.5, frameon=False, handlelength=1, borderaxespad=0.2)
title(ax, "4", "Who gains least", "households whose routine falls in the evening")

fig.text(0.02, 0.965, "Who gains from dynamic electricity pricing?", fontsize=14, fontweight="bold")
fig.text(0.02, 0.012, "All results are associations, not causal effects: households chose the tariff, and a placebo "
         "test failed narrowly.  Source: UK Power Networks, London Datastore (CC BY 4.0).", fontsize=8, color=TEXT2)
fig.savefig(OUT, facecolor="white", bbox_inches="tight", pad_inches=0.15)
print(f"wrote {OUT.relative_to(ROOT)}")
