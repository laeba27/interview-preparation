"""Builds interview-questions/javascript-question-bank.html.

    python3 check.py    # runs every output question (Node + Chrome); must pass first
    python3 build.py    # writes the page

Sources in this folder:
    basics.py          Part 1: basic questions with short answers
    outputs.py         Part 2: "what does this print?" questions (checked by check.py)
    devtools-*.html    Part 3: DevTools & console for QA (hand-written HTML with SVG figures)
"""
import glob
import html
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import basics   # noqa: E402
import outputs  # noqa: E402

OUT = os.path.join(HERE, "..", "interview-questions", "javascript-question-bank.html")
LEVEL = {"b": "Basic", "i": "Intermediate", "a": "Advanced"}
esc = html.escape


def badge(level):
    return f'<span class="lvl {level}">{LEVEL[level]}</span>'


EVENT_LOOP_SVG = """<figure class="diagram">
<svg viewBox="0 0 720 250" role="img" aria-label="The event loop: call stack, browser APIs, microtask queue and task queue">
  <rect class="d-box" x="20" y="20" width="170" height="200" rx="8"/>
  <text class="d-label" x="105" y="44" text-anchor="middle">Call stack</text>
  <text class="d-sub" x="105" y="62" text-anchor="middle">runs one thing at a time</text>
  <rect class="d-fill-accent" x="40" y="150" width="130" height="28" rx="4"/><rect class="d-box-accent" x="40" y="150" width="130" height="28" rx="4"/>
  <text class="d-mono" x="105" y="169" text-anchor="middle">console.log("A")</text>
  <rect class="d-box" x="40" y="182" width="130" height="28" rx="4"/>
  <text class="d-mono" x="105" y="201" text-anchor="middle">main script</text>
  <rect class="d-box" x="275" y="20" width="170" height="80" rx="8"/>
  <text class="d-label" x="360" y="44" text-anchor="middle">Browser APIs</text>
  <text class="d-sub" x="360" y="64" text-anchor="middle">timers · fetch · clicks</text>
  <text class="d-sub" x="360" y="82" text-anchor="middle">wait here, off the stack</text>
  <rect class="d-box-accent" x="510" y="20" width="190" height="80" rx="8"/>
  <text class="d-accent-text" x="605" y="44" text-anchor="middle">① Microtask queue</text>
  <text class="d-mono" x="605" y="64" text-anchor="middle">.then · await</text>
  <text class="d-sub" x="605" y="84" text-anchor="middle">ALL run when the stack empties</text>
  <rect class="d-box" x="510" y="140" width="190" height="80" rx="8"/>
  <text class="d-label" x="605" y="164" text-anchor="middle">② Task queue</text>
  <text class="d-mono" x="605" y="184" text-anchor="middle">setTimeout · click</text>
  <text class="d-sub" x="605" y="204" text-anchor="middle">ONE runs, then microtasks again</text>
  <path class="d-line" d="M190 60 H270"/><path class="d-arrow" d="M270 55 l8 5 -8 5z"/>
  <text class="d-sub" x="230" y="52" text-anchor="middle">hand off</text>
  <path class="d-line" d="M445 60 H505"/><path class="d-arrow" d="M505 55 l8 5 -8 5z"/>
  <path class="d-line" d="M400 100 V180 H505"/><path class="d-arrow" d="M505 175 l8 5 -8 5z"/>
  <text class="d-sub" x="408" y="172">when done</text>
  <path class="d-line-accent" d="M560 100 C 420 140, 300 140, 192 158"/><path class="d-arrow-accent" d="M197 152 l-8 7 10 3z"/>
  <path class="d-dash" d="M510 190 C 330 230, 260 225, 192 200"/><path class="d-arrow" d="M197 195 l-8 6 10 3z"/>
  <text class="d-accent-text" x="236" y="124">event loop: stack empty? → microtasks first</text>
</svg>
<figcaption>The order behind every async output question: <b>sync code</b> → <b>all microtasks</b> → <b>one task</b> → all microtasks → next task…</figcaption>
</figure>"""


def basics_html():
    parts, nav = [], []
    for cat in basics.CATEGORIES:
        nav.append(f'<a href="#{cat["id"]}">{esc(cat["title"])}</a>')
        h = [f'<section id="{cat["id"]}">', f'<h3>{esc(cat["title"])}</h3>']
        for level, q, a in cat["items"]:
            h.append(f'<details class="qa"><summary>{badge(level)}{esc(q)}</summary>'
                     f'<div class="answer">{a}</div></details>')
        h.append("</section>")
        parts.append("\n".join(h))
    return "\n\n".join(parts), nav


