"""MDPI Network article, Fig. 1: problem and proposed solution (English). Python + SVG, no MATLAB.
Usage: python3 fig_net_f1.py  -> ../network-article/figures/Fig1_problem_solution_en.*"""
from svglib import Fig, text, rect, line, poly, export, tower, monitor, server_stack, DARK
from fig_cases import antenna, xmark, tick, rails, joint, cabinet, train, P1, P2, OK, CR, F1, F2, CG, CY, S
from fig_flow_visual import wave

OUT = "../network-article/figures/"


def badge(x, y, code, label, stroke=DARK):
    fill, col = {"G": (CG, "#FFFFFF"), "Y": (CY, DARK)}[code]
    return (rect(x, y, 40, 26, fill=fill, stroke=stroke, sw=1.6 if stroke == DARK else 2.6, rx=3)
            + text(x + 20, y + 19, code, size=S, color=col, weight="bold")
            + text(x - 6, y + 19, label, size=S, anchor="end", weight="bold"))


def legend(F, y, items):
    x = 30
    for c, lab, dash in items:
        F.add(line(x, y, x + 36, y, color=c, sw=3, dash=dash))
        F.add(text(x + 44, y + 5, lab, size=S, anchor="start", color="#404040"))
        x += 44 + 8.2 * len(lab) + 34


def fig1():
    F = Fig(1000, 632)
    RY = 360
    # ---------------- (a) today
    F.add(rect(20, 20, 470, 500, fill="#FFF7F7", stroke=CR, sw=2, rx=8))
    F.add(text(255, 52, "(a) Today: one code channel", size=19, color=CR, weight="bold"))
    F.add(rails(30, 480, RY))
    F.add(joint(260, RY))
    F.add(cabinet(380, 240, w=60, h=50))
    F.add(text(410, 228, "KPTSh-5/7", size=S))
    F.add(poly([(392, 290), (392, 330), (380, RY)], sw=1.8))
    s, ax, rt = train(40, RY, cars=1)
    F.add(s)
    F.add(wave(200, 370, RY + 38, amp=9))
    F.add(line(200, RY + 48, 370, RY + 48, sw=1.6, a_start=True))
    F.add(badge(150, 250, "Y", "K1"))
    F.add('<polygon points="292,226 308,226 299,246 314,246 288,280 296,256 283,256" fill="#C00000"/>')
    F.add(text(300, 214, "25 kV return current", size=S, color=CR))
    F.add(xmark(260, RY + 6, r=11))
    F.add(text(260, 338, "insulated joint", size=S, color=CR))
    F.add(monitor(70, 88, w=80, h=54, screen="#D9D9D9"))
    F.add(text(110, 126, "?", size=30, color=CR, weight="bold"))
    F.add(text(110, 170, "Dispatcher", size=S, weight="bold"))
    for i, t in enumerate(("rails are the only path to the cab",
                           "a weak or lost code shows only in the cab",
                           "no view of the sent vs. received code")):
        F.add(xmark(48, 446 + i * 28, r=6))
        F.add(text(64, 452 + i * 28, t, size=S, anchor="start", color=CR))
    F.add('<polygon points="496,245 526,270 496,295" fill="#7F7F7F"/>')
    # ---------------- (b) proposed
    F.add(rect(530, 20, 450, 500, fill="#F6FBF3", stroke=OK, sw=2, rx=8))
    F.add(text(755, 52, "(b) Proposed: rails + radio", size=19, color="#385723", weight="bold"))
    F.add(rails(540, 970, RY))
    # dispatcher, area server, base station
    F.add(monitor(552, 104, w=80, h=54, screen="#E2F0D9"))
    F.add(rect(563, 124, 24, 10, fill=CY, stroke="none"))
    F.add(rect(597, 124, 24, 10, fill=CY, stroke="none"))
    F.add(text(592, 92, "Dispatcher", size=S, weight="bold"))
    F.add(server_stack(700, 110, w=44, n=3))
    F.add(text(722, 92, "Area server", size=S, weight="bold"))
    F.add(tower(880, 100, h=70, label=None))
    F.add(text(880, 92, "Base station", size=S, weight="bold"))
    F.add(line(698, 132, 638, 132, color=OK, sw=2.4, a_end=True))
    F.add(line(748, 132, 864, 132, color=P1, sw=2.4, a_end=True))
    # trackside: KPTSh-5/7 + D1, fibre to server
    F.add(cabinet(880, 250, w=60, h=50))
    F.add(rect(888, 264, 26, 18, fill=F1, stroke=P1, sw=1.4, rx=2))
    F.add(text(901, 278, "D1", size=S, color=P1, weight="bold"))
    F.add(text(968, 342, "KPTSh-5/7", size=S, anchor="end"))
    F.add(poly([(892, 300), (892, 330), (880, RY)], sw=1.8))
    F.add(poly([(900, 244), (900, 214), (722, 214), (722, 162)], color=P1, sw=2.4, a_end=True))
    F.add(text(714, 200, "fibre ring", size=S, anchor="end", color=P1))
    # train with D2 and radio
    s, ax2, rt2 = train(550, RY, cars=1)
    F.add(s)
    F.add(antenna(ax2, rt2, P2))
    F.add(rect(596, rt2 + 6, 36, 16, fill=F2, stroke=P2, sw=1.4, rx=2))
    F.add(text(614, rt2 + 19, "D2", size=S, color=P2, weight="bold"))
    F.add(line(872, 176, ax2 + 8, rt2 - 40, color=P2, sw=2.2, dash="9,6", a_start=True, a_end=True))
    F.add(text(770, 258, "radio", size=S, color=P2, weight="bold"))
    F.add(wave(720, 870, RY + 38, amp=9))
    F.add(line(720, RY + 48, 870, RY + 48, sw=1.6, a_start=True))
    F.add(badge(722, 290, "Y", "K1"))
    F.add(badge(792, 290, "Y", "K2", stroke=P2))
    F.add(tick(848, 303))
    for i, t in enumerate(("two code channels: rails K1 and radio K2",
                           "D1 and D2 compare sent and received code",
                           "radio code backs up a lost rail code")):
        F.add(tick(552, 448 + i * 28))
        F.add(text(570, 452 + i * 28, t, size=S, anchor="start", color="#385723"))
    legend(F, 552, [(DARK, "ALSN rail code", None), (P1, "D1, fibre", None),
                    (P2, "radio, D2", "9,6"), (OK, "server to dispatcher", None)])
    keys = [("K1", "rail channel"), ("K2", "radio channel"), ("D1", "trackside sensor"),
            ("D2", "onboard sensor"), ("Y", "yellow aspect")]
    x = 30
    for k, v in keys:
        F.add(text(x, 600, k, size=S, anchor="start", weight="bold"))
        F.add(text(x + 8.6 * len(k) + 8, 600, "– " + v, size=S, anchor="start", color="#404040"))
        x += 8.6 * len(k) + 8 + 8.2 * (len(v) + 2) + 30
    export(F, "Fig1_problem_solution_en", outdir=OUT)


if __name__ == "__main__":
    fig1()
    print("done")
