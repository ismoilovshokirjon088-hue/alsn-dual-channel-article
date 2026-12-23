"""Eight case figures for the dual code check (rails C1 + radio C2), Russian, Visio style.
Usage: python3 fig_cases.py [outdir]"""
import sys

from svglib import Fig, text, rect, line, poly, export, tower, signal_light, emu_car, gangway, DARK

OUT = sys.argv[1] if len(sys.argv) > 1 else "../"
P1, P2, OK, CR, GR = "#2E75B6", "#C55A11", "#548235", "#C00000", "#8C8C8C"
F1, F2, FG, FR = "#DEEBF7", "#FBE5D6", "#E2F0D9", "#FBE3E3"
CG, CY = "#00A651", "#FFC000"
S = 15.4
W, H = 1000, 560


def box(x, y, w, h, label, fill="#FFFFFF", stroke=DARK, color=DARK, size=S, bold=False, sw=1.4):
    n = label.count("\n") + 1
    y0 = y + h / 2 - (n - 1) * size * 1.12 / 2 + size * 0.35
    return (f'<rect x="{x + 3}" y="{y + 3}" width="{w}" height="{h}" rx="4" fill="#000000" fill-opacity="0.12"/>\n'
            + rect(x, y, w, h, fill=fill, stroke=stroke, sw=sw, rx=4) + "\n"
            + text(x + w / 2, y0, label, size=size, color=color, weight="bold" if bold else "normal"))


def antenna(x, y, c, up=True):
    s = -1 if up else 1
    return (line(x, y, x, y + s * 22, color=c, sw=1.8) +
            f'<polygon points="{x - 7},{y + s * 22} {x + 7},{y + s * 22} {x},{y + s * 34}" fill="{c}"/>')


def xmark(x, y, c=CR, r=8):
    return line(x - r, y - r, x + r, y + r, color=c, sw=3) + line(x - r, y + r, x + r, y - r, color=c, sw=3)


def tick(x, y, c=OK):
    return poly([(x - 8, y), (x - 2, y + 7), (x + 9, y - 8)], color=c, sw=3.2)


def rails(x0, x1, y1, c=DARK, sleeper="#A88B6E"):
    y2 = y1 + 12
    out = []
    x = x0 + 4
    while x < x1:
        out.append(rect(x, y1 - 7, 6, 26, fill=sleeper, stroke="none"))
        x += 16
    out.append(line(x0, y1, x1, y1, color=c, sw=3.2) + line(x0, y2, x1, y2, color=c, sw=3.2))
    return "\n".join(out)


def joint(x, y1):
    return "\n".join(line(x + d, yy - 9, x + d, yy + 9, sw=1.6) for d in (-4, 4) for yy in (y1, y1 + 12))


def cabinet(x, y, w=80, h=62, grey="#D0D0D0"):
    out = [f'<rect x="{x + 3}" y="{y + 3}" width="{w}" height="{h}" rx="3" fill="#000000" fill-opacity="0.15"/>',
           rect(x, y, w, h, fill=grey, stroke="#404040", sw=1.5, rx=3),
           rect(x - 4, y - 6, w + 8, 7, fill="#A6A6A6", stroke="#404040", sw=1.2, rx=2),
           rect(x + 6, y + 8, w / 2 - 9, h - 16, fill="none", stroke="#595959", sw=1.0, rx=2),
           rect(x + w / 2 + 3, y + 8, w / 2 - 9, h - 16, fill="none", stroke="#595959", sw=1.0, rx=2),
           rect(x + w / 2 - 6, y + h / 2 - 7, 3, 14, fill="#404040", stroke="none"),
           rect(x + w / 2 + 4, y + h / 2 - 7, 3, 14, fill="#404040", stroke="none")]
    for i in range(3):
        out.append(line(x + 11, y + 14 + i * 6, x + w / 2 - 7, y + 14 + i * 6, color="#7F7F7F", sw=1.0))
    return "\n".join(out)


