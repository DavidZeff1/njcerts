#!/usr/bin/env python3
"""Builds the site from src/. Run: python3 build.py   (needs: pip install markdown sympy)

Lesson files are Markdown. Each lesson starts with a line "=== id | Title" and then
"tests:" and "sum:" lines. The quiz follows a line "---quiz". See README.md.
"""
import html, json, random, re, sys
from pathlib import Path
import markdown
from fig import draw
import art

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
    qs = []
    for i, chunk in enumerate(re.split(r"^Q: ", text, flags=re.M)[1:]):
        qs.append(parse_q(chunk, f"{lid}.{i+1}"))
    return qs

def parse_q(chunk, qid):
    global checked
    parts, cur = [("Q", [])], None
    for line in chunk.split("\n"):
        m = re.match(r"^(\*=|\*|E:|N:|V:|T:|K:|G:|R:)\s?(.*)$", line)
        if m: parts.append((m.group(1), [m.group(2)]))
        else: parts[-1][1].append(line)
    q = {"id": qid, "o": [], "a": []}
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
        elif k == "K:": q["keep"] = 1
        elif k == "G:": q["g"] = {"cols": [inline(c) for c in s.split(" | ")], "rows": []}
        elif k == "R:":
            a, n = s.rsplit("=>", 1); q["g"]["rows"].append([inline(a), int(n) - 1])
        elif k == "V:" and CHECK:
            import sympy
            env = {n: getattr(sympy, n) for n in dir(sympy) if not n.startswith("_")}
            env.update(x=sympy.Symbol("x", real=True), t=sympy.Symbol("t", real=True), z=sympy.Symbol("z"), R=sympy.Rational)
            checked += 1
            try: ok = bool(eval(s, env))
            except Exception as e: ok = False; s += f"  ({e})"
            if not ok: errors.append(f"{q['id']}: check failed: {s}")
    if "g" in q:
        q.pop("o"); q.pop("a")
        if len(q["g"]["rows"]) < 2 or any(not 0 <= r[1] < len(q["g"]["cols"]) for r in q["g"]["rows"]): errors.append(f"{q['id']}: bad grid")
        if len(q["g"]["cols"]) > 3 and any("\\(" in c for c in q["g"]["cols"]): errors.append(f"{q['id']}: math can't be shown in a drop-down")
    elif "n" in q: q.pop("o"); q.pop("a")
    elif not q["a"] or len(q["o"]) < 3: errors.append(f"{q['id']}: needs options and an answer")
    elif len(set(q["o"])) != len(q["o"]): errors.append(f"{q['id']}: duplicate options")
    if not q.get("e"): errors.append(f"{q['id']}: no explanation")
    return q

lessons, order = {}, []
for f in sorted(p for p in SRC.glob("*/*.md") if p.parent.name != "exams"):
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
SIGNS = json.loads((SRC / "signs.json").read_text())   # the symbol on each lesson's route shield
for l in order:
    if l not in SIGNS: errors.append(f"{l}: no symbol in src/signs.json")
    if "<svg" not in lessons[l]["html"]: errors.append(f"{l}: no figure")
AREA_OF = {t: next(lessons[l]["area"] for l in order if t in lessons[l]["tests"] and (t != "5733" or lessons[l]["area"] == "math")) for t in TESTS}
(ROOT / "assets/art").mkdir(exist_ok=True)
for n, f in art.SCENES.items(): (ROOT / f"assets/art/{n}.svg").write_text(f())
order.sort(key=lambda l: list(AREAS).index(lessons[l]["area"]))

def nav(cur, root):
    out = []
    def a(href, label, key): return f'<a href="{root}{href}"{" class=\"on\" aria-current=\"page\"" if key == cur else ""} data-l="{key}">{label}</a>'
    for href, label, key in (("index.html", "Start here", "home"), ("exam.html", "Practice exams", "exam"), ("practice.html", "Practice by topic", "practice"), ("formulas.html", "Formula sheet", "formulas"), ("progress.html", "My progress", "progress")):
        out.append(f"<li>{a(href, label, key)}</li>")
    for ar, name in AREAS.items():
        ids = [l for l in order if lessons[l]["area"] == ar]
        if not ids: continue
        out.append(f'<li class="grp" data-area="{ar}">{name}</li>')
        for g in dict.fromkeys(lessons[l]["group"] for l in ids):
            sub = [l for l in ids if lessons[l]["group"] == g]
            out.append(f'<li><details{" open" if cur in sub else ""}><summary>{g}<small data-count="{" ".join(sub)}">{len(sub)}</small></summary><ul>' + "".join(f"<li>{a('learn/'+l+'.html', html.escape(lessons[l]['title']), l)}</li>" for l in sub) + "</ul></details></li>")
    return "\n".join(out)

tpl = (ROOT / "template.html").read_text()
def hero(area, root, title, lede, top="", sign="", extra=""):
    """The big road sign at the top of a page, with its subject's scenery below the text."""
    post = f'<div class="post">{art.shield(sign)}</div>' if sign else ""
    return f'<header class="hero"><div class="say">{top}<h1>{title}</h1>{lede}{extra}</div><div class="scene"><img src="{root}assets/art/{area}.svg" alt="">{post}</div></header>'

