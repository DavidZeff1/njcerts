(function () {
"use strict";
const root = document.body.dataset.root, key = document.body.dataset.key, B = window.BANK, G = window.GEN || {};
const $ = (s, e = document) => e.querySelector(s), $$ = (s, e = document) => [...e.querySelectorAll(s)];
const el = (t, c, h) => { const e = document.createElement(t); if (c) e.className = c; if (h != null) e.innerHTML = h; return e; };
const mathify = e => window.renderMathInElement && renderMathInElement(e, { delimiters: [{ left: "$$", right: "$$", display: true }, { left: "\\(", right: "\\)", display: false }], throwOnError: false });

/* saved progress (this browser only) */
const KEY = "njcerts-v1";
let S = { q: {}, lesson: {}, exams: [] };
try { S = Object.assign(S, JSON.parse(localStorage.getItem(KEY) || "{}")); } catch (e) {}
const save = () => { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} };
const record = (q, ok) => { const r = S.q[q.id] || (S.q[q.id] = [0, 0, 0]); r[ok ? 0 : 1]++; r[2] = ok ? 1 : 0; save(); };


const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const gens = lid => Object.keys(G).filter(g => G[g].l === lid);
function make(g) { // build one generated question
  for (let t = 0; t < 60; t++) {
    const q = G[g].f(); q.id = "g:" + g; q.lesson = G[g].l; q.gen = 1;
    if (q.w) { const o = [q.c, ...q.w.filter((v, i, a) => v !== q.c && a.indexOf(v) === i)].slice(0, 4); if (o.length < 4) continue; const s = shuffle(o); q.o = s; q.a = [s.indexOf(q.c)]; }
    return q;
  }
  return null;
}
const written = lid => B.lessons[lid].qs.map(q => Object.assign({ lesson: lid }, q));

const parseNum = s => { s = s.trim().replace(/[,$%\s]/g, "").replace(/−/g, "-"); const m = s.match(/^(-?\d*\.?\d+)\/(\d*\.?\d+)$/); return m ? m[1] / m[2] : s === "" || isNaN(s) ? NaN : +s; };
const target = q => typeof q.n === "number" ? q.n : parseNum(String(q.n));
const grade = (q, r) => r == null ? false : q.g ? q.g.rows.every((x, i) => r[i] === x[1]) : "n" in q ? Math.abs(parseNum(r) - target(q)) <= (q.tol || 0.0005) : r.length === q.a.length && q.a.every(i => r.includes(i));

let uid = 0;
function card(q, label, val, onChange) {
  const c = el("div", "qcard"), name = "q" + (++uid), multi = q.a && q.a.length > 1;
  const f = el("fieldset"), lg = el("legend");
  lg.append(el("p", "meta", label + (multi ? " · Select all that apply" : q.g ? " · Choose one answer for each row" : q.fr ? " · Enter a fraction" : "n" in q ? " · Type your answer" : "")), el("div", "qtext", q.q));
  f.append(lg); c.append(f);
  if (q.g) { // table grid, or drop-downs when there are many choices
    const v = Array.isArray(val) ? val.slice() : q.g.rows.map(() => null), set = (i, k) => { v[i] = k; onChange(v.some(x => x != null) ? v.slice() : null); }, many = q.g.cols.length > 3, tb = el("table", "gridq" + (many ? " many" : ""));
    if (!many) tb.append(el("tr", "", "<td></td>" + q.g.cols.map(h => `<th scope="col">${h}</th>`).join("")));
    q.g.rows.forEach(([t], i) => {
      const tr = el("tr"); tr.dataset.r = i; tr.append(el("td", "", t));
      if (many) { const td = el("td"), s = el("select"); s.setAttribute("aria-label", "Choice for row " + (i + 1)); s.append(new Option("Choose…", "")); q.g.cols.forEach((h, k) => s.append(new Option(h.replace(/<[^>]+>/g, "").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&amp;/g, "&"), k))); s.value = v[i] == null ? "" : v[i]; s.onchange = () => set(i, s.value === "" ? null : +s.value); td.append(s); tr.append(td); }
      else q.g.cols.forEach((h, k) => { const td = el("td", "c"), r = el("input"); r.type = "radio"; r.name = name + "r" + i; r.checked = v[i] === k; r.setAttribute("aria-label", `Row ${i + 1}: ${h.replace(/<[^>]+>/g, "")}`); r.onchange = () => set(i, k); td.append(r); tr.append(td); });
      tb.append(tr);
    });
    const w = el("div", "scroll"); w.append(tb); f.append(w);
  } else if (q.fr) {
    const p = String(val || "/").split("/"), w = el("div", "frac"), mk = (k, a) => { const i = el("input", "num"); i.type = "text"; i.inputMode = "numeric"; i.autocomplete = "off"; i.setAttribute("aria-label", a); i.value = p[k] || ""; i.oninput = () => { p[k] = i.value.trim(); onChange(p[0] || p[1] ? p.join("/") : null); }; return i; };
    w.append(mk(0, "Numerator"), mk(1, "Denominator")); f.append(w);
  } else if ("n" in q) {
    const i = el("input", "num"); i.type = "text"; i.inputMode = "text"; i.autocomplete = "off"; i.setAttribute("aria-label", "Your answer"); i.placeholder = "Number or fraction"; i.value = val || "";
    i.oninput = () => onChange(i.value.trim() ? i.value : null); f.append(i);
  } else {
    const ord = q.ord || (q.ord = q.gen || q.fix ? q.o.map((_, i) => i) : shuffle(q.o.map((_, i) => i)));
    ord.forEach(k => {
      const l = el("label", "opt"), i = el("input"); i.type = multi ? "checkbox" : "radio"; i.name = name; i.value = k; i.checked = !!(val && val.includes(k));
      i.onchange = () => { const v = $$("input:checked", f).map(x => +x.value); onChange(v.length ? v : null); };
      l.append(i, el("span", "", q.o[k])); l.dataset.k = k; f.append(l);
    });
  }
  mathify(c); return c;
}
function reveal(c, q, r) {
  const ok = grade(q, r);
  $$("input,select", c).forEach(i => i.disabled = true);
  if (q.g) $$("tr[data-r]", c).forEach(tr => { const i = +tr.dataset.r, good = r && r[i] === q.g.rows[i][1]; tr.classList.add(good ? "right" : "wrong"); tr.append(el("td", "tag", good ? "Correct" : "Answer: " + q.g.cols[q.g.rows[i][1]])); });
  $$(".opt", c).forEach(l => { const k = +l.dataset.k, right = q.a.includes(k), mine = r && r.includes(k); if (right) { l.classList.add("right"); l.append(el("span", "tag", mine ? "Correct" : "Answer")); } else if (mine) { l.classList.add("wrong"); l.append(el("span", "tag", "Your pick")); } });
  const fb = el("div", "fb " + (ok ? "ok" : "no"), `<p class="verdict">${ok ? "Correct" : r == null ? "Not answered" : "Not quite"}${"n" in q && !ok ? ": the answer is " + (q.show || q.n) : ""}</p>${q.e}`);
  fb.setAttribute("role", "status"); mathify(fb); c.append(fb); return ok;
}

