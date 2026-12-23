"""Pictorial (few-word) Visio-style flow: KPTSh-5/7 + D1 -> radio -> loco (+ rail ALSN) -> BS, and problem/solution.
Russian only. Usage: python3 fig_flow_visual.py [outdir]"""
import sys

from svglib import Fig, text, rect, line, poly, export, tower, signal_light, emu_car, server_stack, monitor, waves, DARK
from fig_cases import box, antenna, xmark, tick, rails, joint, cabinet, train, badge, P1, P2, OK, CR, GR, F1, F2, FG, FR, CG, CY, S

OUT = sys.argv[1] if len(sys.argv) > 1 else "../"
W, H = 1000, 560


def title(F, s):
    F.add(text(20, 32, s, size=19, anchor="start", weight="bold"))


def legend(F, y, items):
    x = 30
    for c, lab, dash in items:
        F.add(line(x, y, x + 40, y, color=c, sw=3, dash=dash))
        F.add(text(x + 50, y + 5, lab, size=S, anchor="start", color="#404040"))
        x += 60 + 9 * len(lab) + 40


def wave(xa, xb, y, c=DARK, amp=10, per=22, sw=1.8):
    """Square code pulses from xa to xb (baseline y)."""
    pts, x, hi = [(xa, y)], xa, False
    while x < xb:
        nx = min(x + per / 2, xb)
        yy = y - amp if hi else y
        pts += [(x, yy), (nx, yy)]
        x, hi = nx, not hi
    return poly(pts, color=c, sw=sw)


def packet(x, y, cells, h=26):
    out, cx = [], x
    for lab, fill, col, w in cells:
        out.append(rect(cx, y, w, h, fill=fill, stroke=P2, sw=1.6, rx=2))
        out.append(text(cx + w / 2, y + 18, lab, size=S, color=col, weight="bold"))
        cx += w
    return "\n".join(out)


def relay(x, y, lab, c=DARK, fill="#FFFFFF"):
    """Small relay: body + coil + contact."""
    return "\n".join([
        rect(x, y, 48, 40, fill=fill, stroke=c, sw=1.6, rx=3),
        f'<path d="M{x + 8},{y + 26} q4,-10 8,0 q4,-10 8,0 q4,-10 8,0" fill="none" stroke="{c}" stroke-width="1.4"/>',
        text(x + 24, y + 17, lab, size=S, color=c, weight="bold")])


def transformer(cx, cy, c=DARK):
    return (f'<circle cx="{cx}" cy="{cy - 11}" r="15" fill="none" stroke="{c}" stroke-width="1.8"/>'
            f'<circle cx="{cx}" cy="{cy + 11}" r="15" fill="none" stroke="{c}" stroke-width="1.8"/>')


def kptsh(x, y, c=DARK):
    """KPTSh-5/7 transmitter: motor + shaft + cam discs."""
    out = [rect(x, y, 170, 96, fill="#F7F7F7", stroke=c, sw=1.8, rx=4),
           f'<circle cx="{x + 30}" cy="{y + 48}" r="18" fill="#FFFFFF" stroke="{c}" stroke-width="1.6"/>',
           text(x + 30, y + 54, "М", size=S, weight="bold"),
           line(x + 48, y + 48, x + 158, y + 48, sw=2.4)]
    for i, k in enumerate((3, 2, 1)):
        ex = x + 72 + i * 32
        out.append(f'<ellipse cx="{ex}" cy="{y + 48}" rx="7" ry="30" fill="#D9D9D9" stroke="{c}" stroke-width="1.4"/>')
        for j in range(k):
            out.append(rect(ex - 5, y + 22 + j * 12, 10, 7, fill=c, stroke="none"))
    return "\n".join(out)


def clamp(cx, cy, c=P1):
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="16" ry="7" fill="none" stroke="{c}" stroke-width="3.4"/>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="16" ry="7" fill="none" stroke="#FFFFFF" stroke-width="1" stroke-dasharray="3,3"/>')


