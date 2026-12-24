"""MDPI Network article, sensors figure in the demonstrator's own look (dark dispatcher style of
index.html, commit 61474a0: navy panel, outlined rounded boxes, copper/fibre/direct links), redrawn as
vector at >= 8 pt. (a) trackside sensor D1 path (sim view "KPTSh-5/7 and sensor"); (b) onboard sensor D2
and comparator. Sim label "RBC" is the article's "area server". Python + SVG, no MATLAB.
Usage: python3 fig_net_f3.py -> ../network-article/figures/Fig3_sensors_en.*"""
from svglib import Fig, rect, line, poly, export
from fig_net_f5 import text as rtext

OUT = "../network-article/figures/"
BG, BOX = "#0B1222", "#13203A"
TXT, MUT = "#DCE3EE", "#9AA6B8"
GREYB, GREEN, BLUE, CYAN, COPPER, YEL, ORG = "#8C99AE", "#2ECC55", "#3B82F6", "#38BDF8", "#B08A3E", "#FACC15", "#F59E0B"
S = 16.5


def box(F, x, y, w, h, label, stroke=GREYB, sw=2.6, color=TXT, bold=False):
    F.add(rect(x, y, w, h, fill=BOX, stroke=stroke, sw=sw, rx=9))
    lines = label.split("\n")
    y0 = y + h / 2 + 6 - (len(lines) - 1) * 9.5
    for i, ln in enumerate(lines):
        F.add(rtext(x + w / 2, y0 + i * 19, ln, size=S, weight="bold" if bold else "normal", color=color))


def rails(F, x0, x1, y):
    for yy in (y - 9, y + 9):
        F.add(line(x0, yy, x1, yy, color="#C9D2DE", sw=3))
    for x in (x0 + 8, x1 - 8):
        F.add(line(x, y - 17, x, y + 17, color="#C9D2DE", sw=3))


def fig3():
    F = Fig(1000, 640)
    F.add(rect(2, 2, 996, 636, fill=BG, stroke="#22304A", sw=2, rx=14))
    # ---------------- (a) trackside D1
    F.add(rtext(24, 40, "(a) Trackside sensor D1", size=17, anchor="start", weight="bold", color=CYAN))
    yr = 104
    rails(F, 30, 200, yr)
    F.add(rtext(115, yr + 44, "track circuit, track I", size=S, color=MUT))
    box(F, 236, 80, 74, 50, "TT")
    box(F, 350, 72, 190, 66, "KPTSh-5/7")
    F.add(f'<circle cx="{514}" cy="105" r="11" fill="{GREEN}"/>')
    box(F, 580, 80, 120, 50, "D1", stroke=GREEN, bold=True)
    box(F, 740, 80, 104, 50, "SFP", stroke=BLUE)
    for x1, x2 in ((200, 236), (310, 350), (540, 580)):
        F.add(line(x1, 105, x2, 105, color=COPPER, sw=3))
    F.add(line(700, 105, 740, 105, color=BLUE, sw=3))
    F.add(rtext(640, 156, "code, I_D1", size=S, color=GREEN))
    ya = 232
    box(F, 30, ya - 25, 104, 50, "BS22", stroke=BLUE)
    box(F, 846, ya - 25, 120, 50, "BS23", stroke=BLUE)
    F.add(line(134, ya, 700, ya, color=BLUE, sw=4.5))
    F.add(line(714, ya, 846, ya, color=GREEN, sw=4.5))
    F.add(rtext(300, ya - 14, "fibre cable A", size=S, color=TXT))
    F.add(poly([(792, 130), (792, 176), (707, 176), (707, ya - 8)], color=BLUE, sw=3))
    F.add(rect(698, ya - 9, 18, 18, fill=BG, stroke=BLUE, sw=2.6))
    F.add(poly([(906, ya + 25), (906, 300), (640, 300)], color=GREEN, sw=4))
    F.add(rtext(918, 278, "direct", size=S, color=MUT, anchor="start"))
    box(F, 360, 275, 280, 50, "Area server 2 · Gulistan", stroke=CYAN)
    # ---------------- (b) onboard D2
    F.add(line(24, 352, 976, 352, color="#22304A", sw=2))
    F.add(rtext(24, 388, "(b) Onboard sensor D2 and comparator", size=17, anchor="start", weight="bold", color=CYAN))
    yr = 596
    rails(F, 30, 290, yr)
    for cx in (110, 220):
        F.add(rect(cx - 22, yr - 30, 44, 14, fill=YEL, stroke="#7A5C00", sw=1.6, rx=3))
    F.add(rtext(310, yr + 6, "receiving coils", size=S, color=MUT, anchor="start"))
    yb = 420
    box(F, 120, yb, 120, 52, "filter")
    box(F, 300, yb, 120, 52, "decoder")
    box(F, 480, yb, 160, 52, "comparator", stroke=ORG, bold=True)
    box(F, 700, yb, 140, 52, "cab display")
    box(F, 300, yb + 96, 150, 56, "D2", stroke=GREEN, bold=True)
    box(F, 520, yb + 96, 160, 56, "onboard radio", stroke=BLUE)
    F.add(rtext(375, yb + 86, "code, U_D2", size=S, color=GREEN))
    F.add(line(110, yr - 30, 220, yr - 30, color=COPPER, sw=3))
    F.add(poly([(165, yr - 30), (165, yb + 52)], color=COPPER, sw=3, a_end=True, hs=12))
    F.add(line(240, yb + 26, 300, yb + 26, color=COPPER, sw=3, a_end=True, hs=12))
    F.add(line(420, yb + 26, 480, yb + 26, color=TXT, sw=3, a_end=True, hs=12))
    F.add(rtext(450, yb + 14, "K1", size=S, weight="bold", color=TXT))
    F.add(line(640, yb + 26, 700, yb + 26, color=TXT, sw=3, a_end=True, hs=12))
    F.add(line(165, yb + 124, 300, yb + 124, color=GREEN, sw=3, a_end=True, hs=12))
    F.add(f'<circle cx="165" cy="{yb + 124}" r="6" fill="{GREEN}"/>')
    F.add(line(450, yb + 124, 520, yb + 124, color=GREEN, sw=3, a_end=True, hs=12))
    F.add(rtext(485, yb + 112, "report", size=S, color=GREEN))
    F.add(line(600, yb + 96, 600, yb + 52, color=BLUE, sw=3, a_end=True, hs=12))
    F.add(rtext(612, yb + 80, "K2", size=S, weight="bold", color=BLUE, anchor="start"))
    # radio link to BS23
    F.add(line(680, yb + 124, 760, yb + 124, color=BLUE, sw=3))
    F.add(line(760, yb + 124, 760, yb + 98, color=BLUE, sw=3))
    for r in (10, 18):
        F.add(f'<path d="M{760 - r},{yb + 98 - r * 0.2} A{r},{r} 0 0 1 {760 + r},{yb + 98 - r * 0.2}" fill="none" stroke="{BLUE}" stroke-width="2.4"/>')
    F.add(line(790, yb + 112, 846, yb + 112, color=BLUE, sw=2.6, dash="8,6", a_start=True, a_end=True, hs=11))
    box(F, 846, yb + 88, 120, 50, "BS23", stroke=BLUE)
    F.add(rtext(818, yb + 166, "radio: K2 in, D2 report out", size=S, color=MUT))
    export(F, "Fig3_sensors_en", outdir=OUT)


if __name__ == "__main__":
    fig3(); print("done")
