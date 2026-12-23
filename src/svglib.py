"""Small helper library for Visio-style vector figures (pure SVG strings)."""
import math

FONT = "Calibri, Carlito, Arial, sans-serif"
BLUE = "#2E75B6"
DBLUE = "#1F4E79"
LBLUE = "#DEEBF7"
GREEN = "#00A651"
RED = "#C00000"
GREY = "#595959"
LGREY = "#D9D9D9"
DARK = "#262626"


class Fig:
    def __init__(self, w, h, width_mm=184.6):
        self.w, self.h, self.width_mm = w, h, width_mm
        self.parts = []
        self.defs = []

    def add(self, s):
        self.parts.append(s)

    def svg(self):
        hmm = self.width_mm * self.h / self.w
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.width_mm}mm" height="{hmm:.1f}mm" '
            f'viewBox="0 0 {self.w} {self.h}" font-family="{FONT}">\n'
            f'<defs>{"".join(self.defs)}</defs>\n'
            f'<rect x="0" y="0" width="{self.w}" height="{self.h}" fill="#FFFFFF"/>\n'
            + "\n".join(self.parts) + "\n</svg>\n")


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


# MDPI full-page width (mdpi.cls 12/09/2024: \fulllength = 21 cm - 2 x 1.27 cm = 18.46 cm).
# On a 1000-unit-wide canvas, 15.4 units = 2.84 mm = 8.06 pt at final printed size.
FMIN = 15.4


def text(x, y, s, size=16, anchor="middle", weight="normal", color=DARK, style="normal"):
    """Multi-line text: lines separated by \n, y is the first baseline."""
    size = max(size, FMIN)
    lines = s.split("\n")
    out = []
    for i, ln in enumerate(lines):
        out.append(
            f'<text x="{x}" y="{y + i * size * 1.12:.1f}" font-size="{size}" text-anchor="{anchor}" '
            f'font-weight="{weight}" font-style="{style}" fill="{color}">{esc(ln)}</text>')
    return "\n".join(out)


def rect(x, y, w, h, fill="none", stroke=DARK, sw=1.2, rx=0, dash=None, opacity=1):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="{sw}"{d} fill-opacity="{opacity}"/>')


def head(x, y, ang, color, size=9):
    """Arrowhead with tip at (x,y) pointing along angle ang (radians)."""
    a1 = ang + math.pi - 0.38
    a2 = ang + math.pi + 0.38
    p1 = (x + size * math.cos(a1), y + size * math.sin(a1))
    p2 = (x + size * math.cos(a2), y + size * math.sin(a2))
    return (f'<polygon points="{x:.1f},{y:.1f} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" '
            f'fill="{color}" stroke="none"/>')


def line(x1, y1, x2, y2, color=DARK, sw=1.5, dash=None, a_start=False, a_end=False, hs=9):
    ang = math.atan2(y2 - y1, x2 - x1)
    # shorten the visible line under the arrowheads
    sx1, sy1, sx2, sy2 = x1, y1, x2, y2
    if a_start:
        sx1 += (hs * 0.8) * math.cos(ang); sy1 += (hs * 0.8) * math.sin(ang)
    if a_end:
        sx2 -= (hs * 0.8) * math.cos(ang); sy2 -= (hs * 0.8) * math.sin(ang)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out = [f'<line x1="{sx1:.1f}" y1="{sy1:.1f}" x2="{sx2:.1f}" y2="{sy2:.1f}" stroke="{color}" '
           f'stroke-width="{sw}"{d} stroke-linecap="butt"/>']
    if a_end:
        out.append(head(x2, y2, ang, color, hs))
    if a_start:
        out.append(head(x1, y1, ang + math.pi, color, hs))
    return "\n".join(out)


def poly(points, color=DARK, sw=1.5, dash=None, a_start=False, a_end=False, hs=9):
    """Polyline through points with optional arrowheads."""
    out = []
    n = len(points)
    for i in range(n - 1):
        (x1, y1), (x2, y2) = points[i], points[i + 1]
        out.append(line(x1, y1, x2, y2, color, sw, dash,
                        a_start and i == 0, a_end and i == n - 2, hs))
    return "\n".join(out)


# ---------------------------------------------------------------- icons
def monitor(x, y, w=44, h=32, screen=BLUE):
    sw_ = w * 0.06
    return "\n".join([
        rect(x, y, w, h, fill="#404040", stroke="#262626", sw=1, rx=2),
        rect(x + sw_, y + sw_, w - 2 * sw_, h - 2.6 * sw_, fill=screen, stroke="none"),
        f'<polygon points="{x + w * 0.42},{y + h} {x + w * 0.58},{y + h} {x + w * 0.62},{y + h + 7} {x + w * 0.38},{y + h + 7}" fill="#404040"/>',
        rect(x + w * 0.28, y + h + 7, w * 0.44, 3, fill="#404040", stroke="none", rx=1),
    ])