def chip(x, y, lab, c, fill, w=110, h=56):
    out = [f'<rect x="{x + 3}" y="{y + 3}" width="{w}" height="{h}" rx="5" fill="#000" fill-opacity="0.12"/>',
           rect(x, y, w, h, fill=fill, stroke=c, sw=2.2, rx=5)]
    for i in range(5):
        out.append(rect(x + 14 + i * (w - 28) / 4 - 3, y + h - 2, 6, 7, fill=c, stroke="none"))
    out.append(text(x + w / 2, y + h / 2 + 7, lab, size=20, color=c, weight="bold"))
    return "\n".join(out)


def cab_signal(x, y, lit, s=1.0):
    cols = ["#00B050", "#FFC000", "#FFC000", "#FF0000"]
    out = [rect(x, y, 30 * s, 100 * s, fill="#262626", stroke="#000", sw=1, rx=5)]
    for i, c in enumerate(cols):
        on = i == lit
        out.append(f'<circle cx="{x + 15 * s}" cy="{y + (16 + i * 23) * s}" r="{8 * s}" fill="{c}" fill-opacity="{1 if on else 0.22}"/>')
    return "\n".join(out)


def save(F, stem):
    export(F, stem + "_ru", outdir=OUT)


# ------------------------------------------------------------------ 1: KPTSh-5/7 + D1 in the relay cabinet
def v1():
    F = Fig(W, H)
    title(F, "1. КПТШ-5/7 → Д1 → радио")
    RY = 470
    F.add(rails(20, 990, RY))
    for x in (60, 975):
        F.add(joint(x, RY))
    # cabinet cut-away
    F.add(f'<rect x="363" y="73" width="590" height="350" rx="6" fill="#000" fill-opacity="0.12"/>')
    F.add(rect(360, 70, 590, 350, fill="#F2F2F2", stroke="#404040", sw=2.2, rx=6))
    F.add(rect(352, 60, 606, 14, fill="#A6A6A6", stroke="#404040", sw=1.6, rx=3))
    for lx in (400, 910):
        F.add(rect(lx, 420, 12, 34, fill="#7F7F7F", stroke="none"))
    # existing chain
    F.add(kptsh(390, 110))
    F.add(text(475, 230, "КПТШ-5/7", size=S, weight="bold"))
    F.add(relay(610, 96, "Ж"))
    F.add(relay(610, 150, "З"))
    F.add(relay(712, 123, "Т"))
    F.add(transformer(850, 143))
    F.add(text(880, 148, "КТ", size=S, anchor="start", weight="bold"))
    F.add(line(560, 140, 610, 116, sw=1.6, a_end=True))
    F.add(line(560, 176, 610, 170, sw=1.6, a_end=True))
    F.add(poly([(658, 116), (685, 116), (685, 143), (712, 143)], sw=1.6, a_end=True))
    F.add(poly([(658, 170), (685, 170), (685, 143)], sw=1.6))
    F.add(line(760, 143, 835, 143, sw=1.6, a_end=True))
    F.add(poly([(850, 169), (850, 440), (840, RY)], sw=2.0))
    # D1 (new, read-only)
    F.add(clamp(850, 300))
    F.add(f'<circle cx="736" cy="163" r="4" fill="{P1}"/>')
    F.add(chip(640, 270, "Д1", P1, F1))
    F.add(line(834, 300, 750, 300, color=P1, sw=2.2, a_end=True))
    F.add(poly([(736, 163), (736, 230), (695, 230), (695, 270)], color=P1, sw=2.2, a_end=True))
    # short-range radio module, antenna out of the cabinet wall
    F.add(chip(410, 300, "", P2, F2, w=110, h=56))
    F.add(waves(465, 328, r0=6, n=2, step=7, color=P2, sw=2))
    F.add(line(640, 310, 520, 316, color=P2, sw=2.4, a_end=True))
    F.add(poly([(410, 316), (330, 316), (330, 248)], color=P2, sw=2.4))
    F.add(antenna(330, 248, P2))
    F.add(waves(330, 206, r0=10, n=3, step=9, color=P2, sw=2.2))
    # train approaching: K1 along the rails, K2 by radio
    s, ax, rt = train(30, RY, cars=1)
    F.add(s)
    F.add(antenna(ax, rt, P2))
    F.add(line(316, 222, ax + 8, rt - 40, color=P2, sw=2.2, dash="9,6", a_end=True))
    F.add(badge(250, 340, "Ж", "К2", stroke=P2))
    F.add(wave(200, 330, 446, amp=10))
    F.add(line(200, 458, 330, 458, sw=1.6, a_start=True))
    F.add(badge(256, 408, "Ж", "К1"))
    legend(F, 528, [(DARK, "существующее", None), (P1, "Д1 — новое, только чтение", None), (P2, "радио К2 — новое", None)])
    save(F, "Fig_V1_KPTSh_D1")


