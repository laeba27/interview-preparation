# Builds ../notes/exam-roadmap.html from content.py.
# Run from anywhere:  python3 preparation/exam-roadmap-src/build.py
import os
from html import escape as e
from content import EXAMS, PHASES, CALENDAR, PARTS

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "notes", "exam-roadmap.html")
ORDER = list(EXAMS)


def keys(s):
    return [k for k in s.split() if k in EXAMS]


def chips(major, also):
    m, a = keys(major), keys(also)
    if len(m) == len(EXAMS):
        return '<span class="ex maj">All exams</span>'
    out = [f'<span class="ex maj" title="Major in {e(EXAMS[k][0])}">{e(EXAMS[k][1])}</span>' for k in m]
    out += [f'<span class="ex also" title="Also asked in {e(EXAMS[k][0])}">{e(EXAMS[k][1])}</span>' for k in a]
    return "".join(out)


def names(ks):
    return ", ".join(EXAMS[k][0] for k in ks) or "—"


def card(pid, cid, ch):
    title, cover, major, also, target, link = ch
    start = title.startswith("*")
    title = title.lstrip("*")
    pill = '<span class="pill easy">Start here</span>' if start else ""
    more = f'<p class="rm-link"><b>Study from:</b> <a href="{e(link)}">{e(link[:-5].replace("-", " ").title())} notes</a></p>' if link else ""
    return f'''<details class="lc rm" id="rm-{pid}-{cid}" data-maj="{e(" ".join(keys(major)))}" data-also="{e(" ".join(keys(also)))}">
<summary><span class="lc-num">{pid}.{cid}</span><span class="lc-title">{e(title)}</span>{pill}<span class="exs">{chips(major, also)}</span></summary>
<div class="lc-body">
<p><b>Cover:</b> {e(cover)}</p>
<p><b>Major in:</b> {e(names(keys(major)))}<br><b>Also asked in:</b> {e(names(keys(also)))}</p>
<p class="tip"><b>Target:</b> {e(target)}</p>
{more}
</div>
</details>'''


side, body = {}, []
total = 0
for pid, (group, title, phase, intro, chapters) in enumerate(PARTS, 1):
    side.setdefault(group, []).append(f'<a href="#s{pid}">{pid} · {e(title.split(" — ")[-1] if " — " in title else title)} <span class="rm-n"></span></a>')
    cards = "\n\n".join(card(pid, cid, ch) for cid, ch in enumerate(chapters, 1))
    total += len(chapters)
    body.append(f'''<section id="s{pid}" class="rm-sec">
<div class="part">Part {pid} — {e(title)}</div>
<p class="topic-intro"><span class="phase-tag">{e(phase)}</span> {e(intro)}</p>
<div class="progress"><div class="bar"><div class="fill"></div></div><span class="count"></span></div>

{cards}
</section>''')

aside = "\n".join(f'  <h2>{e(g)}</h2>\n  <nav>\n    ' + "\n    ".join(links) + "\n  </nav>" for g, links in side.items())

phase_rows = "".join(
    f"<tr><td><b>{e(p)}</b><br><small>{e(when)}</small></td><td><b>{e(name)}</b><br>{e(what)}</td><td>{e(parts)}</td></tr>"
    for p, when, name, what, parts in PHASES)
cal_rows = "".join(f"<tr><td>{e(x)}</td><td>{e(y)} <span class=\"tag-exp\">Expected</span></td></tr>" for x, y in CALENDAR)
exam_btns = '<button type="button" class="exf-btn" data-ex="all" aria-pressed="true">All exams</button>' + "".join(
    f'<button type="button" class="exf-btn" data-ex="{k}" aria-pressed="false" title="{e(v[0])}">{e(v[1])}</button>'
    for k, v in EXAMS.items())
legend = " · ".join(f"<b>{e(v[1])}</b> = {e(v[0])}" for v in EXAMS.values())

html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Govt Officer + CAT 2027 Roadmap</title>
<link rel="stylesheet" href="../assets/notes.css">
<script>
  try {{ document.documentElement.setAttribute("data-theme",
    localStorage.getItem("notes-theme") || "light"); }} catch (e) {{}}
