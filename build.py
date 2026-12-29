#!/usr/bin/env python3
"""Builds the site from src/. Run: python3 build.py   (needs: pip install markdown sympy)

Lesson files are Markdown. Each lesson starts with a line "=== id | Title" and then
"tests:" and "sum:" lines. The quiz follows a line "---quiz". See README.md.
"""
import html, json, re, sys
from pathlib import Path
import markdown
from fig import draw

ROOT = Path(__file__).parent
SRC = ROOT / "src"
TESTS = json.loads((SRC / "tests.json").read_text())
CHECK = "--check" in sys.argv
errors, checked = [], 0

def md(text):
    keep = []
    def stash(s):
        keep.append(s); return f"\ue000{len(keep)-1}\ue001"
    def fig(m):
        cap = m.group(1).strip()
        try: svg = draw(m.group(2), cap)
        except Exception as e:
            errors.append(f"figure '{cap}': {e}"); svg = ""
        return "\n\n" + stash(f'<figure class="fig">{svg}<figcaption>{html.escape(cap)}</figcaption></figure>') + "\n\n"
    text = re.sub(r"^```fig(.*)\n([\s\S]*?)^```$", fig, text, flags=re.M)
    def code(m):
        ind = m.group(1); body = "\n".join(l[len(ind):] if l.startswith(ind) else l for l in m.group(3).split("\n"))
        return ind + stash(f"<pre><code>{html.escape(body.rstrip())}</code></pre>")
    text = re.sub(r"^([ ]*)```(\w*)\n([\s\S]*?)^[ ]*```$", code, text, flags=re.M)
    text = re.sub(r"`([^`\n]+)`", lambda m: stash(f"<code>{html.escape(m.group(1))}</code>"), text)
    text = re.sub(r"\$\$([\s\S]+?)\$\$", lambda m: stash("$$" + html.escape(m.group(1)) + "$$"), text)
    text = re.sub(r"(?<!\\)\$((?:\\.|[^$\\\n])+?)(?<!\\)\$", lambda m: stash("\\(" + html.escape(m.group(1)) + "\\)"), text)
    text = re.sub(r"\\\$", lambda m: stash('<span class="usd">$</span>'), text)
    text = re.sub(r"~~(.+?)~~", r"<del>\1</del>", text)
    h = markdown.markdown(text, extensions=["tables", "admonition", "sane_lists"])
    for _ in range(3):
        h = re.sub(r"\ue000(\d+)\ue001", lambda m: keep[int(m.group(1))], h)
    h = re.sub(r"<p>(<(?:figure|pre)[\s\S]*?</(?:figure|pre)>)</p>", r"\1", h)
    return h.replace("<table>", '<div class="scroll"><table>').replace("</table>", "</table></div>")

def inline(t):
    h = md(t.strip())
    return h[3:-4] if h.startswith("<p>") and h.count("<p>") == 1 and h.endswith("</p>") else h

def parse_quiz(text, lid):
    global checked
    qs = []
    for i, chunk in enumerate(re.split(r"^Q: ", text, flags=re.M)[1:]):
        parts, cur = [("Q", [])], None
        for line in chunk.split("\n"):
            m = re.match(r"^(\*=|\*|E:|N:|V:|T:)\s?(.*)$", line)
            if m: parts.append((m.group(1), [m.group(2)]))
            else: parts[-1][1].append(line)
        q = {"id": f"{lid}.{i+1}", "o": [], "a": []}
        for k, v in parts:
            s = "\n".join(v).strip()
            if k == "Q": q["q"] = md(s)
            elif k in ("*", "*="):
                if k == "*=": q["a"].append(len(q["o"]))
                q["o"].append(inline(s))
            elif k == "E:": q["e"] = md(s)
            elif k == "N:":
                b = s.split("~"); q["n"] = b[0].strip(); q["tol"] = float(b[1]) if len(b) > 1 else 0.0005
            elif k == "T:": q["t"] = s
            elif k == "V:" and CHECK:
                import sympy
                env = {n: getattr(sympy, n) for n in dir(sympy) if not n.startswith("_")}
                env.update(x=sympy.Symbol("x", real=True), t=sympy.Symbol("t", real=True), z=sympy.Symbol("z"), R=sympy.Rational)
                checked += 1
                try: ok = bool(eval(s, env))
                except Exception as e: ok = False; s += f"  ({e})"
                if not ok: errors.append(f"{q['id']}: check failed: {s}")
        if "n" in q: q.pop("o"); q.pop("a")
        elif not q["a"] or len(q["o"]) < 3: errors.append(f"{q['id']}: needs options and an answer")
        elif len(set(q["o"])) != len(q["o"]): errors.append(f"{q['id']}: duplicate options")
        if not q.get("e"): errors.append(f"{q['id']}: no explanation")
        qs.append(q)
    return qs

