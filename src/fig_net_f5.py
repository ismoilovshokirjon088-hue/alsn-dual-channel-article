"""MDPI Network article, Fig. 5: message sequence of the dual-channel scheme (one code cycle), vector.
Python + SVG, no MATLAB. Usage: python3 fig_net_f5.py -> ../network-article/figures/Fig5_message_sequence_en.*"""
import re
from svglib import Fig, text as _text, rect, line, poly, export, DARK, _tw, esc, FMIN
from fig_cases import P1, P2, OK, F1, F2, S

OUT = "../network-article/figures/"
FG = "#E2F0D9"
VARS = {"T", "τ", "I", "U", "k"}


def text(x, y, s, size=S, anchor="middle", weight="normal", color=DARK):
    """Like svglib.text, but X_Y gives an italic variable with an upright subscript (each run its own <text>)."""
    if "_" not in s or "\n" in s:
        return _text(x, y, s, size=size, anchor=anchor, weight=weight, color=color)
    bold, sub = weight == "bold", FMIN
    runs = []
    for part in re.split(r"([Tτ IUk]_[A-Za-z0-9]+)".replace(" ", ""), s):
        if not part:
            continue
        m = re.fullmatch(r"([TτIUk])_([A-Za-z0-9]+)", part)
        if m:
            runs += [(m.group(1), size, True, 0.0), (m.group(2), sub, False, size * 0.30)]
        else:
            runs.append((part, size, False, 0.0))
    widths = [_tw(t, sz, bold, it) * 1.015 + (sz * 0.12 if t.endswith(' ') else 0) for t, sz, it, _ in runs]
    total = sum(widths)
    cx = x - (total / 2 if anchor == "middle" else total if anchor == "end" else 0)
    out = []
    for (t, sz, it, dy), w in zip(runs, widths):
        tt = esc(t).replace(" ", "\u00a0")
        out.append(f'<text x="{cx:.1f}" y="{y + dy:.1f}" font-size="{sz:.1f}" font-weight="{weight}" '
                   f'font-style="{"italic" if it else "normal"}" fill="{color}">{tt}</text>')
        cx += w
    return "\n".join(out)
LX = {"tx": 175, "srv": 415, "bs": 590, "tr": 750, "dsp": 900}
HEAD = {"tx": ("KPTSh-5/7", "+ sensor D1"), "srv": ("Area server", ""), "bs": ("Base station", ""),
        "tr": ("Train", "D2 + comparator"), "dsp": ("Dispatcher", "workstation")}


def msg(F, a, b, y, label, color=DARK, dash=None, below=None, sw=2.2):
    xa, xb = LX[a], LX[b]
    F.add(line(xa, y, xb, y, color=color, sw=sw, dash=dash, a_end=True))
    mid = (xa + xb) / 2
    F.add(text(mid, y - 8, label, size=S, color=color, weight="bold"))
    if below:
        F.add(text(mid, y + 20, below, size=S, color="#595959"))


def act(F, who, y0, y1, fill, stroke):
    x = LX[who]
    F.add(rect(x - 7, y0, 14, y1 - y0, fill=fill, stroke=stroke, sw=1.2))


def note(F, x, y, lines, fill, stroke, w, anchor="start"):
    h = 10 + 19 * len(lines)
    x0 = x if anchor == "start" else x - w
    F.add(rect(x0, y, w, h, fill=fill, stroke=stroke, sw=1.1, rx=4))
    for i, t in enumerate(lines):
        F.add(text(x0 + 8, y + 22 + 19 * i, t, size=S, anchor="start"))


def fig5():
    F = Fig(1000, 700)
    top, bot = 92, 640
    for k, x in LX.items():
        a, b = HEAD[k]
        F.add(rect(x - 68, 18, 136, 56, fill="#F2F2F2", stroke=DARK, sw=1.4, rx=4))
        F.add(text(x, 42 if b else 52, a, size=S, weight="bold"))
        if b:
            F.add(text(x, 62, b, size=S, color="#404040"))
        F.add(line(x, 74, x, bot, color="#A6A6A6", sw=1.2, dash="5,4"))
    # 1. rail channel K1, continuous
    msg(F, "tx", "tr", 120, "K1: coded current in the rails (every cycle T_c)", sw=2.8)
    # 2. D1 measures and reports over the fibre ring
    act(F, "tx", 136, 196, F1, P1)
    note(F, LX["tx"] - 14, 136, ["D1 measures the", "sent code and I_D1"], F1, P1, 158, anchor="end")
    msg(F, "tx", "srv", 186, "D1 report", color=P1, below="fibre ring A / B")
    F.add(text((LX["tx"] + LX["srv"]) / 2, 228, "block, track, code, I_D1, time", size=S, color="#595959"))
    # 3. server builds K2
    act(F, "srv", 186, 262, "#FFF2CC", "#BF9000")
    note(F, LX["srv"] + 12, 194, ["check age, add", "sequence no., sign"], "#FFF2CC", "#BF9000", 160)
    msg(F, "srv", "bs", 290, "K2 message", color=P2)
    msg(F, "bs", "tr", 320, "radio K2", color=P2, dash="9,6")
    # 4. comparator on the train
    act(F, "tr", 320, 432, F2, P2)
    note(F, LX["tr"] - 14, 352, ["K2 authentic and age ≤ T_c?", "use the stricter of K1, K2;",
                                  "no K1: use K2; neither: no code"], F2, P2, 236, anchor="end")
    # 5. D2 report back
    msg(F, "tr", "bs", 470, "D2 report", color=P2, dash="9,6")
    F.add(text((LX["bs"] + LX["tr"]) / 2, 490, "block, track,", size=S, color="#595959"))
    F.add(text((LX["bs"] + LX["tr"]) / 2, 511, "K1 code, U_D2, time", size=S, color="#595959"))
    F.add(line(LX["bs"], 540, LX["srv"], 540, color=P2, sw=2.2, a_end=True))
    F.add(text((LX["bs"] + LX["srv"]) / 2, 532, "D2 report", size=S, color=P2, weight="bold"))
    # 6. pairing and dispatcher
    act(F, "srv", 540, 600, "#FFF2CC", "#BF9000")
    note(F, LX["srv"] - 14, 556, ["pair D1 and D2 for the block:", "codes equal? k_b = U_D2 / I_D1"],
         "#FFF2CC", "#BF9000", 250, anchor="end")
    msg(F, "srv", "dsp", 596, "block state, alarm on mismatch", color=OK)
    # timing brace for the downlink: D1 report to cab decision
    xb = 34
    F.add(poly([(xb + 10, 186), (xb, 186), (xb, 432), (xb + 10, 432)], color=DARK, sw=1.6))
    F.add(f'<g transform="translate({xb - 8},{(186 + 432) / 2}) rotate(-90)">'
          + text(0, 0, "τ_K2 ≤ T_c", weight="bold") + "</g>")
    # legend
    y = 672
    x = 34
    for c, dash, lab in ((DARK, None, "rails"), (P1, None, "fibre"), (P2, None, "server to base station"),
                         (P2, "9,6", "radio: GSM-R, LTE-R, FRMCS or DMR"), (OK, None, "to dispatcher")):
        F.add(line(x, y - 5, x + 32, y - 5, color=c, sw=2.4, dash=dash))
        F.add(text(x + 40, y, lab, size=S, anchor="start", color="#404040"))
        x += 40 + 7.8 * len(lab) + 34
    export(F, "Fig5_message_sequence_en", outdir=OUT)


if __name__ == "__main__":
    fig5()
    print("done")