def outputs_html():
    parts, nav, n = [], [], 0
    for cat in outputs.CATEGORIES:
        count = len(cat["items"])
        nav.append(f'<a href="#{cat["id"]}">{esc(cat["title"])} ({count})</a>')
        h = [f'<section id="{cat["id"]}">', f'<h3>{esc(cat["title"])}</h3>']
        if cat.get("intro"):
            h.append(f'<div class="plain"><span class="plain-label">The rule</span><p>{cat["intro"]}</p></div>')
        if cat["id"] == "o-async":
            h.append(EVENT_LOOP_SVG)
        for q in cat["items"]:
            n += 1
            code = ""
            if q["html"]:
                code += f'<p class="code-label">HTML</p><pre><code>{esc(q["html"])}</code></pre><p class="code-label">JavaScript</p>'
            code += f'<pre><code>{esc(q["code"])}</code></pre>'
            out_lines = q["output"].split("\n")
            out = "\n".join(
                f'<span class="err">{esc(line)}</span>' if line.startswith("Uncaught") else (esc(line) or "&nbsp;")
                for line in out_lines)
            h.append(
                f'<details class="qa" id="q{n}"><summary>{badge(q["level"])}Q{n}. {esc(q["title"])}</summary>'
                f'<div class="answer">{code}'
                f'<p class="code-label">Output</p><pre class="console-out"><code>{out}</code></pre>'
                f'<p><b>Why:</b> {q["why"]}</p></div></details>')
        h.append("</section>")
        parts.append("\n".join(h))
    return "\n\n".join(parts), nav, n


def devtools_html():
    files = sorted(glob.glob(os.path.join(HERE, "devtools-*.html")))
    return "\n\n".join(open(f, encoding="utf-8").read() for f in files)


REVISION = """<section id="rev">
<h3>One-Screen Revision</h3>
<div class="table-wrap"><table>
<tr><th>Topic</th><th>Remember</th></tr>
<tr><td>Hoisting</td><td><code>var</code> → <code>undefined</code>; function declaration → usable early; <code>let/const/class</code> → TDZ error</td></tr>
<tr><td>Closures in loops</td><td><code>var</code> = one shared variable (3 3 3); <code>let</code> = new one per loop (0 1 2)</td></tr>
<tr><td><code>this</code></td><td>Who's before the dot. Detached method → lost. Arrow → borrows the outer <code>this</code>. <code>bind</code> fixes it for good</td></tr>
<tr><td><code>+</code> vs <code>- * /</code></td><td><code>+</code> with a string joins text; the others convert to numbers</td></tr>
<tr><td>Falsy values</td><td><code>false 0 -0 0n "" null undefined NaN</code>. Everything else is truthy, even <code>[]</code>, <code>{}</code>, <code>"0"</code></td></tr>
<tr><td>Equality</td><td>Use <code>===</code>. <code>null == undefined</code> only. <code>NaN</code> ≠ <code>NaN</code>. Objects compare by reference</td></tr>
<tr><td>Copies</td><td>Spread = shallow. <code>structuredClone</code> = deep. JSON round-trip loses dates and functions</td></tr>
<tr><td>Arrays</td><td><code>sort()</code> sorts as text and changes the original. <code>map(parseInt)</code> → <code>[1, NaN, NaN]</code>. <code>forEach</code> returns <code>undefined</code></td></tr>
<tr><td>Event loop</td><td>Sync → all microtasks (<code>then</code>, <code>await</code>) → one task (<code>setTimeout</code>) → repeat</td></tr>
<tr><td>Promises</td><td>Executor runs immediately. fetch resolves on 404, so check <code>res.ok</code>. <code>all</code> fails fast, <code>allSettled</code> never does</td></tr>
<tr><td>Console helpers</td><td><code>$ $$ $0 $x copy() inspect() getEventListeners() monitorEvents() table()</code></td></tr>
<tr><td>Not clickable?</td><td><code>document.elementFromPoint(x, y)</code> shows what's really on top</td></tr>
<tr><td>Network</td><td>Preserve log + Fetch/XHR filter. Headers → Payload → Response. 4xx = request side, 5xx = server</td></tr>
<tr><td>Saved data</td><td>Application panel; Incognito to rule it out; Clear site data to reset</td></tr>
<tr><td>Ticket</td><td>Environment, steps, expected, actual, evidence (screenshot, console text, request, HAR)</td></tr>
</table></div>
</section>"""


