"""Draws the profile: one ribbon, thirteen plates, two compositions each (wide and phone)."""
import math, os
from kit import *

OUT = os.path.join(HERE, "..", "assets", "line")
os.makedirs(OUT, exist_ok=True)

RED, NIGHT, SKY, COBALT = "#E2361B", "#1C0F24", "#93CBEB", "#1A35B4"
GREEN, PINK, MILK, GOLD = "#07553F", "#F7A8C4", "#F4F3F8", "#F4B41A"
INK, WHITE, DUSK, CORAL = "#1C0F24", "#FFFFFF", "#0B0A14", "#FF6A3D"

# Where the ribbon crosses every seam: (wide, phone)
L, R_ = (97, 46), (1103, 554)


class P:
    """One plate. m = phone composition."""
    def __init__(s, m):
        s.m = m; s.W = 600 if m else 1200; s.rw = 26 if m else 50
        s.L = L[m]; s.R = R_[m]; s.mx = 40 if m else 64

    def pick(s, wide, phone):
        return phone if s.m else wide


def bend(p, x0, x1, y, h, r=None, top=0):
    """Enter at x0, run across at height y, leave at x1."""
    r = r or (36 if p.m else 60); s = 1 if x1 > x0 else -1
    a, b = (0, 1) if s > 0 else (1, 0)
    return (f"M{x0} {top}V{n(y-r)}A{r} {r} 0 0 {a} {x0+s*r} {n(y)}H{x1-s*r}A{r} {r} 0 0 {b} {x1} {n(y+r)}V{h}")


# ---------------------------------------------------------------- lettering
def glyph(c, x, y, w=84, h=220, r=42):
    """Centre-line letters on one skeleton: straight stems and half-circle turns."""
    X = lambda v: n(x + v); Y = lambda v: n(y + v); q = h / 2; a = f"A{r} {r} 0 0 "
    return {
        "S": f"M{X(w)} {Y(r+14)}V{Y(r)}{a}0 {X(w-r)} {Y(0)}H{X(r)}{a}0 {X(0)} {Y(r)}V{Y(q-r)}{a}0 {X(r)} {Y(q)}H{X(w-r)}{a}1 {X(w)} {Y(q+r)}V{Y(h-r)}{a}1 {X(w-r)} {Y(h)}H{X(r)}{a}1 {X(0)} {Y(h-r)}V{Y(h-r-14)}",
        "H": f"M{X(0)} {Y(-25)}V{Y(h+25)}M{X(w)} {Y(-25)}V{Y(h+25)}M{X(0)} {Y(q)}H{X(w)}",
        "U": f"M{X(0)} {Y(-25)}V{Y(h-r)}{a}0 {X(r)} {Y(h)}H{X(w-r)}{a}0 {X(w)} {Y(h-r)}V{Y(-25)}",
        "B": f"M{X(0)} {Y(q)}V{Y(0)}H{X(w-r)}{a}1 {X(w)} {Y(r)}V{Y(q-r)}{a}1 {X(w-r)} {Y(q)}ZH{X(w-r)}{a}1 {X(w)} {Y(q+r)}V{Y(h-r)}{a}1 {X(w-r)} {Y(h)}H{X(0)}Z",
        "A": f"M{X(0)} {Y(h+25)}V{Y(r)}{a}1 {X(r)} {Y(0)}H{X(w-r)}{a}1 {X(w)} {Y(r)}V{Y(h+25)}M{X(0)} {Y(q+16)}H{X(w)}",
        "M": f"M{X(0)} {Y(h+25)}V{Y(38)}A38 38 0 0 1 {X(76)} {Y(38)}V{Y(h+25)}M{X(76)} {Y(38)}A38 38 0 0 1 {X(152)} {Y(38)}V{Y(h+25)}",
        "J": f"M{X(w)} {Y(-25)}V{Y(h-r)}{a}1 {X(w-r)} {Y(h)}H{X(r)}{a}1 {X(0)} {Y(h-r)}V{Y(h-r-14)}",
        "O": f"M{X(r)} {Y(0)}H{X(w-r)}{a}1 {X(w)} {Y(r)}V{Y(h-r)}{a}1 {X(w-r)} {Y(h)}H{X(r)}{a}1 {X(0)} {Y(h-r)}V{Y(r)}{a}1 {X(r)} {Y(0)}Z",
    }[c]


def hero(m):
    p = P(m); H = p.pick(800, 720); bg = RED; cols = (WHITE, GOLD, WHITE)
    css = ("@keyframes w1{0%,70%,100%{stroke:#fff}14%{stroke:#F4B41A}}@keyframes w2{0%,70%,100%{stroke:#F4B41A}14%{stroke:#fff}}"
           ".g .l1,.g .l3{animation:w1 8s ease-in-out infinite}.g .l2{animation:w2 8s ease-in-out infinite}"
           + "".join(f".g{i} path{{animation-delay:{.16*i:.2f}s!important}}" for i in range(12)))
    g, i, x, y1, y2 = "", 0, 89, 95, 387
    rb = lambda d, i: ribbon(d, 50, bg, cols, f"g g{i}")
    if m:  # three heavier strokes so the letters hold at phone size
        rb = lambda d, i: (
            f'<g fill="none" class="g g{i}"><path class="l1" d="{d}" stroke="#fff" stroke-width="54"/>'
            f'<path d="{d}" stroke="{bg}" stroke-width="28"/><path class="l3" d="{d}" stroke="#fff" stroke-width="11"/></g>')
    for c in "SHUBHAM":
        g += rb(glyph(c, x, y1), i); i += 1; x += (152 if c == "M" else 84) + 61
    ix = 1103; x = ix - 4 * 145
    for c in "JOSH":
        g += rb(glyph(c, x, y2), i); i += 1; x += 145
    if m:
        d = f"M{p.R} {n(40+(y2-25)/2)}V{H}"
        b = f'<g transform="translate(2.5 40) scale(.5)">{g}</g>' + ribbon(d, p.rw, bg, cols, "g g11") + beads(d, 6, 120, 2.4, NIGHT)
        b += text("Applied AI engineer", 38, 476, 45, WHITE, "b")
        b += lines(["I build AI tools people can", "check, then test them until", "I know where they break."], 40, 546, 35, 46, WHITE)
    else:
        d = f"M{ix} {y2-25}V{H}"
        b = g + ribbon(d, 50, bg, cols, "g g11") + beads(d, 11, 225, 3, NIGHT)
        b += lines(["Applied AI", "engineer"], 60, 436, 70, 76, WHITE, "b")
        b += lines(["I build AI tools people can check,", "then test them until I know where they break."], 64, 706, 33, 43, WHITE)
    return svg(p.W, H, bg, b, css, "Shubham Joshi, applied AI engineer")