def train(x0, ry, HH=38, cars=2, ghost=False):
    """EMU moving right; x0 = rear end. Returns (svg, lead roof x for antenna, roof y)."""
    FL = ry - 0.155 * HH
    RT = FL - HH
    L = 150
    out = []
    x = x0
    for i in range(cars - 1):
        out.append(emu_car("mid", x, x + L, RT, HH, windows=[(x + 14, x + 70), (x + 86, x + 138)], bogies=[x + 24, x + 126]))
        out.append(gangway(x + L, x + L + 4, RT, HH))
        x += L + 4
    out.append(emu_car("lead", x, x + L, RT, HH, windows=[(x + 14, x + 44), (x + 56, x + 92)], bogies=[x + 26, x + 120]))
    s = "\n".join(out)
    if ghost:
        s = f'<g opacity="0.35">{s}</g>'
    return s, x + 70, RT


def loco_old(x0, ry, HH=38):
    """Older locomotive (no new unit), moving right."""
    FL = ry - 0.155 * HH
    RT = FL - HH
    out = [rect(x0, RT, 190, HH, fill="#7A1F1F", stroke=DARK, sw=1.5, rx=4),
           rect(x0, RT + HH * 0.62, 190, 4, fill="#F2C200", stroke="none"),
           rect(x0 + 162, RT + 6, 20, 13, fill="#C5DAEF", stroke=DARK, sw=1),
           rect(x0 + 8, RT + 6, 20, 13, fill="#C5DAEF", stroke=DARK, sw=1)]
    for gx in range(int(x0) + 40, int(x0) + 150, 24):
        out.append(rect(gx, RT + 8, 14, 10, fill="#5A1515", stroke="none"))
    for bx in (x0 + 40, x0 + 150):
        out.append(rect(bx - 22, FL, 44, 3, fill="#404040", stroke="none"))
        for d in (-12, 12):
            out.append(f'<circle cx="{bx + d}" cy="{FL + 3}" r="3" fill="#7F7F7F" stroke="#262626" stroke-width="1"/>')
    return "\n".join(out)


def badge(x, y, code, label=None, stroke=DARK):
    fill, col = {"З": (CG, "#FFFFFF"), "Ж": (CY, DARK), "КЖ": (CR, "#FFFFFF"), "—": ("#D9D9D9", DARK)}[code]
    s = rect(x, y, 40, 26, fill=fill, stroke=stroke, sw=1.6 if stroke == DARK else 2.6, rx=3) + text(x + 20, y + 19, code, size=S, color=col, weight="bold")
    if label:
        s += text(x - 6, y + 19, label, size=S, anchor="end", weight="bold")
    return s


def footer(F, problem, measure, solved=False):
    if problem:
        F.add(rect(20, 448, 960, 44, fill=FR, stroke=CR, sw=1.4, rx=4))
        F.add(text(34, 476, "Проблема:  " + problem, size=S, anchor="start", color=CR, weight="bold"))
    F.add(rect(20, 500, 960, 48, fill=FG, stroke=OK, sw=1.4, rx=4))
    F.add(text(34, 530, ("Решено:  " if solved else "Мера:  ") + measure, size=S, anchor="start", color="#385723", weight="bold"))


def title(F, s):
    F.add(text(20, 30, s, size=17, anchor="start", weight="bold"))


def save(F, stem):
    export(F, stem + "_ru", outdir=OUT)


