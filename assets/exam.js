/* Practice exams: fixed tests in assets/exams/, timed like the real thing. */
(function () {
"use strict";
const N = window.NJ, { S, save, B, root, $, $$, el, mathify, grade } = N, box = $("#run"), p = new URLSearchParams(location.search);
S.open = S.open || {}; S.last = S.last || {};
const btn = (t, f, g) => { const b = el("button", g ? "ghost" : "", t); b.type = "button"; b.onclick = f; return b; };
const hms = s => (s >= 3600 ? Math.floor(s / 3600) + ":" : "") + String(Math.floor(s / 60) % 60).padStart(2, "0") + ":" + String(s % 60).padStart(2, "0");
const scaled = (t, pct) => { const c = B.tests[t].chance, v = 100 + 100 * (pct - c) / (.95 - c); return Math.round(Math.max(100, Math.min(200, v))); };
const clock = s => s >= 60 ? Math.floor(s / 60) + " min" + (s % 60 ? " " + s % 60 + " s" : "") : s + " s";
const blank = r => r == null || (Array.isArray(r) && r.some(x => x == null));

function load(id, then) {
  if (!/^\d{4}-\d+$/.test(id)) return menu();
  const s = el("script"); s.src = root + "assets/exams/" + id + ".js";
  s.onload = () => { const E = window.EXAM; E.id = id; E.sections.forEach(x => { x.items = x.groups.flatMap(g => g.qs.map(q => Object.assign(q, { p: g.p }))); }); then(E); };
  s.onerror = () => { box.innerHTML = "<p>That exam couldn't be loaded. Refresh the page to try again.</p>"; };
  document.head.append(s);
}

function menu() {
  $("#list").hidden = false; box.innerHTML = "";
  $("#list").innerHTML = Object.entries(B.exams).sort((a, b) => Object.keys(B.tests).indexOf(a[0]) - Object.keys(B.tests).indexOf(b[0])).sort((a, b) => (b[0] === "5165") - (a[0] === "5165")).map(([t, fs]) => { const T = B.tests[t]; return `<section class="cat"><header><h2>${T.name} ${t}</h2><span>${T.shown} questions, ${T.time}</span></header><ul class="list">` + fs.map(f => { const id = t + "-" + f, h = S.exams.filter(x => x.t === t && x.f === f).pop(); return `<li><a href="?exam=${id}"><b>Practice Exam ${f}</b><span>${S.open[id] ? "In progress" + (h && h.part && h.sid === S.open[id].id ? `: ${h.r} right of the ${h.n} you have checked` : "") : h && h.part ? `Stopped early: ${h.r} right of ${h.n} answered` : h ? `Last result: ${h.r} of ${h.n}, estimated score ${h.est} (pass is ${T.pass})` : "Not taken yet"}</span></a></li>`; }).join("") + "</ul></section>"; }).join("");
}

function intro(E) {
  const T = B.tests[E.t], n = E.sections.reduce((s, x) => s + x.items.filter(q => !q.w).length, 0), essays = E.sections.flatMap(x => x.items).filter(q => q.w).length, open = S.open[E.id], last = S.last[E.id];
  $("#intro").hidden = true; box.innerHTML = "";
  box.append(el("h1", "", `${T.name} ${E.t}: Practice Exam ${E.f}`), el("dl", "facts", `<div><dt>Questions</dt><dd>${n}${essays ? " + " + essays + " essays" : ""}</dd></div><div><dt>Time</dt><dd>${T.time}</dd></div><div><dt>Calculator</dt><dd>${T.calc}</dd></div><div><dt>Pass in NJ</dt><dd>${T.pass}</dd></div>`));
  const li = ["Answers and explanations appear when you finish or stop.", "You don't have to do the whole exam at once. Press “Stop and see my score” at any time to see how you did on the questions you answered, and continue with the rest later.", "You can skip, go back, and flag questions. There is no penalty for a wrong answer, so leave nothing blank."];
  if (E.sections.length > 1) li.push(`There are ${E.sections.length} timed sections: ${E.sections.map(s => `${s.name.toLowerCase()} (${s.min} minutes)`).join(", ")}. You can't go back to a section after you finish it.`);
  if (tools(E.t).length) li.push(`Use the buttons at the top for the ${tools(E.t).map(x => x[0].toLowerCase()).join(" and ")}, as on the real test.`);
  li.push("Your answers are saved in this browser. If you close the page, the clock stops and you can continue later.");
  box.append(el("ul", "", li.map(x => `<li>${x}</li>`).join("")));
  const row = el("p", "actions");
  if (open) row.append(btn("Continue", () => run(E, open)));
  row.append(btn(open ? "Start over" : "Start the exam", () => run(E, null), !!open));
  if (last) row.append(btn("Review my last attempt", () => results(E, last, false), 1));
  const a = el("a", "btn ghost", "All practice exams"); a.href = "exam.html"; row.append(a); box.append(row);
}

function run(E, st) {
  st = st || { s: 0, left: E.sections[0].min * 60, R: E.sections.map(x => x.items.map(() => null)), F: E.sections.map(x => x.items.map(() => 0)), cur: 0 };
  st.id = st.id || Date.now(); st.L = st.L || E.sections.map(x => x.items.map(() => 0)); // L marks questions already checked
  document.body.classList.add("testing"); box.innerHTML = ""; $("#intro").hidden = true;
  const sec = E.sections[st.s], items = sec.items, R = st.R[st.s], F = st.F[st.s], L = st.L[st.s], last = st.s === E.sections.length - 1;
  let end = Date.now() + st.left * 1000, over = false, armed = false;
  const keep = () => { st.left = Math.max(0, Math.round((end - Date.now()) / 1000)); S.open[E.id] = st; save(); };
  const bar = el("div", "exam"), tm = el("span", "timer"), cnt = el("span"), tl = el("span", "row"), fin = btn(last ? "Finish exam" : "Finish section", finish, 1), area = el("div"), grid = el("div", "grid"), panel = el("div", "tools");
  tools(E.t).forEach(([n, f]) => { let w; const b = btn(n, () => { if (!w) { w = f(); panel.append(w); mathify(w); } else w.hidden = !w.hidden; b.setAttribute("aria-expanded", !w.hidden); }, 1); tl.append(b); });
  tl.append(btn("Stop and see my score", stop, 1), fin); bar.append(tm, cnt, tl); grid.setAttribute("aria-label", "Jump to a question"); box.append(bar, panel, area, grid);
  const one = items.length === 1;
  const btns = one ? [] : items.map((_, i) => { const b = btn(i + 1, () => show(i)); grid.append(b); return b; });
  const paint = () => {
    btns.forEach((b, i) => { b.className = (!blank(R[i]) ? "ans " : "") + (F[i] ? "flag " : "") + (i === st.cur ? "cur" : ""); b.setAttribute("aria-label", `Question ${i + 1}${blank(R[i]) ? "" : ", answered"}${F[i] ? ", flagged" : ""}`); });
    cnt.textContent = one ? sec.name : `${R.filter(r => !blank(r)).length} of ${items.length} answered`;
  };
  function show(i) {
    st.cur = i; area.innerHTML = ""; const q = items[i]; armed = false; fin.textContent = last ? "Finish exam" : "Finish section";
    const pair = el("div", q.p ? "pair" : "");
    if (q.p) { const x = el("div", "passage", q.p); x.tabIndex = 0; mathify(x); pair.append(x); }
    if (q.w) { const w = el("div"), t = el("textarea", "essay"), c = el("p", "meta"); t.value = R[i] || ""; t.setAttribute("aria-label", "Your essay"); t.spellcheck = false; const cw = () => { c.textContent = (t.value.trim() ? t.value.trim().split(/\s+/).length : 0) + " words"; }; t.oninput = () => { R[i] = t.value.trim() ? t.value : null; cw(); }; cw(); w.append(el("div", "", q.q), t, c); pair.append(w); }
    else { const c = N.card(q, `Question ${i + 1} of ${items.length}${L[i] ? " · Already checked" : ""}`, R[i], v => { R[i] = v; keep(); paint(); }); if (L[i]) N.reveal(c, q, R[i]); pair.append(c); }
    const row = el("div", "row");
    if (!one) {
      const back = btn("Back", () => show(i - 1), 1); back.disabled = !i;
      const flag = btn(F[i] ? "Remove flag" : "Flag for review", () => { F[i] = F[i] ? 0 : 1; flag.textContent = F[i] ? "Remove flag" : "Flag for review"; keep(); paint(); }, 1);
      row.append(back, flag, i < items.length - 1 ? btn("Next", () => show(i + 1)) : btn("Finish", finish));
    }
    area.append(pair, row); paint(); keep();
    if (area.getBoundingClientRect().top < 0) box.scrollIntoView();
  }
  function stop() {
    keep(); $(".warnline", area)?.remove();
    if (!st.R.some((x, s) => x.some((r, i) => !blank(r) && !E.sections[s].items[i].w))) { area.append(el("p", "warnline", "Answer at least one question first. Then you can see how you did.")); return; }
    over = true; clearInterval(iv); window.removeEventListener("pagehide", keep); document.body.classList.remove("testing"); results(E, st.R, true, st);
  }
  function finish() {
    const n = R.filter(blank).length;
    if (!armed && (n || !last)) { armed = true; fin.textContent = "Press again to finish"; $(".warnline", area)?.remove(); area.append(el("p", "warnline", (n && !one ? `<b>${n} question${n > 1 ? "s are" : " is"} blank.</b> There is no penalty for guessing. ` : "") + "Press “" + fin.textContent + "” at the top to finish.")); return; }
    done();
  }
  function done() {
    over = true; clearInterval(iv); window.removeEventListener("pagehide", keep);
    if (!last) { st.s++; st.cur = 0; st.left = E.sections[st.s].min * 60; S.open[E.id] = st; save(); return run(E, st); }
    delete S.open[E.id]; S.last[E.id] = st.R; save(); document.body.classList.remove("testing"); results(E, st.R, true, null, st);
  }
  const tick = () => { if (over) return; const s = Math.max(0, Math.round((end - Date.now()) / 1000)); tm.textContent = hms(s); tm.classList.toggle("low", s < 300); if (s % 15 === 0) keep(); if (!s) done(); };
  const iv = setInterval(tick, 500); window.addEventListener("pagehide", keep); show(st.cur); tick(); window.scrollTo(0, 0);
}

function results(E, all, fresh, part, was) { // part: the open exam, when stopping early. was: the exam just finished
  const T = B.tests[E.t]; box.innerHTML = ""; $("#intro").hidden = true;
  const list = E.sections.flatMap((x, s) => x.items.map((q, i) => ({ q, r: all[s][i], ok: !q.w && grade(q, all[s][i]), s, i }))).filter(x => !part || !blank(x.r)), mc = list.filter(x => !x.q.w), right = mc.filter(x => x.ok).length, n = mc.length, est = scaled(E.t, right / n), pass = +T.pass, cats = {}, miss = {};
  mc.forEach(({ q, ok }) => { const c = cats[q.cat] || (cats[q.cat] = [0, 0]); c[0] += ok; c[1]++; if (!ok) miss[q.lesson] = (miss[q.lesson] || 0) + 1; });
  const st = part || was, done = mc.filter(x => !blank(x.r)).length, total = E.sections.reduce((a, x) => a + x.items.filter(q => !q.w).length, 0);
  if (fresh) {
    mc.forEach(({ q, r, ok, s, i }) => { if (!blank(r) && !st.L[s][i]) { N.record(q, ok); st.L[s][i] = 1; } });
    S.exams = S.exams.filter(x => x.sid !== st.id); S.exams.push(Object.assign({ t: E.t, f: E.f, d: Date.now(), r: right, n, est, cats, sid: st.id }, part ? { part: 1, total } : {})); save();
  }
  const need = Math.ceil((B.tests[E.t].chance + (pass - 100) / 100 * (.95 - B.tests[E.t].chance)) * n);
  if (part) early(); else { box.append(el("h1", "", `${T.name} ${E.t}: Practice Exam ${E.f}`), el("p", "score", `${right} of ${n} correct (${Math.round(100 * right / n)}%). Estimated Praxis score: ${est}. New Jersey's pass is ${pass}.`));
  box.append(el("p", "", (list.some(x => x.q.w) ? "This estimate leaves out the two essays, which count for a large part of the real score. Mark them yourself below. " : "") + `On this exam, about ${need} right answers is a pass. It's an estimate from how ETS scales its tests, and the real conversion changes a little with each version. Aim for ${Math.min(n, need + Math.ceil(n * .07))} or more to have some room.`));
  if (done < n) box.append(el("p", "", `You left ${n - done} blank, and blanks count as wrong here, as on the real test. Of the ${done} you answered, ${right} were right (${done ? Math.round(100 * right / done) : 0}%).`)); }
  function early() {
    const p = right / n, m = 1.28 * Math.sqrt((p * (1 - p) + .25 / n) / n), lo = scaled(E.t, p - m), hi = scaled(E.t, p + m), sec = E.sections[part.s], here = part.R[part.s].filter((r, i) => !blank(r) && !sec.items[i].w).length, used = Math.round(sec.min * 60 - part.left);
    box.append(el("h1", "", `${T.name} ${E.t}: Practice Exam ${E.f}, so far`), el("p", "score", `${right} of the ${n} you answered were correct (${Math.round(100 * p)}%). The other ${total - n} don't count here.`));
    box.append(el("p", "", n < 15 ? `Answer at least 15 questions to get an estimated Praxis score. ${n} ${n === 1 ? "is" : "are"} too few to say much.` : `If you did as well on the rest, your Praxis score would probably be between ${lo} and ${hi}. New Jersey's pass is ${pass}. The more questions you answer, the narrower this range gets.`));
    if (here > 4 && !sec.items[0].w) box.append(el("p", "", `You used about ${clock(Math.round(used / here))} per question. The real test allows ${clock(Math.round(sec.min * 60 / sec.items.length))}.`));
    const go = el("p", "actions"); go.append(btn(n < total ? "Continue with the rest" : "Back to the exam", () => run(E, part))); box.append(go, el("p", "meta", "The clock is stopped. You can continue now or on another day. Questions you have checked here are locked, because you have seen the answers."));
  }
  box.append(el("div", "bars", Object.entries(cats).map(([c, [a, m]]) => `<div><span>${T.cats[c][0]}</span><span>${a} of ${m}</span><span class="wbar"><i style="width:${100 * a / m}%"></i></span></div>`).join("")));
  const top = Object.entries(miss).sort((a, b) => b[1] - a[1]).slice(0, 6);
  if (top.length) box.append(el("h2", "", "Study these next"), el("ul", "list", top.map(([l, k]) => `<li><a href="learn/${l}.html"><b>${B.lessons[l].t}</b><span>${k} missed</span></a></li>`).join("")));
  const wrong = mc.filter(x => !x.ok).map(x => x.q), row = el("p", "actions"), rev = el("div");
  const draw = only => {
    rev.innerHTML = ""; let shown = null, k = 0;
    list.forEach(({ q, r, ok }) => {
      if (!q.w) k++; if (only && ok) return;
      if (q.p && q.p !== shown) { shown = q.p; const x = el("div", "passage", q.p); mathify(x); rev.append(x); }
      if (q.w) { const w = el("div", "qcard"); w.append(el("div", "", q.q), el("h3", "", "Your essay")); const t = el("div", "yours"); t.textContent = r || "You left this blank."; w.append(t, el("div", "fb ok", q.e)); mathify(w); rev.append(w); return; }
      const c = N.card(q, `Question ${k} · ${B.lessons[q.lesson].t}`, r, () => {}); N.reveal(c, q, r); rev.append(c);
    });
  };
  const all2 = btn(part ? "Show every question I answered" : "Show every question", () => { const o = all2.dataset.on !== "1"; all2.dataset.on = o ? "1" : ""; all2.textContent = o ? "Show only the ones I missed" : part ? "Show every question I answered" : "Show every question"; draw(!o); }, 1);
  if (wrong.length) row.append(btn(`Try the ${wrong.length} I missed again`, () => { box.innerHTML = ""; const d = el("div"); box.append(el("h1", "", "Questions you missed"), d); N.stack(d, wrong.map(q => Object.assign({}, q, { q: (q.p ? `<div class="passage">${q.p}</div>` : "") + q.q })), { topics: 1 }); window.scrollTo(0, 0); }));
  row.append(all2); const a = el("a", "btn ghost", "All practice exams"); a.href = "exam.html"; row.append(a);
  box.append(row, el("h2", "", "Review"), rev); draw(true); $("#main").focus(); window.scrollTo(0, 0);
}

/* on-screen tools */
function tools(t) {
  const ref = $("#ref-" + t), out = [];
  if (t === "5733") out.push(["Calculator", basic]);
  if (t === "5165" || t === "5164") out.push(["Graphing calculator", graphing]);
  if (ref) out.push([ref.dataset.name, () => el("div", "tool ref", ref.innerHTML)]);
  return out;
}
function basic() {
  const w = el("div", "tool basic"), d = el("output", "disp", "0"), k = el("div", "keys"); let cur = "0", acc = null, op = null, fresh = true;
  const f = { "+": (a, b) => a + b, "−": (a, b) => a - b, "×": (a, b) => a * b, "÷": (a, b) => a / b }, put = v => { d.textContent = String(+(+v).toPrecision(10)); };
  const eq = () => { if (op) { acc = f[op](acc, +cur); cur = String(acc); put(acc); op = null; } };
  "C ± √ ÷ 7 8 9 × 4 5 6 − 1 2 3 + 0 . =".split(" ").forEach(c => { const b = btn(c, () => {
    if (/[\d.]/.test(c)) { if (fresh) { cur = "0"; fresh = false; } if (c === "." && cur.includes(".")) return; cur = cur === "0" && c !== "." ? c : cur + c; d.textContent = cur; }
    else if (c === "C") { cur = "0"; acc = op = null; fresh = true; put(0); }
    else if (c === "±") { cur = String(-cur); put(cur); } else if (c === "√") { cur = String(Math.sqrt(+cur)); put(cur); fresh = true; }
    else if (c === "=") { eq(); fresh = true; } else { if (!fresh || op == null) { if (op) eq(); acc = +cur; } op = c; fresh = true; }
  }, 1); if (c === "0") b.className += " wide"; k.append(b); });
  w.append(d, k); return w;
}
function compile(src, deg) { // small expression parser: + - * / ^, functions, pi, e, x
  const t = src.replace(/−/g, "-").replace(/×|·/g, "*").replace(/÷/g, "/").replace(/π/g, "pi").toLowerCase().match(/\d*\.?\d+|asin|acos|atan|sin|cos|tan|sqrt|cbrt|abs|log|ln|pi|e|x|[-+*/^()!]|\S/g) || []; let i = 0;
  const A = deg ? Math.PI / 180 : 1, fact = n => { if (n < 0 || n % 1 || n > 170) return NaN; let v = 1; for (let k = 2; k <= n; k++) v *= k; return v; };
  const fn = { sin: v => Math.sin(v * A), cos: v => Math.cos(v * A), tan: v => Math.tan(v * A), asin: v => Math.asin(v) / A, acos: v => Math.acos(v) / A, atan: v => Math.atan(v) / A, sqrt: Math.sqrt, cbrt: Math.cbrt, abs: Math.abs, log: Math.log10, ln: Math.log };
  const sum = () => { let a = term(); while (t[i] === "+" || t[i] === "-") { const o = t[i++], l = a, r = term(); a = o === "+" ? x => l(x) + r(x) : x => l(x) - r(x); } return a; };
  const term = () => { let a = neg(); for (;;) { const o = t[i]; if (o === "*" || o === "/") { i++; const l = a, r = neg(); a = o === "*" ? x => l(x) * r(x) : x => l(x) / r(x); } else if (o != null && /^([\d.(a-z])/.test(o)) { const l = a, r = pow(); a = x => l(x) * r(x); } else return a; } };
  const neg = () => { if (t[i] === "-") { i++; const a = neg(); return x => -a(x); } if (t[i] === "+") { i++; return neg(); } return pow(); };
  const pow = () => { let a = atom(); while (t[i] === "!") { i++; const l = a; a = x => fact(l(x)); } if (t[i] === "^") { i++; const b = a, r = neg(); return x => { const B0 = b(x), E0 = r(x); return Math.pow(B0, E0); }; } return a; };
  const atom = () => { const k = t[i++]; if (k === "(") { const a = sum(); if (t[i] === ")") i++; return a; } if (fn[k]) { const g = fn[k]; const a = t[i] === "(" ? atom() : neg(); return x => g(a(x)); } if (k === "pi") return () => Math.PI; if (k === "e") return () => Math.E; if (k === "x") return x => x; if (k != null && !isNaN(k)) return () => +k; throw Error("Check the expression"); };
  const r = sum(); if (i < t.length) throw Error("Check the expression"); return r;
}
window.NJ.compile = compile;
function graphing() {
  const w = el("div", "tool graph"); let deg = false, ans = 0;
  w.innerHTML = `<div><label>Calculate<input type="text" class="calc" placeholder="e.g. sqrt(2)*3^4, sin(pi/6), 5!" autocomplete="off" spellcheck="false"></label><output class="disp">0</output><p class="row"><button type="button" class="ghost mode">Radians</button></p><p class="meta">Press Enter to calculate. Functions: sin cos tan asin acos atan sqrt cbrt abs log ln.</p></div>
<div><label>y₁ = <input type="text" class="f1" placeholder="x^2-4" autocomplete="off" spellcheck="false"></label><label>y₂ = <input type="text" class="f2" autocomplete="off" spellcheck="false"></label><p class="win">${[["x0", "x min", -10], ["x1", "x max", 10], ["y0", "y min", -10], ["y1", "y max", 10]].map(([c, n, v]) => `<label>${n}<input type="text" class="${c}" value="${v}"></label>`).join("")}</p><canvas width="520" height="260" role="img" aria-label="Graph"></canvas><p class="meta at">Click the graph to read a point.</p></div>`;
  const q = c => $("." + c, w), cv = $("canvas", w), g = cv.getContext("2d"), num = c => { try { return compile(q(c).value)(0); } catch (e) { return NaN; } }, fmt = v => isFinite(v) ? String(+v.toPrecision(10)) : "Undefined";
  const calc = () => { try { ans = compile(q("calc").value.replace(/ans/gi, "(" + ans + ")"), deg)(0); q("disp").textContent = fmt(ans); } catch (e) { q("disp").textContent = e.message; } };
  q("calc").onkeydown = e => { if (e.key === "Enter") calc(); };
  q("mode").onclick = () => { deg = !deg; q("mode").textContent = deg ? "Degrees" : "Radians"; calc(); draw(); };
  const fs = () => ["f1", "f2"].map(c => { try { return q(c).value.trim() ? compile(q(c).value, deg) : null; } catch (e) { return null; } });
  const css = v => { const s = el("span"); s.style.color = `var(${v})`; w.append(s); const c = getComputedStyle(s).color; s.remove(); return c; };
  function draw() {
    const [x0, x1, y0, y1] = ["x0", "x1", "y0", "y1"].map(num), W = cv.width, H = cv.height; g.clearRect(0, 0, W, H); if (!(x1 > x0 && y1 > y0)) return;
    const X = x => (x - x0) / (x1 - x0) * W, Y = y => (y1 - y) / (y1 - y0) * H, step = d => { const m = 10 ** Math.floor(Math.log10(d / 5)), k = d / 5 / m; return m * (k < 2 ? 1 : k < 5 ? 2 : 5); }, line = (a, b, c, d) => { g.beginPath(); g.moveTo(a, b); g.lineTo(c, d); g.stroke(); };
    g.lineWidth = 1; g.font = "12px system-ui"; const sx = step(x1 - x0), sy = step(y1 - y0);
    for (let v = Math.ceil(x0 / sx) * sx; v <= x1; v += sx) { g.strokeStyle = css("--line"); line(X(v), 0, X(v), H); g.fillStyle = css("--muted"); g.fillText(+v.toPrecision(6), X(v) + 3, Math.min(H - 4, Math.max(12, Y(0) + 13))); }
    for (let v = Math.ceil(y0 / sy) * sy; v <= y1; v += sy) { g.strokeStyle = css("--line"); line(0, Y(v), W, Y(v)); if (Math.abs(v) > 1e-9) { g.fillStyle = css("--muted"); g.fillText(+v.toPrecision(6), Math.min(W - 34, Math.max(3, X(0) + 4)), Y(v) - 3); } }
    g.strokeStyle = css("--ink"); line(X(0), 0, X(0), H); line(0, Y(0), W, Y(0));
    fs().forEach((f, k) => { if (!f) return; g.strokeStyle = css(k ? "--c2" : "--acc"); g.lineWidth = 2.2; g.beginPath(); let on = false, py = 0; for (let i = 0; i <= W; i++) { const y = f(x0 + (x1 - x0) * i / W), c = Y(y); if (!isFinite(c) || (on && Math.abs(c - py) > H * 2)) { on = false; continue; } on ? g.lineTo(i, c) : g.moveTo(i, c); on = true; py = c; } g.stroke(); });
  }
  w.oninput = e => { if (!e.target.classList.contains("calc")) draw(); };
  cv.onclick = e => { const b = cv.getBoundingClientRect(), x = num("x0") + (num("x1") - num("x0")) * (e.clientX - b.left) / b.width, x2 = +x.toPrecision(3); q("at").textContent = `x = ${x2}` + fs().map((f, i) => f ? `, y${"₁₂"[i]} = ${fmt(+f(x2).toPrecision(5))}` : "").join(""); };
  requestAnimationFrame(draw); return w;
}

const id = p.get("exam"); id ? load(id, intro) : menu();
})();