def page(path, title, key, body, data=None, area="home"):
    root = "../" if "/" in path else ""
    d = f"<script>window.PAGE={json.dumps(data, ensure_ascii=False).replace('</', '<\\/')}</script>" if data else ""
    s = tpl
    for k, v in dict(TITLE=html.escape(title), NAV=nav(key, root), CONTENT=body, DATA=d, KEY=key, ROOT=root, AREA=area).items():
        s = s.replace(f"<!--{k}-->", v)
    (ROOT / path).write_text(s)

def chips(l, root):
    return " ".join(f'<a class="chip" href="{root}{t}.html" title="{html.escape(TESTS[t]["name"])}">{t} <span>{html.escape(TESTS[t]["cats"][c][0])}</span></a>' for t, c in lessons[l]["tests"].items())

for f in ROOT.glob("learn/*.html"): f.unlink()
for i, lid in enumerate(order):
    L = lessons[lid]
    prev, nxt = (order[i-1] if i else None), (order[i+1] if i+1 < len(order) else None)
    pn = '<nav class="pn" aria-label="Previous and next lesson">' + (f'<a href="{prev}.html"><small>Previous</small>{html.escape(lessons[prev]["title"])}</a>' if prev else "<span></span>") + (f'<a href="{nxt}.html"><small>Next</small>{html.escape(lessons[nxt]["title"])}</a>' if nxt else "") + "</nav>"
    page(f"learn/{lid}.html", L["title"], lid, f'<article class="lesson">{hero(L["area"], "../", html.escape(L["title"]), f"""<p class="lede">{inline(L["sum"])}</p>""", f"""<div class="chips">{chips(lid, "../")}</div>""", SIGNS.get(lid, ""))}{L["html"]}</article><section class="quiz" aria-labelledby="qh"><h2 id="qh">Check yourself</h2><div id="quiz"></div></section>{pn}', {"lesson": lid}, L["area"])

# Practice exams: src/exams/<test>-<number>.md, one fixed test per file
def optnum(o):
    s = re.sub(r"<[^>]+>|[\\\\(),$]|&[a-z]+;", "", re.sub(r"\\\\d?frac\{?(\d+)\}?\{?(\d+)\}?", r" \1/\2 ", o)).replace("−", "-").strip()
    m = re.match(r"^(?:about )?(-?\d*\.?\d+)(?:/(\d+))?(?:\s*(?:%|°|[a-zπ/]).{0,24})?$", s)
    return float(m[1]) / float(m[2] or 1) if m else None

exams, spread = {}, {}
for f in sorted((SRC / "exams").glob("*.md")):
    name = f.stem; t, form = name.split("-"); T = TESTS[t]; rnd = random.Random(name)
    sections, group, count, seen = [], None, {}, {}
    for chunk in re.split(r"^(?=(?:Q\[|P:|S:|W\[))", f.read_text(), flags=re.M)[1:]:
        if chunk.startswith("S:"):
            n, m = chunk[2:].strip().split("|"); sections.append({"name": n.strip(), "min": float(m), "groups": []}); group = None; continue
        if not sections: sections.append({"name": "", "min": T["minutes"], "groups": []})
        if chunk.startswith("P:"):
            s = chunk[2:].strip(); group = {"p": md(s), "qs": []} if s else None
            if group: sections[-1]["groups"].append(group)
            continue
        kind, tag, body = re.match(r"^(\w)\[([^\]]+)\]:\s?([\s\S]*)$", chunk).groups()
        qid = f"x{name}.{sum(count.values())+1}"
        *c, lid = tag.split()
        if lid not in lessons: errors.append(f"{qid}: unknown lesson {lid}"); continue
        cat = c[0] if c else lessons[lid]["tests"].get(t)
        if cat not in T["cats"]: errors.append(f"{qid}: {lid} isn't on {t}"); continue
        if kind == "W":
            p, e = body.split("\nE:", 1); q = {"id": f"x{name}.w{len(sections)}", "w": 1, "q": md(p), "e": md(e)}
        else:
            q = parse_q(body, qid); count[cat] = count.get(cat, 0) + 1
            if "o" in q:
                nums = [optnum(o) for o in q["o"]]
                keep = q.pop("keep", 0) or (None not in nums and nums in (sorted(nums), sorted(nums, reverse=True)))
                if not keep:
                    o = list(range(len(q["o"]))); rnd.shuffle(o)
                    q["o"], q["a"] = [q["o"][i] for i in o], sorted(o.index(i) for i in q["a"])
                q["fix"] = 1
                if len(q["a"]) == 1: spread.setdefault(name, {}).setdefault(q["a"][0], []).append(qid)
            elif "/" in str(q.get("n", "")): q["fr"] = 1
            if q["q"] in seen: errors.append(f"{qid}: same question as {seen[q['q']]}")
            if not group: seen[q["q"]] = qid
        q["lesson"], q["cat"] = lid, cat
        if group: group["qs"].append(q)
        else: sections[-1]["groups"].append({"qs": [q]})
    if t not in ("5713", "5723"):
        for s in sections: rnd.shuffle(s["groups"])
    want = {c: v[1] for c, v in T["cats"].items()}
    if count != want: errors.append(f"exam {name}: has {count}, needs {want}")
    exams.setdefault(t, []).append(int(form))
    (ROOT / "assets/exams").mkdir(exist_ok=True)
    (ROOT / f"assets/exams/{name}.js").write_text("window.EXAM=" + json.dumps({"t": t, "f": int(form), "sections": sections}, ensure_ascii=False, separators=(",", ":")) + ";\n")