# ------------------------------------------------------------------ 2: D1 -> radio -> loco, ALSN K1 along rails at the same time
def v2():
    F = Fig(W, H)
    title(F, "2. Д1 → радио → локомотив;  одновременно АЛСН по рельсам")
    i0 = len(F.parts)
    RY = 400
    F.add(rails(20, 990, RY))
    for x in (40, 960):
        F.add(joint(x, RY))
    F.add(cabinet(800, 250))
    F.add(rect(812, 272, 30, 20, fill=F1, stroke=P1, sw=1.6, rx=2))
    F.add(text(827, 288, "Д1", size=S, color=P1, weight="bold"))
    F.add(antenna(866, 250, P2))
    F.add(waves(866, 206, r0=9, n=3, step=8, color=P2, sw=2))
    F.add(poly([(815, 312), (815, 360), (800, RY)], sw=1.8))
    s, ax, rt = train(150, RY, cars=2)
    F.add(s)
    F.add(antenna(ax, rt, P2))
    # ALSN receiving coils under the nose, ahead of the first axle
    for cx in (434, 448):
        F.add(rect(cx - 5, RY - 12, 10, 7, fill=DARK, stroke="none", rx=1.5))
    F.add(text(441, RY + 44, "ПК", size=S, weight="bold"))
    # K1 rail code toward the train
    F.add(wave(480, 790, RY + 36, amp=11))
    F.add(line(470, RY + 48, 790, RY + 48, sw=1.8, a_start=True))
    F.add(badge(640, RY + 62, "Ж", "К1"))
    # K2 radio with message: track, signal point, code
    F.add(line(856, 214, ax + 8, rt - 40, color=P2, sw=2.4, dash="9,6", a_end=True))
    F.add(packet(470, 186, [("путь I", "#FFFFFF", P2, 70), ("СТ 11", "#FFFFFF", P2, 70), ("Ж", CY, DARK, 44), ("MAC", "#FFFFFF", GR, 60)]))
    F.add(badge(300, 278, "Ж", "К2", stroke=P2))
    F.parts[i0:] = ['<g transform="translate(0,-80)">' + "\n".join(F.parts[i0:]) + "</g>"]
    legend(F, 528, [(DARK, "АЛСН по рельсам (К1)", None), (P2, "радио от Д1 (К2)", "9,6"), (P1, "Д1", None)])
    save(F, "Fig_V2_radio_to_loco")