const CAR = '<svg viewBox="0 0 60 36"><path d="M3 26V17q0-4 5-5l9-2 7-7q2-2 5-2h10q4 0 6 3l5 7 5 2q4 1 4 6v7z" fill="#e4352b"/><path d="M21 10l5-5q1-1 3-1h3v6zM35 4h5q2 0 3 2l3 4H35z" fill="#bfe6ff"/><circle cx="16" cy="27" r="7" fill="#16191c"/><circle cx="46" cy="27" r="7" fill="#16191c"/><circle cx="16" cy="27" r="3" fill="#dfe5ea"/><circle cx="46" cy="27" r="3" fill="#dfe5ea"/><path d="M55 16h4v4h-4z" fill="#ffe08a"/></svg>';
/* untimed practice: a stack of cards with instant feedback */
function stack(box, qs, opts = {}) {
  box.innerHTML = ""; let right = 0, done = 0; const seen = [];
  const road = el("div", "road", CAR); road.setAttribute("aria-hidden", "true"); road.style.setProperty("--p", 0); if (!opts.again) box.append(road); // the car moves one stop for each answer
  qs.forEach((q, i) => {
    let r = null; const b = el("button", "", "Check answer"); b.type = "button"; b.disabled = true;
    const c = card(q, `Question ${i + 1} of ${qs.length}${opts.topics ? " · " + B.lessons[q.lesson].t : ""}`, null, v => { r = v; b.disabled = v == null; });
    b.onclick = () => {
      b.remove(); const ok = reveal(c, q, r); record(q, ok); right += ok; done++; road.style.setProperty("--p", done / qs.length);
      if (q.gen) { const m = el("button", "ghost", "Try another like this"); m.type = "button"; m.style.marginTop = "10px"; m.onclick = () => { const n = make(q.id.slice(2)); const d = el("div"); c.after(d); stack(d, [n], { again: 1 }); m.remove(); d.querySelector("input")?.focus(); }; c.append(m); }
      if (done === qs.length && !opts.again) {
        const pct = Math.round(100 * right / done), s = el("p", "score", `${right} of ${done} correct (${pct}%). ${pct >= 80 ? "Good. Move on, and come back in a few days to check it stuck." : "Read the explanations for the ones you missed, then try again."}`);
        s.setAttribute("role", "status"); box.append(s);
        const a = el("button", "ghost", "Try again"); a.type = "button"; a.onclick = () => { opts.again2 ? opts.again2() : stack(box, qs.map(x => x.gen ? make(x.id.slice(2)) : Object.assign({}, x, { ord: null })), opts); box.scrollIntoView(); }; box.append(a);
        opts.onDone && opts.onDone(pct);
      }
    };
    c.append(b); box.append(c);
  });
}