lessons, order = {}, []
for f in sorted(SRC.glob("*/*.md")):
    for block in re.split(r"^=== ", f.read_text(), flags=re.M)[1:]:
        head, body = block.split("\n", 1)
        lid, title = [s.strip() for s in head.split("|", 1)]
        meta = dict(re.findall(r"^(tests|sum):\s*(.+)$", body.split("\n\n", 1)[0], flags=re.M))
        body = body.split("\n\n", 1)[1]
        text, _, quiz = body.partition("\n---quiz\n")
        tests = {}
        for part in meta["tests"].split(","):
            t, c = part.strip().split(":")
            if t not in TESTS or c not in TESTS[t]["cats"]: errors.append(f"{lid}: unknown {part}")
            tests[t] = c
        if lid in lessons: errors.append("duplicate id " + lid)
        lessons[lid] = dict(id=lid, title=title, sum=meta["sum"], tests=tests, area=f.parent.name, group=f.stem[2:].replace("-", " ").strip().capitalize(), html=md(text), qs=parse_quiz(quiz, lid))
        order.append(lid)

AREAS = json.loads((SRC / "areas.json").read_text())
order.sort(key=lambda l: list(AREAS).index(lessons[l]["area"]))

def nav(cur, root):
    out = []
    def a(href, label, key): return f'<a href="{root}{href}"{" class=\"on\" aria-current=\"page\"" if key == cur else ""} data-l="{key}">{label}</a>'
    for href, label, key in (("index.html", "Start here", "home"), ("practice.html", "Practice and timed tests", "practice"), ("formulas.html", "Formula sheet", "formulas"), ("progress.html", "My progress", "progress")):
        out.append(f"<li>{a(href, label, key)}</li>")
    for ar, name in AREAS.items():
        ids = [l for l in order if lessons[l]["area"] == ar]
        if not ids: continue
        out.append(f'<li class="grp">{name}</li>')
        for g in dict.fromkeys(lessons[l]["group"] for l in ids):
            sub = [l for l in ids if lessons[l]["group"] == g]
            out.append(f'<li><details{" open" if cur in sub else ""}><summary>{g}<small data-count="{" ".join(sub)}">{len(sub)}</small></summary><ul>' + "".join(f"<li>{a('learn/'+l+'.html', html.escape(lessons[l]['title']), l)}</li>" for l in sub) + "</ul></details></li>")
    return "\n".join(out)

tpl = (ROOT / "template.html").read_text()
def page(path, title, key, body, data=None):
    root = "../" if "/" in path else ""
    d = f"<script>window.PAGE={json.dumps(data, ensure_ascii=False).replace('</', '<\\/')}</script>" if data else ""
    s = tpl
    for k, v in dict(TITLE=html.escape(title), NAV=nav(key, root), CONTENT=body, DATA=d, KEY=key, ROOT=root).items():
        s = s.replace(f"<!--{k}-->", v)
    (ROOT / path).write_text(s)

def chips(l, root):
    return " ".join(f'<a class="chip" href="{root}{t}.html" title="{html.escape(TESTS[t]["name"])}">{t} <span>{html.escape(TESTS[t]["cats"][c][0])}</span></a>' for t, c in lessons[l]["tests"].items())