# ------------------------------------------------------------------ 3: on the locomotive: K1 + K2 -> D2 + comparator
def v3():
    F = Fig(W, H)
    title(F, "3. Локомотив: К1 (рельсы) + К2 (радио) → Д2 и сравнение")
    RY = 452
    F.add(rails(20, 990, RY))
    # cut-away car body
    F.add('<path d="M43,173 Q43,153 63,153 L843,153 C933,153 978,303 988,393 Q988,423 958,423 L63,423 Q43,423 43,403 Z" fill="#000" fill-opacity="0.10"/>')
    F.add('<path d="M40,170 Q40,150 60,150 L840,150 C930,150 975,300 985,390 Q985,420 955,420 L60,420 Q40,420 40,400 Z" fill="#F7F9FC" stroke="#262626" stroke-width="2.2"/>')
    F.add(line(60, 157, 840, 157, color="#1F64B4", sw=7))
    for bx in (200, 760):
        F.add(rect(bx - 62, 416, 124, 10, fill="#404040", stroke="none", rx=3))
        for d in (-36, 36):
            F.add(f'<circle cx="{bx + d}" cy="{RY - 14}" r="13" fill="#8C8C8C" stroke="#262626" stroke-width="1.4"/>')
    # coils under the nose (existing)
    for cx in (872, 894):
        F.add(rect(cx - 8, 426, 16, 10, fill=DARK, stroke="none", rx=2))
    F.add(text(852, RY + 40, "ПК", size=S, weight="bold"))
    F.add(wave(905, 985, RY + 30, amp=9, per=16))
    F.add(line(900, RY + 42, 985, RY + 42, sw=1.6, a_start=True))
    F.add(poly([(883, 426), (883, 312), (830, 312)], sw=2.2, a_end=True))
    F.add(box(720, 290, 110, 44, "ДШ", fill="#EDEDED", bold=True))
    # D2 clamps the coil cable (new)
    F.add(clamp(883, 378, c=P2))
    F.add(line(867, 378, 832, 378, color=P2, sw=2.4, a_end=True))
    F.add(chip(720, 352, "Д2", P2, F2, w=110, h=50))
    # roof antenna -> short-range receiver (new)
    F.add(antenna(775, 150, P2))
    F.add(waves(775, 110, r0=9, n=3, step=8, color=P2, sw=2))
    F.add(line(775, 150, 775, 188, color=P2, sw=2.2, a_end=True))
    F.add(box(720, 190, 110, 44, "", fill=F2, stroke=P2, sw=2))
    F.add(waves(775, 212, r0=6, n=2, step=7, color=P2, sw=2))
    # comparator (SIL 4): stricter of K1 and K2
    F.add(box(450, 225, 150, 96, "К1 · К2\nстроже", fill=FG, stroke=OK, color="#385723", bold=True, sw=2.4))
    F.add(poly([(720, 212), (660, 212), (660, 252), (602, 252)], color=P2, sw=2.2, a_end=True))
    F.add(poly([(720, 312), (660, 312), (660, 294), (602, 294)], sw=2.2, a_end=True))
    F.add(badge(640, 176, "Ж", "К2", stroke=P2))
    F.add(badge(640, 322, "Ж", "К1"))
    # cab signal
    F.add(line(450, 273, 200, 273, color=OK, sw=2.6, a_end=True))
    F.add(cab_signal(165, 222, 1))
    F.add(text(180, 344, "ЛС", size=S, weight="bold"))
    # LTE-R modem: comparator result + D2 data -> BS
    F.add(box(300, 176, 120, 40, "LTE-R", fill="#FFFFFF", stroke=P2, color=P2, bold=True, sw=2))
    F.add(poly([(525, 225), (525, 196), (422, 196)], color=OK, sw=2.2, a_end=True))
    F.add(poly([(720, 378), (360, 378), (360, 218)], color=P2, sw=2.2, a_end=True))
    F.add(antenna(360, 150, P2))
    F.add(line(360, 176, 360, 150, color=P2, sw=2.2))
    F.add(text(384, 126, "→ БС", size=S, anchor="start", color=P2, weight="bold"))
    legend(F, 528, [(DARK, "существующее АЛСН", None), (P2, "новое: радио, Д2, LTE-R", None), (OK, "сравнение", None)])
    save(F, "Fig_V3_loco_receive")