/* pools */
const inTest = (t, c) => Object.keys(B.lessons).filter(l => B.lessons[l].tests[t] && (!c || B.lessons[l].tests[t] === c));
function pick(lids, n) { // spread across lessons, prefer unseen and missed questions
  const rank = q => { const r = S.q[q.id]; return (r ? (r[2] ? 2 : .5) : 0) + Math.random(); };
  const piles = shuffle(lids).map(l => { const w = written(l).sort((a, b) => rank(a) - rank(b)), g = shuffle(gens(l)); const o = []; while (w.length || g.length) { if (w.length) o.push(w.shift()); if (g.length) o.push(make(g.shift())); } return o.filter(Boolean); });
  const out = []; while (out.length < n && piles.some(p => p.length)) for (const p of piles) if (p.length && out.length < n) out.push(p.shift());
  const allg = lids.flatMap(gens); let guard = 0; const texts = new Set(out.map(q => q.q));
  while (out.length < n && allg.length && guard++ < 400) { const q = make(allg[Math.floor(Math.random() * allg.length)]); if (q && !texts.has(q.q)) { texts.add(q.q); out.push(q); } }
  return shuffle(out);
}

const avail = (t, c) => { const l = inTest(t, c); return l.some(x => gens(x).length) ? B.tests[t].cats[c][1] : Math.min(B.tests[t].cats[c][1], l.reduce((s, x) => s + B.lessons[x].qs.length, 0)); };
const full = t => Object.keys(B.tests[t].cats).reduce((s, c) => s + avail(t, c), 0);

