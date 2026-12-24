"""MDPI Network article, Fig. 2: the dual-channel architecture around Gulistan (km 114.8–127.6), vector.
Positions of block joints, KPTSh-5/7 sensors and base stations come from the demonstrator's own topology code
(../network-article/figures/sim_topology.json; index.html commit 61474a0, base-station spacing 7 km).
Track I sensors feed fibre cable A, track II sensors feed cable B, as in the demonstrator.
Python + SVG, no MATLAB. Usage: python3 fig_net_f2.py -> ../network-article/figures/Fig2_architecture_en.*"""
import json
from svglib import Fig, text, rect, line, poly, export, tower, monitor, server_stack, DARK
from fig_cases import train, antenna, xmark, tick, P1, P2, OK, CR, F1, F2, CG, CY, S

OUT = "../network-article/figures/"
D = json.load(open(OUT + "sim_topology.json"))
BJ = D["BJ"]
K0, K1 = 114.8, 127.6
X0, X1 = 70, 980
sx = lambda k: X0 + (k - K0) * (X1 - X0) / (K1 - K0)
yA, yI, yII, yB = 170, 262, 334, 436


def badge(x, y, code, label, stroke=DARK):
    fill, col = {"G": (CG, "#FFFFFF"), "Y": (CY, DARK), "-": ("#F2F2F2", "#7F7F7F")}[code]
    return (rect(x, y, 34, 24, fill=fill, stroke=stroke, sw=1.4 if stroke == DARK else 2.4, rx=3)
            + text(x + 17, y + 17, "no" if code == "-" else code, size=S, color=col, weight="bold")
            + text(x - 5, y + 17, label, size=S, anchor="end", weight="bold"))


def kptsh(x, y):
    """KPTSh-5/7 cabinet with the trackside sensor D1 (36 x 30)."""
    return (rect(x - 18, y, 36, 30, fill="#D0D0D0", stroke="#404040", sw=1.3, rx=2)
            + rect(x - 21, y - 5, 42, 6, fill="#A6A6A6", stroke="#404040", sw=1.0, rx=1.5)
            + rect(x - 13, y + 7, 26, 17, fill=F1, stroke=P1, sw=1.3, rx=2)
            + text(x, y + 21, "D1", size=S, color=P1, weight="bold"))


def small_train(xc, ry, left, sc=0.62):
    s, ax, rt = train(0, 0, HH=38, cars=1)
    sg = -1 if left else 1
    tx = xc - sg * 75 * sc
    g = f'<g transform="translate({tx:.1f},{ry}) scale({sg * sc},{sc})">{s}</g>'
    return g, tx + sg * ax * sc, ry + rt * sc


LAMPC = {"G": "#00A651", "Y": "#FFC000", "R": "#C00000", None: "#BFBFBF"}


def signal(x, ytrack, up, face_left, aspect=None, name=""):
    """Two-lamp light signal at a block joint: post from the track side, head away from the post."""
    sg = -1 if up else 1
    y0 = ytrack + sg * 9
    y1 = ytrack + sg * (30 if up else 21)
    out = [line(x, y0, x, y1, sw=1.6)]
    d = -1 if face_left else 1
    hx = x + d * 4
    out.append(rect(min(hx, hx + d * 30), y1 - 7, 30, 14, fill="#262626", stroke="#262626", sw=1, rx=7))
    for i in range(2):
        cx = hx + d * (8 + i * 14)
        col = LAMPC[aspect] if (aspect and i == 0) else "#7F7F7F"
        out.append(f'<circle cx="{cx:.1f}" cy="{y1}" r="4.6" fill="{col}"/>')
    if name:
        tx = x - d * 4
        out.append(text(tx, y1 + 5, name, size=S, anchor="end" if face_left else "start", color="#404040"))
    return "\n".join(out)


