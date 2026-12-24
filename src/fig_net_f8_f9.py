"""MDPI Network article, Figs. 8 and 9 (user's choice 2026-12-23: bounds only, nothing assumed).
Fig. 8: K2 interruption lengths stated by the sources, against the code cycle T_c.
  GSM-R  SUBSET-093 v2.3.0: transmission interference period < 0.8 s (95 %), < 1 s (99 %) (cl. 6.3.6.3);
         connection loss <= 1e-2 per hour, re-establishment < 8.5 s (95 %), <= 10 s (cl. 6.3.5.4, 6.3.2.3);
         handover ~300 ms (Annex B, informative).
  LTE-R  published model (lte-r-simulation, commit 6b962a4, figure4 model summary): handover data-plane
         blackout T_HO = 100 ms; radio-link failure after T310 = 1.0 s plus 500 ms re-establishment;
         standby-path switching ~10 ms (C2/C3).
  FRMCS / DMR: no interruption value in TS 22.289 Table 5.2.2-1 or TS 102 361; not drawn.
  Fibre  demonstrator (index.html 61474a0): track I sensors feed cable A, track II sensors feed cable B, so a
         cut of one cable in one span silences D1 of one track in that span until repair; the ring keeps the
         base stations connected unless both cables are cut in the same span.
Fig. 9: detection time per fault = one code cycle to decode + radio uplink bound of the D2 report
  (GSM-R 0.5 s; LTE-R C0 rho 0.7 p99 0.155 s from the model samples; FRMCS 0.1 s; DMR 0.21 s).
  Processing terms (D1, fibre, server, decoder) are not included: no source gives them.
Python + matplotlib, no MATLAB. Usage: python3 fig_net_f8_f9.py"""
from decimal import Decimal, ROUND_HALF_UP
r2 = lambda x: str(Decimal(str(round(x, 6))).quantize(Decimal("0.01"), ROUND_HALF_UP))
import json
import math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm

OUT = "../network-article/figures/"
for f in ("Regular", "Bold", "Italic", "BoldItalic"):
    fm.fontManager.addfont(f"/usr/share/fonts/truetype/crosextra/Carlito-{f}.ttf")
plt.rcParams.update({"font.family": "Carlito", "font.size": 9, "axes.linewidth": 0.8,
                     "mathtext.fontset": "custom", "mathtext.it": "Carlito:italic", "mathtext.rm": "Carlito"})
COL = {"GSM-R": "#C55A11", "LTE-R": "#2E75B6", "FRMCS": "#548235", "DMR": "#7030A0", "Fibre": "#595959"}
TC5, TC7 = 1.6, 1.86
stats7 = json.load(open("../network-article/data/fig7_stats.json"))
LTE_P99 = stats7["LTE-R C0 rho=0.7"]["p99_s"]


def save(fig, stem):
    for ext, kw in (("pdf", {}), ("svg", {}), ("_600dpi.png", {"dpi": 600}), ("_check.png", {"dpi": 220})):
        fig.savefig(OUT + stem + ("." + ext if not ext.startswith("_") else ext), **kw)


# ------------------------------------------------------------------ Fig. 8
rows = [  # (system, event, duration s, note)
    ("GSM-R", "handover (informative)", 0.3, "SUBSET-093 Annex B"),
    ("GSM-R", "interference period, 95 %", 0.8, "SUBSET-093 6.3.6.3"),
    ("GSM-R", "interference period, 99 %", 1.0, "SUBSET-093 6.3.6.3"),
    ("GSM-R", "connection re-establishment, 95 %", 8.5, "after a loss, <= 1e-2 per hour"),
    ("GSM-R", "connection re-establishment, max", 10.0, "SUBSET-093 6.3.2.3"),
    ("LTE-R", "standby-path switch (C2, C3)", 0.010, "LTE-R model"),
    ("LTE-R", "handover blackout (C0)", 0.100, "LTE-R model"),
    ("LTE-R", "radio-link failure: T310 + re-establishment", 1.5, "LTE-R model"),
    ("Fibre", "one cable cut in one span", None, "D1 of one track, until repair"),
]
fig, ax = plt.subplots(figsize=(18.46 / 2.54, 8.6 / 2.54))
y = np.arange(len(rows))[::-1]
XMAX = 40
out8 = []
for yi, (sysn, ev, d, note) in zip(y, rows):
    c = COL[sysn]
    if d is None:
        ax.barh(yi, XMAX - 0.01, left=0.01, height=0.62, color=c, alpha=0.25, hatch="///", edgecolor=c, lw=0)
        ax.text(0.012, yi, "until repair: K1 still reaches the cab; K2 missing for the blocks of one track",
                va="center", ha="left", fontsize=8.5, color="#262626",
                bbox=dict(boxstyle="square,pad=0.1", fc="white", ec="none"))
        out8.append({"system": sysn, "event": ev, "duration_s": None})
        continue
    ax.barh(yi, d - 0.01, left=0.01, height=0.62, color=c, alpha=0.85)
    k = math.ceil(d / TC5)
    lab = f"{d:g} s: up to {k} K2 message{'s' if k > 1 else ''} lost"
    if d >= 3:
        ax.text(0.012, yi, lab, va="center", ha="left", fontsize=8.5, color="white", fontweight="bold")
    else:
        ax.text(d * 1.1, yi, lab, va="center", fontsize=8.5, color="#262626",
                bbox=dict(boxstyle="square,pad=0.1", fc="white", ec="none"))
    out8.append({"system": sysn, "event": ev, "duration_s": d, "max_missed_K2_KPTSh5": k,
                 "max_missed_K2_KPTSh7": math.ceil(d / TC7)})