# ---------------------------------------------------------------- case 1: common source
def c1():
    F = Fig(W, H)
    title(F, "Случай 1. Общий источник: К1 и К2 из одного КПТШ-5/7 пути I")
    RY = 370
    F.add(rails(20, 990, RY))
    for x in (40, 520):
        F.add(joint(x, RY))
    # cabinet zoom
    F.add(rect(470, 52, 510, 232, fill="#F2F2F2", stroke="#404040", sw=1.6, rx=6))
    F.add(text(484, 74, "РШ пути I (СТ 11)", size=S, anchor="start", weight="bold"))
    F.add(box(490, 92, 120, 44, "Реле Ж, З", stroke=CR, sw=2.0))
    F.add(xmark(600, 96))
    F.add(text(550, 158, "ошибка: «З»", size=S, color=CR, weight="bold"))
    F.add(box(650, 92, 130, 44, "КПТШ-5/7"))
    F.add(line(610, 114, 650, 114, sw=1.6, a_end=True))
    F.add(poly([(780, 114), (810, 114), (810, 190), (830, 190)], sw=1.6, a_end=True))
    F.add(poly([(810, 114), (810, 98), (830, 98)], sw=1.6, a_end=True))
    F.add(box(830, 76, 135, 44, "Реле Т → К1", fill="#FFFFFF"))
    F.add(box(830, 168, 135, 44, "Д1 → радио К2", fill=F2, stroke=P2, color=P2))
    F.add(antenna(940, 168, P2))
    F.add(poly([(897, 120), (897, 148), (630, 148), (630, 300), (530, RY)], sw=1.4))
    F.add(text(800, 256, "один источник → один и тот же код", size=S, color=CR, weight="bold"))
    # train ahead occupies the next section
    s, _, _ = train(700, RY, cars=1)
    F.add(s)
    F.add(text(780, 418, "БУ k+1 занят", size=S, weight="bold"))
    # our train
    s, ax, rt = train(60, RY)
    F.add(s)
    F.add(antenna(ax, rt, P2))
    F.add(line(940, 134, ax, rt - 36, color=P2, sw=1.8, dash="8,5", a_end=True))
    F.add(badge(110, 196, "З", "К1"))
    F.add(badge(230, 196, "З", "К2"))
    F.add(text(282, 216, "=", size=20, anchor="start", weight="bold"))
    F.add(text(304, 216, "совпали, но неверно", size=S, anchor="start", color=CR, weight="bold"))
    F.add(text(120, 418, "Путь I →", size=S, color="#595959", weight="bold"))
    # server
    F.add(box(30, 56, 400, 64, "Сервер: ЭЦ/ДЦ и Д2 → БУ k+1 занят,\nожидается КЖ, а пришло З → тревога ДСП", fill=FG, stroke=OK, sw=1.8))
    footer(F, "сравнение на поезде не видит ошибку выбора кода — К1 и К2 одинаково неверны",
           "сервер сверяет код с занятостью ЭЦ/ДЦ и Д2 поезда впереди → тревога ДСП")
    save(F, "Fig_case1_common_source")


# ---------------------------------------------------------------- case 2: lost shunt
def c2():
    F = Fig(W, H)
    title(F, "Случай 2. Потеря шунта: БУ k+1 «свободен», хотя там поезд")
    RY = 370
    F.add(rails(20, 990, RY))
    F.add(rect(560, RY - 4, 400, 20, fill=CR, stroke="none", opacity=0.22))
    for x in (40, 530, 975):
        F.add(joint(x, RY))
    F.add(text(762, 418, "шунт потерян (ржавчина, лёгкий поезд)", size=S, color=CR, weight="bold"))
    F.add(signal_light(540, 296, s=1.4))
    F.add(cabinet(560, 150))
    F.add(antenna(626, 150, P2))
    F.add(text(650, 186, "КПТШ-5/7: БУ k+1 «свободен» → З", size=S, anchor="start", color=CR, weight="bold"))
    F.add(poly([(575, 212), (575, 250), (548, 250), (548, RY)], color="#404040", sw=1.5))
    # train A ahead
    s, axA, rtA = train(640, RY)
    F.add(s)
    F.add(antenna(axA + 60, rtA, OK))
    F.add(text(800, 300, "поезд A", size=S, weight="bold"))
    # our train B
    s, ax, rt = train(70, RY)
    F.add(s)
    F.add(antenna(ax, rt, P2))
    F.add(line(626, 116, ax, rt - 36, color=P2, sw=1.8, dash="8,5", a_end=True))
    F.add(badge(110, 196, "З", "К1"))
    F.add(badge(230, 196, "З", "К2"))
    F.add(text(290, 216, "оба «свободно»", size=S, anchor="start", color=CR, weight="bold"))
    F.add(text(120, 418, "поезд B →", size=S, weight="bold"))
    # uplink of train A and server
    F.add(tower(930, 50, h=64, label=None))
    F.add(line(axA + 60, rtA - 36, 922, 118, color=OK, sw=1.8, a_end=True))
    F.add(text(850, 236, "Д2 + одометр:\nпоезд A в БУ k+1", size=S, anchor="middle", color=OK, weight="bold"))
    F.add(box(380, 46, 470, 64, "Сервер: РЦ свободна, а Д2 поезда A в БУ k+1\n→ тревога ДСП, ограничение по команде ДСП", fill=FG, stroke=OK, sw=1.8))
    F.add(line(915, 78, 850, 78, color=OK, sw=1.8, a_end=True))
    footer(F, "РЦ не видит поезд A → К1 и К2 оба дают З поезду B",
           "Д2 + одометр поезда A через БС → сервер сравнивает с РЦ → тревога ДСП")
    save(F, "Fig_case2_lost_shunt")