# ---------------------------------------------------------------- Taset Neo: the day as windows on a line
def window(x, y, w, h, kind, frame, paper, ink, hot=None):
    """App window centred on x, bottom at y."""
    X, Y = x - w / 2, y - h
    b = rect(X, Y, w, h, frame, 8) + rect(X + 4, Y + w * .13, w - 8, h - w * .13 - 4, paper, 5)
    b += "".join(disc(X + w * (.07 + .065 * i), Y + w * .067, w * .022, paper) for i in range(3))
    ix, iy, iw, ih = X + w * .12, Y + w * .25, w * .76, h - w * .37
    ln = lambda i, f, c=ink: f'<path d="M{n(ix)} {n(iy+i*ih/4)}h{n(iw*f)}" stroke="{c}" stroke-width="{n(w*.045)}" stroke-linecap="round"/>'
    if kind == "mail": b += envelope(x, Y + h * .56, w * .5, paper, ink)
    if kind == "code": b += "".join(f'<path d="M{n(ix+iw*a)} {n(iy+i*ih/4)}h{n(iw*f)}" stroke="{[ink,RED][i%2]}" stroke-width="{n(w*.045)}" stroke-linecap="round"/>' for i, (a, f) in enumerate([(0, .5), (.14, .6), (.28, .3), (.14, .5), (0, .2)]))
    if kind == "call": b += person(x - w * .18, Y + h - 5, w * .3, ink) + person(x + w * .18, Y + h - 5, w * .3, hot or COBALT)
    if kind == "doc": b += "".join(ln(i, f) for i, f in enumerate([.6, 1, .9, 1, .5]))
    if kind == "chart": b += "".join(rect(ix + iw * (.03 + .26 * i), iy + ih * (1 - v), iw * .18, ih * v, [ink, COBALT][i == 2], 2) for i, v in enumerate([.45, .65, 1, .8]))
    return b


def taset(m):
    p = P(m); H = p.pick(800, 1140); bg = SKY; T = 9
    if m: d = f"M{p.R} 0V700A36 36 0 0 1 {p.R-36} 736H{p.L+36}A36 36 0 0 0 {p.L} 772V{H}"; ry = 736
    else: d = bend(p, p.R, p.L, 600, H); ry = 600
    kinds = ["mail", "code", "doc", "call", "chart", "mail"]
    xs = p.pick([166, 320, 474, 628, 782, 936], [132, 300, 468]); ww, wh = p.pick((132, 110), (140, 116))
    if m: kinds = ["code", "call", "doc"]
    hi = kinds.index("call")
    css = (f"@keyframes look{{0%{{transform:translateX({n(p.pick(1000,490)-xs[hi])}px)}}14%{{transform:translateX({n(xs[0]-xs[hi])}px)}}34%,100%{{transform:none}}}}"
           "@keyframes found{0%,34%{opacity:0}39%,96%{opacity:1}100%{opacity:0}}"
           f".lens{{animation:look {T}s cubic-bezier(.5,0,.2,1) -5s infinite}}.hit{{animation:found {T}s -5s infinite}}")
    b = ribbon(d, p.rw, bg, (INK, COBALT, INK)) + beads(d, p.pick(11, 6), p.pick(210, 150), 2.6, RED)
    for x, k in zip(xs, kinds):
        b += f'<path d="M{x} {ry-p.rw/2}V{ry-p.rw/2-30}" stroke="{INK}" stroke-width="5"/>' + window(x, ry - p.rw/2 - 26, ww, wh, k, INK, WHITE, INK)
    hx, hy = xs[hi], ry - p.rw / 2 - 26 - wh / 2
    for x, t in (zip(xs[::1], ["9 am", "", "", "Tue 2:02 pm, Zoom", "", "5 pm"]) if not m else zip(xs, ["11 am", "2:02 pm, Zoom", "4 pm"])):
        if t: b += text(t, x, ry + p.rw / 2 + p.pick(38, 36), p.pick(25, 26), INK, anchor="middle")
    r = p.pick(92, 92)
    b += f'<g class="lens"><path d="M{n(hx+r*.7)} {n(hy+r*.7)}l{r*.55:.0f} {r*.55:.0f}" stroke="{RED}" stroke-width="20" stroke-linecap="round"/>{ring(hx, hy, r, RED, 13)}</g>'
    q = lambda x, y, w, rows, f, c, s, l, tail: rect(x, y, w, len(rows) * l + s * .9, f, 16) + lines(rows, x + s * .7, y + s * 1.48, s, l, c)
    if m:
        b += text("Taset Neo", 38, 108, 82, INK, "b") + lines(["A private, searchable memory", "of your workday, for you and", "your AI agents"], 40, 166, 33, 42, INK)
        b += q(40, 300, 380, ["What did I promise Acme?"], INK, WHITE, 28, 38, 0)
        b += f'<g class="hit">{q(100, 376, 400, ["Revised pricing by Friday"], WHITE, INK, 29, 40, 0)}</g>'
        ty = 868; b += text("Claude Code, simulated work week", 96, ty, 27, INK)
        for j, (lab, k) in enumerate([("with Taset", 14), ("without", 2)]):
            yy = ty + 62 + j * 92; b += text(f"{lab}: {k} of 14 right", 96, yy, 29, INK, "b")
            b += "".join(disc(106 + i * 33, yy + 32, 12, COBALT) if i < k else ring(106 + i * 33, yy + 32, 10, INK, 3) for i in range(14))
    else:
        b += text("Taset Neo", 58, 138, 112, INK, "b") + lines(["A private, searchable memory of your", "workday, for you and your AI agents"], 64, 200, 34, 44, INK)
        b += q(64, 284, 408, ["What did I promise Acme?"], INK, WHITE, 29, 40, 0)
        b += f'<g class="hit">{q(600, 284, 384, ["Revised pricing by Friday"], WHITE, INK, 29, 40, 0)}</g>'
        b += lines(["Claude Code, tested on", "a simulated work week"], 164, 718, 26, 36, INK)
        for j, (lab, k) in enumerate([("with Taset", 14), ("without", 2)]):
            yy = 709 + j * 40; b += "".join(disc(484 + i * 26, yy, 10, COBALT) if i < k else ring(484 + i * 26, yy, 8.5, INK, 3) for i in range(14))
            b += text(f"{k} of 14 {lab}", 856, yy + 10, 27, INK, "b")
    return svg(p.W, H, bg, b, css, "Taset Neo")


