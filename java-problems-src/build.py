"""Builds practice/java-problems.html from the level files in this folder.

    python3 check.py            # compile + run every answer, saves real outputs to out/
    python3 build.py            # writes ../practice/java-problems.html

Each levelN.py / dsa.py defines LEVEL:

    LEVEL = {
        "key": "l1",                      # tab id
        "tab": "L1",                      # short tab label
        "title": "Input, Output & Variables",
        "heading": "Level 1 — Input, Output & Variables",
        "time": "3–4 days",               # estimated time, for the overview table
        "intro": "html",                  # the level's opening paragraph
        "parts": [{"title": "Part A — Core Basics", "problems": [P, ...]}, ...],
        "concepts": ["html", ...],
        "tip": ("tip" | "warn", "html") or None,
    }

Each problem P is a dict:
    n        problem number (int)
    title    plain text
    d        "e" | "m" | "h"
    q        html — the problem in easy words, with an example
    hint     html or None — the book's hint
    idea     html — how to think about it, in simple words
    code     raw Java — a full program with `public class Main`
    stdin    raw text fed to the program for the example run ("" if no input)
    cx       ("O(n)", "O(1)") or None — time, space
    key      html or None — "Remember" box
    trap     html or None — "Watch out" box

Text fields are HTML (write &lt; for <). code and stdin are plain text and get escaped here.
"""
import html
import importlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ORDER = ["level1", "level2", "level3", "level4", "level5",
         "level6", "level7", "level8", "level9", "dsa"]
DIFF = {"e": ("diff-e", "easy", "Easy"), "m": ("diff-m", "medium", "Medium"), "h": ("diff-h", "hard", "Hard")}
esc = html.escape


def load_levels():
    levels = []
    for name in ORDER:
        try:
            mod = importlib.import_module(name)
        except ModuleNotFoundError:
            continue
        levels.append(mod.LEVEL)
    return levels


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
    h = [f'<details class="lc {cls}" id="jp-{p["n"]}">',
         f'<summary><span class="lc-num">#{p["n"]}</span><span class="lc-title">{esc(p["title"])}</span>'
         f'<span class="pill {pill}">{label}</span></summary>',
         '<div class="lc-body">',
         f'<div class="lc-box lc-problem"><span class="lc-label">The problem</span>\n{p["q"]}\n</div>']
    if p.get("hint"):
        h.append(f'<div class="lc-box hintbox"><span class="lc-label">Hint</span>\n<p>{p["hint"]}</p>\n</div>')
    h.append('<details class="reveal"><summary><span class="when-closed">Show answer</span>'
             '<span class="when-open">Hide answer</span></summary>')
    h.append(f'<h5 class="step optimal"><span class="n">1</span>The idea</h5>\n{p["idea"]}')
    h.append(f'<h5 class="step optimal"><span class="n">2</span>The code</h5>\n'
             f'<pre><code>{esc(p["code"].strip())}</code></pre>')
    if p.get("cx"):
        t, s = p["cx"]
        h.append(f'<p class="cx"><span class="t">Time {esc(t)}</span><span class="s">Space {esc(s)}</span></p>')
    out = outs.get(str(p["n"]))
    if out is not None:
        h.append('<h5 class="step optimal"><span class="n">3</span>Example run</h5>\n<div class="runs">')
        if p.get("stdin", "").strip():
            h.append(f'<div><span class="run-label">Input</span><pre class="run"><code>{esc(p["stdin"].rstrip())}</code></pre></div>')
        h.append(f'<div><span class="run-label">Output</span><pre class="run"><code>{esc(out.rstrip())}</code></pre></div>')
        h.append('</div>')
    if p.get("key"):
        h.append(f'<div class="lc-box key"><span class="lc-label">Remember</span>\n<p>{p["key"]}</p>\n</div>')
    if p.get("trap"):
        h.append(f'<div class="lc-box trap"><span class="lc-label">Watch out</span>\n<p>{p["trap"]}</p>\n</div>')
    h.append('</details>\n</div>\n</details>')
    return "\n".join(h)


def sidebar(levels):
    h = []
    for L in levels:
        k = L["key"]
        for i, part in enumerate(L["parts"]):
            h.append(f'  <h2 data-tab="{k}">{esc(part["title"])}</h2>\n  <nav data-tab="{k}">')
            for p in part["problems"]:
                h.append(f'    <a href="#jp-{p["n"]}">{p["n"]} · {esc(p["title"])}</a>')
            h.append('  </nav>')
        h.append(f'  <h2 data-tab="{k}">Wrap-up</h2>\n  <nav data-tab="{k}">\n'
                 f'    <a href="#{k}-concepts">Concepts covered</a>\n  </nav>')
    return "\n".join(h)