/* timed test */
function exam(box, t, frac) {
  const T = B.tests[t], qs = Object.entries(T.cats).flatMap(([c, [, n]]) => pick(inTest(t, c), Math.min(avail(t, c), Math.max(1, Math.round(n * frac)))).map(q => Object.assign(q, { cat: c })));
  const list = shuffle(qs), R = list.map(() => null), F = list.map(() => false); let cur = 0, end = Date.now() + T.minutes * 60000 * list.length / Object.values(T.cats).reduce((s, c) => s + c[1], 0), over = false;
  box.innerHTML = ""; const bar = el("div", "exam"), tm = el("span", "timer"), cnt = el("span"), fin = el("button", "ghost", "Finish test"); fin.type = "button"; bar.append(tm, cnt, fin);
  const area = el("div"), grid = el("div", "grid"); grid.setAttribute("aria-label", "Jump to a question"); box.append(bar, area, grid);
  const btns = list.map((_, i) => { const b = el("button", "", i + 1); b.type = "button"; b.onclick = () => show(i); grid.append(b); return b; });
  const paint = () => { btns.forEach((b, i) => { b.className = (R[i] != null ? "ans " : "") + (F[i] ? "flag " : "") + (i === cur ? "cur" : ""); b.setAttribute("aria-label", `Question ${i + 1}${R[i] != null ? ", answered" : ""}${F[i] ? ", flagged" : ""}`); }); cnt.textContent = `${R.filter(r => r != null).length} of ${list.length} answered`; };
  function show(i) {
    cur = i; area.innerHTML = ""; const c = card(list[i], `Question ${i + 1} of ${list.length}`, R[i], v => { R[i] = v; paint(); });
    const row = el("div", "row"), mk = (h, f, d, g) => { const b = el("button", g ? "ghost" : "", h); b.type = "button"; b.disabled = !!d; b.onclick = f; row.append(b); return b; };
    mk("Back", () => show(i - 1), i === 0, 1); mk(F[i] ? "Remove flag" : "Flag for review", e => { F[i] = !F[i]; e.target.textContent = F[i] ? "Remove flag" : "Flag for review"; paint(); }, 0, 1);
    if (i < list.length - 1) mk("Next", () => show(i + 1)); else mk("Finish test", finish);
    area.append(c, row); paint();
  }
  const tick = () => { if (over || !box.isConnected) return; const s = Math.max(0, Math.round((end - Date.now()) / 1000)); tm.textContent = `${Math.floor(s / 3600) ? Math.floor(s / 3600) + ":" : ""}${String(Math.floor(s / 60) % 60).padStart(2, "0")}:${String(s % 60).padStart(2, "0")}`; tm.classList.toggle("low", s < 300); if (!s) return done(); setTimeout(tick, 500); };
  let armed = false;
  function finish() { const left = R.filter(r => r == null).length; if (left && !armed) { armed = true; fin.textContent = `Finish with ${left} blank?`; area.querySelector(".warnline")?.remove(); area.append(el("p", "warnline", `<b>${left} question${left > 1 ? "s are" : " is"} blank.</b> There is no penalty for guessing, so answer them, or press Finish again.`)); return; } done(); }
  fin.onclick = finish;
  window.onbeforeunload = () => over ? undefined : "";
  function done() {
    over = true; window.onbeforeunload = null; box.innerHTML = ""; const cats = {}; let right = 0;
    list.forEach((q, i) => { const ok = grade(q, R[i]); if (R[i] != null) record(q, ok); right += ok; const c = cats[q.cat] || (cats[q.cat] = [0, 0]); c[0] += ok; c[1]++; });
    const pct = Math.round(100 * right / list.length); S.exams.push({ t, d: Date.now(), r: right, n: list.length, cats }); save();
    box.append(el("h2", "", `${right} of ${list.length} correct (${pct}%)`), ...(R.some(r => r == null) ? [el("p", "", `You left ${R.filter(r => r == null).length} blank. Of the ${R.filter(r => r != null).length} you answered, ${right} were right.`)] : []), el("p", "", `This test drew random questions from the lessons. For something closer to the real test, with an estimated Praxis score, take a <a href="${root}exam.html">practice exam</a>. Aim for 80% or better on two full tests in a row before you book.`));
    box.append(el("div", "bars", Object.entries(cats).map(([c, [a, n]]) => `<div><span>${T.cats[c][0]}</span><span>${a} of ${n}</span><span class="wbar"><i style="width:${100 * a / n}%"></i></span></div>`).join("")));
    const miss = {}; list.forEach((q, i) => { if (!grade(q, R[i])) miss[q.lesson] = (miss[q.lesson] || 0) + 1; });
    const top = Object.entries(miss).sort((a, b) => b[1] - a[1]).slice(0, 6);
    if (top.length) box.append(el("h2", "", "Study these next"), el("ul", "list", top.map(([l, n]) => `<li><a href="${root}learn/${l}.html"><b>${B.lessons[l].t}</b><span>${n} missed</span></a></li>`).join("")));
    box.append(el("h2", "", "Review every question"));
    list.forEach((q, i) => { const c = card(q, `Question ${i + 1} · ${B.lessons[q.lesson].t}`, R[i], () => {}); reveal(c, q, R[i]); box.append(c); });
    $("#main").focus(); window.scrollTo(0, 0);
  }
  show(0); tick();
}

