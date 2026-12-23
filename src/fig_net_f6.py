"""MDPI Network article, Fig. 6: the modelled Tashkent–Jizzakh line (237 km), vector.
Data: ../network-article/figures/sim_topology.json, dumped from the demonstrator's own line and topology code
(index.html, commit 61474a0, base-station spacing 7 km). Python + SVG, no MATLAB.
Usage: python3 fig_net_f6.py  -> ../network-article/figures/Fig6_line_overview_en.*"""
import json
from svglib import Fig, text, rect, line, export, server_stack, DARK
from fig_cases import P1, OK, S

OUT = "../network-article/figures/"
D = json.load(open(OUT + "sim_topology.json"))
ST, BS, BJ, RBC_B = D["ST"], D["bs"], D["BJ"], D["RBC_B"]
RBC_ST = [ST[i] for i in D["RBC_AT"]]
ZF = ["#EEF4FB", "#F3F8EE", "#FDF3EA"]          # zone fills, area servers 1–3
X0, X1 = 70, 925
ROWS = [(0, 120), (117, 237)]                    # km shown in each row (3 km overlap so Gulistan sits in row 2)
H_ROW = 320


def fig6():
    F = Fig(1000, 2 * H_ROW + 80)
    for r, (k0, k1) in enumerate(ROWS):
        y0 = 10 + r * H_ROW
        sx = lambda k: X0 + (k - k0) * (X1 - X0) / (k1 - k0)
        yA, yI, yII, yB = y0 + 150, y0 + 172, y0 + 192, y0 + 214
        # area-server zones
        edges = [0] + RBC_B + [237]
        for z in range(3):
            a, b = max(edges[z], k0), min(edges[z + 1], k1)
            if b <= a:
                continue
            F.add(rect(sx(a), y0 + 18, sx(b) - sx(a), 262, fill=ZF[z], stroke="none"))
            F.add(text((sx(a) + sx(b)) / 2, y0 + 36, f"Area server {z + 1} zone", size=S, color="#404040", weight="bold"))
        for e in RBC_B:
            if k0 < e < k1:
                F.add(line(sx(e), y0 + 18, sx(e), y0 + 280, color="#7F7F7F", sw=1.2, dash="6,4"))
        # fibre ring: cable A above, cable B below the tracks
        F.add(line(sx(k0), yA, sx(k1), yA, color=P1, sw=2.2))
        F.add(line(sx(k0), yB, sx(k1), yB, color=P1, sw=2.2))
        F.add(text(X0 - 8, yA + 5, "A", size=S, anchor="end", color=P1, weight="bold"))
        F.add(text(X0 - 8, yB + 5, "B", size=S, anchor="end", color=P1, weight="bold"))
        # tracks I and II
        for y, lab in ((yI, "I"), (yII, "II")):
            F.add(line(sx(k0), y, sx(k1), y, color=DARK, sw=2.4))
            F.add(text(X0 - 8, y + 5, lab, size=S, anchor="end", weight="bold"))
        # block joints: one KPTSh-5/7 with a trackside sensor D1 per joint and track
        for j in BJ:
            if k0 <= j <= k1:
                F.add(line(sx(j), yI - 5, sx(j), yII + 5, color="#7F7F7F", sw=1.0))
        # stations (yards) and halts
        for st in ST:
            if not k0 - 0.5 <= st["k"] <= k1 + 0.5:
                continue
            x = sx(st["k"])
            if st["op"]:
                F.add(f'<circle cx="{x:.1f}" cy="{(yI + yII) / 2}" r="2.6" fill="#7F7F7F"/>')
                continue
            w = max(6, (0.95 if st["y"] >= 4 else 0.7) * 2 * (X1 - X0) / (k1 - k0))
            F.add(rect(x - w / 2, yI - 7, w, yII - yI + 14, fill="#FFFFFF", stroke=DARK, sw=1.4, rx=2))
            name = st["en"]
            F.add(f'<text transform="translate({x:.1f},{yA - 30}) rotate(-38)" font-size="{S}" '
                  f'font-weight="{"bold" if st["big"] else "normal"}" fill="{DARK}">{name}</text>')
            F.add(line(x, yA - 26, x, yI - 7, color="#BFBFBF", sw=0.8))
        # base stations on the ring, alternately on cable A and cable B
        for b in BS:
            if not k0 <= b["km"] <= k1:
                continue
            x, top = sx(b["km"]), b["top"]
            yc = yA if top else yB
            tri = (f"{x - 6:.1f},{yc - 2} {x + 6:.1f},{yc - 2} {x:.1f},{yc - 15}" if top
                   else f"{x - 6:.1f},{yc + 2} {x + 6:.1f},{yc + 2} {x:.1f},{yc + 15}")
            F.add(f'<polygon points="{tri}" fill="{P1}"/>')
            F.add(text(x + 7, yc - 4 if top else yc + 16, str(b["id"]), size=S, anchor="start", color=P1))
        # area servers in the posts of Chinaz, Gulistan and Dashtabad
        for n, st in enumerate(RBC_ST):
            if k0 <= st["k"] <= k1:
                x = sx(st["k"])
                F.add(line(x, yB, x, yB + 38, color=OK, sw=1.6))
                F.add(server_stack(x - 13, yB + 38, w=26, n=2, uh=9, gap=2))
                F.add(text(x + 18, yB + 52, f"Area server {n + 1}", size=S, anchor="start", color="#385723", weight="bold"))
        # km scale
        ys = y0 + 296
        F.add(line(sx(k0), ys, sx(k1), ys, color="#595959", sw=1.0))
        k = (k0 // 20 + 1) * 20 if k0 % 20 else k0
        while k <= k1:
            F.add(line(sx(k), ys, sx(k), ys + 5, color="#595959", sw=1.0))
            F.add(text(sx(k), ys + 20, f"{k} km", size=S, color="#595959"))
            k += 20
    # legend
    yl = 2 * H_ROW + 40
    x = 70
    items = [("line", DARK, "tracks I and II"), ("tick", "#7F7F7F", "block joint: KPTSh-5/7 + D1 per track"),
             ("tri", P1, "base station n"), ("line", P1, "fibre ring, cables A and B"), ("dot", "#7F7F7F", "halt"), ("bold", DARK, "Bold name: passenger station")]
    for kind, c, lab in items:
        if kind == "line":
            F.add(line(x, yl - 5, x + 28, yl - 5, color=c, sw=2.4)); dx = 36
        elif kind == "tick":
            F.add(line(x + 6, yl - 14, x + 6, yl + 4, color=c, sw=1.2)); dx = 16
        elif kind == "tri":
            F.add(f'<polygon points="{x},{yl} {x + 12},{yl} {x + 6},{yl - 13}" fill="{c}"/>'); dx = 20
        elif kind == "bold":
            dx = 0
        else:
            F.add(f'<circle cx="{x + 4}" cy="{yl - 5}" r="2.6" fill="{c}"/>'); dx = 14
        F.add(text(x + dx, yl, lab, size=S, anchor="start", color="#404040"))
        x += dx + 7.6 * len(lab) + 26
        if lab.startswith("block"):
            x, yl = 70, yl + 26
    export(F, "Fig6_line_overview_en", outdir=OUT)


if __name__ == "__main__":
    fig6()
    print("done")
