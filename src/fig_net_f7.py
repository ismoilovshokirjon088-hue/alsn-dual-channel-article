"""MDPI Network article, Fig. 7: radio leg of the K2 delivery against the ALSN code cycle.
Only values that a source states are drawn (user's choice 2026-12-23, "Chegarasi bilan"):
  LTE-R : empirical delay samples of the published LTE-R model (Network 2026, 6, 119; repository
          ismoilovshokirjon088-hue/lte-r-simulation, commit 6b962a4, figure4_output/Figure4_cdf_samples.csv:
          200 km/h, Band 31, 5 MHz, 256-byte message, 2000 samples per case).
  GSM-R : ERTMS/ETCS SUBSET-093 v2.3.0, cl. 6.3.4.3: 30-byte block, end-to-end transfer delay <= 0.5 s (99 %).
  FRMCS : 3GPP TS 22.289, Table 5.2.2-1, very critical data: <= 100 ms with 99.9999 % reliability.
  DMR   : ETSI TS 102 361-1/-3 timing: 30 ms slot, 60 ms frame, 18 bytes per data block, one data header burst.
          K2 = 20-byte payload + 4-byte message CRC = 2 data blocks + 1 header = 3 bursts on one slot:
          (3 - 1) x 60 ms + 30 ms = 150 ms, plus up to one frame (60 ms) waiting for the slot -> 150-210 ms.
ALSN code cycle T_c: 1.6 s (KPTSh-5), 1.86 s (KPTSh-7).
Python + matplotlib, no MATLAB. Usage: python3 fig_net_f7.py"""
import csv
import collections
import json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm

OUT = "../network-article/figures/"
DATA = "../network-article/data/lter_delay_samples_200kmh.csv"
for f in ("Regular", "Bold", "Italic", "BoldItalic"):
    fm.fontManager.addfont(f"/usr/share/fonts/truetype/crosextra/Carlito-{f}.ttf")
plt.rcParams.update({"font.family": "Carlito", "font.size": 9, "axes.linewidth": 0.8,
                     "mathtext.fontset": "custom", "mathtext.it": "Carlito:italic", "mathtext.rm": "Carlito"})
C_LTE, C_GSM, C_FR, C_DMR, C_TC = "#2E75B6", "#C55A11", "#548235", "#7030A0", "#404040"

S = collections.defaultdict(list)
for r in csv.DictReader(open(DATA)):
    S[(r["rho"], r["config"])].append(float(r["delay_ms"]) / 1000.0)


def ccdf(v):
    v = np.sort(np.asarray(v))
    n = len(v)
    return v, 1.0 - np.arange(1, n + 1) / n


fig, ax = plt.subplots(figsize=(18.46 / 2.54, 9.6 / 2.54))
YMIN = 1e-7
# LTE-R empirical curves (last point has CCDF 0 -> drop it on a log axis)
stats = {}
for (rho, cfg), ls, lab in ((("0.7", "C0"), "-", r"LTE-R, C0 (3GPP baseline), $\rho$ = 0.7"),
                            (("0.7", "C3"), "--", r"LTE-R, C3, $\rho$ = 0.7"),
                            (("0.9", "C0"), ":", r"LTE-R, C0, $\rho$ = 0.9")):
    v = S[(rho, cfg)]
    x, y = ccdf(v)
    xs = np.concatenate(([x[0]], x))           # P(tau > t) = 1 - i/n holds from x_i to x_(i+1);
    ys = np.concatenate(([1.0], y[:-1], [y[-2]]))  # the last plateau (1/n) ends at the largest sample
    ax.step(xs, ys, where="post", color=C_LTE, ls=ls, lw=1.5, label=lab)
    a = np.asarray(v)
    stats[f"LTE-R {cfg} rho={rho}"] = {"n": len(a), "p50_s": float(np.percentile(a, 50)),
                                        "p99_s": float(np.percentile(a, 99)), "max_s": float(a.max()),
                                        "share_le_1.6s": float((a <= 1.6).mean()),
                                        "share_le_1.86s": float((a <= 1.86).mean())}
# GSM-R: requirement point
ax.plot([0.5], [0.01], "o", ms=7, color=C_GSM, label="GSM-R requirement: 0.5 s at 99 % (SUBSET-093)")
ax.annotate("GSM-R", (0.5, 0.01), xytext=(8, 4), textcoords="offset points", color=C_GSM, fontweight="bold")
# FRMCS: requirement point
ax.plot([0.1], [1e-6], "s", ms=7, color=C_FR, label="FRMCS requirement: 100 ms at 99.9999 % (TS 22.289)")
ax.annotate("FRMCS", (0.1, 1e-6), xytext=(8, 4), textcoords="offset points", color=C_FR, fontweight="bold")
# DMR: range derived from frame timing
ax.axvspan(0.150, 0.210, color=C_DMR, alpha=0.18, lw=0,
           label="DMR, from frame timing: 150–210 ms (TS 102 361)")
ax.annotate("DMR", (0.18, 3e-7), ha="center", color=C_DMR, fontweight="bold")
# code cycle
for tc, lab in ((1.6, "$T_c$ = 1.6 s\nKPTSh-5"), (1.86, "$T_c$ = 1.86 s\nKPTSh-7")):
    ax.axvline(tc, color=C_TC, lw=1.1, ls=(0, (6, 3)))
ax.annotate("$T_c$ = 1.6 s (KPTSh-5)", (1.6, 0.3), xytext=(-4, 0), textcoords="offset points",
            ha="right", color=C_TC)
ax.annotate("1.86 s\n(KPTSh-7)", (1.86, 0.05), xytext=(4, 0), textcoords="offset points",
            ha="left", color=C_TC)
ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlim(0.005, 4)
ax.set_ylim(YMIN, 1.5)
ax.set_xlabel(r"radio delay of the K2 message $\tau_{radio}$, s")
ax.set_ylabel(r"$P(\tau_{radio} > t)$")
ax.set_xticks([0.01, 0.03, 0.1, 0.3, 1, 3])
ax.set_xticklabels(["0.01", "0.03", "0.1", "0.3", "1", "3"])
ax.grid(True, which="major", color="#D9D9D9", lw=0.6)
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.17), ncol=2, fontsize=8.5, frameon=False)
fig.tight_layout(pad=0.3)
fig.savefig(OUT + "Fig7_k2_delay_en.pdf")
fig.savefig(OUT + "Fig7_k2_delay_en.svg")
fig.savefig(OUT + "Fig7_k2_delay_en_600dpi.png", dpi=600)
fig.savefig(OUT + "Fig7_k2_delay_en_check.png", dpi=220)
json.dump(stats, open("../network-article/data/fig7_stats.json", "w"), indent=1)
print(json.dumps(stats, indent=1))
