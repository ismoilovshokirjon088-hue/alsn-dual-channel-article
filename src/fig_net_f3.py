"""MDPI Network article, Fig. 3: where the two sensors sit, vector (redrawn from the demonstrator's
"KPTSh-5/7 and sensor" connection view, index.html commit 61474a0, in the article's own terms).
(a) trackside sensor D1 at the KPTSh-5/7 output and its path over cable A to the area server;
(b) onboard sensor D2 at the input of the ALSN receiver filter, and the comparator that takes K1 and K2.
Python + SVG, no MATLAB. Usage: python3 fig_net_f3.py -> ../network-article/figures/Fig3_sensors_en.*"""
from svglib import Fig, text, rect, line, poly, export, tower, server_stack, DARK
from fig_cases import rails, joint, train, antenna, P1, P2, OK, F1, F2, S
from fig_net_f5 import text as rtext

OUT = "../network-article/figures/"
GB, GS = "#F2F2F2", "#7F7F7F"


def box(F, x, y, w, h, label, fill=GB, stroke=GS, sw=1.4, bold=False, color=DARK):
    F.add(rect(x, y, w, h, fill=fill, stroke=stroke, sw=sw, rx=5))
    lines = label.split("\n")
    y0 = y + h / 2 + 5.5 - (len(lines) - 1) * 8.6
    for i, ln in enumerate(lines):
        F.add(rtext(x + w / 2, y0 + i * 17.2, ln, size=S, weight="bold" if bold else "normal", color=color))


def fig3():
    F = Fig(1000, 600)
    # ---------------- (a) trackside
    F.add(text(20, 34, "(a) Trackside sensor D1", size=17, anchor="start", weight="bold"))
    ry = 118
    F.add(rails(30, 200, ry))
    for x in (40, 190):
        F.add(joint(x, ry))
    F.add(text(115, ry + 50, "track circuit, track I", size=S))
    box(F, 236, 96, 70, 56, "TT")
    box(F, 346, 90, 150, 68, "KPTSh-5/7\ncode transmitter")
    box(F, 540, 90, 120, 68, "D1\ncode, I_D1", fill=F1, stroke=P1, sw=2, bold=True, color=P1)
    box(F, 700, 96, 90, 56, "SFP")
    F.add(line(200, ry + 6, 236, ry + 6, color="#A6762E", sw=2.4))
    F.add(line(306, 124, 346, 124, color="#A6762E", sw=2.4))
    F.add(line(496, 124, 540, 124, color="#A6762E", sw=2.4))
    F.add(line(660, 124, 700, 124, color=P1, sw=2.4))
    F.add(text(518, 112, "", size=S))
    # cable A with BS22, BS23 and the area server
    ya = 222
    F.add(line(110, ya, 840, ya, color=P1, sw=3))
    F.add(text(300, ya - 10, "fibre cable A", size=S, color=P1, weight="bold"))
    F.add(poly([(745, 152), (745, 190), (690, 190), (690, ya)], color=P1, sw=2.4))
    F.add(rect(683, ya - 7, 14, 14, fill="#FFFFFF", stroke=P1, sw=2))
    box(F, 30, ya - 24, 80, 48, "BS22", fill="#DEEBF7", stroke="#1F4E79")
    box(F, 840, ya - 24, 80, 48, "BS23", fill="#DEEBF7", stroke="#1F4E79")
    F.add(poly([(880, ya + 24), (880, 274), (650, 274)], color=OK, sw=2.6))
    F.add(server_stack(560, 258, w=40, n=2, uh=13, gap=3))
    F.add(text(550, 279, "Area server 2", size=S, weight="bold", color="#385723", anchor="end"))
    F.add(text(625, 268, "", size=S))
    F.add(line(600, 274, 650, 274, color=OK, sw=2.6))
    # ---------------- (b) onboard
    F.add(line(20, 312, 980, 312, color="#D9D9D9", sw=1))
    F.add(text(20, 346, "(b) Onboard sensor D2 and comparator", size=17, anchor="start", weight="bold"))
    ry = 560
    F.add(rails(30, 560, ry))
    s, ax, rt = train(330, ry, HH=46, cars=1)
    F.add(f'<g opacity="0.9">{s}</g>')
    # receiving coils in front of the first axle
    for cx in (470, 470):
        F.add(rect(cx - 14, ry - 14, 28, 10, fill="#FFC000", stroke=DARK, sw=1.2, rx=2))
    F.add(text(470, ry + 34, "receiving coils", size=S))
    # onboard chain
    y0 = 372
    box(F, 420, y0, 100, 52, "filter")
    box(F, 560, y0, 100, 52, "decoder")
    box(F, 700, y0, 120, 52, "comparator", fill="#FFF2CC", stroke="#BF9000", bold=True)
    box(F, 860, y0, 110, 52, "cab display")
    box(F, 560, y0 + 92, 130, 52, "D2\ncode, U_D2", fill=F2, stroke=P2, sw=2, bold=True, color=P2)
    box(F, 730, y0 + 92, 120, 52, "onboard radio")
    F.add(poly([(470, ry - 14), (470, y0 + 52)], sw=2, a_end=True))
    F.add(line(520, y0 + 26, 560, y0 + 26, sw=2, a_end=True))
    F.add(line(660, y0 + 26, 700, y0 + 26, sw=2, a_end=True))
    F.add(text(680, y0 + 16, "K1", size=S, weight="bold"))
    F.add(line(820, y0 + 26, 860, y0 + 26, sw=2, a_end=True))
    F.add(poly([(540, y0 + 26), (540, y0 + 118), (560, y0 + 118)], color=P2, sw=2, a_end=True))
    F.add(f'<circle cx="540" cy="{y0 + 26}" r="4" fill="{P2}"/>')
    F.add(line(690, y0 + 118, 730, y0 + 118, color=P2, sw=2, a_end=True))
    F.add(text(710, y0 + 162, "D2 report", size=S, color=P2, anchor="middle"))
    F.add(line(790, y0 + 92, 790, y0 + 52, color=P2, sw=2, a_end=True))
    F.add(text(800, y0 + 76, "K2", size=S, weight="bold", color=P2, anchor="start"))
    F.add(line(850, y0 + 118, 880, y0 + 118, color=P2, sw=2))
    F.add(antenna(880, y0 + 118, P2))
    F.add(text(894, y0 + 100, "radio K2 in,", size=S, color=P2, anchor="start"))
    F.add(text(894, y0 + 118, "D2 report out", size=S, color=P2, anchor="start"))
    export(F, "Fig3_sensors_en", outdir=OUT)


if __name__ == "__main__":
    fig3()
    print("done")