window.NJ = { S, save, KEY, B, root, $, $$, el, mathify, record, grade, card, reveal, stack };

/* page wiring */
$$("[data-l]").forEach(a => { if ((S.lesson[a.dataset.l] || 0) >= 80) a.classList.add("done"); });
$$("[data-count]").forEach(s => { const ids = s.dataset.count.split(" "), n = ids.filter(l => (S.lesson[l] || 0) >= 80).length; s.textContent = `${n}/${ids.length}`; });
$("#menu").onclick = e => { const o = document.body.classList.toggle("open"); e.target.setAttribute("aria-expanded", o); e.target.textContent = o ? "Close" : "Contents"; };
$("#theme").onclick = () => { const d = document.documentElement, dark = d.dataset.theme ? d.dataset.theme === "dark" : matchMedia("(prefers-color-scheme:dark)").matches; d.dataset.theme = dark ? "light" : "dark"; try { localStorage.setItem("njcerts-theme", d.dataset.theme); } catch (e) {} };
const on = $("#nav a.on"); if (on && innerWidth > 900) { const s = $("#side"); s.scrollTop = on.getBoundingClientRect().top - s.getBoundingClientRect().top - 200; }
let loading;
$("#q").oninput = e => {
  const v = e.target.value.trim().toLowerCase(), box = $("#results");
  const run = () => { box.innerHTML = ""; if (v.length < 2) return; const w = v.split(/\s+/); const hit = SEARCH.map(([l, t, x]) => { const T = t.toLowerCase(), X = x.toLowerCase(); return [l, t, x, w.every(k => T.includes(k) || X.includes(k)) ? (w.some(k => T.includes(k)) ? 10 : 1) : 0, X.indexOf(w[0])]; }).filter(r => r[3]).sort((a, b) => b[3] - a[3]).slice(0, 12);
    if (!hit.length) return box.append(el("li", "", "<small>No lessons match that.</small>"));
    hit.forEach(([l, t, x, , p]) => { const li = el("li"), a = el("a"); a.href = root + "learn/" + l + ".html"; a.textContent = t; const s = el("small"); s.textContent = p > -1 ? "…" + x.slice(Math.max(0, p - 30), p + 60).replace(/\\\(|\\\)|\$\$/g, "") + "…" : ""; a.append(s); li.append(a); box.append(li); }); };
  if (window.SEARCH) return run(); if (!loading) { loading = el("script"); loading.src = root + "assets/search.js"; document.head.append(loading); } loading.addEventListener("load", run);
};
mathify($("#main"));

