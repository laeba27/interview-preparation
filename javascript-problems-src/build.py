"""Builds practice/javascript-problems.html from the part files in this folder.

    python3 check.py            # runs every answer with Node, saves real outputs to out/
    python3 build.py            # writes ../practice/javascript-problems.html

Same format as ../java-problems-src (see its build.py for the field list), plus:
    lc       (number, "slug") or None — the matching LeetCode problem, shown as a link
    code     raw JavaScript that prints its example with console.log
"""
import html
import importlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ORDER = ["strings", "arrays", "logic", "classics"]
DIFF = {"e": ("diff-e", "easy", "Easy"), "m": ("diff-m", "medium", "Medium"), "h": ("diff-h", "hard", "Hard")}
esc = html.escape


def load_levels():
    return [importlib.import_module(name).LEVEL for name in ORDER]


def load_outputs():
    outs = {}
    d = os.path.join(HERE, "out")
    if os.path.isdir(d):
        for f in sorted(os.listdir(d)):
            if f.endswith(".json"):
                with open(os.path.join(d, f)) as fh:
                    outs.update(json.load(fh))
    return outs


def problems(level):
    for part in level["parts"]:
        yield from part["problems"]


def card(p, outs):
    cls, pill, label = DIFF[p["d"]]
    lc = ""
    if p.get("lc"):
        num, slug = p["lc"]
        lc = (f'<p><a href="https://leetcode.com/problems/{slug}/" target="_blank" rel="noopener">'
              f'LeetCode {num} ↗</a></p>')
    h = [f'<details class="lc {cls}" id="jsp-{p["n"]}">',
         f'<summary><span class="lc-num">#{p["n"]}</span><span class="lc-title">{esc(p["title"])}</span>'
         f'<span class="pill {pill}">{label}</span></summary>',
         '<div class="lc-body">',
         f'<div class="lc-box lc-problem"><span class="lc-label">The problem</span>\n{p["q"]}\n{lc}</div>']
    if p.get("hint"):
        h.append(f'<div class="lc-box hintbox"><span class="lc-label">Hint</span>\n<p>{p["hint"]}</p>\n</div>')
    h.append(f'<h5 class="step optimal"><span class="n">1</span>The idea</h5>\n{p["idea"]}')
    h.append(f'<h5 class="step optimal"><span class="n">2</span>The code</h5>\n'
             f'<pre><code>{esc(p["code"].strip())}</code></pre>')
    if p.get("cx"):
        t, s = p["cx"]
        h.append(f'<p class="cx"><span class="t">Time {esc(t)}</span><span class="s">Space {esc(s)}</span></p>')
    out = outs.get(str(p["n"]))
    if out is not None:
        h.append('<h5 class="step optimal"><span class="n">3</span>Example run</h5>\n<div class="runs">'
                 f'<div><span class="run-label">Output</span><pre class="run"><code>{esc(out.rstrip())}</code></pre></div>'
                 '</div>')
    if p.get("key"):
        h.append(f'<div class="lc-box key"><span class="lc-label">Remember</span>\n<p>{p["key"]}</p>\n</div>')
    if p.get("trap"):
        h.append(f'<div class="lc-box trap"><span class="lc-label">Watch out</span>\n<p>{p["trap"]}</p>\n</div>')
    h.append('</div>\n</details>')
    return "\n".join(h)


def sidebar(levels):
    h = []
    for L in levels:
        k = L["key"]
        for part in L["parts"]:
            h.append(f'  <h2 data-tab="{k}">{esc(part["title"])}</h2>\n  <nav data-tab="{k}">')
            for p in part["problems"]:
                h.append(f'    <a href="#jsp-{p["n"]}">{p["n"]} · {esc(p["title"])}</a>')
            h.append('  </nav>')
        h.append(f'  <h2 data-tab="{k}">Wrap-up</h2>\n  <nav data-tab="{k}">\n'
                 f'    <a href="#{k}-concepts">Concepts covered</a>\n  </nav>')
    return "\n".join(h)


def glance(levels):
    rows = []
    for i, L in enumerate(levels, 1):
        ps = list(problems(L))
        rng = f'{ps[0]["n"]}–{ps[-1]["n"]}'
        rows.append(f'<tr><td>{i}</td><td>{esc(L["title"])}</td><td>{rng}</td><td>{esc(L.get("time", ""))}</td></tr>')
    return "\n".join(rows)