# ---------------------------------------------------------------- case 3: radio range shorter than the section
def c3():
    F = Fig(W, H)
    title(F, "Случай 3. Зона радио К2 меньше длины блок-участка")
    RY = 340
    F.add(rails(20, 990, RY))
    for x in (40, 930):
        F.add(joint(x, RY))
    F.add(f'<path d="M560,{RY - 4} A215,140 0 0 1 990,{RY - 4} Z" fill="{P2}" fill-opacity="0.12" stroke="{P2}" stroke-width="1.4" stroke-dasharray="6,5"/>')
    F.add(text(775, 222, "зона К2", size=S, color=P2, weight="bold"))
    F.add(signal_light(942, 266, s=1.4))
    F.add(cabinet(880, 150))
    F.add(antenna(946, 150, P2))
    F.add(text(840, 170, "КПТШ-5/7\n+ Д1", size=S, anchor="end", weight="bold"))
    # dimension line for the block section
    F.add(line(40, 392, 930, 392, sw=1.2, a_start=True, a_end=True))
    F.add(text(485, 414, "блок-участок k", size=S, color="#595959"))
    # train outside range
    s, ax, rt = train(70, RY)
    F.add(s)
    F.add(antenna(ax, rt, P2))
    F.add(xmark(ax, rt - 50))
    F.add(badge(110, 210, "Ж", "К1"))
    F.add(badge(230, 210, "—", "К2"))
    F.add(text(285, 230, "только К1", size=S, anchor="start", weight="bold"))
    # same train later, inside range (ghost)
    s, ax2, rt2 = train(560, RY, ghost=True)
    F.add(s)
    F.add(line(946, 116, ax2, rt2 - 4, color=P2, sw=1.8, dash="8,5", a_end=True))
    F.add(badge(600, 92, "Ж", "К1"))
    F.add(badge(720, 92, "Ж", "К2"))
    F.add(text(774, 112, "сравнение", size=S, anchor="start", color=OK, weight="bold"))
    footer(F, "в начале БУ К2 нет — двойная проверка работает только у шкафа",
           "нет К2 = только К1, без торможения, запись в журнал; ретранслятор в середине БУ — опция")
    save(F, "Fig_case3_radio_range")


# ---------------------------------------------------------------- case 4: double track (solved)
def c4():
    F = Fig(W, H)
    title(F, "Случай 4. Двухпутка: у каждого пути свой КПТШ-5/7 и № пути в сообщении")
    R1, R2 = 270, 380
    F.add(rails(20, 990, R1))
    F.add(rails(20, 990, R2, c="#7F7F7F", sleeper="#CDBBA8"))
    F.add(text(30, 312, "Путь I →", size=S, anchor="start", color="#595959", weight="bold"))
    F.add(text(30, 422, "← Путь II", size=S, anchor="start", color=GR, weight="bold"))
    F.add(cabinet(840, 70))
    F.add(antenna(906, 70, P2))
    F.add(text(830, 100, "КПТШ-5/7 пути I", size=S, anchor="end", weight="bold"))
    F.add(poly([(860, 132), (860, R1)], color="#404040", sw=1.5))
    F.add(cabinet(720, 412, grey="#E4E4E4"))
    F.add(antenna(786, 412, GR))
    F.add(text(812, 448, "КПТШ-5/7 пути II", size=S, anchor="start", color=GR, weight="bold"))
    s, ax, rt = train(80, R1)
    F.add(s)
    F.add(antenna(ax, rt, P2))
    F.add(line(906, 36, ax + 4, rt - 36, color=P2, sw=2.0, dash="8,5", a_end=True))
    F.add(line(786, 378, ax + 10, rt - 30, color=GR, sw=1.6, dash="6,5", a_end=True))
    F.add(xmark(560, 287))
    F.add(box(390, 38, 300, 42, "путь I, СТ 12, Ж  →  принять", fill=FG, stroke=OK, color="#385723", bold=True))
    F.add(tick(672, 59))
    F.add(box(500, 160, 300, 44, "путь II, СТ 11, З  →  отбросить", fill="#F2F2F2", stroke=GR, color=GR, bold=True))
    F.add(box(30, 56, 300, 64, "Поезд знает свой путь и СТ впереди:\nмаршрут ДЦ + база линии + одометр", stroke=P1, color=P1))
    footer(F, None, "поезд принимает только № своего пути и № СТ впереди; чужой путь отбрасывается",
           solved=True)
    save(F, "Fig_case4_double_track")