# ------------------------------------------------------------------ 4: loco -> BS -> server -> DSP
def v4():
    F = Fig(W, H)
    title(F, "4. Локомотив → БС (LTE-R) → сервер → ДСП")
    RY = 450
    F.add(rails(20, 990, RY))
    for x in (40, 500, 960):
        F.add(joint(x, RY))
    for cx in (440, 900):
        F.add(cabinet(cx, 340, w=56, h=46))
        F.add(rect(cx + 6, 352, 26, 18, fill=F1, stroke=P1, sw=1.4, rx=2))
        F.add(text(cx + 19, 366, "Д1", size=S, color=P1, weight="bold"))
        F.add(antenna(cx + 44, 340, P2))
    trains = []
    for x0 in (70, 560):
        s, ax, rt = train(x0, RY, cars=2)
        F.add(s)
        F.add(antenna(ax, rt, P2))
        trains.append((ax, rt))
        F.add(rect(x0 + 194, rt + 6, 36, 16, fill=F2, stroke=P2, sw=1.4, rx=2))
        F.add(text(x0 + 212, rt + 19, "Д2", size=S, color=P2, weight="bold"))
        F.add(wave(x0 + 316, x0 + 420, RY + 34, amp=8, per=16))
        F.add(line(x0 + 310, RY + 44, x0 + 420, RY + 44, sw=1.5, a_start=True))
        F.add(text(x0 + 300, RY + 40, "К1", size=S, anchor="end", weight="bold"))
    # BS
    F.add(tower(600, 70, h=120, label="БС", lab_side="left"))
    for (ax, rt), cx in zip(trains, (440, 900)):
        F.add(line(cx + 44, 306, ax + 10, rt - 38, color=P2, sw=1.6, dash="4,4", a_end=True))
    for (ax, rt), ex in zip(trains, (588, 612)):
        F.add(line(ax, rt - 38, ex, 160, color=P2, sw=2.4, dash="9,6", a_end=True))
    F.add(packet(170, 210, [("Д1", F1, P1, 50), ("Д2", F2, P2, 50), ("К1", "#FFFFFF", DARK, 50), ("К2", "#FFFFFF", P2, 50)]))
    # server and DSP
    F.add(line(612, 120, 720, 120, color=OK, sw=2.6, a_end=True, a_start=True))
    F.add(server_stack(722, 92, w=60, n=4, uh=14))
    F.add(text(752, 175, "Сервер", size=S, weight="bold"))
    F.add(line(790, 120, 862, 120, color=OK, sw=2.6, a_end=True))
    F.add(monitor(866, 92, w=90, h=60, screen="#E2F0D9"))
    # mini track diagram on the DSP screen
    F.add(line(876, 122, 946, 122, color=DARK, sw=2))
    F.add(rect(884, 116, 18, 12, fill=CY, stroke="none"))
    F.add(rect(918, 116, 18, 12, fill=CG, stroke="none"))
    F.add(text(911, 186, "ДСП", size=S, weight="bold"))
    legend(F, 528, [(DARK, "К1 по рельсам", None), (P2, "поезд → БС", "9,6"), (P2, "Д1 → поезд (К2)", "4,4"), (OK, "БС → сервер → ДСП", None)])
    save(F, "Fig_V4_loco_to_BS")