def glance(levels):
    rows = []
    for L in levels:
        n = sum(1 for _ in problems(L))
        name = "DSA" if L["key"] == "dsa" else L["key"][1:]
        rows.append(f'<tr><td>{name}</td><td>{esc(L["title"])}</td><td>{n}</td><td>{esc(L.get("time", ""))}</td></tr>')
    return "\n".join(rows)


def panel(L, outs):
    k = L["key"]
    h = [f'<div class="panel" id="panel-{k}" role="tabpanel" aria-labelledby="tab-{k}">',
         '<div class="progress"><div class="bar"><div class="fill"></div></div><span class="count"></span></div>',
         f'<div class="stage">{esc(L["heading"])}<small>{L["intro"]}</small></div>']
    for i, part in enumerate(L["parts"]):
        h.append(f'<section id="{k}-{chr(97 + i)}">\n<h3>{esc(part["title"])}</h3>')
        if part.get("intro"):
            h.append(f'<p class="topic-intro">{part["intro"]}</p>')
        h.extend(card(p, outs) for p in part["problems"])
        h.append('</section>')
    h.append(f'<section id="{k}-concepts">\n<h3>Concepts covered in this level</h3>\n<ul>')
    h.extend(f'<li>{c}</li>' for c in L["concepts"])
    h.append('</ul>')
    if L.get("tip"):
        kind, text = L["tip"]
        cls, lab = ("key", "Tip") if kind == "tip" else ("trap", "Watch out")
        h.append(f'<div class="lc-box {cls}"><span class="lc-label">{lab}</span>\n<p>{text}</p>\n</div>')
    if L.get("outro"):
        h.append(L["outro"])
    h.append('</section>\n</div>')
    return "\n".join(h)


PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Java Problems — 250 with Answers</title>
<link rel="stylesheet" href="../assets/notes.css">
<script>
  try {{ document.documentElement.setAttribute("data-theme",
    localStorage.getItem("notes-theme") || "light"); }} catch (e) {{}}
</script>
</head>
<!-- Generated by java-problems-src/build.py — edit the level files there, not this page. -->
<body data-store="javaprob">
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
<nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="../index.html">Home</a></li><li><a href="../index.html#technical">Technical</a></li><li><a href="../notes/java.html">Java</a></li><li><span aria-current="page">Problems</span></li></ol></nav>
<header class="top">
  <h1>Java Foundation — {total} Problems</h1>
  <div class="top-actions">
    <button class="ghost" id="menuBtn">☰ Problems</button>
    <a class="ghost-link" href="../notes/java.html">Java Notes</a>
    <button class="ghost" id="theme">Dark mode</button>
  </div>
</header>
<p class="sub">9 levels and a DSA warm-up. Every problem has the idea in simple words, a full Java program you can run, and a real example run. All {total} programs have been compiled and run with Java 21.</p>

<div class="lc-box lc-problem"><span class="lc-label">How to use this page</span>
<p>Each level builds on the one before. If you skip ahead and struggle, go back and do the level you skipped. The struggle is a sign, not bad luck.</p>
<ul>
<li><b>Solve each problem yourself first.</b> The answer stays hidden until you press <span class="hl">Show answer</span>.</li>
<li>Stuck for 20 minutes? Re-read the hint. Still stuck after 30? Read only <b>The idea</b>, then write the code yourself.</li>
<li>After solving, compare with the answer and note what you could do better.</li>
<li>Mark hard problems. Come back in 3 days and solve them again from scratch.</li>
<li>Target: <b>3–5 problems a day</b>, one level a week. Tick <span class="hl">Solved</span> on each card; your progress is saved in this browser.</li>
</ul>
<p>Every answer is a full program in a class called <code>Main</code>. Save it as <code>Main.java</code>, then run <code>java Main.java</code>.</p>
</div>

<div style="overflow-x:auto"><table class="glance">
<tr><th>Level</th><th>Topic</th><th>Problems</th><th>Time</th></tr>
{glance}
</table></div>

<div class="tabs" role="tablist" aria-label="Level">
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
    for L in levels:
        L.setdefault("heading", L["title"])
    total = sum(1 for L in levels for _ in problems(L))
    tabs = "\n".join(f'  <button class="tab" role="tab" id="tab-{L["key"]}" aria-controls="panel-{L["key"]}" '
                     f'title="{esc(L["title"])}">{esc(L["tab"])}</button>' for L in levels)
    page = PAGE.format(sidebar=sidebar(levels), total=total, glance=glance(levels), tabs=tabs,
                       panels="\n\n".join(panel(L, outs) for L in levels))
    dest = os.path.join(HERE, "..", "practice", "java-problems.html")
    with open(dest, "w") as fh:
        fh.write(page)
    missing = [p["n"] for L in levels for p in problems(L) if str(p["n"]) not in outs]
    print(f"wrote {os.path.relpath(dest)}: {len(levels)} levels, {total} problems"
          + (f"; no saved output for {missing} (run check.py)" if missing else ""))


if __name__ == "__main__":
    main()