def server_stack(x, y, w=40, n=3, uh=13, gap=3):
    out = []
    for i in range(n):
        yy = y + i * (uh + gap)
        out.append(rect(x, yy, w, uh, fill="#3A3A3A", stroke="#1A1A1A", sw=1, rx=2))
        out.append(rect(x + 4, yy + uh / 2 - 2, w * 0.35, 4, fill="#7F7F7F", stroke="none", rx=1))
        out.append(f'<circle cx="{x + w - 7}" cy="{yy + uh / 2}" r="1.8" fill="#70AD47"/>')
        out.append(f'<circle cx="{x + w - 12}" cy="{yy + uh / 2}" r="1.8" fill="#FFC000"/>')
    return "\n".join(out)


def cylinder(x, y, w=30, h=36, fill="#A6A6A6", stroke="#404040"):
    ry = w * 0.18
    return "\n".join([
        f'<path d="M{x},{y + ry} v{h - 2 * ry} a{w / 2},{ry} 0 0 0 {w},0 v{-(h - 2 * ry)}" fill="{fill}" stroke="{stroke}" stroke-width="1.1"/>',
        f'<ellipse cx="{x + w / 2}" cy="{y + ry}" rx="{w / 2}" ry="{ry}" fill="#D9D9D9" stroke="{stroke}" stroke-width="1.1"/>',
        f'<path d="M{x},{y + h / 2} a{w / 2},{ry} 0 0 0 {w},0" fill="none" stroke="{stroke}" stroke-width="0.9"/>',
    ])


def shield(x, y, s=30, fill=DBLUE):
    w = s * 0.85
    return "\n".join([
        f'<path d="M{x + w / 2},{y} L{x + w},{y + s * 0.18} L{x + w},{y + s * 0.5} Q{x + w},{y + s * 0.85} {x + w / 2},{y + s} Q{x},{y + s * 0.85} {x},{y + s * 0.5} L{x},{y + s * 0.18} Z" fill="{fill}" stroke="#14375A" stroke-width="1"/>',
        rect(x + w * 0.32, y + s * 0.46, w * 0.36, s * 0.28, fill="#FFFFFF", stroke="none", rx=1.5),
        f'<path d="M{x + w * 0.38},{y + s * 0.46} v-{s * 0.08} a{w * 0.12},{w * 0.12} 0 0 1 {w * 0.24},0 v{s * 0.08}" fill="none" stroke="#FFFFFF" stroke-width="2"/>',
    ])


def waves(cx, cy, r0=7, n=3, step=6, color=BLUE, sw=1.6, both=True, span=50):
    out = []
    for k in range(n):
        r = r0 + k * step
        for side in ([-1, 1] if both else [1]):
            a1 = math.radians(-span) if side == 1 else math.radians(180 + span)
            a2 = math.radians(span) if side == 1 else math.radians(180 - span)
            x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
            x2, y2 = cx + r * math.cos(a2), cy + r * math.sin(a2)
            sweep = 1 if side == 1 else 0
            out.append(f'<path d="M{x1:.1f},{y1:.1f} A{r},{r} 0 0 {sweep} {x2:.1f},{y2:.1f}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round"/>')
    return "\n".join(out)


def tower(cx, top, h=52, label="BS", lab_size=15, lab_side="below"):
    """Lattice mast with radio waves. top = y of antenna tip."""
    base = top + h
    ty = top + 8
    out = [
        waves(cx, ty, r0=7, n=3, step=6),
        f'<polygon points="{cx},{ty} {cx - 11},{base} {cx + 11},{base}" fill="none" stroke="{DBLUE}" stroke-width="1.6"/>',
        f'<line x1="{cx - 6}" y1="{ty + (base - ty) * 0.5}" x2="{cx + 6}" y2="{ty + (base - ty) * 0.5}" stroke="{DBLUE}" stroke-width="1.1"/>',
        f'<line x1="{cx - 8.5}" y1="{ty + (base - ty) * 0.75}" x2="{cx + 8.5}" y2="{ty + (base - ty) * 0.75}" stroke="{DBLUE}" stroke-width="1.1"/>',
        f'<line x1="{cx - 6}" y1="{ty + (base - ty) * 0.5}" x2="{cx + 8.5}" y2="{ty + (base - ty) * 0.75}" stroke="{DBLUE}" stroke-width="0.9"/>',
        f'<line x1="{cx + 6}" y1="{ty + (base - ty) * 0.5}" x2="{cx - 8.5}" y2="{ty + (base - ty) * 0.75}" stroke="{DBLUE}" stroke-width="0.9"/>',
        f'<circle cx="{cx}" cy="{ty}" r="3.2" fill="{DBLUE}"/>',
    ]
    if label:
        if lab_side == "below":
            out.append(text(cx, base + lab_size, label, lab_size, weight="bold"))
        elif lab_side == "right":
            out.append(text(cx + 16, base - 2, label, lab_size, anchor="start", weight="bold"))
        else:
            out.append(text(cx - 16, base - 2, label, lab_size, anchor="end", weight="bold"))
    return "\n".join(out)