for f in ROOT.glob("learn/*.html"): f.unlink()
for i, lid in enumerate(order):
    L = lessons[lid]
    prev, nxt = (order[i-1] if i else None), (order[i+1] if i+1 < len(order) else None)
    pn = '<nav class="pn" aria-label="Previous and next lesson">' + (f'<a href="{prev}.html"><small>Previous</small>{html.escape(lessons[prev]["title"])}</a>' if prev else "<span></span>") + (f'<a href="{nxt}.html"><small>Next</small>{html.escape(lessons[nxt]["title"])}</a>' if nxt else "") + "</nav>"
    page(f"learn/{lid}.html", L["title"], lid, f'<article class="lesson"><div class="chips">{chips(lid, "../")}</div><h1>{html.escape(L["title"])}</h1><p class="lede">{inline(L["sum"])}</p>{L["html"]}</article><section class="quiz" aria-labelledby="qh"><h2 id="qh">Check yourself</h2><div id="quiz"></div></section>{pn}', {"lesson": lid})

for t, T in TESTS.items():
    rows, total = [], sum(c[1] for c in T["cats"].values())
    for c, (cname, n) in T["cats"].items():
        ids = [l for l in order if lessons[l]["tests"].get(t) == c]
        if not ids: errors.append(f"{t}: no lessons for {c}")
        rows.append(f'<section class="cat"><header><h2>{cname}</h2><span>about {n} of {total} questions</span></header><div class="wbar"><i style="width:{100*n/total:.0f}%"></i></div><ul class="list">' + "".join(f'<li><a href="learn/{l}.html" data-l="{l}"><b>{html.escape(lessons[l]["title"])}</b><span>{inline(lessons[l]["sum"])}</span></a></li>' for l in ids) + "</ul></section>")
    page(f"{t}.html", f'{T["name"]} ({t})', t, f'<article class="lesson"><h1>{T["name"]} <span class="code">{t}</span></h1><p class="lede">{T["lede"]}</p><dl class="facts"><div><dt>Pass in NJ</dt><dd>{T["pass"]}</dd></div><div><dt>Questions</dt><dd>{T["shown"]}</dd></div><div><dt>Time</dt><dd>{T["time"]}</dd></div><div><dt>Calculator</dt><dd>{T["calc"]}</dd></div></dl>{md(T["notes"])}<p class="actions"><a class="btn" href="practice.html?test={t}&mode=timed">Take a timed test</a> <a class="btn ghost" href="practice.html?test={t}">Practice by topic</a> <a class="btn ghost" href="{T["guide"]}">Official ETS guide (PDF)</a></p></article>{"".join(rows)}', None)

for name, title, key in (("index", "NJ teacher test prep", "home"), ("practice", "Practice and timed tests", "practice"), ("formulas", "Formula sheet", "formulas"), ("progress", "My progress", "progress")):
    t = (SRC / f"{name}.html").read_text()
    t = re.sub(r"<!--MD-->([\s\S]*?)<!--/MD-->", lambda m: md(m.group(1)), t)
    t = t.replace("<!--NLESSONS-->", str(len(order))).replace("<!--NQ-->", str(sum(len(l["qs"]) for l in lessons.values())))
    page(f"{name}.html", title, key, t)

plain = lambda h: re.sub(r"\s+", " ", html.unescape(re.sub(r"<svg[\s\S]*?</svg>|<[^>]+>", " ", h))).strip()
bank = {"tests": {t: {k: T[k] for k in ("name", "cats", "minutes", "lede")} for t, T in TESTS.items()}, "lessons": {l: {"t": lessons[l]["title"], "s": plain(inline(lessons[l]["sum"])), "tests": lessons[l]["tests"], "qs": lessons[l]["qs"]} for l in order}}
(ROOT / "assets/bank.js").write_text("window.BANK=" + json.dumps(bank, ensure_ascii=False, separators=(",", ":")) + ";\n")
(ROOT / "assets/search.js").write_text("window.SEARCH=" + json.dumps([[l, lessons[l]["title"], plain(lessons[l]["html"])[:6000]] for l in order], ensure_ascii=False, separators=(",", ":")) + ";\n")

print(f"{len(order)} lessons, {sum(len(l['qs']) for l in lessons.values())} written questions" + (f", {checked} answers computed" if CHECK else ""))
for t, T in TESTS.items():
    print(t, {c: sum(len(lessons[l]["qs"]) for l in order if lessons[l]["tests"].get(t) == c) for c in T["cats"]}, "needs", {c: v[1] for c, v in T["cats"].items()})
if errors:
    print("\nPROBLEMS\n" + "\n".join(errors)); sys.exit(1)
