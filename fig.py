"""Small SVG drawing helper used by ```fig blocks in the lesson files."""
import math, html

NS = {k: getattr(math, k) for k in ("sin", "cos", "tan", "pi", "sqrt", "exp", "log", "log2", "e", "atan2", "radians")}

def draw(code, caption=""):
    st = dict(x0=0, x1=10, y0=0, y1=6, w=460, k=None)
    out = []
    def view(x0, x1, y0, y1, w=460, h=None):
        st.update(x0=x0, x1=x1, y0=y0, y1=y1, w=w)
        st["kx"] = w / (x1 - x0)
        st["h"] = h or w * (y1 - y0) / (x1 - x0)
        st["ky"] = st["h"] / (y1 - y0)
    def P(x, y):
        return (x - st["x0"]) * st["kx"], (st["y1"] - y) * st["ky"]
    def f(*v):
        return " ".join(f"{a:.1f}" for a in v)
    def seg(x1, y1, x2, y2, c="ink", d=False, w=2):
        a, b = P(x1, y1), P(x2, y2)
        out.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" class="f-{c}" stroke-width="{w}"{" stroke-dasharray=\"5 5\"" if d else ""}/>')
    def arrow(x1, y1, x2, y2, c="acc", w=2):
        a, b = P(x1, y1), P(x2, y2)
        t = math.atan2(b[1] - a[1], b[0] - a[0]); n = max(9, 3 * w)   # the head grows with the line
        seg(x1, y1, x2 - n * .7 * math.cos(t) / st["kx"], y2 + n * .7 * math.sin(t) / st["ky"], c, w=w)
        pts = [(b[0] - n * math.cos(t + s), b[1] - n * math.sin(t + s)) for s in (.45, -.45)]
        out.append(f'<polygon points="{f(*b)} {f(*pts[0])} {f(*pts[1])}" class="fill-{c}"/>')
    def poly(pts, c="acc", fill=True, d=False):
        s = " ".join(f(*P(*p)) for p in pts)
        out.append(f'<polygon points="{s}" class="f-{c}{" tint" if fill else " none"}" stroke-width="2"{" stroke-dasharray=\"5 5\"" if d else ""}/>')
    def circ(x, y, r, c="acc", fill=False, hollow=False):
        a = P(x, y)
        out.append(f'<ellipse cx="{a[0]:.1f}" cy="{a[1]:.1f}" rx="{r*st["kx"]:.1f}" ry="{r*st["ky"]:.1f}" class="f-{c}{" hollow" if hollow else " tint" if fill else " none"}" stroke-width="2"/>')
    def arc(x, y, r, a0, a1, c="acc", w=2):
        pts = [P(x + r * math.cos(math.radians(a0 + (a1 - a0) * i / 40)), y + r * math.sin(math.radians(a0 + (a1 - a0) * i / 40))) for i in range(41)]
        out.append(f'<polyline points="{" ".join(f(*p) for p in pts)}" class="f-{c} none" stroke-width="{w}"/>')
    def label(x, y, t, c="ink", a="middle", b=False, s=14):
        p = P(x, y)
        out.append(f'<text x="{p[0]:.1f}" y="{p[1]+s*.35:.1f}" text-anchor="{a}" class="t-{c}" font-size="{s}"{" font-weight=\"600\"" if b else ""}>{html.escape(str(t))}</text>')
    def pt(x, y, t="", c="acc", dx=0, dy=0, hollow=False, a="middle"):
        p = P(x, y)
        out.append(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="4.5" class="{"hollow f-"+c if hollow else "fill-"+c}" stroke-width="2"/>')
        if t:
            q = (p[0] + dx, p[1] - 14 + dy)
            out.append(f'<text x="{q[0]:.1f}" y="{q[1]+5:.1f}" text-anchor="{a}" class="t-ink" font-size="14">{html.escape(t)}</text>')
    def axes(step=1, ystep=None, nums=True, xl="x", yl="y"):
        ystep = ystep or step
        x0, x1, y0, y1 = st["x0"], st["x1"], st["y0"], st["y1"]
        i = math.ceil(x0 / step)
        while i * step <= x1:
            seg(i * step, y0, i * step, y1, "grid", w=1); i += 1
        i = math.ceil(y0 / ystep)
        while i * ystep <= y1:
            seg(x0, i * ystep, x1, i * ystep, "grid", w=1); i += 1
        seg(x0, 0, x1, 0, "axis", w=1.5); seg(0, y0, 0, y1, "axis", w=1.5)
        if nums:   # leave room for the numbers when an axis is at the edge
            st["left"] = 26 if P(0, 0)[0] < 24 else 6; st["low"] = 22 if st["h"] - P(0, 0)[1] < 20 else 6
            i = math.ceil(x0 / step)
            while i * step <= x1:
                v = i * step
                if v and x0 < v < x1:
                    p = P(v, 0); out.append(f'<text x="{p[0]:.1f}" y="{p[1]+15:.1f}" text-anchor="middle" class="t-muted" font-size="11">{v:g}</text>')
                i += 1
            i = math.ceil(y0 / ystep)
            while i * ystep <= y1:
                v = i * ystep
                if v and y0 < v < y1:
                    p = P(0, v); out.append(f'<text x="{p[0]-6:.1f}" y="{p[1]+4:.1f}" text-anchor="end" class="t-muted" font-size="11">{v:g}</text>')
                i += 1
        p = P(x1, 0); out.append(f'<text x="{p[0]-4:.1f}" y="{p[1]-8:.1f}" text-anchor="end" class="t-muted" font-size="13" font-style="italic">{xl}</text>')
        p = P(0, y1); out.append(f'<text x="{p[0]+8:.1f}" y="{p[1]+13:.1f}" class="t-muted" font-size="13" font-style="italic">{yl}</text>')
    def fn(g, a=None, b=None, c="acc", d=False, w=2.5):
        a = st["x0"] if a is None else a; b = st["x1"] if b is None else b
        runs, cur = [], []
        span = st["y1"] - st["y0"]
        for i in range(401):
            x = a + (b - a) * i / 400
            try: y = g(x)
            except Exception: y = None
            if y is None or isinstance(y, complex) or y > st["y1"] + span * .02 or y < st["y0"] - span * .02:
                if len(cur) > 1: runs.append(cur)
                cur = []
            else: cur.append(P(x, y))
        if len(cur) > 1: runs.append(cur)
        for r in runs:
            out.append(f'<polyline points="{" ".join(f(*p) for p in r)}" class="f-{c} none" stroke-width="{w}"{" stroke-dasharray=\"6 5\"" if d else ""}/>')
    def area(g, a, b, c="acc"):
        pts = [P(a, 0)] + [P(a + (b - a) * i / 80, g(a + (b - a) * i / 80)) for i in range(81)] + [P(b, 0)]
        out.append(f'<polygon points="{" ".join(f(*p) for p in pts)}" class="tint" stroke="none"/>')
    def right(x, y, dx, dy, s=None):
        s = s or (st["x1"] - st["x0"]) * .03
        out.append(f'<polyline points="{f(*P(x+dx*s,y))} {f(*P(x+dx*s,y+dy*s))} {f(*P(x,y+dy*s))}" class="f-ink none" stroke-width="1.5"/>')
    def box(x, y, w, h, t="", c="acc", sub="", s=14):
        a = P(x, y + h)
        out.append(f'<rect x="{a[0]:.1f}" y="{a[1]:.1f}" width="{w*st["kx"]:.1f}" height="{h*st["ky"]:.1f}" rx="6" class="f-{c} tint" stroke-width="1.5"/>')
        if t: label(x + w / 2, y + h / 2 + ((8 / st["ky"]) if sub else 0), t, b=True, s=s)
        if sub: label(x + w / 2, y + h / 2 - 10 / st["ky"], sub, "muted", s=12)
    def raw(s): out.append(s)
    def disc(x, y, r, c="acc", line=None):
        """Solid circle. r is in x units, so it stays round."""
        a = P(x, y)
        out.append(f'<circle cx="{a[0]:.1f}" cy="{a[1]:.1f}" r="{r*st["kx"]:.1f}" class="solid-{c}{" f-"+line if line else ""}"{" stroke-width=\"2\"" if line else ""}/>')
    def rect(x, y, w, h, c="acc", solid=True, rx=4, line=None):
        a = P(x, y + h)
        out.append(f'<rect x="{a[0]:.1f}" y="{a[1]:.1f}" width="{w*st["kx"]:.1f}" height="{h*st["ky"]:.1f}" rx="{rx}" class="{"solid-"+c if solid else "tint f-"+c}{" f-"+line if line else ""}" stroke-width="{1.5 if line or not solid else 0}"/>')
    def _smooth(pts, close=False):
        q = [P(*p) for p in pts]; n = len(q)
        g = (lambda i: q[i % n]) if close else (lambda i: q[max(0, min(n - 1, i))])
        d = f"M{f(*q[0])}"
        for i in range(n if close else n - 1):
            a, b, c_, e = g(i - 1), g(i), g(i + 1), g(i + 2)
            d += f"C{f(b[0]+(c_[0]-a[0])/6, b[1]+(c_[1]-a[1])/6, c_[0]-(e[0]-b[0])/6, c_[1]-(e[1]-b[1])/6, *c_)}"
        return d + ("Z" if close else "")
    def curve(pts, c="acc", w=2.5, d=False, head=False):
        """Smooth line through the points. head=True ends it with an arrowhead."""
        out.append(f'<path d="{_smooth(pts)}" class="f-{c} none" stroke-width="{w}"{" stroke-dasharray=\"6 5\"" if d else ""}/>')
        if head:
            a, b = P(*pts[-2]), P(*pts[-1]); t = math.atan2(b[1] - a[1], b[0] - a[0]); n = max(10, 3 * w)
            h = [(b[0] - n * math.cos(t + s), b[1] - n * math.sin(t + s)) for s in (.45, -.45)]
            out.append(f'<polygon points="{f(*b)} {f(*h[0])} {f(*h[1])}" class="fill-{c}"/>')
    def blob(pts, c="acc", solid=False, w=2):
        """Smooth closed shape through the points."""
        out.append(f'<path d="{_smooth(pts, True)}" class="{"solid-"+c if solid else "tint f-"+c}" stroke-width="{0 if solid else w}"/>')
    def solid(pts, c="acc"):
        out.append(f'<polygon points="{" ".join(f(*P(*p)) for p in pts)}" class="solid-{c}"/>')
    def lines(x, y, ts, c="ink", a="middle", b=False, s=13, gap=1.3):
        """Several lines of text, centered on y."""
        for i, t in enumerate(ts): label(x, y + ((len(ts) - 1) / 2 - i) * s * gap / st["ky"], t, c, a, b, s)
    def chip(x, y, t, c="acc", s=13, w=None):
        """Filled rounded label centered on (x, y)."""
        a = P(x, y); w = w * st["kx"] if w else len(str(t)) * s * .6 + 18; h = s + 12
        out.append(f'<rect x="{a[0]-w/2:.1f}" y="{a[1]-h/2:.1f}" width="{w:.1f}" height="{h}" rx="6" class="solid-{c}"/>')
        label(x, y, t, "on" + ("4" if c == "c4" else ""), b=True, s=s)
    def _dir(v, q):
        return math.degrees(math.atan2(q[1] - v[1], q[0] - v[0]))
    def wedge(x, y, r, a0, a1, c="acc", t="", at=1.55, s=14, tint=True):
        """Filled angle mark from direction a0 to a1 (degrees), with a label just outside it."""
        pts = [(x, y)] + [(x + r * math.cos(math.radians(a0 + (a1 - a0) * i / 24)), y + r * math.sin(math.radians(a0 + (a1 - a0) * i / 24))) for i in range(25)]
        out.append(f'<polygon points="{" ".join(f(*P(*p)) for p in pts)}" class="{"tint f-" if tint else "solid-"}{c}" stroke-width="{2 if tint else 0}"/>')
        m = math.radians((a0 + a1) / 2)
        if t: label(x + r * at * math.cos(m), y + r * at * math.sin(m), t, c if tint else "on", b=True, s=s)
    def ang(v, p, q, r=.6, c="acc", t="", at=1.55, s=14):
        """Angle mark at v between the directions of p and q, the short way around."""
        a, b = _dir(v, p), _dir(v, q)
        if (b - a) % 360 > 180: a, b = b, a
        wedge(*v, r, a, a + (b - a) % 360, c, t, at, s)
    def sq(v, p, q, c="ink", n=11):
        """Right-angle mark at v between the directions of p and q."""
        a, b = math.radians(_dir(v, p)), math.radians(_dir(v, q)); n /= st["kx"]
        u, w = (n * math.cos(a), n * math.sin(a)), (n * math.cos(b), n * math.sin(b))
        pts = [(v[0] + u[0], v[1] + u[1]), (v[0] + u[0] + w[0], v[1] + u[1] + w[1]), (v[0] + w[0], v[1] + w[1])]
        out.append(f'<polyline points="{" ".join(f(*P(*p)) for p in pts)}" class="f-{c} none" stroke-width="2"/>')
    def tick(p, q, n=1, c="ink", at=.5):
        """n short marks across a side: sides with the same marks are equal."""
        a, b = P(*p), P(*q); L = math.hypot(b[0] - a[0], b[1] - a[1]); u = ((b[0] - a[0]) / L, (b[1] - a[1]) / L)
        for i in range(n):
            o = at * L + (i - (n - 1) / 2) * 5; x, y = a[0] + u[0] * o, a[1] + u[1] * o
            out.append(f'<line x1="{x-6*u[1]:.1f}" y1="{y+6*u[0]:.1f}" x2="{x+6*u[1]:.1f}" y2="{y-6*u[0]:.1f}" class="f-{c}" stroke-width="2.2"/>')
    def par(p, q, n=1, c="ink", at=.5):
        """n arrowheads on a side: sides with the same arrowheads are parallel."""
        a, b = P(*p), P(*q); L = math.hypot(b[0] - a[0], b[1] - a[1]); t = math.atan2(b[1] - a[1], b[0] - a[0])
        for i in range(n):
            o = at * L + (i - (n - 1) / 2) * 7 + 3; x, y = a[0] + math.cos(t) * o, a[1] + math.sin(t) * o
            h = [(x - 8 * math.cos(t + k), y - 8 * math.sin(t + k)) for k in (.6, -.6)]
            out.append(f'<polyline points="{f(*h[0])} {f(x, y)} {f(*h[1])}" class="f-{c} none" stroke-width="2.2"/>')
    def ell(x, y, rx, ry, c="acc", a0=0, a1=360, fill=False, d=False, w=2):
        """Ellipse, or part of one from a0 to a1 degrees."""
        s_ = " ".join(f(*P(x + rx * math.cos(math.radians(a0 + (a1 - a0) * i / 60)), y + ry * math.sin(math.radians(a0 + (a1 - a0) * i / 60)))) for i in range(61))
        out.append(f'<polyline points="{s_}" class="f-{c}{" tint" if fill else " none"}" stroke-width="{w}"{" stroke-dasharray=\"5 5\"" if d else ""}/>')
    def reg(x, y, r, n, a0=90):
        """Corners of a regular polygon."""
        return [(x + r * math.cos(math.radians(a0 + 360 * i / n)), y + r * math.sin(math.radians(a0 + 360 * i / n))) for i in range(n)]
    def nl(y, a, b, step=1, fmt="{:g}", nums=True, c="ink"):
        """Number line from a to b at height y."""
        g = (b - a) * .04; arrow(a, y, b + g * 1.6, y, c); arrow(b, y, a - g * 1.6, y, c)
        for i in range(int(round((b - a) / step)) + 1):
            v = a + i * step; q = 5 / st["ky"]; seg(v, y - q, v, y + q, c, w=1.5)
            if nums: label(v, y - 18 / st["ky"], fmt.format(v), "muted", s=12)
    def cells(x, y, vals, w=1, h=.8, c="acc", hi=(), hc="c2", s=15, idx=False):
        """Row of joined boxes. hi = positions drawn in hc; idx = show positions underneath."""
        for i, v in enumerate(vals):
            k = hc if i in hi else c
            rect(x + i * w, y, w, h, k, solid=False, rx=0); label(x + (i + .5) * w, y + h / 2, v, b=True, s=s)
            if idx: label(x + (i + .5) * w, y - 11 / st["ky"], i, "muted", s=11)
    def bars(x, y, vals, w=.8, gap=.4, sc=1, c="acc", names=(), show=True, hi=(), hc="c2", s=13):
        """Bar chart standing on y. sc = height of one unit."""
        for i, v in enumerate(vals):
            X = x + i * (w + gap); rect(X, y, w, v * sc, hc if i in hi else c, rx=2)
            if show: label(X + w / 2, y + v * sc + 10 / st["ky"], f"{v:g}" if show is True else show[i], b=True, s=s)
            if i < len(names): label(X + w / 2, y - 12 / st["ky"], names[i], s=12)
        n = len(vals); seg(x - gap / 2, y, x + n * (w + gap) - gap / 2, y)
    def flow(x, y, items, w=2, h=1, gap=.6, c="acc", s=13, cs=None):
        """Row of boxes joined by arrows. "|" breaks a line."""
        for i, t in enumerate(items):
            X = x + i * (w + gap); box(X, y, w, h, c=cs[i] if cs else c); lines(X + w / 2, y + h / 2, t.split("|"), b=True, s=s)
            if i: arrow(X - gap * .92, y + h / 2, X - gap * .08, y + h / 2, "ink")
    def person(x, y, h=1.4, c="acc"):
        """Person standing on y."""
        k = st["ky"] / st["kx"]; r = h * .17 * k; disc(x, y + h * .82, r, c)
        blob([(x - r * 1.5, y), (x - r * 1.45, y + h * .4), (x - r * .7, y + h * .58), (x + r * .7, y + h * .58), (x + r * 1.45, y + h * .4), (x + r * 1.5, y)], c, solid=True)
    def page(x, y, w=1, h=1.3, c="acc", n=4, hi=()):
        """Sheet of paper with n lines of writing; hi = lines drawn in orange."""
        rect(x, y, w, h, c, solid=False, rx=3)
        for i in range(n):
            Y = y + h * (1 - (i + 1) / (n + 1)); seg(x + w * .15, Y, x + w * (.85 if i < n - 1 else .6), Y, "c2" if i in hi else "muted", w=4 if i in hi else 2)
    def screen(x, y, w=1.6, h=1.1, c="acc", t="", s=12):
        """Computer screen on a stand, bottom at y."""
        rect(x, y + h * .2, w, h * .8, c, solid=False, rx=4); seg(x + w / 2, y + h * .2, x + w / 2, y + .03 * h, c, w=4); seg(x + w * .3, y, x + w * .7, y, c, w=4)
        if t: lines(x + w / 2, y + h * .6, t.split("|"), b=True, s=s)
    def drum(x, y, rx, h, c="acc", t="", s=13):
        """Cylinder for a database, tank or beaker, centered on x with its bottom at y."""
        ry = rx * .28 * st["kx"] / st["ky"]
        ell(x, y, rx, ry, c, 180, 360); seg(x - rx, y, x - rx, y + h, c); seg(x + rx, y, x + rx, y + h, c); ell(x, y + h, rx, ry, c, fill=True)
        if t: lines(x, y + h * .42, t.split("|"), b=True, s=s)
    def cloud(x, y, w=3, h=1.4, c="acc", t="", s=14):
        """Cloud centered on (x, y)."""
        blob([(x + w * a, y + h * b) for a, b in ((-.5, -.2), (-.45, .15), (-.25, .2), (-.12, .48), (.15, .48), (.27, .22), (.46, .15), (.5, -.2), (.3, -.42), (0, -.45), (-.3, -.42))], c)
        if t: lines(x, y, t.split("|"), b=True, s=s)
    def yes(x, y, c="c5"):
        a = P(x, y); out.append(f'<polyline points="{f(a[0]-8, a[1])} {f(a[0]-2, a[1]+6)} {f(a[0]+9, a[1]-8)}" class="f-{c} none" stroke-width="4"/>')
    def no(x, y, c="bad"):
        a = P(x, y)
        for k in (1, -1): out.append(f'<line x1="{a[0]-7:.1f}" y1="{a[1]-7*k:.1f}" x2="{a[0]+7:.1f}" y2="{a[1]+7*k:.1f}" class="f-{c}" stroke-width="4"/>')
    view(0, 10, 0, 6)
    env = dict(NS, nl=nl, cells=cells, bars=bars, flow=flow, person=person, page=page, screen=screen, drum=drum, cloud=cloud, yes=yes, no=no, set=set, sorted=sorted, round=round, list=list, chr=chr, reversed=reversed, wedge=wedge, ang=ang, sq=sq, tick=tick, par=par, ell=ell, reg=reg, sum=sum, float=float, int=int, raw=raw, disc=disc, rect=rect, curve=curve, blob=blob, solid=solid, lines=lines, chip=chip, math=math, view=view, seg=seg, arrow=arrow, poly=poly, circ=circ, arc=arc, label=label, pt=pt, axes=axes, fn=fn, area=area, right=right, box=box, range=range, abs=abs, max=max, min=min, enumerate=enumerate, str=str, len=len, zip=zip)
    exec(code, env)
    L = st.get("left", 6)
    return f'<svg viewBox="-{L} -6 {st["w"]+6+L:.0f} {st["h"]+6+st.get("low", 6):.0f}" style="max-width:{st["w"]+6+L:.0f}px" role="img" aria-label="{html.escape(caption, quote=True)}">{"".join(out)}</svg>'