ax.set_yticks(y)
ax.set_yticklabels([f"{s}: {e}" for s, e, _, _ in rows])
for t, c in zip(ax.get_yticklabels(), rows):
    t.set_color(COL[c[0]])
for m in (1, 2, 4, 8):
    ax.axvline(m * TC5, color="#404040", lw=0.9, ls=(0, (6, 3)) if m == 1 else (0, (2, 3)))
    ax.text(m * TC5, len(rows) - 0.25, "$T_c$" if m == 1 else f"{m}$T_c$", ha="center", va="bottom",
            fontsize=8.5, color="#404040")
ax.set_xscale("log")
ax.set_xlim(0.01, XMAX)
ax.set_ylim(-0.6, len(rows) + 0.25)
ax.set_xlabel("interruption of the radio channel K2, s  (log scale; $T_c$ = 1.6 s, KPTSh-5)")
ax.set_xticks([0.01, 0.1, 1, 10])
ax.set_xticklabels(["0.01", "0.1", "1", "10"])
ax.grid(True, axis="x", color="#D9D9D9", lw=0.6)
ax.set_axisbelow(True)
fig.tight_layout(pad=0.3)
save(fig, "Fig8_k2_interruptions_en")
plt.close(fig)

# ------------------------------------------------------------------ Fig. 9
radio = {"GSM-R": 0.5, "LTE-R": LTE_P99, "FRMCS": 0.1, "DMR": 0.21}
src = {"GSM-R": "99 %", "LTE-R": "p99, C0", "FRMCS": "99.9999 %", "DMR": "frame timing"}
scen = [("rail code lost at the cab\n(D1 sends, D2 receives none)", True),
        ("wrong code at the cab\n(D2 code differs from D1)", True),
        ("transmitter output lost\n(D1 measures no code)", False),
        ("D1 report missing\n(cable cut in its span)", False)]
fig, ax = plt.subplots(figsize=(18.46 / 2.54, 10.4 / 2.54))
yy, labels, out9 = [], [], []
pos = 0
for name, uses_radio in scen:
    group = list(radio) if uses_radio else ["fibre only"]
    ax.text(0.02, pos, name.replace("\n", " "), ha="left", va="center", fontsize=8.5, fontweight="bold")
    pos -= 0.85
    for g in group:
        r = radio.get(g, 0.0)
        c = COL.get(g, COL["Fibre"])
        ax.barh(pos, TC5, height=0.7, color="#BFBFBF")
        if r:
            ax.barh(pos, r, left=TC5, height=0.7, color=c)
        tot = TC5 + r
        ax.plot([TC7 + r], [pos], marker="|", ms=9, mew=1.6, color="#262626")
        ax.text(TC7 + r + 0.05, pos, f"{r2(tot)} s  (KPTSh-7: {r2(TC7 + r)} s)", va="center", fontsize=8.5)
        yy.append(pos)
        labels.append(g if uses_radio else "no radio leg")
        out9.append({"scenario": name.replace("\n", " "), "system": g, "detect_s_KPTSh5": round(tot, 3),
                     "detect_s_KPTSh7": round(TC7 + r, 3)})
        pos -= 1
    pos -= 0.25
ax.set_yticks(yy)
ax.set_yticklabels(labels)
for t in ax.get_yticklabels():
    t.set_color(COL.get(t.get_text(), "#404040"))
ax.set_xlim(0, 3.2)
ax.set_ylim(pos + 0.55, 0.55)
ax.set_xlabel("detection time at the area server, s")
ax.grid(True, axis="x", color="#D9D9D9", lw=0.6)
ax.set_axisbelow(True)
from matplotlib.patches import Patch
from matplotlib.lines import Line2D
ax.legend(handles=[Patch(color="#BFBFBF", label="one code cycle to decode, $T_c$ = 1.6 s (KPTSh-5)"),
                   Patch(color="#7F7F7F", label="radio uplink of the D2 report (colour = system)"),
                   Line2D([], [], marker="|", ls="", ms=9, mew=1.6, color="#262626", label="total with $T_c$ = 1.86 s (KPTSh-7)")],
          loc="upper center", bbox_to_anchor=(0.45, -0.12), ncol=2, fontsize=8.5, frameon=False)
fig.tight_layout(pad=0.3)
save(fig, "Fig9_detection_time_en")
json.dump({"fig8": out8, "fig9": out9}, open("../network-article/data/fig8_fig9_values.json", "w"), indent=1)
print(json.dumps({"fig8": out8, "fig9": out9}, indent=1))