def fig2():
    F = Fig(1000, 640)
    # ---- fibre ring and base stations
    for y, lab in ((yA, "cable A"), (yB, "cable B")):
        F.add(line(sx(K0), y, sx(K1), y, color=P1, sw=2.6))
        F.add(text(X0 - 6, y + 5, lab, size=S, anchor="end", color=P1, weight="bold"))
    bs = {b["id"]: b for b in D["bs"]}
    b23, b22 = sx(bs[23]["km"]), sx(bs[22]["km"])
    F.add(tower(b23, yA - 66, h=66, label=None))
    F.add(text(b23, yA - 90, "BS23", size=S, weight="bold", color="#1F4E79"))
    F.add(tower(b22, yB - 62, h=62, label=None))
    F.add(text(b22, yB - 88, "BS22", size=S, weight="bold", color="#1F4E79"))
    # ---- Gulistan interlocking post: station dispatcher + area server 2 on the ring node of BS23
    px0, px1 = sx(118.25), sx(121.25)
    F.add(rect(px0, 18, px1 - px0, 116, fill="#F6FBF3", stroke=OK, sw=1.6, rx=6))
    F.add(text((px0 + px1) / 2, 38, "Gulistan post", size=S, weight="bold", color="#385723"))
    F.add(monitor(px0 + 18, 54, w=62, h=42, screen="#E2F0D9"))
    F.add(text(px0 + 49, 124, "Dispatcher", size=S))
    F.add(server_stack(px1 - 66, 56, w=40, n=3, uh=11, gap=3))
    F.add(text(px1 - 46, 124, "Area server 2", size=S))
    F.add(line(px1 - 70, 76, px0 + 84, 76, color=OK, sw=2.2, a_end=True))
    F.add(poly([(px1, 76), (b23 - 30, 76), (b23 - 30, yA)], color=P1, sw=2.2))
    F.add(line(px1 - 26, 76, px1, 76, color=P1, sw=2.2))
    # ---- tracks, station, insulated joints
    st0, st1 = sx(120.38), sx(123.02)
    F.add(rect(st0, yI - 22, st1 - st0, yII - yI + 44, fill="#F2F2F2", stroke="#A6A6A6", sw=1.0, rx=4))
    F.add(text(st0 + 10, yII - 12, "Gulistan station", size=S, anchor="start", color="#595959", weight="bold"))
    for y, lab in ((yI, "I"), (yII, "II")):
        F.add(line(sx(K0), y, sx(K1), y, color=DARK, sw=3))
        F.add(text(X0 - 6, y + 5, "track " + lab, size=S, anchor="end", weight="bold"))
    for j in BJ:
        if K0 < j < K1:
            for y in (yI, yII):
                F.add(line(sx(j) - 3, y - 8, sx(j) - 3, y + 8, sw=1.6) + line(sx(j) + 3, y - 8, sx(j) + 3, y + 8, sw=1.6))
    # ---- KPTSh-5/7 + D1 at the feed end of every block: track I -> cable A, track II -> cable B
    for j in BJ[:-1]:
        k = j + 0.06                                      # track I runs towards Tashkent: feed end = block start
        if K0 + 0.3 < k < K1 - 0.3:
            x = sx(k) + 20
            F.add(kptsh(x, yA + 26))
            F.add(line(x, yA + 21, x, yA, color=P1, sw=1.8))
            F.add(poly([(x, yA + 56), (x, yI - 12), (sx(k) + 5, yI)], sw=1.4))
    for j in BJ[1:]:
        k = j - 0.06                                      # track II runs towards Jizzakh: feed end = block end
        if K0 + 0.3 < k < K1 - 0.3:
            x = sx(k) - 20
            F.add(kptsh(x, yII + 34))
            F.add(line(x, yII + 64, x, yB, color=P1, sw=1.8))
            F.add(poly([(x, yII + 29), (x, yII + 12), (sx(k) - 5, yII)], sw=1.4))
    # ---- light signals per PTE (demonstrator positions): track I faces trains towards Tashkent, track II towards Jizzakh
    ASP = {("1", 118.298): "Y", ("2", 125.075): "G"}
    for sgl in D["sig"]:
        k = sgl["km"]
        if not (K0 + 0.2 < k < K1 - 0.2):
            continue
        if sgl["kind"] == "exit" and sgl["name"] not in ("НI", "ЧII"):
            continue
        tr = str(sgl["tr"])
        nm = {"НI": "N1", "ЧII": "Ch2", "Н": "N", "Ч": "Ch"}.get(sgl["name"], sgl["name"])
        if tr == "1":
            F.add(signal(sx(k), yI, up=True, face_left=True, aspect=ASP.get((tr, round(k, 3)))))
        else:
            F.add(signal(sx(k), yII, up=False, face_left=False, aspect=ASP.get((tr, round(k, 3)))))
    # ---- train on track I: both codes agree (Y = Y)
    g, ax, rt = small_train(sx(119.3), yI, left=True)
    F.add(g)
    F.add(antenna(ax, rt, P2))
    F.add(rect(ax - 5, rt + 4, 30, 14, fill=F2, stroke=P2, sw=1.2, rx=2))
    F.add(text(ax + 10, rt + 15.5, "D2", size=S, color=P2, weight="bold"))
    F.add(line(b23 + 6, yA - 52, ax, rt - 36, color=P2, sw=2, dash="8,5", a_start=True, a_end=True))
    F.add(badge(sx(119.3) - 52, yI + 12, "Y", "K1"))
    F.add(badge(sx(119.3) + 22, yI + 12, "Y", "K2", stroke=P2))
    F.add(tick(sx(119.3) + 72, yI + 24))
    # ---- train on track II: rail code lost, radio code used
    g, ax, rt = small_train(sx(122.9), yII, left=False)
    F.add(g)
    F.add(antenna(ax, rt, P2))
    F.add(rect(ax - 25, rt + 4, 30, 14, fill=F2, stroke=P2, sw=1.2, rx=2))
    F.add(text(ax - 10, rt + 15.5, "D2", size=S, color=P2, weight="bold"))
    F.add(line(b23 - 6, yA - 52, ax, rt - 36, color=P2, sw=2, dash="8,5", a_start=True, a_end=True))
    F.add(badge(ax + 46, yI + 12, "-", "K1"))
    F.add(xmark(ax + 92, yI + 24, r=6))
    F.add(badge(ax + 136, yI + 12, "G", "K2", stroke=P2))
    F.add(text(ax + 176, yI + 29, "used", size=S, anchor="start", color=P2, weight="bold"))
    # ---- km marks
    for k in (116, 118, 120, 122, 124, 126):
        F.add(line(sx(k), yB + 14, sx(k), yB + 20, color="#595959", sw=1))
        F.add(text(sx(k), yB + 36, f"km {k}", size=S, color="#595959"))
    # ---- legend (two rows)
    y = 520
    rows = [[("line", DARK, None, "track"), ("joint", DARK, None, "insulated joint (block boundary)"),
             ("cab", None, None, "KPTSh-5/7 with trackside sensor D1")],
            [("line", P1, None, "fibre ring, cables A and B"), ("line", P2, "8,5", "radio link to onboard sensor D2"),
             ("line", OK, None, "server to dispatcher")],
            [("sig", None, None, "light signal (lit lamp: aspect ahead of the train)"),
             ("none", None, None, "BS spacing 6.65 km here (at most 7 km), on alternating sides")]]
    for row in rows:
        x = 70
        for kind, c, dash, lab in row:
            if kind == "line":
                F.add(line(x, y - 5, x + 34, y - 5, color=c, sw=2.6, dash=dash)); dx = 42
            elif kind == "joint":
                F.add(line(x, y - 5, x + 30, y - 5, sw=2.6) + line(x + 12, y - 13, x + 12, y + 3, sw=1.6)
                      + line(x + 18, y - 13, x + 18, y + 3, sw=1.6)); dx = 38
            elif kind == "sig":
                F.add(signal(x + 4, y + 22, up=True, face_left=False, aspect="Y")); dx = 46
            elif kind == "none":
                dx = 0
            else:
                F.add(rect(x, y - 15, 30, 20, fill="#D0D0D0", stroke="#404040", sw=1.2, rx=2)); dx = 38
            F.add(text(x + dx, y, lab, size=S, anchor="start", color="#404040"))
            x += dx + 7.7 * len(lab) + 34
        y += 30
    F.add(text(70, y, "K1: code from the rails (ALSN); K2: the same code sent by radio; "
               "Y, G: yellow and green aspect; no: no code received.", size=S, anchor="start", color="#404040"))
    export(F, "Fig2_architecture_en", outdir=OUT)


if __name__ == "__main__":
    fig2()
    print("done")