def phone(x, y, s=1.0):
    w, h = 16 * s, 34 * s
    out = [rect(x, y, w, h, fill="#404040", stroke="#1A1A1A", sw=1, rx=3 * s),
           rect(x + 2.5 * s, y + 4 * s, w - 5 * s, 9 * s, fill="#9DC3E6", stroke="none")]
    for r in range(4):
        for c in range(3):
            out.append(rect(x + (3 + c * 4) * s, y + (16 + r * 4) * s, 2.5 * s, 2.5 * s, fill="#D9D9D9", stroke="none"))
    out.append(f'<line x1="{x + w * 0.8}" y1="{y}" x2="{x + w * 0.8}" y2="{y - 7 * s}" stroke="#1A1A1A" stroke-width="{2 * s}"/>')
    return "\n".join(out)


def person(cx, y, s=1.0, color="#404040", hat=False):
    out = [f'<circle cx="{cx}" cy="{y + 8 * s}" r="{7 * s}" fill="{color}"/>',
           f'<path d="M{cx - 14 * s},{y + 34 * s} Q{cx - 14 * s},{y + 17 * s} {cx},{y + 17 * s} Q{cx + 14 * s},{y + 17 * s} {cx + 14 * s},{y + 34 * s} Z" fill="{color}"/>']
    if hat:
        out.append(f'<path d="M{cx - 9 * s},{y + 6 * s} A{9 * s},{8 * s} 0 0 1 {cx + 9 * s},{y + 6 * s} Z" fill="#FFC000" stroke="#7F6000" stroke-width="0.8"/>')
        out.append(rect(cx - 11 * s, y + 5 * s, 22 * s, 2.5 * s, fill="#FFC000", stroke="#7F6000", sw=0.8))
    return "\n".join(out)


def handheld(x, y, s=1.0):
    return "\n".join([
        rect(x, y, 9 * s, 18 * s, fill="#404040", stroke="#1A1A1A", sw=0.8, rx=1.5),
        rect(x + 1.5 * s, y + 3 * s, 6 * s, 4 * s, fill="#9DC3E6", stroke="none"),
        f'<line x1="{x + 2 * s}" y1="{y}" x2="{x + 2 * s}" y2="{y - 8 * s}" stroke="#1A1A1A" stroke-width="{1.8 * s}"/>'])


def bullet_cam(x, y, s=1.0, flip=False):
    """Bullet camera, body length ~30*s, looking left (or right if flip)."""
    g = [rect(0, 0, 26, 11, fill="#F2F2F2", stroke="#404040", sw=1, rx=2.5),
         rect(-3, -1.5, 5, 14, fill="#404040", stroke="none", rx=1.5),
         f'<circle cx="-1" cy="5.5" r="3" fill="#1F3864"/>',
         f'<line x1="18" y1="11" x2="22" y2="20" stroke="#404040" stroke-width="2.4"/>',
         rect(17, 19, 11, 3, fill="#404040", stroke="none", rx=1)]
    tr = f"translate({x},{y}) scale({-s if flip else s},{s})"
    return f'<g transform="{tr}">' + "".join(g) + "</g>"


def dome_cam(cx, y, s=1.0):
    return "\n".join([
        rect(cx - 13 * s, y, 26 * s, 4 * s, fill="#7F7F7F", stroke="#404040", sw=0.8, rx=1),
        f'<path d="M{cx - 11 * s},{y + 4 * s} A{11 * s},{11 * s} 0 0 0 {cx + 11 * s},{y + 4 * s} Z" fill="#262626" stroke="#000" stroke-width="0.8"/>',
        f'<circle cx="{cx}" cy="{y + 9 * s}" r="{3.2 * s}" fill="#5B9BD5"/>'])


def router(x, y, s=1.0, wifi=True):
    """Small router/TAT box with two antennas. (x,y) top-left of body."""
    w, h = 30 * s, 10 * s
    out = [f'<line x1="{x + 6 * s}" y1="{y}" x2="{x + 4 * s}" y2="{y - 13 * s}" stroke="#262626" stroke-width="{2 * s}" stroke-linecap="round"/>',
           f'<line x1="{x + w - 6 * s}" y1="{y}" x2="{x + w - 4 * s}" y2="{y - 13 * s}" stroke="#262626" stroke-width="{2 * s}" stroke-linecap="round"/>',
           rect(x, y, w, h, fill="#262626", stroke="#000", sw=0.8, rx=2),
           f'<circle cx="{x + 8 * s}" cy="{y + h / 2}" r="{1.4 * s}" fill="#70AD47"/>',
           f'<circle cx="{x + 13 * s}" cy="{y + h / 2}" r="{1.4 * s}" fill="#70AD47"/>']
    if wifi:
        out.append(waves(x + w / 2, y - 8 * s, r0=5 * s, n=2, step=4.5 * s, sw=1.3 * s, span=45))
    return "\n".join(out)


