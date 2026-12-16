"""Drawing kit: outlined type, the five-line ribbon, dot fields."""
import json, math, os
from fontTools.ttLib import TTCollection, TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

HERE = os.path.dirname(os.path.abspath(__file__))
_FUT = TTCollection("/System/Library/Fonts/Supplemental/Futura.ttc").fonts
_BY = {f["name"].getDebugName(4): f for f in _FUT}
FONTS = {"b": _BY["Futura Bold"], "m": _BY["Futura Medium"]}


def data(name):
    return json.load(open(os.path.join(HERE, "data", name + ".json")))


def n(v):
    s = f"{v:.1f}"
    return s[:-2] if s.endswith(".0") else s


def _kern(font):
    if not hasattr(font, "_k"):
        font._k = {}
        if "kern" in font:
            for t in font["kern"].kernTables:
                font._k.update(getattr(t, "kernTable", {}))
    return font._k


def measure(s, size, f="m", track=0):
    return _run(s, size, f, track)[1]


def _run(s, size, f, track):
    font = FONTS[f]; cmap = font.getBestCmap(); hmtx = font["hmtx"]; k = _kern(font)
    sc = size / font["head"].unitsPerEm
    x, prev, out = 0, None, []
    for ch in s:
        g = cmap.get(ord(ch))
        if g is None:
            raise ValueError(f"no glyph for {ch!r}")
        if prev:
            x += k.get((prev, g), 0) * sc
        out.append((g, x)); x += hmtx[g][0] * sc + track; prev = g
    return out, x - track


def text(s, x, y, size, fill, f="m", anchor="start", track=0, extra=""):
    font = FONTS[f]; gs = font.getGlyphSet(); sc = size / font["head"].unitsPerEm
    run, w = _run(s, size, f, track)
    x -= {"start": 0, "middle": w / 2, "end": w}[anchor]
    pen = SVGPathPen(gs, ntos=lambda v: n(v))
    for g, gx in run:
        gs[g].draw(TransformPen(pen, (sc, 0, 0, -sc, x + gx, y)))
    return f'<path {extra} fill="{fill}" d="{pen.getCommands()}"/>'


def lines(rows, x, y, size, lead, fill, f="m", **k):
    return "".join(text(r, x, y + i * lead, size, fill, f, **k) for i, r in enumerate(rows))


def ribbon(d, w, bg, cols, cls="", extra=""):
    """One path stroked five times. Outer, middle and core lines are separate colours."""
    a, b, c = cols
    if w < 40:  # phones: three sturdy lines instead of five thin ones
        out = [f'<g fill="none" class="{cls}" {extra}>']
        for k, col, q in [("l1", a, 1), ("", bg, .5), ("l3", c, .22)]:
            out.append(f'<path class="{k}" d="{d}" stroke="{col}" stroke-width="{n(w * q)}"/>')
        return "".join(out) + "</g>"
    out = [f'<g fill="none" class="{cls}" {extra}>']
    for i, col in enumerate([a, bg, b, bg, c]):
        k = {0: ' class="l1"', 2: ' class="l2"', 4: ' class="l3"'}.get(i, "")
        out.append(f'<path{k} d="{d}" stroke="{col}" stroke-width="{n(w * (1 - i * .2))}"/>')
    return "".join(out) + "</g>"


def beads(d, r, gap, dur, fill, phase=0, rev=False):
    """Discs running along a path: a zero-length dash with round caps."""
    a, b = (-phase, -phase - gap)
    if rev:
        a, b = b, a
    return (f'<path class="bead" d="{d}" fill="none" stroke="{fill}" stroke-width="{n(2*r)}" stroke-linecap="round" '
            f'stroke-dasharray="0 {n(gap)}" style="--a:{n(a)};--b:{n(b)};animation-duration:{dur}s"/>')


def dots(pts, r, fill, extra=""):
    if not pts:
        return ""
    px, py, d = None, None, []
    for x, y in pts:
        d.append(f"M{n(x)} {n(y)}h.01")
    return f'<path {extra} d="{"".join(d)}" fill="none" stroke="{fill}" stroke-width="{n(2*r)}" stroke-linecap="round"/>'