# ------------------------------------------------------------------ 5: problem -> solution
def v5():
    F = Fig(W, 600)
    title(F, "Проблема → решение")
    # left panel: today
    F.add(rect(20, 52, 470, 470, fill="#FFF7F7", stroke=CR, sw=2, rx=8))
    F.add(text(255, 84, "Сегодня", size=20, color=CR, weight="bold"))
    RY = 360
    F.add(rails(30, 480, RY))
    F.add(joint(260, RY))
    F.add(cabinet(380, 240, w=60, h=50))
    F.add(poly([(392, 290), (392, 330), (380, RY)], sw=1.8))
    s, ax, rt = train(40, RY, cars=1)
    F.add(s)
    F.add(wave(200, 370, RY + 38, amp=9))
    F.add(line(200, RY + 48, 370, RY + 48, sw=1.6, a_start=True))
    F.add(badge(150, 220, "Ж", "К1"))
    # faults: 25 kV noise, broken joint, weak current
    F.add('<polygon points="292,226 308,226 299,246 314,246 288,280 296,256 283,256" fill="#C00000"/>')
    F.add(xmark(260, RY + 6, r=11))
    F.add(text(300, 220, "25 кВ", size=S, anchor="start", color=CR, weight="bold"))
    F.add(text(260, 338, "изостык", size=S, color=CR))
    # DSP sees nothing
    F.add(monitor(70, 118, w=80, h=54, screen="#D9D9D9"))
    F.add(text(110, 156, "?", size=30, color=CR, weight="bold"))
    F.add(text(110, 200, "ДСП", size=S, weight="bold"))
    for i, t in enumerate(("один канал кода", "отказ не виден заранее", "ДСП не видит код и ток")):
        F.add(xmark(48, 446 + i * 28, r=6))
        F.add(text(64, 452 + i * 28, t, size=S, anchor="start", color=CR))
    # arrow between panels
    F.add('<polygon points="496,262 526,287 496,312" fill="#7F7F7F"/>')
    # right panel: solution
    F.add(rect(530, 52, 450, 470, fill="#F6FBF3", stroke=OK, sw=2, rx=8))
    F.add(text(755, 84, "Решение", size=20, color="#385723", weight="bold"))
    F.add(rails(540, 970, RY))
    F.add(cabinet(880, 250, w=60, h=50))
    F.add(rect(888, 264, 26, 18, fill=F1, stroke=P1, sw=1.4, rx=2))
    F.add(text(901, 278, "Д1", size=S, color=P1, weight="bold"))
    F.add(antenna(930, 250, P2))
    F.add(poly([(892, 300), (892, 330), (880, RY)], sw=1.8))
    s, ax2, rt2 = train(550, RY, cars=1)
    F.add(s)
    F.add(antenna(ax2, rt2, P2))
    F.add(rect(596, rt2 + 6, 36, 16, fill=F2, stroke=P2, sw=1.4, rx=2))
    F.add(text(614, rt2 + 19, "Д2", size=S, color=P2, weight="bold"))
    F.add(line(924, 218, ax2 + 10, rt2 - 40, color=P2, sw=2.2, dash="9,6", a_end=True))
    F.add(wave(720, 870, RY + 38, amp=9))
    F.add(line(720, RY + 48, 870, RY + 48, sw=1.6, a_start=True))
    F.add(badge(735, 296, "Ж", "К1"))
    F.add(badge(815, 296, "Ж", "К2", stroke=P2))
    F.add(tick(866, 309))
    # train -> BS -> DSP
    F.add(tower(720, 100, h=70, label=None))
    F.add(line(ax2 + 4, rt2 - 40, 712, 152, color=P2, sw=1.8, dash="4,4", a_end=True))
    F.add(line(706, 122, 650, 122, color=OK, sw=2.4, a_end=True))
    F.add(monitor(562, 98, w=84, h=56, screen="#E2F0D9"))
    F.add(rect(574, 120, 24, 10, fill=CY, stroke="none"))
    F.add(rect(608, 120, 24, 10, fill=CG, stroke="none"))
    F.add(text(604, 182, "ДСП", size=S, weight="bold"))
    F.add(tick(662, 160))
    for i, t in enumerate(("два канала: К1 + К2", "Д1 + Д2: ток и код онлайн", "радио только ограничивает")):
        F.add(tick(552, 448 + i * 28))
        F.add(text(570, 452 + i * 28, t, size=S, anchor="start", color="#385723"))
    legend(F, 568, [(DARK, "АЛСН", None), (P1, "Д1", None), (P2, "радио, Д2, LTE-R", None), (OK, "сервер, ДСП", None)])
    save(F, "Fig_V5_problem_solution")


if __name__ == "__main__":
    for f in (v1, v2, v3, v4, v5):
        f()
    print("done")