def switch(x, y, w=34, h=9):
    out = [rect(x, y, w, h, fill="#2F5597", stroke="#1F3864", sw=0.8, rx=1.5)]
    n = 6
    for i in range(n):
        out.append(rect(x + 3 + i * (w - 6) / n, y + h / 2 - 1.5, (w - 6) / n - 1.5, 3, fill="#FFFFFF", stroke="none"))
    return "\n".join(out)


def poe_switch(cx, cy, s=1.0):
    w, h = 26 * s, 18 * s
    x, y = cx - w / 2, cy - h / 2
    return "\n".join([
        rect(x, y, w, h, fill="#F2F2F2", stroke="#404040", sw=1, rx=2),
        f'<circle cx="{cx}" cy="{cy}" r="{3 * s}" fill="none" stroke="#404040" stroke-width="1"/>',
        f'<line x1="{x + 4 * s}" y1="{cy}" x2="{cx - 3 * s}" y2="{cy}" stroke="#404040" stroke-width="1"/>',
        f'<line x1="{cx + 3 * s}" y1="{cy}" x2="{x + w - 4 * s}" y2="{cy}" stroke="#404040" stroke-width="1"/>',
        f'<line x1="{cx}" y1="{y + 3 * s}" x2="{cx}" y2="{cy - 3 * s}" stroke="#404040" stroke-width="1"/>',
        f'<line x1="{cx}" y1="{cy + 3 * s}" x2="{cx}" y2="{y + h - 3 * s}" stroke="#404040" stroke-width="1"/>'])


def console(x, y, s=1.0):
    """Driver control console (angled desk with screen and buttons)."""
    return "\n".join([
        f'<polygon points="{x},{y + 18 * s} {x + 10 * s},{y} {x + 36 * s},{y} {x + 40 * s},{y + 18 * s}" fill="#404040" stroke="#1A1A1A" stroke-width="0.8"/>',
        f'<polygon points="{x + 13 * s},{y + 3 * s} {x + 25 * s},{y + 3 * s} {x + 24 * s},{y + 12 * s} {x + 11 * s},{y + 12 * s}" fill="#70AD47"/>',
        f'<circle cx="{x + 30 * s}" cy="{y + 6 * s}" r="{1.8 * s}" fill="#FF0000"/>',
        f'<circle cx="{x + 32 * s}" cy="{y + 12 * s}" r="{1.8 * s}" fill="#FFC000"/>',
        rect(x, y + 18 * s, 40 * s, 4 * s, fill="#262626", stroke="none")])


def signal_light(x, y, s=1.0):
    return "\n".join([
        f'<line x1="{x + 5 * s}" y1="{y + 24 * s}" x2="{x + 5 * s}" y2="{y + 50 * s}" stroke="#404040" stroke-width="{2.4 * s}"/>',
        rect(x, y, 10 * s, 26 * s, fill="#262626", stroke="#000", sw=0.8, rx=2.5),
        f'<circle cx="{x + 5 * s}" cy="{y + 5.5 * s}" r="{3 * s}" fill="#FF0000"/>',
        f'<circle cx="{x + 5 * s}" cy="{y + 13 * s}" r="{3 * s}" fill="#7F6000"/>',
        f'<circle cx="{x + 5 * s}" cy="{y + 20.5 * s}" r="{3 * s}" fill="#00B050"/>',
        rect(x - 3 * s, y + 49 * s, 16 * s, 3 * s, fill="#404040", stroke="none")])


def bell(x, y, s=1.0):
    return "\n".join([
        f'<path d="M{x + 10 * s},{y + 2 * s} Q{x + 3 * s},{y + 3 * s} {x + 3 * s},{y + 12 * s} L{x + 1 * s},{y + 17 * s} L{x + 19 * s},{y + 17 * s} L{x + 17 * s},{y + 12 * s} Q{x + 17 * s},{y + 3 * s} {x + 10 * s},{y + 2 * s} Z" fill="#FFC000" stroke="#7F6000" stroke-width="0.8"/>',
        f'<circle cx="{x + 10 * s}" cy="{y + 19.5 * s}" r="{2.5 * s}" fill="#7F6000"/>'])


def speaker(x, y, s=1.0):
    return "\n".join([
        f'<polygon points="{x},{y + 6 * s} {x + 5 * s},{y + 6 * s} {x + 12 * s},{y} {x + 12 * s},{y + 20 * s} {x + 5 * s},{y + 14 * s} {x},{y + 14 * s}" fill="{DBLUE}"/>',
        waves(x + 12 * s, y + 10 * s, r0=4 * s, n=2, step=4 * s, color=RED, sw=1.4, both=False, span=45)])