def disc(x, y, r, fill, extra=""):
    return f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r)}" fill="{fill}" {extra}/>'


def ring(x, y, r, col, w, extra=""):
    return f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r)}" fill="none" stroke="{col}" stroke-width="{n(w)}" {extra}/>'


def arc(x, y, r, a0, a1):
    """Clockwise arc, angles in turns from twelve o'clock."""
    p = lambda a: (x + r * math.sin(2 * math.pi * a), y - r * math.cos(2 * math.pi * a))
    (x0, y0), (x1, y1) = p(a0), p(a1)
    return f"M{n(x0)} {n(y0)}A{n(r)} {n(r)} 0 {int(a1 - a0 > .5)} 1 {n(x1)} {n(y1)}"


def rect(x, y, w, h, fill, r=0, extra=""):
    return f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}" rx="{r}" fill="{fill}" {extra}/>'


def person(x, y, s, col, extra=""):
    """Head and shoulders, standing on (x, y), s wide."""
    return (f'<g {extra}>{disc(x, y - s * .92, s * .27, col)}'
            f'<path d="M{n(x-s/2)} {n(y)}V{n(y-s*.12)}A{n(s/2)} {n(s*.46)} 0 0 1 {n(x+s/2)} {n(y-s*.12)}V{n(y)}Z" fill="{col}"/></g>')


def robot(x, y, s, col, eye, extra=""):
    h = s * .72
    return (f'<g {extra}>{rect(x-s/2, y-h, s, h, col, n(s*.16))}<path d="M{n(x)} {n(y-h)}V{n(y-h-s*.2)}" stroke="{col}" stroke-width="{n(s*.07)}"/>'
            f'{disc(x, y-h-s*.24, s*.09, col)}{disc(x-s*.2, y-h*.56, s*.1, eye)}{disc(x+s*.2, y-h*.56, s*.1, eye)}'
            f'<path d="M{n(x-s*.17)} {n(y-h*.24)}h{n(s*.34)}" stroke="{eye}" stroke-width="{n(s*.06)}" stroke-linecap="round"/></g>')


def envelope(x, y, w, fill, line):
    """Centred on (x, y)."""
    h = w * .66
    return (rect(x - w/2, y - h/2, w, h, fill, n(w*.08), f'stroke="{line}" stroke-width="{n(w*.06)}"')
            + f'<path d="M{n(x-w*.44)} {n(y-h*.36)}L{n(x)} {n(y+h*.1)}L{n(x+w*.44)} {n(y-h*.36)}" fill="none" stroke="{line}" stroke-width="{n(w*.06)}" stroke-linejoin="round"/>')


def sheet(x, y, w, fill, line, mark=None):
    """A small invoice centred on (x, y): rules, then a total."""
    h = w * 1.3
    b = rect(x - w/2, y - h/2, w, h, fill, n(w*.06))
    b += f'<path d="M{n(x-w*.34)} {n(y-h*.3)}h{n(w*.4)}M{n(x-w*.34)} {n(y-h*.1)}h{n(w*.68)}M{n(x-w*.34)} {n(y+h*.04)}h{n(w*.68)}" stroke="{line}" stroke-width="{n(w*.07)}" stroke-linecap="round"/>'
    return b + rect(x + w*.02, y + h*.2, w*.34, h*.12, mark or line, n(w*.03))


def image(name, x, y, w, h, extra=""):
    import base64
    raw = base64.b64encode(open(os.path.join(HERE, "data", "img", name + ".webp"), "rb").read()).decode()
    return f'<image x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}" preserveAspectRatio="xMidYMid slice" href="data:image/webp;base64,{raw}" {extra}/>'


BASE = ("@keyframes run{from{stroke-dashoffset:var(--a)}to{stroke-dashoffset:var(--b)}}"
        ".bead{stroke-dashoffset:var(--a);animation:run 4s linear infinite}")


def svg(w, h, bg, body, css="", title=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">'
            f"<title>{title}</title><style>{BASE}{css}"
            f"@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>"
            f'<rect class="bg" width="{w}" height="{h}" fill="{bg}"/>{body}</svg>')
