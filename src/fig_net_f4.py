"""MDPI Network article, Fig. 4: what the cab shows for each combination of K1 and K2 (comparator rule:
the more restrictive valid code; radio code when the rail code is lost; white when neither is present).
Vector, redrawn from the demonstrator's driver screen (index.html commit 61474a0) in the article's terms.
Python + SVG, no MATLAB. Usage: python3 fig_net_f4.py -> ../network-article/figures/Fig4_cab_states_en.*"""
from svglib import Fig, text, rect, line, export, DARK
from fig_cases import P2, CR, S

OUT = "../network-article/figures/"
LAMP = {"G": "#00A651", "Y": "#FFC000", "R": "#E02020", "W": "#F2F2F2"}
TXT = {"G": "#FFFFFF", "Y": DARK, "RY": DARK, "W": DARK, "-": "#7F7F7F"}


def lamp(F, cx, cy, code, on):
    r = 13
    if not on:
        F.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#E7E9EE" stroke="#A6A6A6" stroke-width="1.2"/>')
    elif code == "RY":
        F.add(f'<path d="M{cx},{cy - r} A{r},{r} 0 0 0 {cx},{cy + r} Z" fill="{LAMP["R"]}"/>'
              f'<path d="M{cx},{cy - r} A{r},{r} 0 0 1 {cx},{cy + r} Z" fill="{LAMP["Y"]}"/>'
              f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{DARK}" stroke-width="1.4"/>')
    else:
        F.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{LAMP[code]}" stroke="{DARK}" stroke-width="1.4"/>')
    F.add(text(cx + 24, cy + 5.5, code, size=S, anchor="start", weight="bold" if on else "normal",
               color=DARK if on else "#7F7F7F"))


def badge(F, x, y, code, stroke=DARK):
    if code == "-":
        F.add(rect(x, y, 62, 26, fill="#F2F2F2", stroke="#7F7F7F", sw=1.4, rx=3))
        F.add(text(x + 31, y + 18, "no code", size=S, color="#7F7F7F", weight="bold"))
        return
    fill = {"G": LAMP["G"], "Y": LAMP["Y"], "W": LAMP["W"]}[code]
    F.add(rect(x, y, 62, 26, fill=fill, stroke=stroke, sw=1.4 if stroke == DARK else 2.4, rx=3))
    F.add(text(x + 31, y + 18, code, size=S, color=TXT[code], weight="bold"))


def panel(F, x0, y0, title, k1, k2, shown, note, note_col):
    W, H = 470, 232
    F.add(rect(x0, y0, W, H, fill="#FFFFFF", stroke="#7F7F7F", sw=1.4, rx=6))
    F.add(text(x0 + 14, y0 + 26, title, size=S, anchor="start", weight="bold"))
    # lamp column
    F.add(rect(x0 + 16, y0 + 40, 74, 176, fill="#F7F8FA", stroke="#BFBFBF", sw=1, rx=5))
    for i, c in enumerate(("G", "Y", "RY", "R", "W")):
        lamp(F, x0 + 36, y0 + 62 + i * 33, c, c == shown)
    # codes
    xl, xb = x0 + 116, x0 + 300
    F.add(text(xl, y0 + 70, "rail code K1", size=S, anchor="start"))
    badge(F, xb, y0 + 52, k1)
    F.add(text(xl, y0 + 112, "radio code K2", size=S, anchor="start", color=P2))
    badge(F, xb, y0 + 94, k2, stroke=P2)
    F.add(line(xl, y0 + 132, x0 + W - 16, y0 + 132, color="#BFBFBF", sw=1))
    F.add(text(xl, y0 + 158, "cab shows", size=S, anchor="start", weight="bold"))
    badge(F, xb, y0 + 140, shown)
    F.add(text(xl, y0 + 196, note, size=S, anchor="start", color=note_col))


def fig4():
    F = Fig(1000, 520)
    panel(F, 20, 14, "(a) Both codes agree", "Y", "Y", "Y", "match", "#385723")
    panel(F, 510, 14, "(b) Codes differ", "G", "Y", "Y", "stricter code shown, dispatcher alerted", CR)
    panel(F, 20, 262, "(c) Rail code lost", "-", "G", "G", "radio code used (authentic, fresh)", P2)
    panel(F, 510, 262, "(d) Neither code present", "-", "-", "W", "white aspect, no code", DARK)
    export(F, "Fig4_cab_states_en", outdir=OUT)


if __name__ == "__main__":
    fig4()
    print("done")