if (window.PAGE && PAGE.lesson) {
  const l = PAGE.lesson, start = () => stack($("#quiz"), [...shuffle(written(l)), ...gens(l).map(make).filter(Boolean)], { onDone: p => { S.lesson[l] = Math.max(S.lesson[l] || 0, p); save(); }, again2: () => start() });
  start();
}
if (key === "practice") {
  const box = $("#run"), p = new URLSearchParams(location.search), ts = $("#test"), topics = $("#topics");
  Object.entries(B.tests).forEach(([t, T]) => ts.add(new Option(`${T.name} (${t})`, t)));
  if (B.tests[p.get("test")]) ts.value = p.get("test"); if (p.get("mode")) $(`[name=mode][value=${p.get("mode")}]`).checked = true;
  const mode = () => $("[name=mode]:checked").value;
  const sync = () => { const t = ts.value, T = B.tests[t], tot = full(t); topics.innerHTML = "<legend>Topics</legend>" + Object.entries(T.cats).map(([c, [n]]) => `<label><input type="checkbox" value="${c}" checked> ${n}</label>`).join(""); topics.hidden = mode() !== "topic"; $("#lenwrap").hidden = mode() === "missed";
    $("#len").innerHTML = mode() === "timed" ? `<option value="1">Full length: ${tot} questions, ${T.minutes} minutes</option><option value="0.5">Half: about ${Math.round(tot / 2)} questions, ${Math.round(T.minutes / 2)} minutes</option><option value="0.25">Quarter: about ${Math.round(tot / 4)} questions, ${Math.round(T.minutes / 4)} minutes</option>` : "<option>10</option><option selected>20</option><option>40</option>"; };
  ts.onchange = sync; $$("[name=mode]").forEach(m => m.onchange = sync); sync();
  $("#setup").onsubmit = e => {
    e.preventDefault(); const t = ts.value; $("#setup").hidden = true; const intro = $("#intro"); intro.hidden = true;
    if (mode() === "timed") return exam(box, t, +$("#len").value);
    let qs;
    if (mode() === "missed") { qs = inTest(t).flatMap(l => [...written(l), ...gens(l).map(g => S.q["g:" + g] ? make(g) : null).filter(Boolean)]).filter(q => S.q[q.id] && !S.q[q.id][2]); qs = shuffle(qs).slice(0, 40); }
    else { const cs = $$("input:checked", topics).map(i => i.value); qs = pick(cs.flatMap(c => inTest(t, c)), +$("#len").value); }
    if (!qs.length) { box.innerHTML = "<p>Nothing here yet. Questions you miss will show up in this list.</p>"; $("#setup").hidden = false; return; }
    stack(box, qs, { topics: 1, again2: () => location.reload() });
  };
}
if (key === "progress") {
  const box = $("#prog"); let any = false;
  Object.entries(B.tests).forEach(([t, T]) => {
    const rows = Object.entries(T.cats).map(([c, [n]]) => { let r = 0, a = 0; inTest(t, c).forEach(l => [...B.lessons[l].qs.map(q => q.id), ...gens(l).map(g => "g:" + g)].forEach(i => { const s = S.q[i]; if (s) { a++; r += s[2]; } })); return [n, r, a]; });
    const ls = inTest(t), d = ls.filter(l => (S.lesson[l] || 0) >= 80).length; if (!rows.some(r => r[2]) && !S.exams.some(x => x.t === t)) return; any = true;
    box.append(el("h2", "", `${T.name} (${t})`), el("p", "", `${d} of ${ls.length} lessons at 80% or better. The bars show how many of the questions you have tried were right last time.`), el("div", "bars", rows.map(([n, r, a]) => `<div><span>${n}</span><span>${a ? r + " of " + a : "not started"}</span><span class="wbar"><i style="width:${a ? 100 * r / a : 0}%"></i></span></div>`).join("")));
    const ex = S.exams.filter(x => x.t === t); if (ex.length) box.append(el("h3", "", "Timed tests"), el("ul", "", ex.slice(-8).reverse().map(x => `<li>${new Date(x.d).toLocaleDateString()}, ${x.f ? "Practice Exam " + x.f + (x.est && !x.part ? " (estimated score " + x.est + ")" : "") : "random mix"}: ${x.r} of ${x.n}${x.part ? " answered" : ""} (${Math.round(100 * x.r / x.n)}%)${x.part ? ", stopped early" : ""}</li>`).join("")));
  });
  if (!any) box.append(el("p", "", "Nothing yet. Answer a few questions and your results will appear here."));
  $("#export").onclick = () => { const a = el("a"); a.href = URL.createObjectURL(new Blob([JSON.stringify(S)], { type: "application/json" })); a.download = "njcerts-progress.json"; a.click(); };
  $("#import").onchange = async e => { try { const d = JSON.parse(await e.target.files[0].text()); if (!d.q || !d.lesson) throw 0; localStorage.setItem(KEY, JSON.stringify(d)); location.reload(); } catch (x) { $("#msg").textContent = "That file isn't a progress file from this site."; } };
  let sure = false; $("#reset").onclick = e => { if (!sure) { sure = true; e.target.textContent = "Press again to erase everything"; return; } localStorage.removeItem(KEY); location.reload(); };
}
})();