# ---------------------------------------------------------------- AgentDock: read, draft, stop
def agentdock(m):
    p = P(m); bg = GOLD; H = p.pick(800, 900); y = p.pick(560, 640); T = 7
    d = bend(p, p.L, p.R, y, H)
    xs = p.pick([400, 620, 880], [175, 295, 430]); w = p.pick(62, 46)
    stop = xs[2] - p.pick(58, 42); step = p.pick(76, 56)
    slots = [p.pick(1030, 512), stop, stop - step, stop - 2 * step, stop - 3 * step, p.pick(170, 92)]
    if m: slots = [512, stop, stop - step, stop - 2 * step, 92, 92]
    f = lambda v: f"translateX({n(v)}px)"
    css = ("".join(f"@keyframes go{i}{{0%,{40+3*i}%{{transform:{f(slots[i+1])}}}{62+5*i}%,100%{{transform:{f(slots[i])}}}}}.t{i}{{animation:go{i} {T}s cubic-bezier(.45,0,.3,1) infinite}}" for i in range(5))
           + "@keyframes out{0%,56%{opacity:1}62%,100%{opacity:0}}@keyframes in{0%,50%{opacity:0}62%,100%{opacity:1}}"
           f".out{{animation:out {T}s infinite}}.in{{animation:in {T}s infinite}}"
           "@keyframes gate{0%,36%{transform:none}42%,60%{transform:rotate(84deg)}67%,100%{transform:none}}"
           f"@keyframes nod{{0%,24%,50%,100%{{transform:none}}32%,40%{{transform:translateY({p.pick(20,15)}px)}}}}"
           "@keyframes ok{0%,32%{opacity:0}34%,62%{opacity:1}64%,100%{opacity:0}}@keyframes wait{0%,32%{opacity:1}34%,62%{opacity:0}64%,100%{opacity:1}}"
           f".gate{{transform-origin:{xs[2]}px {y+p.pick(70,50)}px;animation:gate {T}s cubic-bezier(.5,0,.2,1) infinite}}.nod{{animation:nod {T}s ease-in-out infinite}}.ok{{opacity:0;animation:ok {T}s infinite}}.wait{{animation:wait {T}s infinite}}")
    b = ribbon(d, p.rw, bg, (INK, RED, INK)); up = p.pick(70, 50); gw = p.pick(18, 13)
    for i, (gx, lab) in enumerate(zip(xs, ["read", "draft", "send"])):
        if i == 2: b += f'<g class="gate"><path d="M{gx} {y+up}V{y-up}" stroke="{RED}" stroke-width="{gw}" stroke-linecap="round"/></g>' + disc(gx, y + up, gw, INK)
        else: b += f'<path d="M{gx} {y+up}V{y+p.rw/2+8}M{gx} {y-p.rw/2-8}V{y-up}" stroke="{INK}" stroke-width="{gw}" stroke-linecap="round"/>'
        b += text(lab, gx, y + up + p.pick(58, 50), p.pick(36, 33), INK, "b", "middle")
    for i in range(5):
        if m and i == 4: continue
        b += f'<g class="{"out" if i == 0 else "in" if i == (3 if m else 4) else ""}"><g class="t{i}" style="transform:{f(slots[i+1])}">{envelope(0, y, w, WHITE, INK)}</g></g>'
    ps = p.pick(120, 92); py = y - up - p.pick(34, 26)
    b += person(xs[2], py, ps, RED, 'class="nod"')
    bx = xs[2] - ps / 2 - 24
    for c, t, fc in [("wait", "waiting for you", INK), ("ok", "you said yes", COBALT)]:
        tw = measure(t, p.pick(30, 27), "b") + 40
        b += f'<g class="{c}">{rect(bx - tw, py - ps*.96, tw, p.pick(56,50), fc, 14)}{text(t, bx - 20, py - ps*.96 + p.pick(38,34), p.pick(30,27), WHITE, "b", "end")}</g>'
    if m:
        b += text("AgentDock", 90, 108, 78, INK, "b") + lines(["Lets AI agents work in real", "accounts with set permissions.", "They can read and draft.", "Sending waits for a person."], 92, 168, 33, 43, INK)
    else:
        b += text("AgentDock", 160, 138, 112, INK, "b") + lines(["Lets AI agents work in real accounts with set permissions.", "They can read and draft. Sending waits for a person."], 166, 200, 34, 44, INK)
        b += text("Runs sit in a Postgres queue, so they survive a crash.", 166, 764, 25, INK)
    return svg(p.W, H, bg, b, css, "AgentDock")


# ---------------------------------------------------------------- Tacet: the expert, then the machine
def tacet(m):
    p = P(m); bg = NIGHT; H = p.pick(1000, 1200); T = 12; y = p.pick(760, 790)
    d = bend(p, p.R, p.L, y, H); w = p.pick(112, 66); top = y - p.rw / 2 - w * .65 - 4
    ex, rx = p.pick((330, 730), (146, 370)); pit = p.pick(200, 112)
    lift = p.pick(180, 108)
    # The belt moves four places, stops, and one invoice is lifted out. First half: the expert. Second: Tacet.
    go = f"translateX({-4*pit}px)"; up = f"translateY(-{lift}px)"
    css = (f"@keyframes ta{{0%{{transform:{go};opacity:1}}21%,49.9%{{transform:none;opacity:1}}50%,100%{{transform:none;opacity:0}}}}"
           f"@keyframes tb{{0%,49.9%{{transform:{go};opacity:0}}50%{{transform:{go};opacity:1}}71%,100%{{transform:none;opacity:1}}}}"
           f"@keyframes la{{0%,25%{{transform:none;opacity:1}}32%,44%{{transform:{up};opacity:1}}48%,100%{{transform:{up};opacity:0}}}}"
           f"@keyframes lb{{0%,75%{{transform:none;opacity:1}}82%,94%{{transform:{up};opacity:1}}98%,100%{{transform:{up};opacity:0}}}}"
           "@keyframes s1{0%,22%{opacity:0}25%,44%{opacity:1}48%,100%{opacity:0}}@keyframes s2{0%,72%{opacity:0}75%,94%{opacity:1}98%,100%{opacity:0}}"
           f"@keyframes rl{{0%,46%{{transform:none;opacity:0}}50%,54%{{transform:none;opacity:1}}66%,70%{{transform:translateX({rx-ex}px);opacity:1}}73%,100%{{transform:translateX({rx-ex}px);opacity:0}}}}"
           "@keyframes blinkeye{0%,92%,100%{transform:none}96%{transform:translateY(4px)}}"
           f".tb,.s2,.rl{{opacity:0}}.la{{transform:{up}}}"
           + "".join(f".{k}{{animation:{k} {T}s cubic-bezier(.45,0,.25,1) -4.6s infinite}}" for k in ["ta", "tb", "la", "lb", "s1", "s2", "rl"]) + ".rb{animation:blinkeye 4s infinite}")
    e0, e1 = p.L + p.pick(30, 18), p.W - p.L - p.pick(30, 18); f = p.pick(70, 30) / (e1 - e0)
    b = (f'<linearGradient id="g" gradientUnits="userSpaceOnUse" x1="{e0}" y1="0" x2="{e1}" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="{f:.3f}" stop-color="#fff"/><stop offset="{1-f:.3f}" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
         f'<mask id="c" maskUnits="userSpaceOnUse" x="0" y="0" width="{p.W}" height="{H}">{rect(e0, 0, e1-e0, H, "url(#g)")}</mask>')
    b += ribbon(d, p.rw, bg, (GOLD, WHITE, GOLD))
    def train(c, odd, gap, oc):
        g = "".join(sheet(rx + k * pit, top, w, WHITE, "#8E7FA0", INK) for k in range(-5, 7) if k not in (odd, gap))
        return f'<g class="{c}">{g}<g class="{oc}">{sheet(rx + odd * pit + w*.1, top - w*.1, w, PINK, NIGHT)}<g stroke="{NIGHT}" stroke-width="0">{sheet(rx + odd * pit - w*.04, top + w*.02, w, CORAL, WHITE, INK)}</g></g></g>'
    b += f'<g mask="url(#c)">{train("ta", -2, 4, "la")}{train("tb", 0, 2, "lb")}</g>'
    hy = top - w * .65 - p.pick(52, 40); ps = p.pick(140, 84)
    side = p.pick(130, 78)
    b += person(ex + side, hy, ps, GOLD) + robot(rx + side, hy, ps * .9, SKY, NIGHT, 'class="rb"')
    def say(cls, x, yy, rows, fc, tc, s, anchor="start"):
        tw = max(measure(r, s, "b") for r in rows) + 36; x -= tw / 2
        return f'<g class="{cls}">{rect(x, yy, tw, len(rows)*s*1.25+22, fc, 12)}{lines(rows, x+18, yy+s+10, s, s*1.25, tc, "b")}</g>'
    sy = hy - ps * 1.28 - p.pick(60, 78)
    if m:
        b += say("s1", 224, sy, ["Why? They", "bill twice"], GOLD, NIGHT, 26) + say("rl", 224, sy, ["Rule: hold", "double bills"], WHITE, NIGHT, 26) + say("s2", 430, sy, ["Billed twice.", "Holding it."], SKY, NIGHT, 26)
        b += text("Tacet", 38, 120, 104, WHITE, "b") + lines(["When an expert does something", "it didn't expect, it asks why.", "The answer becomes a rule,", "tested on past cases."], 40, 180, 32, 42, WHITE)
        b += text("the expert", ex + 40, y + 58, 28, GOLD, anchor="middle") + text("then Tacet", rx + 50, y + 58, 28, SKY, anchor="middle")
        b += lines(["One answer took a sample ledger", "from 96% to 100% correct."], 92, 940, 31, 42, WHITE)
    else:
        b += say("s1", ex + side, sy + 8, ["Why? They bill twice"], GOLD, NIGHT, 28) + say("rl", ex + side, sy + 8, ["Rule: hold double bills"], WHITE, NIGHT, 28) + say("s2", rx + side, sy + 8, ["Billed twice. Holding it."], SKY, NIGHT, 28)
        b += text("Tacet", 60, 138, 116, WHITE, "b") + lines(["When an expert does something it didn't expect, Tacet asks", "why. The answer becomes a rule, tested on past cases."], 64, 198, 34, 44, WHITE)
        b += text("first, the expert", ex + 60, y + 70, 31, GOLD, anchor="middle") + text("then Tacet", rx + 60, y + 70, 31, SKY, anchor="middle")
        b += text("On a sample ledger, one answer took it from 96% to 100% correct.", 164, 920, 31, WHITE)
    return svg(p.W, H, bg, b, css, "Tacet")