def envelope(x, y, s=1.0):
    return "\n".join([
        rect(x, y, 22 * s, 15 * s, fill="#FFC000", stroke="#C55A11", sw=1),
        f'<polyline points="{x},{y} {x + 11 * s},{y + 9 * s} {x + 22 * s},{y}" fill="none" stroke="#C55A11" stroke-width="1.2"/>'])


def ambulance(x, y, s=1.0):
    return "\n".join([
        rect(x, y + 4 * s, 16 * s, 12 * s, fill="#FFFFFF", stroke=RED, sw=1.2, rx=1),
        f'<polygon points="{x + 16 * s},{y + 8 * s} {x + 21 * s},{y + 8 * s} {x + 24 * s},{y + 12 * s} {x + 24 * s},{y + 16 * s} {x + 16 * s},{y + 16 * s}" fill="{RED}"/>',
        rect(x + 6 * s, y + 6 * s, 3 * s, 8 * s, fill=RED, stroke="none"),
        rect(x + 3.5 * s, y + 8.5 * s, 8 * s, 3 * s, fill=RED, stroke="none"),
        rect(x + 5 * s, y + 1 * s, 5 * s, 3 * s, fill="#0070C0", stroke="none"),
        f'<circle cx="{x + 5 * s}" cy="{y + 17 * s}" r="{2.6 * s}" fill="#262626"/>',
        f'<circle cx="{x + 19 * s}" cy="{y + 17 * s}" r="{2.6 * s}" fill="#262626"/>'])


def cloud_path(x, y, w, h):
    """Cloud outline inside box (x,y,w,h)."""
    def P(u, v):
        return f"{x + u * w:.1f},{y + v * h:.1f}"
    return (f'M{P(0.12, 0.85)} '
            f'C{P(-0.04, 0.85)} {P(-0.04, 0.45)} {P(0.12, 0.48)} '
            f'C{P(0.10, 0.18)} {P(0.32, 0.08)} {P(0.42, 0.22)} '
            f'C{P(0.50, -0.02)} {P(0.74, 0.0)} {P(0.76, 0.24)} '
            f'C{P(0.92, 0.14)} {P(1.04, 0.36)} {P(0.94, 0.52)} '
            f'C{P(1.06, 0.62)} {P(1.0, 0.90)} {P(0.86, 0.88)} '
            f'C{P(0.74, 1.04)} {P(0.52, 1.04)} {P(0.46, 0.92)} '
            f'C{P(0.36, 1.04)} {P(0.16, 1.02)} {P(0.12, 0.85)} Z')


# ---------------------------------------------------------------- additions (rev 2)
import re as _re


def tat_icon(x, y, w=70, h=36, label=True, status=None):
    out = [rect(x, y, w, h, fill="#FFF5F5", stroke=RED, sw=1.4, rx=3)]
    if status:
        out.append(text(x + w / 2, y + 15, "TAT", 15, weight="bold", color=RED))
        out.append(text(x + w / 2, y + h - 6, status, 14.6, color=RED))
    elif label:
        out.append(text(x + w / 2, y + 15, "TAT", 15, weight="bold", color=RED))
        out.append(switch(x + (w - 44) / 2, y + h - 13, 44, 8))
    else:
        out.append(switch(x + 4, y + h / 2 - 3.5, w - 8, 7))
    return "\n".join(out)


def nvr_icon(x, y, w=44, h=36, label=True):
    """Onboard network video recorder: box with 'NVR' and two drive bays."""
    out = [rect(x, y, w, h, fill="#F2F2F2", stroke="#404040", sw=1.2, rx=3)]
    if label:
        out.append(text(x + w / 2, y + 15, "NVR", 14.6, weight="bold", color=DARK))
        by = y + h - 13
    else:
        by = y + h / 2 - 4
    for i in range(2):
        bx = x + 5 + i * (w - 10) / 2
        out.append(rect(bx, by, (w - 10) / 2 - 3, 8, fill="#7F7F7F", stroke="#404040", sw=0.6, rx=1))
        out.append(f'<circle cx="{bx + (w - 10) / 2 - 7:.1f}" cy="{by + 4}" r="1.3" fill="#70AD47"/>')
    return "\n".join(out)


def car_break(x, ytop, ybot, color=DARK):
    """Two slanted parallel strokes marking omitted cars, centred at x."""
    out = [f'<rect x="{x - 14}" y="{ytop - 6}" width="28" height="{ybot - ytop + 12}" fill="#FFFFFF" stroke="none"/>']
    for dx in (-6, 6):
        out.append(f'<line x1="{x + dx - 7}" y1="{ybot + 4}" x2="{x + dx + 7}" y2="{ytop - 4}" stroke="{color}" stroke-width="1.8"/>')
    return "\n".join(out)