def build():
    b_html, b_nav = basics_html()
    o_html, o_nav, n_out = outputs_html()
    d_html = devtools_html()
    n_basic = sum(len(c["items"]) for c in basics.CATEGORIES)
    d_nav = [
        ("d1", "D1 · Panels &amp; Shortcuts"), ("d2", "D2 · Elements Panel"), ("d3", "D3 · The Console"),
        ("d4", "D4 · querySelector Patterns"), ("d5", "D5 · Changing the Page"), ("d6", "D6 · Storage &amp; Cookies"),
        ("d7", "D7 · Network Panel"), ("d8", "D8 · Sources &amp; Breakpoints"), ("d9", "D9 · Devices &amp; Screenshots"),
        ("d10", "D10 · Performance &amp; Lighthouse"), ("d11", "D11 · Console Errors Decoded"),
        ("d12", "D12 · “The Client Says…”"), ("d13", "D13 · Writing the Ticket"), ("d14", "D14 · Cheat Sheet"),
    ]
    for sid, _ in d_nav:
        assert f'id="{sid}"' in d_html, sid
    nav = (
        '  <h2>Part 1 · Basics</h2>\n  <nav>\n    ' + "\n    ".join(b_nav) + "\n  </nav>\n"
        '  <h2>Part 2 · Predict the Output</h2>\n  <nav>\n    ' + "\n    ".join(o_nav) + "\n  </nav>\n"
        '  <h2>Part 3 · DevTools &amp; QA</h2>\n  <nav>\n    '
        + "\n    ".join(f'<a href="#{i}">{t}</a>' for i, t in d_nav) + "\n  </nav>\n"
        '  <h2>Practice</h2>\n  <nav>\n    <a href="../practice/devtools-playground.html">ShopEasy Practice Store ↗</a>\n'
        '    <a href="#rev">One-Screen Revision</a>\n  </nav>\n')

    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>JavaScript Question Bank — Basics, Output &amp; DevTools</title>
<!-- Generated by js-question-bank-src/build.py. Edit the sources there, not this file. -->
<link rel="stylesheet" href="../assets/notes.css">
<script>
  try {{ document.documentElement.setAttribute("data-theme",
    localStorage.getItem("notes-theme") || "light"); }} catch (e) {{}}
</script>
<style>
.code-label{{margin:14px 0 4px;font-size:11.5px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--muted);}}
pre.console-out{{border-left:3px solid var(--accent);}}
pre.console-out .err{{color:#e5484d;}}
kbd{{display:inline-block;padding:1px 6px;border:1px solid var(--line);border-bottom-width:2px;border-radius:5px;
  background:var(--panel);font:12px ui-monospace,SFMono-Regular,Menlo,monospace;white-space:nowrap;}}
</style>
</head>
<body>
<div class="scrim"></div>
<div class="layout">

<button class="icon-btn" id="reopen" title="Show sidebar ([)" aria-label="Show sidebar">☰</button>
<aside>
  <div class="sidebar-head">
    <a class="back-link" href="../index.html">← All topics</a>
    <button class="icon-btn" id="collapseBtn" title="Hide sidebar ([)" aria-label="Hide sidebar">‹</button>
  </div>
  <input id="search" type="text" placeholder="Filter topics…" autocomplete="off">

{nav}</aside>

<main>
<nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="../index.html">Home</a></li><li><a href="../index.html#technical">Technical</a></li><li><a href="javascript.html">JavaScript</a></li><li><span aria-current="page">Question Bank</span></li></ol></nav>
<header class="top">
  <h1>JavaScript Question Bank</h1>
  <div class="top-actions">
    <button class="ghost" id="menuBtn">☰ Topics</button>
    <a class="ghost-link" href="javascript.html">Interview Q&amp;A</a>
    <a class="ghost-link" href="../practice/devtools-playground.html">Practice store</a>
    <button class="ghost" id="theme">Dark mode</button>
  </div>
</header>
<p class="sub">Three parts: <b>{n_basic} basic questions</b> with short answers, <b>{n_out} "what does this print?" questions</b> with the reason for each, and a full <b>DevTools &amp; console guide for QA and support work</b>: inspecting, changing the page, Network, storage and real client scenarios. Every output on this page was produced by actually running the code.</p>

<div class="lc-box key"><span class="lc-label">How to use this page</span><p>For output questions, <b>cover the answer and say your guess out loud</b>, with the reason, before opening it. The reason is what interviewers grade. For Part 3, keep the <a href="../practice/devtools-playground.html" target="_blank">ShopEasy practice store</a> open in another tab with DevTools and type every command yourself.</p></div>

<div class="qa-tools">
  <button class="ghost" id="toggleAll">Expand all</button>
  <span class="count" id="qaCount"></span>
</div>

<div class="part">Part 1 — Basics</div>
{b_html}

<div class="part">Part 2 — Predict the Output</div>
<div class="lc-box trap"><span class="lc-label">How to answer out loud</span><p>"First the synchronous code runs, so A and C print. Then the microtask queue, so the promise logs 3. Then the timer…" Walk through it <b>line by line, saying what each variable holds</b>. A right answer with no reasoning scores less than a wrong answer with clear reasoning that you then correct.</p></div>
{o_html}

{d_html}

<div class="part">Revision</div>
{REVISION}

</main>
</div>
<script src="../assets/notes.js"></script>
<script src="../assets/annotate.js"></script>
</body>
</html>
"""
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(page)
    print(f"wrote {os.path.relpath(OUT, HERE)}: {n_basic} basics, {n_out} outputs, {len(d_nav)} DevTools sections")


if __name__ == "__main__":
    build()