# ---------------------------------------------------------------- case 5: section boundary timing
def c5():
    F = Fig(W, H)
    title(F, "Случай 5. Граница БУ: К1 и К2 меняются не в один момент")
    RY = 200
    F.add(rails(20, 990, RY))
    for x in (40, 480, 960):
        F.add(joint(x, RY))
    for cx, n in ((420, "СТ 11"), (880, "СТ 12")):
        F.add(cabinet(cx, 70, w=70, h=54))
        F.add(antenna(cx + 60, 70, P2))
        F.add(text(cx - 8, 100, n, size=S, anchor="end", weight="bold"))
    s, ax, rt = train(200, RY, cars=2)
    F.add(s)
    F.add(text(490, 246, "изостык", size=S, anchor="start", color="#595959"))
    # timing chart
    X0, X1, T1, T2 = 150, 940, 470, 610
    F.add(text(40, 300, "К1", size=S, anchor="start", weight="bold"))
    F.add(text(40, 370, "К2", size=S, anchor="start", color=P2, weight="bold"))
    F.add(rect(T1, 272, T2 - T1, 120, fill=CY, stroke="none", opacity=0.30))
    for y, tt, c in ((296, T1, DARK), (366, T2, P2)):
        F.add(rect(X0, y - 14, tt - X0, 24, fill=CY, stroke=c, sw=1.4))
        F.add(text((X0 + tt) / 2, y + 4, "Ж", size=S, weight="bold"))
        F.add(rect(tt, y - 14, X1 - tt, 24, fill=CG, stroke=c, sw=1.4))
        F.add(text((tt + X1) / 2, y + 4, "З", size=S, color="#FFFFFF", weight="bold"))
    F.add(line(X0, 420, X1, 420, sw=1.2, a_end=True))
    F.add(text(X1, 440, "t", size=S, anchor="end", style="italic"))
    F.add(text((T1 + T2) / 2, 440, "≤ 1–2 цикла: К1 ≠ К2 — не тревога", size=S, color="#7F6000", weight="bold"))
    footer(F, "К1 меняется на изостыке, К2 — при переходе на сообщение СТ 12 → ложное расхождение",
           "после изостыка (ДШ + одометр) ждать 1–2 цикла; всё это время берётся более строгий код")
    save(F, "Fig_case5_boundary")


# ---------------------------------------------------------------- case 6: jamming and interference
def c6():
    F = Fig(W, H)
    title(F, "Случай 6. Глушение радио и помехи: К2 пропадает")
    RY = 340
    F.add(rails(20, 990, RY))
    for x in (40, 930):
        F.add(joint(x, RY))
    F.add(cabinet(860, 150))
    F.add(antenna(926, 150, P2))
    F.add(text(852, 180, "КПТШ-5/7\n+ Д1", size=S, anchor="end", weight="bold"))
    s, ax, rt = train(120, RY)
    F.add(s)
    F.add(antenna(ax, rt, P2))
    F.add(line(926, 116, 700, 150, color=P2, sw=1.8, dash="8,5"))
    F.add(line(560, 172, ax, rt - 36, color=P2, sw=1.8, dash="8,5", a_end=True, ))
    F.add('<polygon points="622,128 640,128 629,150 646,150 616,186 625,160 610,160" fill="#C00000"/>')
    F.add(xmark(600, 175))
    # jammer van
    F.add(rect(560, 60, 110, 40, fill="#D9D9D9", stroke=DARK, sw=1.4, rx=6))
    F.add(rect(640, 66, 24, 16, fill="#C5DAEF", stroke=DARK, sw=1))
    for wx in (584, 646):
        F.add(f'<circle cx="{wx}" cy="100" r="7" fill="#595959" stroke="{DARK}"/>')
    F.add(line(580, 60, 580, 38, sw=1.6))
    F.add(text(690, 86, "глушилка / помехи", size=S, anchor="start", color=CR, weight="bold"))
    F.add(badge(160, 212, "Ж", "К1"))
    F.add(badge(280, 212, "—", "К2"))
    F.add(text(135, 266, "2 цикла без К2 → только К1", size=S, anchor="start", weight="bold"))
    F.add(box(30, 56, 360, 44, "ДСП: на участке нет К2 (диагностика)", fill=FG, stroke=OK, sw=1.6))
    footer(F, "радио можно заглушить; К2 теряется на время помехи",
           "потеря К2 — только в диагностику, не торможение; подмена исключена EN 50159 (MAC, №, время)")
    save(F, "Fig_case6_jamming")


