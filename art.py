"""Scenery for the page headers, and the route shields. build.py writes the scenes to assets/art/.

The sky is left transparent, so each scene sits on its subject's sign color (see study.css).
"""
import html, math, random

W, H = 1000, 240

def _svg(body, defs=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMax slice"><defs>{defs}</defs>{body}</svg>'

def _grad(i, a, b):
    return f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'

def _road(edge, asphalt="#2b2f33"):
    return (f'<path d="M0 206H1000V240H0Z" fill="{asphalt}"/><path d="M0 206H1000" stroke="{edge}" stroke-width="4"/>'
            '<path d="M0 224H1000" stroke="#ffc72c" stroke-width="3" stroke-dasharray="34 22"/>')

def math_scene():
    """The George Washington Bridge: the main cable is a parabola."""
    top, low, deck = 60, 142, 176
    cable = lambda x: top + (low - top) * (1 - ((x - 500) / 250) ** 2)
    hang = "".join(f'<path d="M{x} {cable(x):.0f}V{deck}"/>' for x in range(270, 750, 20))
    main = " ".join(f"{x},{cable(x):.1f}" for x in range(250, 751, 10))
    t = lambda x: (f'<path d="M{x-17} 206V52H{x+17}V206" fill="none" stroke="#dfe9f5" stroke-width="8"/><path d="M{x-17} 52H{x+17}M{x-17} 86H{x+17}M{x-17} 120H{x+17}M{x-17} 52L{x+17} 86M{x+17} 52L{x-17} 86M{x-17} 86L{x+17} 120M{x+17} 86L{x-17} 120M{x-17} 120L{x+17} 154M{x+17} 120L{x-17} 154" stroke="#b9cfe8" stroke-width="3"/>')
    b = ('<circle cx="500" cy="104" r="46" fill="#ffc72c"/>'
         '<path d="M0 150Q120 96 260 140T520 150T800 132T1000 120V240H0Z" fill="#2f7fd0"/><path d="M0 176Q200 140 400 172T760 170T1000 150V240H0Z" fill="#1d66b5"/>'
         '<path d="M0 190H1000V240H0Z" fill="#8cc6f2"/><path d="M80 212h90M260 226h70M420 210h110M640 224h90M820 212h100" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".7"/>')
    b += f'<g stroke="#dfe9f5" stroke-width="1.5">{hang}</g><g fill="none" stroke="#fff" stroke-width="4"><polyline points="{main}"/><path d="M250 {top}Q120 110 0 {deck-16}M750 {top}Q880 110 1100 {deck-8}"/></g>'
    b += f'<path d="M0 {deck}H1000V{deck+11}H0Z" fill="#12395f"/><path d="M0 {deck+2}H1000" stroke="#ffc72c" stroke-width="2"/>' + t(250) + t(750)
    b = '<g transform="translate(-90)">' + b.replace('H1000', 'H1100').replace('T1000 1', 'T1100 1') + '</g>'
    for x, c in ((120, "#e4572e"), (420, "#fff"), (560, "#ffc72c"), (880, "#63d3a0")):
        b += f'<rect x="{x}" y="{deck-10}" width="26" height="9" rx="3" fill="{c}"/><rect x="{x+6}" y="{deck-15}" width="13" height="7" rx="2" fill="{c}"/>'
    return _svg(b)

def cs_scene():
    """A night skyline. The lit windows are bits."""
    r = random.Random(5652); b = '<circle cx="590" cy="40" r="26" fill="#ffe9a8"/><circle cx="580" cy="33" r="23" fill="#54238a"/>'
    b += "".join(f'<circle cx="{r.randint(0,1000)}" cy="{r.randint(4,110)}" r="{r.choice((1,1.4,2))}" fill="#fff" opacity=".8"/>' for _ in range(46))
    x = -10
    while x < 1000:
        w = r.choice((50, 64, 78)); h = r.randint(50, 110); b += f'<rect x="{x}" y="{206-h}" width="{w}" height="{h}" fill="#7d4bb5"/>'; x += w + r.randint(0, 10)
    x = -6
    while x < 1000:
        n = r.choice((3, 4, 5)); w = n * 14 + 10; rows = r.randint(4, 11); h = rows * 13 + 8; y = 206 - h
        b += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#2c0f4d"/><path d="M{x} {y}h6v{h}h-6z" fill="#431a70"/>'
        if rows > 9: b += f'<path d="M{x+w/2} {y}v-24" stroke="#2c0f4d" stroke-width="4"/><circle cx="{x+w/2}" cy="{y-25}" r="3.5" fill="#ff6b57"/>'
        for i in range(rows):
            for j in range(n):
                if r.random() < .5: b += f'<rect x="{x+9+14*j}" y="{y+7+13*i}" width="8" height="7" fill="{r.choice(("#ffc72c","#ffc72c","#ffe9a8","#63e6e2"))}"/>'
        x += w + r.randint(2, 16)
    return _svg(b + _road("#c9a6ee", "#1c0b30"))

def core_scene():
    """The boardwalk at sunset."""
    b = '<circle cx="330" cy="150" r="62" fill="url(#s)"/><path d="M0 150H1000V240H0Z" fill="#7a2d10"/><path d="M262 158h136M280 168h100M296 178h68" stroke="#ffd27a" stroke-width="4" stroke-linecap="round"/><path d="M40 164h120M500 160h90M640 176h130M120 184h80" stroke="#c75b21" stroke-width="3" stroke-linecap="round"/>'
    cx, cy, R = 650, 104, 78
    b += f'<g stroke="#fff3df" fill="none"><circle cx="{cx}" cy="{cy}" r="{R}" stroke-width="5"/><circle cx="{cx}" cy="{cy}" r="{R-12}" stroke-width="2"/>'
    a = [math.radians(30 * i + 8) for i in range(12)]
    b += "".join(f'<path d="M{cx} {cy}L{cx+R*math.cos(t):.1f} {cy+R*math.sin(t):.1f}" stroke-width="2"/>' for t in a) + f'<path d="M{cx} {cy}L{cx-44} 200M{cx} {cy}L{cx+44} 200" stroke-width="7"/></g>'
    for i, t in enumerate(a):
        x, y = cx + R * math.cos(t), cy + R * math.sin(t); b += f'<path d="M{x-9:.1f} {y:.1f}h18l-3 12h-12z" fill="{("#ffc72c","#17817c","#fff","#3c1a0c")[i%4]}"/>'
    def booth(x, w, h, c, d):
        n = 6; s = w / n; o = f'<rect x="{x}" y="{200-h}" width="{w}" height="{h}" fill="{d}"/><rect x="{x+10}" y="{200-h+28}" width="{w-20}" height="{h-46}" fill="#ffe2a6"/>'
        o += "".join(f'<path d="M{x+s*i:.1f} {200-h}h{s:.1f}v16a{s/2:.1f} 7 0 0 1 {-s:.1f} 0z" fill="{c if i%2==0 else "#fff"}"/>' for i in range(n)); return o
    b += booth(60, 96, 70, "#17817c", "#3c1a0c") + booth(166, 74, 56, "#ffc72c", "#4e2410") + booth(470, 88, 62, "#d9342b", "#3c1a0c") + booth(780, 110, 74, "#ffc72c", "#3c1a0c") + booth(900, 84, 58, "#17817c", "#4e2410")
    b += '<path d="M0 200H1000V240H0Z" fill="#c98b4e"/><path d="M0 200H1000" stroke="#f2c48d" stroke-width="5"/>' + "".join(f'<path d="M{x} 203L{500+(x-500)*1.5:.0f} 240" stroke="#8d5524" stroke-width="2"/>' for x in range(-20, 1021, 26))
    b += "".join(f'<path d="M{x} {y}q7-8 13 0q7-8 13 0" fill="none" stroke="#fff3df" stroke-width="3" stroke-linecap="round"/>' for x, y in ((420, 44), (460, 62), (120, 60), (850, 40)))
    return _svg(b, _grad("s", "#ffe08a", "#ff9d3b"))

def science_scene():
    """Barnegat Lighthouse, pines, and the rock layers beneath them."""
    r = random.Random(5442)
    b = '<circle cx="860" cy="52" r="26" fill="#ffc72c"/><path d="M0 120Q140 70 300 112T620 96T1000 110V240H0Z" fill="#2b9166"/><path d="M0 146Q220 104 430 140T800 132T1000 142V240H0Z" fill="#157650"/>'
    def pine(x, y, h, c): return f'<path d="M{x} {y-h}l{h*.17:.0f} {h*.36:.0f}h-{h*.07:.0f}l{h*.15:.0f} {h*.3:.0f}h-{h*.08:.0f}l{h*.16:.0f} {h*.28:.0f}h-{h*.66:.0f}l{h*.16:.0f} -{h*.28:.0f}h-{h*.08:.0f}l{h*.15:.0f} -{h*.3:.0f}h-{h*.07:.0f}z" fill="{c}"/>'
    b += "".join(pine(x, 160 + r.randint(-4, 6), r.randint(36, 62), r.choice(("#0a4f34", "#0d5d3e"))) for x in list(range(10, 400, 27)) + list(range(700, 1000, 29)))
    b += '<path d="M0 158Q260 144 520 160T1000 156V240H0Z" fill="#8fcf6a"/><path d="M0 172Q260 158 520 174T1000 170V240H0Z" fill="#a8703d"/><path d="M0 190Q250 172 520 194T1000 186V240H0Z" fill="#d8a25c"/><path d="M0 208Q240 190 520 212T1000 204V240H0Z" fill="#7b4a2c"/><path d="M0 226Q260 212 520 230T1000 222V240H0Z" fill="#4b2c1e"/>'
    b += '<g fill="none" stroke="#fff0d0" stroke-width="3"><path d="M150 196a8 8 0 1 1 8 8a13 13 0 1 1 13-13"/><path d="M640 214l20-9l20 9M646 211v7M660 205v12M674 211v7"/></g><path d="M350 194l9 15h-18zM880 210l9 13h-18z" fill="#fff0d0" opacity=".85"/>'
    b += '<path d="M566 52L0 0V96ZM594 52L1000 4V100Z" fill="#fff3b0" opacity=".3"/><path d="M560 160L567 104H593L600 160Z" fill="#d9342b"/><path d="M567 104L570 66H590L593 104Z" fill="#fff"/><path d="M584 66H590L593 104L600 160H590Z" opacity=".16"/><rect x="564" y="61" width="32" height="6" fill="#22323a"/><rect x="571" y="44" width="18" height="17" fill="#ffe27a"/><path d="M567 44L580 30L593 44Z" fill="#22323a"/><path d="M575 160v-13a5 5 0 0 1 10 0v13z" fill="#22323a"/>'
    return _svg(b)

def home_scene():
    """The Parkway at the end of the day: the road runs to the shore."""
    b = ('<circle cx="700" cy="96" r="44" fill="#ffc72c"/><g fill="#fff"><path d="M110 64a20 20 0 0 1 38-8a17 17 0 0 1 30 8a12 12 0 0 1 0 22h-66a12 12 0 0 1-2-22z"/><path d="M850 44a16 16 0 0 1 30-6a14 14 0 0 1 24 6a10 10 0 0 1 0 18h-52a10 10 0 0 1-2-18z"/></g>'
         '<path d="M0 124H1000V190H0Z" fill="#1672b8"/><path d="M640 134h120M656 144h88M672 154h56" stroke="#ffe08a" stroke-width="3" stroke-linecap="round"/><path d="M330 136h60M820 140h80M240 146h50" stroke="#8fd0f5" stroke-width="3" stroke-linecap="round"/>'
         '<path d="M0 128Q160 96 330 132Q420 150 520 150H0ZM1000 130Q900 108 800 146L760 152H1000Z" fill="#2b9166"/><path d="M0 150Q300 138 520 148T1000 148V240H0Z" fill="#8fcf6a"/><path d="M560 148Q700 140 1000 156V176Q760 152 560 152Z" fill="#f2d79a"/>'
         '<path d="M520 148H540Q560 190 840 240H330Q520 190 520 148Z" fill="#33383d"/><path d="M530 150Q540 195 590 240" stroke="#ffc72c" stroke-width="5" stroke-dasharray="16 12" fill="none"/><path d="M521 150Q518 192 340 240M540 150Q560 190 832 240" stroke="#fff" stroke-width="3" fill="none"/>')
    b += '<path d="M892 150L897 92H915L920 150Z" fill="#d9342b"/><path d="M897 92L899 64H913L915 92Z" fill="#fff"/><path d="M896 64h20v-5h-20zM901 59h10V46H901zM898 46l8-10 8 10z" fill="#22323a"/>'
    for x, y, h in ((40, 176, 74), (84, 190, 92), (140, 178, 66), (220, 184, 78), (275, 172, 52), (960, 200, 88), (900, 190, 56)):
        b += f'<path d="M{x} {y-h}l{h*.2:.0f} {h*.45:.0f}h-{h*.08:.0f}l{h*.2:.0f} {h*.45:.0f}h-{h*.64:.0f}l{h*.2:.0f} -{h*.45:.0f}h-{h*.08:.0f}z" fill="#0d5d3e"/><rect x="{x-3}" y="{y-h*.1:.0f}" width="6" height="{h*.16:.0f}" fill="#5b3a20"/>'
    b += '<g transform="translate(618 196)"><path d="M2 20q-2-16 10-17l8-11q2-3 6-3h22q4 0 6 3l8 11q12 1 10 17z" fill="#d9342b"/><path d="M17 3l6-9h28l6 9z" fill="#bfe6ff"/><rect x="0" y="20" width="74" height="6" rx="3" fill="#22323a"/><path d="M6 10h11v5H6zM57 10h11v5H57z" fill="#ffe08a"/><path d="M27 9h20v8H27z" fill="#fff"/><path d="M6 26h12v7H6zM56 26h12v7H56z" fill="#16191c"/></g>'
    return _svg(b)

SCENES = {"math": math_scene, "cs": cs_scene, "core": core_scene, "science": science_scene, "home": home_scene}

def shield(t):
    """A route marker with a short symbol on it."""
    n = max(1, len([c for c in t if c not in "̄"])); s = min(50, 104 / n if n > 2 else 50)
    return (f'<svg class="shield" viewBox="0 0 100 100" aria-hidden="true"><path d="M20 4Q35 14 50 4Q65 14 80 4L95 19Q84 36 92 54Q96 84 50 97Q4 84 8 54Q16 36 5 19Z" fill="#fff" stroke="#16191c" stroke-width="5" stroke-linejoin="round"/>'
            f'<text x="50" y="{51+s*.35:.0f}" text-anchor="middle" font-size="{s:.0f}">{html.escape(t)}</text></svg>')
