"""MDPI Network article, cab indication figure in the demonstrator's own look (driver screen of
index.html, commit 61474a0: lamp column G/Y/RY/R/W and the code lines "Code from the rails (ALSN)",
"Code by radio", "Code check"), redrawn as vector at >= 8 pt; one panel per row of Table 2 that changes the
cab (a-d). Sim label "RBC" is the article's "area server". Python + SVG, no MATLAB.
Usage: python3 fig_net_f4.py -> ../network-article/figures/Fig4_cab_states_en.*"""
from svglib import Fig, rect, line, export
from fig_net_f5 import text as rtext

OUT = "../network-article/figures/"
BG, PANEL, EDGE = "#0B1222", "#050A14", "#22304A"
TXT, MUT, CYAN, YEL, GRN = "#DCE3EE", "#9AA6B8", "#38BDF8", "#FACC15", "#2ECC55"
LAMP = {"G": "#2ECC55", "Y": "#FACC15", "RY": "#F97316", "R": "#EF4444", "W": "#F1F5F9"}
S = 16.5

CASES = [
    ("(a) Both codes agree", "Y", "Y", "Y", ["codes agree: Y"], GRN),
    ("(b) Codes differ", "G", "Y", "Y", ["codes differ, the stricter", "is shown: Y; dispatcher alerted"], YEL),
    ("(c) Rail code lost", None, "G", "G", ["no code from the rails,", "the radio code is used: G"], YEL),
    ("(d) Neither code present", None, None, "W", ["no code from the rails or radio:", "white"], YEL),
]


def panel(F, x, y, w, h, title, k1, k2, lit, check, ccol):
    F.add(rect(x, y, w, h, fill=PANEL, stroke=EDGE, sw=2.4, rx=12))
    F.add(rtext(x + 18, y + 32, title, size=17, anchor="start", weight="bold", color=CYAN))
    F.add(line(x + 14, y + 46, x + w - 14, y + 46, color=EDGE, sw=1.6))
    # lamp column
    for i, a in enumerate(["G", "Y", "RY", "R", "W"]):
        cy = y + 76 + i * 38
        on = a == lit
        if on:
            F.add(f'<circle cx="{x + 42}" cy="{cy}" r="19" fill="{LAMP[a]}" fill-opacity="0.25"/>')
        F.add(f'<circle cx="{x + 42}" cy="{cy}" r="14" fill="{LAMP[a] if on else "#1B2740"}" stroke="#33415C" stroke-width="1.6"/>')
        F.add(rtext(x + 66, cy + 6, a, size=S, anchor="start", weight="bold" if on else "normal", color=TXT if on else MUT))
    tx = x + 112
    ty = y + 78
    F.add(rtext(tx, ty, "Code from the rails (ALSN)", size=S, anchor="start", color=MUT))
    F.add(rtext(tx, ty + 22, k1 if k1 else "no data", size=S, anchor="start", weight="bold", color=TXT if k1 else YEL))
    F.add(rtext(tx, ty + 52, "Code by radio (KPTSh → server → BS)", size=S, anchor="start", color=MUT))
    if k2:
        F.add(f'<circle cx="{tx + 7}" cy="{ty + 68}" r="7" fill="{LAMP[k2]}"/>')
        F.add(rtext(tx + 22, ty + 74, k2, size=S, anchor="start", weight="bold", color=TXT))
    else:
        F.add(rtext(tx, ty + 74, "no data", size=S, anchor="start", weight="bold", color=YEL))
    F.add(rtext(tx, ty + 104, "Code check", size=S, anchor="start", color=MUT))
    for i, ln in enumerate(check):
        F.add(rtext(tx, ty + 126 + i * 21, ln, size=S, anchor="start", weight="bold", color=ccol))


def fig4():
    F = Fig(1000, 548)
    F.add(rect(0, 0, 1000, 548, fill=BG, stroke="none"))
    W, H = 486, 258
    for i, c in enumerate(CASES):
        panel(F, 10 + (i % 2) * (W + 8), 10 + (i // 2) * (H + 12), W, H, *c)
    export(F, "Fig4_cab_states_en", outdir=OUT)


if __name__ == "__main__":
    fig4(); print("done")