# ---------------------------------------------------------------- case 7: keys and time without GNSS
def c7():
    F = Fig(W, H)
    title(F, "Случай 7. Ключи MAC и время без GNSS")
    F.add(box(30, 60, 220, 64, "Центр ключей\n(сервер)", fill=FG, stroke=OK, sw=1.8, bold=True))
    F.add(box(330, 50, 200, 44, "КД-П в шкафу", fill=F1, stroke=P1, color=P1))
    F.add(box(330, 110, 200, 44, "Блок на локомотиве", fill=F2, stroke=P2, color=P2))
    F.add(line(250, 84, 330, 72, color=OK, sw=1.8, a_end=True))
    F.add(line(250, 100, 330, 132, color=OK, sw=1.8, a_end=True))
    F.add(text(545, 78, "ключ при ТО шкафа", size=S, anchor="start", color=OK))
    F.add(text(545, 138, "ключ в депо", size=S, anchor="start", color=OK))
    # code pulses = common clock
    RY = 380
    F.add(rails(20, 990, RY))
    F.add(cabinet(870, 250))
    F.add(text(862, 280, "Д1", size=S, anchor="end", weight="bold", color=P1))
    s, ax, rt = train(80, RY)
    F.add(s)
    F.add(antenna(ax, rt, P2))
    F.add(text(ax + 14, rt - 18, "Д2", size=S, anchor="start", weight="bold", color=P2))
    Y0, Y1 = 230, 196
    pts = []
    x = 380
    for k in range(5):
        pts += [(x, Y0), (x, Y1), (x + 46, Y1), (x + 46, Y0), (x + 78, Y0)]
        x += 78
    F.add(poly(pts, color=DARK, sw=2.0))
    for k in range(5):
        F.add(line(380 + k * 78, 180, 380 + k * 78, 244, color=CR, sw=1.2, dash="4,3"))
    F.add(text(575, 172, "импульсы кода КПТШ — общие часы", size=S, weight="bold"))
    F.add(text(575, 268, "Д1 и Д2 видят один и тот же фронт", size=S, color=CR))
    footer(F, "без GNSS нет общего времени; ключи надо хранить и менять", "ключи — из центра ключей; время — № цикла и фронт импульса КПТШ, возраст сообщения ≤ 1 цикл; GNSS не нужен")
    save(F, "Fig_case7_keys_time")


# ---------------------------------------------------------------- case 8: mixed fleet and certification
def c8():
    F = Fig(W, H)
    title(F, "Случай 8. Смешанный парк и сертификация")
    RY = 320
    F.add(rails(20, 990, RY))
    for x in (40, 500, 960):
        F.add(joint(x, RY))
    s, ax, rt = train(560, RY)
    F.add(s)
    F.add(antenna(ax, rt, P2))
    F.add(loco_old(110, RY))
    F.add(badge(150, 180, "Ж", "К1"))
    F.add(text(205, 200, "как сегодня", size=S, anchor="start", weight="bold"))
    F.add(badge(620, 180, "Ж", "К1"))
    F.add(badge(740, 180, "Ж", "К2"))
    F.add(text(794, 200, "сравнение", size=S, anchor="start", color=OK, weight="bold"))
    F.add(text(205, 372, "без блока", size=S, color="#595959", weight="bold"))
    F.add(text(715, 372, "с блоком сравнения", size=S, color="#595959", weight="bold"))
    F.add(box(250, 56, 500, 64, "Блок сравнения SIL 4:\nEN 50126 / 50128 / 50129, канал К2 — EN 50159", stroke=OK, sw=1.8))
    footer(F, "не все локомотивы получат блок сразу; блок требует сертификации",
           "К2 — дополнение: без блока поезд работает как сегодня; блоки ставятся поэтапно")
    save(F, "Fig_case8_fleet")


if __name__ == "__main__":
    for f in (c1, c2, c3, c4, c5, c6, c7, c8):
        f()
    print("done")