def mtext(x, y, s, size=18, anchor="middle", weight="normal", color=DARK, italic_vars=True):
    """Math-like text: T_{E2E} or T_acq gives subscripts. Variables in italics."""
    sub = size * 0.72
    parts = _re.split(r'(_\{[^}]*\}|_[A-Za-z0-9]+)', s)
    spans = []
    for p in parts:
        if not p:
            continue
        if p.startswith("_"):
            t = p[2:-1] if p.startswith("_{") else p[1:]
            spans.append(f'<tspan dy="{size * 0.28:.1f}" font-size="{sub:.1f}" font-style="normal">{esc(t)}</tspan>'
                         f'<tspan dy="{-size * 0.28:.1f}"></tspan>')
        else:
            out = ""
            for tok in _re.split(r'(\bT\b)', p):
                if tok == "T" and italic_vars:
                    out += f'<tspan font-style="italic">T</tspan>'
                else:
                    out += esc(tok)
            spans.append(out)
    return (f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}" '
            f'fill="{color}">' + "".join(spans) + "</text>")


def grid_overlay(w, h, minor=10, major=50):
    out = []
    for gx in range(0, int(w) + 1, minor):
        c = "#9DC3E6" if gx % major == 0 else "#DDEBF7"
        out.append(f'<line x1="{gx}" y1="0" x2="{gx}" y2="{h}" stroke="{c}" stroke-width="0.5"/>')
    for gy in range(0, int(h) + 1, minor):
        c = "#9DC3E6" if gy % major == 0 else "#DDEBF7"
        out.append(f'<line x1="0" y1="{gy}" x2="{w}" y2="{gy}" stroke="{c}" stroke-width="0.5"/>')
    return "\n".join(out)


def export(F, stem, outdir="./"):
    import cairosvg
    from PIL import Image
    svg = F.svg()
    open(outdir + stem + ".svg", "w").write(svg)
    cairosvg.svg2pdf(bytestring=svg.encode(), write_to=outdir + stem + ".pdf")
    p = outdir + stem + "_600dpi.png"
    cairosvg.svg2png(bytestring=svg.encode(), write_to=p, output_width=round(F.width_mm / 25.4 * 600))
    Image.open(p).save(p, dpi=(600, 600))
    # grid preview (alignment check only, not for the journal)
    gsvg = svg.replace('fill="#FFFFFF"/>\n', 'fill="#FFFFFF"/>\n' + grid_overlay(F.w, F.h) + "\n", 1)
    cairosvg.svg2png(bytestring=gsvg.encode(), write_to=outdir + stem + "_grid-preview.png", output_width=2000)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=outdir + stem + "_check.png", output_width=2000)


# ---------------------------------------------------------------- high-speed EMU (vector, livery after the UTY Hyundai Rotem EMU)
ROOF_BLUE = "#1F64B4"
STRIPE_GREEN = "#00A651"
STRIPE_BLUE = "#1F64B4"
WIN_FILL = "#C5DAEF"
SKIRT = "#C9CED6"
_uid = [0]


def _body_path(kind, x0, x1, RT, H, Ln):
    FL = RT + H
    r = 0.08 * H
    if kind == "mid":
        return (f"M{x0 + r},{RT} L{x1 - r},{RT} Q{x1},{RT} {x1},{RT + r} L{x1},{FL - r} Q{x1},{FL} {x1 - r},{FL} "
                f"L{x0 + r},{FL} Q{x0},{FL} {x0},{FL - r} L{x0},{RT + r} Q{x0},{RT} {x0 + r},{RT} Z")
    xn = x1 - Ln
    return (f"M{x0 + r},{RT} L{xn},{RT} C{xn + 0.55 * Ln},{RT} {x1 - 0.07 * Ln},{RT + 0.42 * H} {x1},{RT + 0.80 * H} "
            f"Q{x1 + 0.01 * Ln},{RT + 0.97 * H} {x1 - 0.12 * Ln},{FL} L{x0 + r},{FL} Q{x0},{FL} {x0},{FL - r} "
            f"L{x0},{RT + r} Q{x0},{RT} {x0 + r},{RT} Z")