</script>
<style>
.exs{{display:inline-flex;flex-wrap:wrap;gap:4px;margin-right:auto;}}
.ex{{font-size:10.5px;font-weight:650;padding:1px 7px;border-radius:20px;white-space:nowrap;letter-spacing:.02em;}}
.ex.maj{{background:var(--sky);color:var(--sky-ink);border:1px solid var(--sky-ink);}}
.ex.also{{color:var(--muted);border:1px dashed var(--line);}}
.phase-tag{{display:inline-block;font-size:11px;font-weight:700;letter-spacing:.04em;padding:2px 9px;border-radius:20px;
  background:var(--sun);color:var(--sun-ink);margin-right:4px;vertical-align:1px;}}
.tag-exp{{font-size:10.5px;font-weight:700;padding:1px 7px;border-radius:20px;background:var(--sun);color:var(--sun-ink);white-space:nowrap;}}
.exf{{position:sticky;top:0;z-index:5;background:var(--bg);padding:10px 0;margin:14px 0 6px;border-bottom:1px solid var(--line);
  display:flex;flex-wrap:wrap;gap:6px;align-items:center;}}
.exf-label{{font-size:11px;letter-spacing:.08em;text-transform:uppercase;font-weight:700;color:var(--muted);margin-right:4px;}}
.exf-btn{{font:inherit;font-size:13px;font-weight:600;padding:5px 11px;border-radius:8px;cursor:pointer;
  background:var(--panel);color:var(--text);border:1.5px solid var(--line);}}
.exf-btn:hover{{border-color:var(--sky-ink);}}
.exf-btn[aria-pressed="true"]{{background:var(--sky);color:var(--sky-ink);border-color:var(--sky-ink);}}
.exf-major{{margin-left:auto;}}
.exf-count{{font-size:12.5px;color:var(--muted);width:100%;}}
details.rm.ex-hidden,section.rm-sec.ex-hidden{{display:none;}}
.rm-link{{font-size:14px;}}
.legend-ex{{font-size:13px;color:var(--muted);line-height:1.8;}}
@media (max-width:520px){{ .exf{{position:static;}} .exf-major{{margin-left:0;}} }}
</style>
</head>
<body data-roadmap="exam-2027">
<div class="scrim"></div>
<button class="icon-btn" id="reopen" title="Show sidebar ([)" aria-label="Show sidebar">☰</button>
<div class="layout">

<aside>
  <div class="sidebar-head">
    <a class="back-link" href="../index.html">← All topics</a>
    <button class="icon-btn" id="collapseBtn" title="Hide sidebar ([)" aria-label="Hide sidebar">‹</button>
  </div>
  <input id="search" type="text" placeholder="Filter parts…" autocomplete="off">
  <h2>Start</h2>
  <nav>
    <a href="#start">How to Use This Roadmap</a>
  </nav>
{aside}
</aside>

<main>
<nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="../index.html">Home</a></li><li><a href="../index.html#govt">Government Exams</a></li><li><span aria-current="page">Officer + CAT 2027 Roadmap</span></li></ol></nav>
<header class="top">
  <h1>Govt Officer + CAT 2027 Roadmap</h1>
  <div class="top-actions">
    <button class="ghost" id="menuBtn">☰ Parts</button>
    <a class="ghost-link" href="../syllabus/bank-exams.html">Bank syllabus</a>
    <a class="ghost-link" href="../syllabus/cat.html">CAT syllabus</a>
    <button class="ghost" id="theme">Dark mode</button>
  </div>
</header>
<p class="sub">One combined checklist for officer-grade exams (SBI PO, IBPS PO, RBI Grade B, SEBI and NABARD Grade A, IT Officer, Insurance AO) and CAT 2027. {total} chapters, ordered from where to start, each tagged with the exams where it matters most.</p>

<section id="start">
<div class="plain">
<span class="plain-label">How to use this roadmap</span>
<p>Work through the parts <b>in order inside each subject</b>; chapters marked <span class="pill easy">Start here</span> come first. Subjects run in parallel: do some quant, reasoning, English and current affairs every day.</p>
<p>Each chapter shows exam tags. A <span class="ex maj">filled</span> tag means the chapter is a <b>major scoring area</b> in that exam. A <span class="ex also">dashed</span> tag means it is asked, but only a little.</p>
<p>Use the <b>exam filter</b> below to see only the chapters for one exam. Tick <b>Done</b> when you can solve the chapter's questions at the target speed. Ticks are saved in this browser.</p>
<p class="analogy">Common chapters (arithmetic, DI, reading, grammar) count for almost every exam, including CAT, so they give the best return on your time. Stream subjects (ESI, F&amp;M, ARD, IT) are only for the exams that ask them.</p>
</div>
<p class="legend-ex">{legend}</p>