def panel(L, outs):
    k = L["key"]
    h = [f'<div class="panel" id="panel-{k}" role="tabpanel" aria-labelledby="tab-{k}">',
         '<div class="progress"><div class="bar"><div class="fill"></div></div><span class="count"></span></div>',
         f'<div class="stage">{esc(L["heading"])}<small>{L["intro"]}</small></div>']
    for i, part in enumerate(L["parts"]):
        h.append(f'<section id="{k}-{chr(97 + i)}">')
        h.extend(card(p, outs) for p in part["problems"])
        h.append('</section>')
    h.append(f'<section id="{k}-concepts">\n<h3>Concepts covered in this part</h3>\n<ul>')
    h.extend(f'<li>{c}</li>' for c in L["concepts"])
    h.append('</ul>')
    if L.get("tip"):
        kind, text = L["tip"]
        cls, lab = ("key", "Tip") if kind == "tip" else ("trap", "Watch out")
        h.append(f'<div class="lc-box {cls}"><span class="lc-label">{lab}</span>\n<p>{text}</p>\n</div>')
    h.append('</section>\n</div>')
    return "\n".join(h)


PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>JavaScript Interview Problems</title>
<link rel="stylesheet" href="../assets/notes.css">
<script>
  try {{ document.documentElement.setAttribute("data-theme",
    localStorage.getItem("notes-theme") || "light"); }} catch (e) {{}}
</script>
</head>
<!-- Generated by javascript-problems-src/build.py — edit the part files there, not this page. -->
<body data-store="jsprob">
<div class="scrim"></div>
<button class="icon-btn" id="reopen" title="Show sidebar ([)" aria-label="Show sidebar">☰</button>
<div class="layout">

<aside>
  <div class="sidebar-head">
    <a class="back-link" href="../index.html">← All topics</a>
    <button class="icon-btn" id="collapseBtn" title="Hide sidebar ([)" aria-label="Hide sidebar">‹</button>
  </div>
  <input id="search" type="text" placeholder="Filter problems…" autocomplete="off">
{sidebar}
</aside>

<main>
<nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="../index.html">Home</a></li><li><a href="../index.html#technical">Technical</a></li><li><a href="../notes/javascript.html">JavaScript</a></li><li><span aria-current="page">Problems</span></li></ol></nav>
<header class="top">
  <h1>JavaScript Interview Problems — {total} with Answers</h1>
  <div class="top-actions">
    <button class="ghost" id="menuBtn">☰ Problems</button>
    <a class="ghost-link" href="../notes/javascript.html">JavaScript Notes</a>
    <button class="ghost" id="theme">Dark mode</button>
  </div>
</header>
<p class="sub">The basic coding questions most often asked in JavaScript interviews: strings, arrays, logic, and JavaScript-only classics like closures, debounce and promises. Each one has the idea in simple words, a solution, and its real output. All {total} answers have been run with Node.js.</p>

<div class="lc-box lc-problem"><span class="lc-label">How to use this page</span>
<ul>
<li><b>Try each problem yourself first</b>, on paper or in the browser console, before opening the answer.</li>
<li>Stuck for 15 minutes? Read the hint. Still stuck? Read only <b>The idea</b>, then write the code yourself.</li>
<li>Practise saying your plan out loud, and always state the time and space complexity at the end.</li>
<li>Most problems link to LeetCode, so you can submit your answer there and test it against hidden cases.</li>
<li>Target: <b>4–5 problems a day</b>, so all {total} take about two weeks. Tick <span class="hl">Solved</span> on each card; your progress is saved in this browser.</li>
</ul>
<p>To run an answer, paste it into the browser console (F12), or save it as <code>p.js</code> and run <code>node p.js</code>.</p>
</div>

<div style="overflow-x:auto"><table class="glance">
<tr><th>Part</th><th>Topic</th><th>Problems</th><th>Time</th></tr>
{glance}
</table></div>

<div class="tabs" role="tablist" aria-label="Part">
{tabs}
</div>

{panels}

</main>
</div>

<script src="../assets/notes.js"></script>
<script src="../assets/annotate.js"></script>
<script src="../assets/code-tools.js"></script>
</body>
</html>
"""


def main():
    levels = load_levels()
    outs = load_outputs()
    total = sum(1 for L in levels for _ in problems(L))
    tabs = "\n".join(f'  <button class="tab" role="tab" id="tab-{L["key"]}" aria-controls="panel-{L["key"]}" '
                     f'title="{esc(L["title"])}">{esc(L["tab"])}</button>' for L in levels)
    page = PAGE.format(sidebar=sidebar(levels), total=total, glance=glance(levels), tabs=tabs,
                       panels="\n\n".join(panel(L, outs) for L in levels))
    dest = os.path.join(HERE, "..", "practice", "javascript-problems.html")
    with open(dest, "w") as fh:
        fh.write(page)
    missing = [p["n"] for L in levels for p in problems(L) if str(p["n"]) not in outs]
    print(f"wrote {os.path.relpath(dest)}: {len(levels)} parts, {total} problems"
          + (f"; no saved output for {missing} (run check.py)" if missing else ""))


if __name__ == "__main__":
    main()