for t in exams: exams[t].sort()

for t, T in TESTS.items():
    rows, total = [], sum(c[1] for c in T["cats"].values())
    for c, (cname, n) in T["cats"].items():
        ids = [l for l in order if lessons[l]["tests"].get(t) == c]
        if not ids: errors.append(f"{t}: no lessons for {c}")
        rows.append(f'<section class="cat"><header><h2>{cname}</h2><span>about {n} of {total} questions</span></header><div class="wbar"><i style="width:{100*n/total:.0f}%"></i></div><ul class="list routes">' + "".join(f'<li><a href="learn/{l}.html" data-l="{l}">{art.shield(SIGNS.get(l, ""))}<b>{html.escape(lessons[l]["title"])}</b><span>{inline(lessons[l]["sum"])}</span></a></li>' for l in ids) + "</ul></section>")
    page(f"{t}.html", f'{T["name"]} ({t})', t, f'<article class="lesson">{hero(AREA_OF[t], "", T["name"], f"""<p class="lede">{T["lede"]}</p>""", sign=t)}<dl class="facts"><div><dt>Pass in NJ</dt><dd>{T["pass"]}</dd></div><div><dt>Questions</dt><dd>{T["shown"]}</dd></div><div><dt>Time</dt><dd>{T["time"]}</dd></div><div><dt>Calculator</dt><dd>{T["calc"]}</dd></div></dl>{md(T["notes"])}<p class="actions">{" ".join(f'<a class="btn" href="exam.html?exam={t}-{n}">Practice Exam {n}</a>' for n in exams.get(t, []))} <a class="btn ghost" href="practice.html?test={t}">Practice by topic</a> <a class="btn ghost" href="{T["guide"]}">Official ETS guide (PDF)</a></p></article>{"".join(rows)}', None, AREA_OF[t])

for name, title, key in (("index", "NJ teacher test prep", "home"), ("exam", "Practice exams", "exam"), ("practice", "Practice by topic", "practice"), ("formulas", "Formula sheet", "formulas"), ("progress", "My progress", "progress")):
    t = (SRC / f"{name}.html").read_text()
    t = re.sub(r"<!--MD-->([\s\S]*?)<!--/MD-->", lambda m: md(m.group(1)), t)
    t = t.replace("<!--NLESSONS-->", str(len(order))).replace("<!--NQ-->", str(sum(len(l["qs"]) for l in lessons.values()))).replace("<!--NEXAMS-->", str(sum(map(len, exams.values()))))
    if name != "index":   # the home page writes its own header
        t = re.sub(r"<h1>(.*?)</h1>\s*(<p class=\"lede\"[\s\S]*?</p>)", lambda m: hero("home", "", m[1], m[2], sign={"exam": "EXIT", "practice": "GO", "formulas": "πr²", "progress": "80%"}[name]), t, count=1)
    page(f"{name}.html", title, key, t)

plain = lambda h: re.sub(r"\s+", " ", html.unescape(re.sub(r"<svg[\s\S]*?</svg>|<[^>]+>", " ", h))).strip()
bank = {"exams": exams, "tests": {t: {k: T[k] for k in ("name", "cats", "minutes", "lede", "pass", "shown", "time", "calc", "chance")} for t, T in TESTS.items()}, "lessons": {l: {"t": lessons[l]["title"], "s": plain(inline(lessons[l]["sum"])), "tests": lessons[l]["tests"], "qs": lessons[l]["qs"]} for l in order}}
(ROOT / "assets/bank.js").write_text("window.BANK=" + json.dumps(bank, ensure_ascii=False, separators=(",", ":")) + ";\n")
(ROOT / "assets/search.js").write_text("window.SEARCH=" + json.dumps([[l, lessons[l]["title"], plain(lessons[l]["html"])[:6000]] for l in order], ensure_ascii=False, separators=(",", ":")) + ";\n")

print(f"{len(order)} lessons, {sum(len(l['qs']) for l in lessons.values())} written questions" + (f", {checked} answers computed" if CHECK else ""))
for t, T in TESTS.items():
    print(t, {c: sum(len(lessons[l]["qs"]) for l in order if lessons[l]["tests"].get(t) == c) for c in T["cats"]}, "needs", {c: v[1] for c, v in T["cats"].items()})
for n, d in spread.items(): print("exam", n, "answer positions", {"ABCDE"[k]: len(v) for k, v in sorted(d.items())})
if errors:
    print("\nPROBLEMS\n" + "\n".join(errors)); sys.exit(1)