def emu_car(kind, x0, x1, RT, H, windows=(), doors=(), bogies=(), pantograph=None, Ln=None, outline=DARK):
    """One car of the EMU. kind: 'lead' (nose right), 'rear' (nose left) or 'mid'.
    windows: list of (xa, xb) window-band spans; doors: list of door centre x; bogies: list of bogie centre x.
    All x are global; for 'rear' they are mirrored internally so the caller passes plain global coordinates."""
    _uid[0] += 1
    cid = f"emuclip{_uid[0]}"
    FL = RT + H
    Ln = Ln if Ln is not None else 1.25 * H
    mirror = kind == "rear"
    k = "mid" if kind == "mid" else "cab"
    # work in 'lead' orientation; mirror globally for the rear cab
    m = (lambda x: x0 + x1 - x) if mirror else (lambda x: x)
    path = _body_path(k, x0, x1, RT, H, Ln)
    xn = x1 - Ln
    g = [f'<defs><clipPath id="{cid}"><path d="{path}"/></clipPath></defs>',
         f'<path d="{path}" fill="#FFFFFF" stroke="none"/>',
         f'<g clip-path="url(#{cid})">',
         rect(x0 - 2, RT - 2, x1 - x0 + 4, 0.09 * H + 2, fill=ROOF_BLUE, stroke="none"),
         rect(x0 - 2, RT + 0.87 * H, x1 - x0 + 4, 0.15 * H, fill=SKIRT, stroke="none"),
         f'<line x1="{x0 - 2}" y1="{RT + 0.87 * H}" x2="{x1 + 2}" y2="{RT + 0.87 * H}" stroke="#8C949E" stroke-width="0.8"/>']
    if k == "cab":
        # blue nose swoosh, windscreen, cab side window, stripes sweeping up to the nose
        g.append(f'<path d="M{xn - 0.15 * Ln},{RT - 2} L{xn - 0.15 * Ln},{RT + 0.09 * H} '
                 f'C{xn + 0.30 * Ln},{RT + 0.09 * H} {x1 - 0.22 * Ln},{RT + 0.22 * H} {x1 + 2},{RT + 0.64 * H} '
                 f'L{x1 + 4},{RT - 4} Z" fill="{ROOF_BLUE}" stroke="none"/>')
        g.append(f'<path d="M{xn + 0.16 * Ln},{RT + 0.15 * H} Q{xn + 0.46 * Ln},{RT + 0.13 * H} {xn + 0.68 * Ln},{RT + 0.36 * H} '
                 f'L{xn + 0.60 * Ln},{RT + 0.40 * H} Q{xn + 0.40 * Ln},{RT + 0.25 * H} {xn + 0.16 * Ln},{RT + 0.24 * H} Z" '
                 f'fill="#1B2F4D" stroke="none"/>')
        g.append(f'<path d="M{xn - 0.10 * Ln},{RT + 0.30 * H} L{xn + 0.08 * Ln},{RT + 0.30 * H} L{xn + 0.14 * Ln},{RT + 0.44 * H} '
                 f'L{xn - 0.10 * Ln},{RT + 0.44 * H} Z" fill="#1B2F4D" stroke="none"/>')
        for yy, c, w, ytip in ((0.755, STRIPE_GREEN, 0.026, 0.56), (0.805, STRIPE_BLUE, 0.032, 0.63)):
            g.append(f'<path d="M{x0 - 4},{RT + yy * H} L{xn + 0.05 * Ln},{RT + yy * H} '
                     f'Q{x1 - 0.28 * Ln},{RT + yy * H} {x1 + 3},{RT + ytip * H}" fill="none" stroke="{c}" stroke-width="{w * H:.2f}"/>')
    else:
        for yy, c, w in ((0.755, STRIPE_GREEN, 0.026), (0.805, STRIPE_BLUE, 0.032)):
            g.append(f'<line x1="{x0 - 2}" y1="{RT + yy * H}" x2="{x1 + 2}" y2="{RT + yy * H}" stroke="{c}" stroke-width="{w * H:.2f}"/>')
    g.append("</g>")
    body = "\n".join(g)
    if mirror:
        body = f'<g transform="translate({x0 + x1},0) scale(-1,1)">{body}</g>'
    out = [body]
    # windows (global coordinates, not mirrored)
    wy, wh = RT + 0.29 * H, 0.21 * H
    for xa, xb in windows:
        out.append(rect(xa, wy, xb - xa, wh, fill=WIN_FILL, stroke="#2F5597", sw=0.9, rx=wh / 2.6))
        n = max(1, int(round((xb - xa) / (0.36 * H))))
        for i in range(1, n):
            xx = xa + i * (xb - xa) / n
            out.append(f'<line x1="{xx:.1f}" y1="{wy + 1}" x2="{xx:.1f}" y2="{wy + wh - 1}" stroke="#FFFFFF" stroke-width="{0.025 * H:.2f}"/>')
    for dx in doors:
        dw = 0.20 * H
        out.append(rect(dx - dw / 2, RT + 0.14 * H, dw, 0.70 * H, fill="none", stroke="#7F7F7F", sw=1, rx=0.06 * H))
        out.append(rect(dx - dw / 4, RT + 0.24 * H, dw / 2, 0.20 * H, fill="#1B2F4D", stroke="none", rx=0.05 * H))
    out.append(f'<path d="{path}" fill="none" stroke="{outline}" stroke-width="1.5" stroke-linejoin="round"'
               + (f' transform="translate({x0 + x1},0) scale(-1,1)"' if mirror else "") + '/>')
    for bx in bogies:
        out.append(rect(bx - 0.30 * H, FL + 0.005 * H, 0.60 * H, 0.06 * H, fill="#404040", stroke="none", rx=0.02 * H))
        for d in (-0.17, 0.17):
            out.append(f'<circle cx="{bx + d * H:.1f}" cy="{FL + 0.075 * H:.1f}" r="{0.07 * H:.1f}" fill="#7F7F7F" stroke="#262626" stroke-width="1"/>')
    if pantograph is not None:
        p = pantograph
        base_y = RT - 0.045 * H
        sw = max(1.6, 0.022 * H)
        out.append(rect(p - 0.22 * H, base_y, 0.34 * H, 0.045 * H, fill="#595959", stroke="#262626", sw=0.8, rx=0.01 * H))
        for ix in (p - 0.18 * H, p + 0.06 * H):
            out.append(rect(ix - 0.025 * H, base_y - 0.035 * H, 0.05 * H, 0.035 * H, fill="#A6A6A6", stroke="#404040", sw=0.6))
        knee = (p + 0.06 * H, RT - 0.17 * H)
        head = (p - 0.07 * H, RT - 0.29 * H)
        out.append(f'<polyline points="{p - 0.14 * H:.1f},{base_y - 0.03 * H:.1f} {knee[0]:.1f},{knee[1]:.1f} {head[0]:.1f},{head[1]:.1f}" '
                   f'fill="none" stroke="#404040" stroke-width="{sw:.2f}" stroke-linejoin="round" stroke-linecap="round"/>')
        out.append(f'<line x1="{p - 0.05 * H:.1f}" y1="{base_y - 0.03 * H:.1f}" x2="{knee[0]:.1f}" y2="{knee[1]:.1f}" stroke="#404040" stroke-width="{sw * 0.6:.2f}"/>')
        out.append(f'<path d="M{head[0] - 0.19 * H:.1f},{head[1] + 0.03 * H:.1f} L{head[0] - 0.16 * H:.1f},{head[1]:.1f} L{head[0] + 0.16 * H:.1f},{head[1]:.1f} '
                   f'L{head[0] + 0.19 * H:.1f},{head[1] + 0.03 * H:.1f}" fill="none" stroke="#262626" stroke-width="{max(2.0, 0.03 * H):.2f}" '
                   f'stroke-linecap="round" stroke-linejoin="round"/>')
    return "\n".join(out)