<h4>Year plan: Nov 2026 → Nov 2027</h4>
<div class="table-wrap"><table>
<tr><th>Phase</th><th>Focus</th><th>Parts</th></tr>
{phase_rows}
</table></div>

<h4>Exam calendar to plan around</h4>
<div class="table-wrap"><table>
<tr><th>Exam</th><th>Expected window</th></tr>
{cal_rows}
</table></div>
<p class="tip">Windows are estimates from the 2026 cycles. Check the <a href="../syllabus/bank-exams.html">Bank</a>, <a href="../syllabus/govt-exams.html">UPSC/Railway/PSU</a> and <a href="../syllabus/cat.html">CAT</a> syllabus pages for official dates.</p>

<h4>Daily routine (4–5 hours)</h4>
<ul>
<li><b>Quant:</b> 1.5 h (Parts 1–3)</li>
<li><b>Reasoning or DILR:</b> 1 h (Parts 4–6)</li>
<li><b>English / RC:</b> 1 h, including the editorial (Part 7)</li>
<li><b>Current affairs:</b> 30–45 min (Part 8)</li>
<li><b>Stream subject:</b> 1 h from Phase 2 (Parts 9–12, only the ones your target exams need)</li>
</ul>

<div class="progress rm-total"><div class="bar"><div class="fill"></div></div><span class="count"></span></div>
<div class="qa-tools rm-tools">
  <button class="ghost" id="rmExpand">Expand all</button>
  <button class="ghost" id="rmHideDone" aria-pressed="false">Hide done</button>
  <button class="ghost" id="rmReset">Reset ticks</button>
</div>
<div class="rm-map" id="rmMap"></div>

<div class="exf" role="group" aria-label="Filter chapters by exam">
  <span class="exf-label">Show chapters for</span>
  {exam_btns}
  <button type="button" class="exf-btn exf-major" id="exMajor" aria-pressed="false">Major only</button>
  <span class="exf-count" id="exCount"></span>
</div>
</section>

{chr(10).join(body)}

</main>
</div>

<script src="../assets/notes.js"></script>
<script>
(function examFilter(){{
  const btns = [...document.querySelectorAll(".exf-btn[data-ex]")];
  const major = document.getElementById("exMajor");
  const count = document.getElementById("exCount");
  const cards = [...document.querySelectorAll("details.rm")];
  let sel = "all", majOnly = false;
  try {{ sel = localStorage.getItem("exam-roadmap-filter") || "all"; majOnly = localStorage.getItem("exam-roadmap-major") === "1"; }} catch (e) {{}}
  function apply() {{
    let shown = 0;
    cards.forEach(d => {{
      const maj = d.dataset.maj.split(" ").filter(Boolean), also = d.dataset.also.split(" ").filter(Boolean);
      const ok = sel === "all" ? (!majOnly || maj.length > 0)
        : maj.includes(sel) || (!majOnly && also.includes(sel));
      d.classList.toggle("ex-hidden", !ok);
      if (ok) shown++;
    }});
    document.querySelectorAll("section.rm-sec").forEach(s =>
      s.classList.toggle("ex-hidden", !s.querySelector("details.rm:not(.ex-hidden)")));
    btns.forEach(b => b.setAttribute("aria-pressed", String(b.dataset.ex === sel)));
    major.setAttribute("aria-pressed", String(majOnly));
    const label = sel === "all" ? "all exams" : btns.find(b => b.dataset.ex === sel).title;
    count.textContent = shown + " of " + cards.length + " chapters shown for " + label + (majOnly ? " (major only)" : "");
    try {{ localStorage.setItem("exam-roadmap-filter", sel); localStorage.setItem("exam-roadmap-major", majOnly ? "1" : "0"); }} catch (e) {{}}
  }}
  btns.forEach(b => b.addEventListener("click", () => {{ sel = b.dataset.ex; apply(); }}));
  major.addEventListener("click", () => {{ majOnly = !majOnly; apply(); }});
  if (!btns.some(b => b.dataset.ex === sel)) sel = "all";
  apply();
}})();
</script>
</body>
</html>
'''

with open(OUT, "w", encoding="utf-8") as f:
    f.write(html)
print(f"wrote {os.path.relpath(OUT)} — {len(PARTS)} parts, {total} chapters")