# ---------------------------------------------------------------- software-world-model
SK = [("find_record", "Find a record"), ("count_report", "Count"), ("edit_field", "Edit a field"),
      ("bulk_mark_sent", "Bulk update"), ("create_client", "Create a client"), ("record_payment", "Record a payment"),
      ("create_invoice", "Create an invoice"), ("cross_record_calc", "Total records"),
      ("composite_pay_oldest", "All three in a row")]
NAVY, DIM = "#122163", "#5468BC"


def swm(m):
    p = P(m); bg = NAVY; ep = data("episodes"); H = p.pick(1200, 1740); T = 10
    d = f"M{p.R} 0V{H}"; b = ribbon(d, p.rw, bg, (WHITE, GOLD, WHITE)) + beads(d, p.pick(11, 6), 200, 2.4, CORAL)
    css = (f"@keyframes a{{0%,14%{{opacity:0}}18%,94%{{opacity:1}}100%{{opacity:0}}}}@keyframes b{{0%,40%{{opacity:0}}44%,94%{{opacity:1}}100%{{opacity:0}}}}"
           f".a{{animation:a {T}s -5s infinite}}.b{{animation:b {T}s -5s infinite}}")
    # two tables: before and after one request
    x0 = p.pick(64, 40); tw = p.pick(440, 464); rh = p.pick(50, 44); ty = p.pick(326, 430)
    rows = [("invoice", "2026/00126", "2026/00126", ""), ("reference", "PO-28703", "PO-99292", "a"), ("total", "$3,400", "$3,400", ""), ("payment", "paid", "undone", "b")]
    def table(x, y, after):
        g = text("after the agent said done" if after else "the invoice before", x, y - 16, 26, WHITE, "b") + rect(x, y, tw, rh * 4, WHITE, 10)
        for i, (k, v0, v1, c) in enumerate(rows):
            yy = y + i * rh
            if i: g += f'<path d="M{x+14} {yy}H{x+tw-14}" stroke="#C9D0F0" stroke-width="2"/>'
            g += text(k, x + 22, yy + rh * .67, 27, "#56639F")
            if after and c:
                g += text(v0, x + tw - 22, yy + rh * .67, 28, NAVY, "b", "end")
                f = GOLD if c == "a" else CORAL; r = 'M%s %s' % (x, yy)
                g += f'<g class="{c}">{rect(x, yy, tw, rh, f, 10)}{text(k, x+22, yy+rh*.67, 27, NAVY)}{text(v1, x+tw-22, yy+rh*.67, 28, NAVY, "b", "end")}</g>'
            else: g += text(v0, x + tw - 22, yy + rh * .67, 28, NAVY, "b", "end")
        return g
    if m:
        b += lines(["Software", "World Model"], 38, 96, 68, 70, WHITE, "b") + lines(["Checks what an AI agent really", "changed, by comparing the", "whole database before and after"], 40, 218, 31, 41, WHITE)
        b += table(x0, ty, 0) + table(x0, ty + 250, 1); ey = ty + 250 + rh * 4
        b += f'<g class="a">{disc(x0+10, ey+32, 10, GOLD)}{text("asked for", x0+30, ey+41, 27, GOLD, "b")}</g><g class="b">{disc(x0+200, ey+32, 10, CORAL)}{text("not asked for", x0+220, ey+41, 27, CORAL, "b")}</g>'
        cy = ey + 106
    else:
        b += text("Software World Model", 58, 112, 76, WHITE, "b") + lines(["A benchmark that checks what an AI agent really changed,", "by comparing the whole database before and after."], 64, 174, 34, 44, WHITE)
        x1 = 590; ay = ty + rh * 2
        b += table(x0, ty, 0) + table(x1, ty, 1) + f'<path d="M{x0+tw+16} {ay}H{x1-18}M{x1-34} {ay-14}L{x1-18} {ay}L{x1-34} {ay+14}" fill="none" stroke="{WHITE}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
        ey = ty + rh * 4
        b += f'<g class="a">{disc(x1+10, ey+34, 10, GOLD)}{text("asked for", x1+30, ey+43, 27, GOLD, "b")}</g><g class="b">{disc(x1+214, ey+34, 10, CORAL)}{text("not asked for", x1+234, ey+43, 27, CORAL, "b")}</g>'
        cy = ey + 130
    b += text("332 of 635 test runs did the job cleanly" if not m else "332 of 635 runs were clean", x0, cy, p.pick(32, 28), WHITE, "b")
    bx = p.pick(314, 40); bw = (p.pick(904, 514) - bx) / 72; rowh = p.pick(38, 62); bh = p.pick(24, 26); yy = cy + p.pick(34, 50)
    tot = {k: sum(v.count(k) for v in ep.values()) for k in "SCIFX"}; assert sum(tot.values()) == 635
    P_ = {"S": "", "C": "", "F": "", "X": ""}
    for key, lab in SK:
        s = "".join(sorted(ep[key], key="SCIFX".index)).replace("I", "C")
        b += text(lab, x0, yy + (bh - 5 if not m else -8), p.pick(26, 25), WHITE) + text(f"{s.count(chr(83))} of {len(s)}", p.pick(1034, 514), yy + (bh - 5 if not m else -8), p.pick(26, 25), WHITE, "b", "end")
        for i, v in enumerate(s):
            P_[v] += f"M{n(bx+(i+.5)*bw)} {n(yy+bh)}v-{n(bh)}"
        yy += rowh
    for v, c in [("S", WHITE), ("C", GOLD), ("F", CORAL), ("X", DIM)]: b += f'<path d="{P_[v]}" stroke="{c}" stroke-width="{n(bw*.66)}"/>'
    yy += p.pick(22, 4)
    for i, (c, t) in enumerate([(WHITE, f"{tot['S']} did the job cleanly"), (GOLD, f"{tot['C']+tot['I']} did it, but changed something else"),
                                (CORAL, f"{tot['F']} said done when it wasn't"), (DIM, f"{tot['X']} failed and didn't claim to finish")]):
        kx, ky = p.pick((x0 + i % 2 * 470, yy + i // 2 * 42), (x0, yy + i * 41)); b += rect(kx, ky - 8, 16, 24, c, 2) + text(t, kx + 30, ky + 13, p.pick(27, 25), WHITE)
    print("swm bottom", yy + p.pick(64, 140), "of", H)
    return svg(p.W, H, bg, b, css, "Software World Model")


# ---------------------------------------------------------------- orca: the ribbon is the call
DEEP, SEA, FOAM = "#0B5166", "#07384A", "#BFE6E4"


def orca(m):
    p = P(m); bg = DEEP; H = p.pick(1200, 1740); calls = data("orca_calls")
    held = [c[2] for c in calls if c[1] == "S01" and c[0] != "BP"]; assert (len(held), sum(v > 0 for v in held)) == (253, 240)
    sil = open(os.path.join(HERE, "data", "orca.svg")).read(); sil = sil[sil.index("<g"):sil.rindex("</svg>")].replace("#3d5560", "#5B8794").replace("#f3f1e8", WHITE).replace('fill="#000"', f'fill="{INK}"')
    sw = p.pick(.62, .46); wx, wy = p.pick((166, 320), (92, 400))
    css = ("@keyframes swim{0%,100%{transform:translateY(0) rotate(-1.2deg)}50%{transform:translateY(16px) rotate(1deg)}}.sw{transform-box:fill-box;transform-origin:center;animation:swim 7s ease-in-out infinite}"
           "@keyframes snd{from{stroke-dashoffset:0}to{stroke-dashoffset:-46}}.snd{animation:snd 1.1s linear infinite}")
    b = f'<g class="sw"><g transform="translate({n(wx+1000*sw)} {wy}) scale(-{sw} {sw})">{sil}</g></g>'
    # two tones at once: the upper one dies away, the lower one carries on
    css += "@keyframes vu{0%,100%{transform:scaleY(1)}50%{transform:scaleY(.55)}}.vu{transform-box:fill-box;transform-origin:center;animation:vu .9s ease-in-out infinite}"
    def tone(x, y, w, hh, col, fade):
        st = p.pick(17, 15); k = int(w / st); g = ""
        for i in range(k):
            a = (.55 + .45 * abs(math.sin(i * 1.9))) * ((1 - i / (k * .72)) if fade else 1)
            if a > .03: g += f'<path class="vu" style="animation-delay:-{i*.13%.9:.2f}s" d="M{n(x+i*st)} {n(y-hh*a/2)}v{n(hh*a)}" stroke="{col}" stroke-width="{p.pick(9,8)}" stroke-linecap="round"/>'
            elif fade: g += disc(x + i * st, y, 2.5, col)
        return g
    if m:
        yu, yl = wy + 300, wy + 412; yy = wy + 496
        d = f"M{p.L} 0V{yy-36}A36 36 0 0 0 {p.L+36} {yy}H{p.R-36}A36 36 0 0 1 {p.R} {yy+36}V{H}"
        b += tone(98, yu, 470, 74, GOLD, 1) + tone(98, yl, 470, 60, WHITE, 0)
        b += text("upper tone seems to stop first", 560, yu - 48, 26, GOLD, anchor="end") + text("lower tone carries on", 560, yl - 42, 26, WHITE, anchor="end")
        b += ribbon(d, p.rw, bg, (FOAM, SEA, WHITE)) + beads(d, 6, 150, 2, CORAL); base = yy + 14
    else:
        yl = 700; d = f"M{p.L} 0V{yl-60}A60 60 0 0 0 {p.L+60} {yl}H{p.R-60}A60 60 0 0 1 {p.R} {yl+60}V{H}"
        b += tone(820, 420, 320, 96, GOLD, 1) + tone(820, 574, 320, 72, WHITE, 0)
        b += text("upper tone seems to stop first", 1140, 350, 26, GOLD, anchor="end") + text("lower tone carries on", 1140, 520, 26, WHITE, anchor="end")
        b += ribbon(d, p.rw, bg, (FOAM, SEA, WHITE)) + beads(d, 11, 210, 2.2, CORAL); base = yl + 25
    # 253 held-back calls, one bubble each
    import collections
    bins = collections.defaultdict(list)
    lo, hi = -12, 38; hx, hw = p.pick((190, 850), (70, 450)); st = p.pick(1, 2); r = p.pick(7.2, 7)
    for v in sorted(held): bins[math.floor(max(lo, min(hi - .01, v)) / st)].append(v)
    nb = (hi - lo) / st; px = hw / nb; by = H - p.pick(116, 190); tall = max(map(len, bins.values())); rp = 2 * r + p.pick(1, .6)
    pos, neg = [], []
    for k, vs in bins.items():
        for j, v in enumerate(vs): (pos if v > 0 else neg).append((hx + (k * st - lo) / st * px + px / 2, by - r - j * rp))
    # a bin can straddle zero only if it starts below it, so split colours by value
    zx = hx + (0 - lo) / st * px
    b += f'<path d="M{hx} {by+4}H{hx+hw}" stroke="{FOAM}" stroke-width="4"/><path d="M{n(zx)} {by+4}v-{n(tall*rp+14)}" stroke="{FOAM}" stroke-width="3" stroke-dasharray="3 8"/>'
    b += dots(pos, r, WHITE) + dots(neg, r, CORAL)
    for v in (-10, 0, 10, 20, 30):
        tx = hx + (v - lo) / (hi - lo) * hw
        b += f'<path d="M{n(tx)} {by+4}v9" stroke="{FOAM}" stroke-width="3"/>' + text(f"{v:+d} dB" if v else "0", tx, by + p.pick(38, 36), p.pick(23, 21), FOAM, anchor="middle")
    print("orca hist height", tall * rp, "top", by - tall * rp, "base", base)
    if m:
        b += lines(["Inside an", "orca call"], 90, 108, 82, 80, WHITE, "b") + lines(["Does the upper tone fade first?", "Measured at one underwater", "microphone, tested at two more."], 92, 246, 31, 41, WHITE)
        b += lines(["240 of 253", "calls"], 92, base + 82, 46, 52, GOLD, "b")
        b += text("didn't", zx - 12, by + 70, 25, CORAL, anchor="end") + text("upper tone faded more", zx + 12, by + 70, 25, WHITE)
        b += lines(["One bubble per call. In a different call,", "used as a comparison, 50 of 108 did."], 40, by + 118, 25, 34, FOAM)
    else:
        b += text("Inside an orca call", 162, 128, 94, WHITE, "b") + lines(["Does the upper tone of this call fade before the lower one? I picked a", "measure at one underwater microphone, then tested it at two others."], 166, 188, 31, 41, WHITE)
        b += lines(["240 of 253", "calls"], 64, 800, 45, 50, GOLD, "b") + lines(["had the upper tone fade", "more. In a different call,", "used as a comparison,", "50 of 108 did."], 66, 900, 26, 34, FOAM)
        b += text("didn't", zx - 14, by + 78, 27, CORAL, anchor="end") + text("upper tone faded more", zx + 14, by + 78, 27, WHITE)
    return svg(p.W, H, bg, b, css, "Inside an orca call")


# ---------------------------------------------------------------- ACHP
def achp(m):
    p = P(m); bg = PINK; H = p.pick(800, 1000); d = bend(p, p.R, p.L, H - p.pick(90, 70), H)
    css = ("@keyframes dup{0%,30%{opacity:1}52%,92%{opacity:0}100%{opacity:1}}"
           + "".join(f".d{i}{{animation:dup 8s {(11-i)*.09-4:.2f}s infinite}}" for i in range(1, 12)))
    b = ribbon(d, p.rw, bg, (INK, RED, INK)) + beads(d, p.pick(11, 6), p.pick(210, 150), 2.6, COBALT)
    # 875 county markets, one dot each
    cw, cp = p.pick((59, 16.4), (40, 11.8)); cx, cy = p.pick((72, 268), (46, 342)); dr = p.pick(6.6, 4.7)
    pts = [(cx + i % cw * cp, cy + i // cw * cp) for i in range(875)]
    b += dots(pts[:493], dr, COBALT) + dots(pts[493:], dr, WHITE)
    # one enrollment record and its eleven copies
    w, g = p.pick((48, 80), (34, 41)); rx, ry = p.pick((92, 640), (59, 788))
    for i in range(11, -1, -1):
        x = rx + i * g
        rec = sheet(x, ry, w, WHITE, RED, RED) if i == 0 else sheet(x, ry, w, INK, PINK, PINK)
        b += rec if i == 0 else rect(x - w/2, ry - w*.65, w, w * 1.3, "none", 3, f'stroke="{INK}" stroke-width="3"') + f'<g class="d{i}">{rec}</g>'
    if m:
        b += lines(["Medicare", "analysis"], 38, 106, 82, 80, INK, "b") + lines(["Where a group of nonprofit health", "plans is ahead on cost: 493 of", "875 county markets (blue)."], 40, 236, 30, 38, INK)
        b += lines(["First I had to catch an error: our", "data counted each enrollment 12 times."], 40, 692, 26, 35, INK)
    else:
        b += text("Medicare analysis", 58, 132, 98, INK, "b") + text("Where a group of nonprofit health plans is ahead on cost:", 64, 188, 33, INK) + text("493 of 875 county markets", 64, 232, 33, COBALT, "b")
        b += text("First I had to catch an error: our data counted each enrollment 12 times.", 64, 582, 28, INK)
    return svg(p.W, H, bg, b, css, "Medicare analysis for ACHP")


# ---------------------------------------------------------------- OpsPilot
QN = {"technical_product_support": "Technical", "customer_general": "General", "billing_and_payments": "Billing",
      "service_outages_and_maintenance": "Outages", "returns_and_exchanges": "Returns", "sales_and_pre_sales": "Sales", "human_resources": "HR"}
PINE, MOSS = "#083D2F", "#4E9A80"


def opspilot(m):
    p = P(m); bg = PINE; q = data("tickets"); H = p.pick(1200, 1480); pit = p.pick(7.9, 7.9); rr = pit * .42
    rows = p.pick(54, 78); floor = H - p.pick(150, 186); x = p.pick(176, 94); gap = p.pick(73, 14); cut = p.pick(14, 12)
    d = f"M{p.L} 0V{H}"; b2 = ""; tracks = []; tot = [0, 0, 0]; line = []
    for k in QN:
        t = q[k]; nc = math.ceil(len(t) / rows); sure = [z for z in t if z[0] >= .8]; rest = [z for z in t if z[0] < .8]
        ok, bad, hum = [], [], []
        for j, (c, o) in enumerate(sorted(sure, key=lambda z: -z[1])): (ok if o else bad).append((x + j % nc * pit, floor - j // nc * pit))
        hb = floor - math.ceil(len(sure) / nc) * pit - cut
        for j, _ in enumerate(rest): hum.append((x + j % nc * pit, hb - j // nc * pit))
        tot = [tot[0] + len(ok), tot[1] + len(bad), tot[2] + len(hum)]
        b2 += dots(ok, rr, WHITE) + dots(bad, rr, CORAL) + dots(hum, rr, MOSS)
        wq = (nc - 1) * pit; tracks.append((x + wq / 2, hb - math.ceil(len(rest) / nc) * pit - 8, len(t), k, x, wq)); x += wq + gap + pit
    assert sum(tot) == 3563; print("opspilot", tot, "right", x - gap, "of", p.W)
    y0 = p.pick(360, 420); sp = p.pick(13, 10); rad = p.pick(40, 22); cols = [WHITE, GOLD, PINK, SKY, CORAL, GOLD, WHITE]; b = ""
    for i, (tx, ty, cnt, k, qx, wq) in enumerate(tracks):
        yy = y0 + (6 - i) * sp; dd = f"M{n(p.L+p.rw/2)} {yy}H{n(tx-rad)}A{rad} {rad} 0 0 1 {n(tx)} {yy+rad}V{n(ty)}"
        b += f'<path d="{dd}" fill="none" stroke="{cols[i]}" stroke-width="{p.pick(5,4)}"/>'; g = max(26, min(420, 60000 / cnt))
        b += beads(dd, p.pick(7, 5.5), g, round(g / p.pick(190, 130), 2), cols[i])
    b = ribbon(d, p.rw, bg, (WHITE, GOLD, WHITE)) + beads(d, p.pick(11, 6), 60, .6, WHITE) + b + b2
    for i, (tx, ty, cnt, k, qx, wq) in enumerate(tracks):
        if m and i > 1: continue
        b += text(QN[k], qx - rr if i < 3 else tx, floor + p.pick(36, 34), p.pick(22, 24), WHITE, anchor="start" if i < 3 else "middle")
    if m: b += text("+ 5 more", 566, floor + 34, 24, WHITE, anchor="end")
    key = [(WHITE, f"{tot[0]:,} routed right"), (CORAL, f"{tot[1]} routed wrong"), (MOSS, f"{tot[2]:,} sent to a person")]
    for i, (c, t) in enumerate(key):
        kx, ky = p.pick(([180, 486, 774][i], floor + 92), (104, floor + 72 + i * 34)); b += disc(kx, ky, 9, c) + text(t, kx + 20, ky + 9, p.pick(26, 25), WHITE)
    if m: b += text("OpsPilot", 90, 108, 90, WHITE, "b") + lines(["Sorts support tickets into seven", "queues and passes the unclear", "ones to a person. 74% right on", "3,563 tickets it had never seen;", "85% on the ones it routed."], 92, 166, 31, 41, WHITE)
    else: b += text("OpsPilot", 162, 132, 110, WHITE, "b") + lines(["Sorts support tickets into seven queues and passes unclear ones", "to a person. It got 74% right on 3,563 tickets it had never seen,", "and 85% right on the ones it routed itself."], 166, 192, 32, 42, WHITE)
    return svg(p.W, H, bg, b, "", "OpsPilot")


# ---------------------------------------------------------------- callswap
LILAC = "#C9BBF2"


def callswap(m):
    p = P(m); bg = LILAC; H = p.pick(800, 1060); t = data("sealed"); d = bend(p, p.L, p.R, H - p.pick(90, 70), H)
    css = "@keyframes fill{0%{transform:scaleX(0)}16%,90%{transform:none}100%{transform:scaleX(0)}}.f{transform-box:fill-box;transform-origin:left;animation:fill 9s cubic-bezier(.4,0,.1,1) infinite}"
    b = ribbon(d, p.rw, bg, (INK, RED, INK)) + beads(d, p.pick(11, 6), p.pick(210, 150), 2.6, COBALT)
    ds = [("sms_spam", "Spam texts"), ("clinc150", "Assistant"), ("banking77", "Banking"), ("massive", "Voice")]
    bw, bh, gp = p.pick((200, 30, 12), (210, 28, 11))
    for i, (k, lab) in enumerate(ds):
        x, y = p.pick((170 + i * 246, 438), (92 + i % 2 * 250, 494 + i // 2 * 230)); three = [z for z in t if z[0] == k]
        b += text(lab, x, y - 22, 30, INK, "b")
        for j, (_, mod, cov, ver) in enumerate(three):
            yy = y + j * (bh + gp); b += rect(x, yy, bw, bh, "#E6DDFB", 5) + rect(x, yy, bw * cov, bh, COBALT if ver == "PASS" else INK, 5, f'class="f" style="animation-delay:{-6+.12*(i*3+j):.2f}s"')
        b += f'<path d="M{n(x+bw*.7)} {y-10}V{n(y+3*bh+2*gp+10)}" stroke="{RED}" stroke-width="5" stroke-linecap="round"/>'
        np = sum(z[3] == "PASS" for z in three); b += text(f"{np} of 3 passed", x, y + 3 * bh + 2 * gp + 40, 26, COBALT if np else INK)
    if m:
        b += text("CallSwap", 90, 108, 86, INK, "b") + lines(["Tests whether a small, cheap", "model could take over some of", "your AI calls before you switch"], 92, 168, 32, 42, INK)
        b += lines(["Three small models per task.", "Red line: the 70% it must handle.", "Blue: passed, 99% agreement."], 92, 324, 26, 36, INK)
    else:
        b += text("CallSwap", 162, 132, 108, INK, "b") + lines(["Tests whether a small, cheap model could take over some of your", "AI calls, before you switch. In 9 of these 12 tests the answer was no."], 166, 194, 32, 42, INK)
        b += lines(["Three small models per task: keywords, embeddings, fine-tuned. Bar: calls it", "could handle. Red: the 70% it needs. Blue: passed, agreeing 99% of the time."], 166, 304, 26, 35, INK)
    return svg(p.W, H, bg, b, css, "CallSwap")


# ---------------------------------------------------------------- localddi: one capsule per pair
def localddi(m):
    p = P(m); bg = MILK; H = p.pick(800, 1140); q = data("pairs"); assert q == {"testable": 793, "listed": 721}
    d = bend(p, p.R, p.L, H - p.pick(90, 70), H)
    b = ribbon(d, p.rw, bg, (COBALT, RED, COBALT)) + beads(d, p.pick(11, 6), p.pick(210, 150), 2.4, INK)
    nx = p.pick(53, 26); px, py = p.pick((18.2, 17), (17.6, 15)); x0, y0 = p.pick((70, 394), (54, 520)); w, h = p.pick((5.2, 8.5), (5.4, 8))
    l = r_ = o = ""
    for i in range(793):
        k = i if i < 721 else i - 721 + math.ceil(721 / nx) * nx; x, y = x0 + k % nx * px, y0 + k // nx * py + (p.pick(8, 9) if i >= 721 else 0)
        if i < 721: l += f"M{n(x)} {n(y)}h{n(w)}"; r_ += f"M{n(x)} {n(y)}h.01"
        else: o += f"M{n(x)} {n(y)}h{n(w)}"
    b += f'<g fill="none" stroke-width="{h}" stroke-linecap="round"><path d="{l}" stroke="{COBALT}"/><path d="{r_}" stroke="{RED}"/><path d="{o}" stroke="#4A4560"/><path d="{o}" stroke="{bg}" stroke-width="{h-4}"/></g>'
    css = "@keyframes rock{0%,100%{transform:rotate(-5deg)}50%{transform:rotate(5deg)}}.pl{transform-box:fill-box;transform-origin:center;animation:rock 5s ease-in-out infinite}"
    def pill(x, y, a, c1, c2, s):
        return f'<g class="pl" style="animation-delay:-{abs(a)/30:.1f}s"><g transform="translate({x} {y}) rotate({a})" fill="none" stroke-linecap="round" stroke-width="{s}"><path d="M{-s*.75} 0H{s*.75}" stroke="{c2}"/><path d="M{-s*.75} 0H-1" stroke="{c1}"/><path d="M-1 0h2" stroke="{c1}" stroke-linecap="butt"/></g></g>'
    if m:
        b += text("localddi", 38, 112, 92, INK, "b") + lines(["Checks whether two drugs", "are known to interact, on your", "own machine. Fills in for a US", "government service that closed."], 40, 172, 32, 42, INK)
        b += lines(["793 high-priority drug pairs.", "721 found, 72 missed (empty)."], 40, 424, 28, 38, INK, "b") + text("For research, not for clinical use.", 92, 1030, 26, INK)
    else:
        b += text("localddi", 58, 138, 112, INK, "b") + lines(["Checks whether two drugs are known to interact, on your own", "machine. It fills in for a free US government service that closed."], 64, 200, 33, 43, INK)
        b += pill(800, 92, -32, RED, GOLD, 58) + pill(930, 92, 34, COBALT, SKY, 58)
        b += text("793 high-priority drug pairs, one capsule each: 721 found, 72 missed (empty)", 64, 346, 27, INK) + text("For research, not clinical use.", 164, 776, 25, INK)
    return svg(p.W, H, bg, b, css, "localddi")


# ---------------------------------------------------------------- Vibe Curator: the ribbon is the frame
def vibe(m):
    p = P(m); bg = "#191320"; H = p.pick(1000, 800); T = 20; names = [("cat", "A cat asleep on a windowsill while it rains"), ("balloons", "A hot air balloon festival at sunrise"), ("windmill", "A windmill in a field of wheat"), ("orbit", "A space station orbiting Earth")]
    t, bt = p.pick((290, 880), (350, 690)); r = p.pick(60, 36); l, rr = p.L, p.R
    d = f"M{l} 0V{t-r}A{r} {r} 0 0 0 {l+r} {t}H{rr-r}A{r} {r} 0 0 1 {rr} {t+r}V{bt-r}A{r} {r} 0 0 1 {rr-r} {bt}H{l+r}A{r} {r} 0 0 0 {l} {bt+r}V{H}"
    css = f"@keyframes sc{{0%,22%{{opacity:1}}25%,97%{{opacity:0}}100%{{opacity:1}}}}.sc{{animation:sc {T}s infinite}}" + "@media (prefers-reduced-motion:reduce){.sc{opacity:0}.sc0{opacity:1}}"
    g = p.rw / 2 + p.pick(8, 6); x, y, w, h = l - p.rw / 2, t + g, rr - g - l + p.rw / 2, bt - t - 2 * g
    b = f'<clipPath id="f">{rect(x, y, w, h, "#000", p.pick(24, 14))}</clipPath>'
    for i, (nm, pr) in enumerate(names):
        s = p.pick(30, 23); pw = measure(pr, s) + 44
        b += f'<g class="sc sc{i}" style="opacity:{int(i==0)};animation-delay:{i*T/4-T if i else 0:g}s">{image(nm, x, y, w, h, chr(99)+"lip-path="+chr(34)+"url(#f)"+chr(34))}{rect(x+p.pick(24,10), y+h-s*2.5, pw, s*1.8, bg, 10)}{text(pr, x+p.pick(46,32), y+h-s*1.28, s, WHITE)}</g>'
    b += ribbon(d, p.rw, bg, (GOLD, CORAL, GOLD)) + beads(d, p.pick(11, 6), p.pick(210, 150), 2.4, WHITE)
    if m: b += lines(["Vibe Curator"], 90, 104, 68, 70, WHITE, "b") + lines(["Describe a scene. An AI agent", "writes it as a live program you", "can keep editing. These are", "real results."], 92, 160, 31, 41, WHITE)
    else: b += text("Vibe Curator", 160, 124, 94, WHITE, "b") + text("Describe a scene, and an AI agent writes it as a live program", 166, 178, 31, WHITE) + text("you can open and change. All four scenes here are real results.", 166, 218, 31, WHITE)
    return svg(p.W, H, bg, b, css, "Vibe Curator")


# ---------------------------------------------------------------- Mythloom
def mythloom(m):
    p = P(m); bg = "#2B1D3F"; H = p.pick(1000, 1000); W = data("worlds"); T = 10; gy = H - p.pick(90, 70); d = bend(p, p.L, p.R, gy, H)
    css = (f"@keyframes w{{0%,49.9%{{opacity:1}}50%,100%{{opacity:0}}}}.w{{animation:w {T}s step-end infinite}}"
           "@keyframes hop{0%,100%{transform:none}50%{transform:translateY(-8px)}}.hop{animation:hop .9s steps(2) infinite}@media (prefers-reduced-motion:reduce){.w1{opacity:0}}")
    x, y, w, h = p.pick((166, 262, 970, 492), (92, 320, 474, 480)); sp = p.pick(6, 5); b = ""
    def sprite(s, pal, sx, sy):
        by = {}
        for j, row in enumerate(s):
            for i, ch in enumerate(row[:16]):
                if ch not in ". ": by[pal[int(ch, 16)]] = by.get(pal[int(ch, 16)], "") + f"M{sx+i*sp} {n(sy+j*sp)}h{sp}v{sp}h-{sp}z"
        return "".join(f'<path d="{v}" fill="{c}"/>' for c, v in by.items())
    for i, (img, k) in enumerate([("glass", 2), ("moths", 0)]):
        o = W[k]; s = p.pick(28, 25); pr = "“" + o["theme"] + "”"; rows = _wrap(pr, w - 60, s)
        g = image(img, x, y, w, h, 'style="image-rendering:pixelated"') + rect(x, y, w, len(rows) * s * 1.3 + 24, "#120B1E") + lines(rows, x + 22, y + s + 10, s, s * 1.3, GOLD)
        for j, sprt in enumerate(o["sprites"][:p.pick(7, 5)]):
            g += f'<g class="hop" style="animation-delay:-{j*.23:.2f}s" shape-rendering="crispEdges">{sprite(sprt, o["palette"], p.pick(190, 96) + j * p.pick(134, 94), gy - p.rw/2 - sp*16 - 2)}</g>'
        b += f'<g class="w w{i}" style="animation-delay:-{(2-i)%2*T/2:g}s">{g}</g>'
    b += rect(x - 4, y - 4, w + 8, h + 8, "none", 8, f'stroke="{GOLD}" stroke-width="7"')
    b += ribbon(d, p.rw, bg, (GOLD, "#A86BD4", GOLD)) + beads(d, p.pick(11, 6), p.pick(210, 150), 2.4, WHITE)
    if m: b += text("Mythloom", 90, 108, 86, WHITE, "b") + lines(["Type one line and play the world", "Claude makes from it: the map,", "the monsters and the music."], 92, 168, 31, 41, WHITE)
    else: b += text("Mythloom", 160, 126, 98, WHITE, "b") + lines(["Type one line and play the world Claude makes from it: the map,", "the monsters and the music. The rules stay in ordinary code."], 166, 182, 31, 41, WHITE)
    return svg(p.W, H, bg, b, css, "Mythloom")


def _wrap(s, w, size, f="m"):
    out, cur = [], ""
    for t in s.split():
        c = (cur + " " + t).strip()
        if measure(c, size, f) > w and cur: out.append(cur); cur = t
        else: cur = c
    return out + [cur]


def end(m):
    p = P(m); bg = RED; H = p.pick(600, 700); y = p.pick(430, 560); r = p.pick(60, 36); bw, bh = p.pick((330, 108), (280, 92)); bx = p.W - p.pick(64, 40) - bw
    d = f"M{p.L} 0V{y-r}A{r} {r} 0 0 0 {p.L+r} {y}H{bx+20}"; x = p.pick(176, 94)
    css = "@keyframes nudge{0%,70%,100%{transform:none}80%{transform:translateX(10px)}}.n{animation:nudge 4s ease-in-out infinite}"
    b = ribbon(d, p.rw, bg, (WHITE, GOLD, WHITE)) + beads(d, p.pick(11, 6), p.pick(210, 150), 2.4, NIGHT)
    b += f'<g class="n">{rect(bx, y-bh/2, bw, bh, WHITE, n(bh/2))}{text("Email me", bx+bw/2, y+p.pick(18,15), p.pick(52,43), RED, "b", "middle")}</g>'
    if m: b += lines(["I'm looking for", "my next role"], x, 108, 58, 64, WHITE, "b") + lines(["Applied AI, forward-deployed,", "GTM engineering or data.", "San Francisco, and happy", "to relocate."], x + 2, 250, 33, 44, WHITE)
    else: b += text("I'm looking for my next role", x - 4, 138, 64, WHITE, "b") + lines(["Applied AI, forward-deployed, GTM engineering or data.", "Based in San Francisco, and happy to relocate."], x, 204, 36, 48, WHITE)
    return svg(p.W, H, bg, b, css, "Email Shubham")


PLATES = [hero, swm, taset, agentdock, tacet, orca, achp, opspilot, callswap, localddi, vibe, mythloom, end]
if __name__ == "__main__":
    for f_ in os.listdir(OUT): os.remove(os.path.join(OUT, f_))
    for f in PLATES:
        for m in (0, 1):
            s = f(m); name = f"{f.__name__}{'-phone' if m else ''}.svg"; open(os.path.join(OUT, name), "w").write(s)
            print(f"{name:24}{len(s)//1024:5} KB")