def gangway(xa, xb, RT, H):
    return rect(xa - 1, RT + 0.10 * H, xb - xa + 2, 0.74 * H, fill="#595959", stroke="#262626", sw=0.8)


def track(x0, x1, FL, H, color=DARK):
    return f'<line x1="{x0}" y1="{FL + 0.155 * H:.1f}" x2="{x1}" y2="{FL + 0.155 * H:.1f}" stroke="{color}" stroke-width="1.8"/>'


# ---------------------------------------------------------------- math text laid out as separate runs (robust in cairosvg, Visio, draw.io)
_FONTDIR = "/usr/share/fonts/truetype/crosextra/Carlito-"
_fcache = {}


def _tw(s, size, bold=False, italic=False):
    from PIL import ImageFont
    key = (size, bold, italic)
    if key not in _fcache:
        st = ("Bold" if bold else "") + ("Italic" if italic else "")
        _fcache[key] = ImageFont.truetype(_FONTDIR + (st or "Regular") + ".ttf", 200)
    return _fcache[key].getlength(s) * size / 200.0


def mtext(x, y, s, size=18, anchor="middle", weight="normal", color=DARK, italic_vars=True):
    """T_acq / T_{E2E}: italic T, upright subscript, each run its own <text> with explicit x."""
    bold = weight == "bold"
    size = max(size, FMIN)
    sub = max(size * 0.80, FMIN)
    runs = []  # (text, size, italic, dy)
    for p in _re.split(r'(_\{[^}]*\}|_[A-Za-z0-9]+)', s):
        if not p:
            continue
        if p.startswith("_"):
            runs.append((p[2:-1] if p.startswith("_{") else p[1:], sub, False, size * 0.30))
        else:
            for tok in _re.split(r'(\bT\b)', p):
                if tok:
                    runs.append((tok, size, tok == "T" and italic_vars, 0.0))
    widths = [_tw(t, sz, bold, it) - (size * 0.07 if it else 0) for t, sz, it, _ in runs]
    total = sum(widths)
    cx = x - (total / 2 if anchor == "middle" else total if anchor == "end" else 0)
    out = []
    for (t, sz, it, dy), w in zip(runs, widths):
        out.append(f'<text x="{cx:.1f}" y="{y + dy:.1f}" font-size="{sz:.1f}" font-weight="{weight}" '
                   f'font-style="{"italic" if it else "normal"}" fill="{color}" xml:space="preserve">{esc(t)}</text>')
        cx += w
    return "\n".join(out)
