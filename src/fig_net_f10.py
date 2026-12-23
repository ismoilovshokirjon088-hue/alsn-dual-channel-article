"""MDPI Network article, Fig. 10: dispatcher views of the demonstrator, vector.
Rows copied from the demonstrator screens captured on 2026-12-23 (index.html commit 61474a0, paused run):
(a) Gulistan station dispatcher workstation, train list; (b) line-wide train table (first 11 rows).
Python + SVG, no MATLAB. Usage: python3 fig_net_f10.py -> ../network-article/figures/Fig10_dispatcher_en.*"""
from svglib import Fig, text, rect, line, export, DARK
from fig_cases import S

OUT = "../network-article/figures/"
DOT = {"G": "#00A651", "Y": "#FFC000", "RY": None, "-": None}
CAT = {"Suburban": "#7BD67B", "Freight": "#C49A6C", "Passenger": "#E7E9EE", "High-speed": "#5BC8F0"}


def code_cell(F, x, y, c):
    if c == "-":
        F.add(text(x, y, "no code", size=S, anchor="start", color="#C00000", weight="bold"))
        return
    if c == "RY":
        F.add(f'<path d="M{x + 6},{y - 12} A6,6 0 0 0 {x + 6},{y} Z" fill="#E02020"/>'
              f'<path d="M{x + 6},{y - 12} A6,6 0 0 1 {x + 6},{y} Z" fill="#FFC000"/>')
    else:
        F.add(f'<circle cx="{x + 6}" cy="{y - 6}" r="6" fill="{DOT[c]}"/>')
    F.add(text(x + 18, y, c, size=S, anchor="start"))


def table(F, x0, y0, cols, rows, hi=None, codes=()):
    rh = 27
    xs = [x0]
    for _, w in cols:
        xs.append(xs[-1] + w)
    F.add(rect(x0, y0, xs[-1] - x0, rh, fill="#E7E9EE", stroke="none"))
    for (h, _), x in zip(cols, xs):
        F.add(text(x + 6, y0 + 19, h, size=S, anchor="start", weight="bold", color="#404040"))
    for i, r in enumerate(rows):
        y = y0 + rh * (i + 1)
        if i == hi:
            F.add(rect(x0, y, xs[-1] - x0, rh, fill="#FDE9E9", stroke="none"))
        F.add(line(x0, y, xs[-1], y, color="#D9D9D9", sw=0.8))
        for j, (v, x) in enumerate(zip(r, xs)):
            if j in codes:
                code_cell(F, x + 6, y + 19, v)
            elif j == 1 and v in CAT:
                F.add(rect(x + 6, y + 8, 11, 11, fill=CAT[v], stroke="#7F7F7F", sw=0.6, rx=1.5))
                F.add(text(x + 23, y + 19, v, size=S, anchor="start"))
            else:
                F.add(text(x + 6, y + 19, v, size=S, anchor="start", weight="bold" if j == 0 else "normal"))
    yb = y0 + rh * (len(rows) + 1)
    F.add(rect(x0, y0, xs[-1] - x0, yb - y0, fill="none", stroke="#A6A6A6", sw=1))
    return yb


def fig10():
    F = Fig(1000, 572)
    F.add(text(20, 28, "(a) Gulistan station dispatcher workstation: trains in the station area", size=S,
               anchor="start", weight="bold"))
    cols = [("No.", 90), ("Category", 130), ("Track", 60), ("Movement", 210), ("Distance", 90), ("km/h", 60),
            ("Rail code", 110), ("Radio code", 110), ("Arrives", 100)]
    rows = [("UZT 008", "Suburban", "II", "standing on track 4", "0.1 km", "0", "G", "G", "—"),
            ("UZT 013", "High-speed", "I", "stopped on the stretch", "1.4 km", "0", "RY", "RY", "—"),
            ("UZT 011", "Freight", "I", "passed", "2.1 km", "90", "-", "G", "—"),
            ("UZT 012", "Freight", "II", "passing through", "6.6 km", "90", "G", "G", "in 5 min")]
    yb = table(F, 20, 40, cols, rows, hi=2, codes=(6, 7))
    y2 = yb + 42
    F.add(text(20, y2, "(b) Line-wide train table (first 11 trains)", size=S, anchor="start", weight="bold"))
    cols = [("No.", 90), ("Category", 130), ("Track", 60), ("Km", 70), ("Between stations", 250), ("km/h", 60),
            ("Rail code", 110), ("Radio code", 110), ("BS", 80)]
    rows = [("UZT 009", "Suburban", "I", "18.1", "at Urtaaul station", "42", "G", "G", "BS5"),
            ("UZT 001", "Freight", "I", "22.3", "at Uzbekistan station", "16", "G", "G", "BS6"),
            ("UZT 005", "Freight", "I", "53.8", "at Almazar station", "90", "G", "G", "BS12"),
            ("UZT 007", "Passenger", "I", "63.2", "at Chinaz station", "66", "G", "G", "BS14"),
            ("UZT 015", "Suburban", "I", "74.8", "Mekhnat – Ref depot", "120", "G", "G", "BS16"),
            ("UZT 011", "Freight", "I", "119.6", "Ulgurji – Gulistan", "90", "-", "G", "BS23"),
            ("UZT 013", "High-speed", "I", "123.1", "Gulistan – Bayaut", "0", "RY", "RY", "BS23"),
            ("UZT 017", "Freight", "I", "186.1", "Dashtabad – Passing loop 6", "90", "G", "G", "BS35"),
            ("UZT 020", "Freight", "II", "15.1", "Erkin – Zangiata", "90", "G", "G", "BS4"),
            ("UZT 018", "Suburban", "II", "23.0", "at Uzbekistan station", "45", "G", "G", "BS6"),
            ("UZT 016", "Freight", "II", "62.9", "Boboyorov – Chinaz", "61", "Y", "Y", "BS14")]
    table(F, 20, y2 + 12, cols, rows, hi=5, codes=(6, 7))
    export(F, "Fig10_dispatcher_en", outdir=OUT)


if __name__ == "__main__":
    fig10()
    print("done")
