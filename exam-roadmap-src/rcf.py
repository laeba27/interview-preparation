# Builds ../notes/rcf-mt-it.html — 30-day plan for RCF Management Trainee (IT) 2026.
# Run from anywhere:  python3 preparation/exam-roadmap-src/rcf.py
import os
from html import escape as e

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "notes", "rcf-mt-it.html")
IT = "govt-it-officer.html"

# Each day: (title, IT task, IT link anchor or "", aptitude task, aptitude link, target)
WEEKS = [
  ("Week 1 — Diagnose, then DBMS & Networks", "Days 1–7",
   "DBMS and networking give the most discipline questions in PSU IT papers, and they are easy to score once learnt. "
   "Aptitude runs alongside every day for 60–75 minutes.",
   [
    ("Diagnostic mock + exam strategy", "Download RCF's sample mock for MT (IT) from rcfltd.com → HR → Recruitment and attempt it timed (90 min). Then read how PSU IT exams are set and how to handle negative marking.", "#s1",
     "Note your weakest aptitude area from the mock", "", "Write down: score, attempted, wrong, time left"),
    ("DBMS basics & keys", "DBMS vs file system, ER model, keys (primary, candidate, foreign, super), integrity constraints", "#s3",
     "Quant: percentage + ratio (20 Q)", "aptitude-quant.html", "40 DBMS MCQs at 80%+ accuracy"),
    ("SQL commands & joins", "DDL/DML/DCL/TCL, SELECT with GROUP BY/HAVING, all join types, subqueries, views", "#s4",
     "Reasoning: inequalities + coding-decoding (20 Q)", "aptitude-reasoning.html", "Predict the output of 20 SQL queries"),
    ("Normalisation & transactions", "1NF→BCNF, functional dependencies, ACID, concurrency, locking, indexing", "#s5",
     "English: error spotting + fillers (20 Q)", "aptitude-verbal.html", "Normalise 5 tables on paper"),
    ("OSI, TCP/IP & devices", "7 layers and what each does, TCP vs UDP, hub/switch/router/gateway", "cn-competitive.html#n-osi",
     "Quant: profit-loss + SI/CI (20 Q)", "aptitude-quant.html", "Draw the OSI model from memory"),
    ("IP addressing & subnetting", "IPv4 classes, private ranges, CIDR, subnet mask, hosts per subnet, IPv6 basics", "cn-competitive.html#n-subnet",
     "Reasoning: syllogism (20 Q)", "aptitude-reasoning.html", "Solve 15 subnetting questions in 15 min"),
    ("Protocols, ports + week test", "HTTP/HTTPS, DNS, DHCP, FTP, SMTP/POP/IMAP, SSH, ARP; standard port numbers", "cn-competitive.html#n-ports",
     "Weekly test: 50 aptitude questions in 30 min", "", "One 50-question DBMS + CN test; log every mistake"),
   ]),
  ("Week 2 — OS, DSA, Programming & SE", "Days 8–14",
   "Core CS theory that every IT paper samples. Learn the standard numericals (scheduling, page faults, "
   "complexity), because they repeat.",
   [
    ("Operating systems I", "Process vs thread, states, CPU scheduling (FCFS, SJF, RR, priority) with Gantt charts", "#s9",
     "Quant: time & work (20 Q)", "aptitude-quant.html", "Solve 10 scheduling numericals"),
    ("Operating systems II", "Deadlock (conditions, Banker's), memory management, paging, page replacement, virtual memory", "#s9",
     "Reasoning: seating arrangement (2 puzzles)", "aptitude-reasoning.html", "10 page-fault questions (FIFO, LRU, Optimal)"),
    ("Data structures", "Array, stack, queue, linked list, trees, BST, heap, graph basics, hashing", "#s10",
     "English: reading comprehension (2 passages)", "aptitude-verbal.html", "Write traversal orders for 5 trees"),
    ("Algorithms & complexity", "Big-O, searching, sorting comparison table, recursion, greedy vs DP basics", "#s10",
     "Quant: time, speed & distance (20 Q)", "aptitude-quant.html", "Memorise the sorting complexity table"),
    ("Programming & OOP", "C/Java basics, output-prediction questions, OOP pillars, overloading vs overriding", "#s12",
     "Reasoning: blood relations + direction (20 Q)", "aptitude-reasoning.html", "20 output-prediction questions"),
    ("Software engineering", "SDLC models, Agile, testing levels and types, UML, cohesion/coupling, COCOMO basics", "#s11",
     "Quant: data interpretation (2 sets)", "aptitude-quant.html", "Compare all SDLC models in one table"),
    ("Week test", "Mixed 50-question test: OS + DSA + programming + SE", "",
     "Weekly test: 50 aptitude questions in 30 min", "", "Accuracy 75%+; revise every wrong answer"),
   ]),
  ("Week 3 — Remaining syllabus + full forms", "Days 15–21",
   "Lighter but frequently asked areas. PSU papers love full forms, security terms and number systems, which are quick marks.",
   [
    ("Computer organisation & digital logic", "Number systems and conversions, logic gates, Boolean algebra, K-map, memory hierarchy, cache", "#s13",
     "Quant: number series + simplification (20 Q)", "aptitude-quant.html", "20 conversion and K-map questions"),
    ("Web technologies", "HTML, CSS, JavaScript basics, HTTP methods and status codes, client-server, XML/JSON", "#s15",
     "English: para jumbles + cloze (15 Q)", "aptitude-verbal.html", "List HTTP status codes from memory"),
    ("Cyber security & cryptography", "Malware types, attacks (phishing, DoS, SQL injection), firewall, symmetric vs asymmetric, hashing, digital signature", "#s16",
     "Reasoning: puzzles (2 sets)", "aptitude-reasoning.html", "30 security MCQs"),
    ("Cloud, emerging tech & ERP", "IaaS/PaaS/SaaS, virtualisation, big data, AI/ML, IoT, blockchain. Add ERP/SAP basics: RCF runs enterprise systems, so modules like MM, SD, FI, HR are useful for the interview too", "#s17",
     "GA: RCF & fertiliser sector (see the GA card in Part 5)", "", "One-page note on cloud and ERP"),
    ("Compiler & theory of computation (light)", "Phases of a compiler, lexical vs syntax analysis, DFA/NFA, regular expressions; only the basics", "#s14",
     "Quant: mixtures + partnership (20 Q)", "aptitude-quant.html", "Don't go deep; 20 basic MCQs only"),
    ("IT Act & full forms", "IT Act 2000 key sections, CERT-In, Digital India terms; 150 full forms (RAM, ROM, URL, DNS, SMTP and more)", "#s18",
     "English: synonyms/antonyms + idioms", "aptitude-verbal.html", "Full forms quiz: 100 in 15 min"),
    ("Full mock 1", "First full 100-question mock in 90 min, then the mixed mock in the notes", "#s20",
     "Analyse: which section lost marks to negatives?", "", "Spend 2× the mock time on analysis"),
   ]),
  ("Week 4 — Mocks & revision", "Days 22–30",
   "No new topics now. Alternate a full mock with targeted revision of your mistakes. Keep current affairs going daily.",
   [
    ("Revise DBMS + SQL", "Re-read your notes, redo every DBMS/SQL MCQ you got wrong", "#s3",
     "Quant: DI + arithmetic mixed (30 Q)", "aptitude-quant.html", "Error log for DBMS empty"),
    ("Full mock 2", "100 Q / 90 min; follow the time split below", "",
     "Full mock includes aptitude", "", "Beat mock 1's net score"),
    ("Revise CN + OS", "Subnetting, ports, scheduling, page replacement numericals", "#s7",
     "Reasoning: mixed (30 Q)", "aptitude-reasoning.html", "15 numericals without mistakes"),
    ("Full mock 3", "100 Q / 90 min", "",
     "Full mock includes aptitude", "", "Net score trend going up"),
    ("Revise DSA, programming, SE", "Complexity table, output questions, SDLC and testing", "#s10",
     "English: RC + error spotting (30 Q)", "aptitude-verbal.html", "All weak topics touched once"),
    ("Full mock 4", "100 Q / 90 min", "",
     "Full mock includes aptitude", "", "Decide your final attempt strategy"),
    ("Security, COA, web, cloud + full forms", "Fast revision of the quick-mark topics", "#s19",
     "GA: last 3 months of current affairs + RCF facts", "", "Full forms quiz again"),
    ("Full mock 5 (final)", "Last full mock at the exam's time of day", "",
     "Full mock includes aptitude", "", "Only light revision after this"),
    ("Exam eve", "Skim your one-page notes and error log. No new material. Check admit card, ID, centre route, reporting time.", "",
     "Sleep early", "", "Calm and rested"),
   ]),
  ("After the test — Interview (20% of merit)", "From the day after the exam",
   "The interview is worth 20% of the final merit, so start right after the online test. Don't wait for the result.",
   [
    ("Your projects & internships", "Explain RDX, Xellerate, Smile Returns and your projects in 2 minutes each: problem, your role, stack, result", "",
     "", "", "Practise out loud with a timer"),
    ("Core CS viva", "DBMS, OS, CN, OOP, DSA basics asked conversationally: be ready to explain, not just recall", "",
     "", "", "One topic a day, explained aloud"),
    ("Why RCF, why PSU, IT in a fertiliser company", "RCF's business, plants and products; how IT supports plants (ERP, plant data, cyber security of control systems)", "",
     "", "", "3 prepared answers"),
    ("HR questions", "Strengths/weaknesses, relocation (posting can be at Trombay or Thal), long-term goals", "behavioural.html",
     "", "", "Mock interview with a friend"),
   ]),
]

GA = """<details class="lc rm" id="rm-ga">
<summary><span class="lc-num">GA</span><span class="lc-title">General awareness: RCF & fertiliser sector (do once, revise weekly)</span></summary>
<div class="lc-body">
<p><b>Full notes:</b> <a href="rcf-ga.html">RCF MT — General Awareness</a> (company, fertilizer sector, PSUs, current affairs, IT awareness). They cover:</p>
<ul>
<li>RCF basics: ministry (Chemicals &amp; Fertilizers, Department of Fertilizers), CMD, headquarters (Chembur, Mumbai), PSU status, the two plants (Trombay and Thal) and main brands</li>
<li>Fertiliser sector: urea vs DAP vs NPK, nutrient-based subsidy, neem-coated urea, nano fertilisers, PM-PRANAM, One Nation One Fertiliser</li>
<li>Other fertiliser PSUs and cooperatives: NFL, FACT, IFFCO, KRIBHCO, HURL</li>
<li>Current affairs of the last 6 months: economy, appointments, awards, sports, government schemes</li>
</ul>
<p class="tip"><b>Target:</b> 15–20 minutes a day; the GA part of aptitude is quick marks if you revise it.</p>
</div>
</details>"""


def day_card(w, d, n, day):
    title, task, anchor, apt, apt_link, target = day
    it_link = ""
    if anchor.startswith("#"):
        it_link = f' <a href="{IT}{anchor}">Open notes →</a>'
    elif anchor:
        it_link = f' <a href="{anchor}">Open notes →</a>'
    apt_html = ""
    if apt:
        link = f' <a href="{apt_link}">Notes →</a>' if apt_link else ""
        apt_html = f"<p><b>Aptitude (60–75 min):</b> {e(apt)}{link}</p>"
    label = f"Day {n}" if n else f"{w}.{d}"
    return f'''<details class="lc rm" id="rm-{w}-{d}">
<summary><span class="lc-num">{label}</span><span class="lc-title">{e(title)}</span></summary>
<div class="lc-body">
<p><b>Study:</b> {e(task)}{it_link}</p>
{apt_html}
<p class="tip"><b>Target:</b> {e(target)}</p>
</div>
</details>'''


side, body, n = [], [], 0
for w, (title, span, intro, days) in enumerate(WEEKS, 1):
    cards = []
    for d, day in enumerate(days, 1):
        is_day = w <= 4
        if is_day:
            n += 1
        cards.append(day_card(w, d, n if is_day else 0, day))
    side.append(f'<a href="#s{w}">{e(title.split(" — ")[0])} · {e(span)} <span class="rm-n"></span></a>')
    extra = ("\n\n" + GA) if w == 3 else ""
    body.append(f'''<section id="s{w}" class="rm-sec">
<div class="part">{e(title)}</div>
<p class="topic-intro"><span class="phase-tag">{e(span)}</span> {e(intro)}</p>
<div class="progress"><div class="bar"><div class="fill"></div></div><span class="count"></span></div>

{chr(10).join(cards)}{extra}
</section>''')

html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>RCF MT (IT) Plan</title>
<link rel="stylesheet" href="../assets/notes.css">
<script>
  try {{ document.documentElement.setAttribute("data-theme",
    localStorage.getItem("notes-theme") || "light"); }} catch (e) {{}}
</script>
<style>
.phase-tag{{display:inline-block;font-size:11px;font-weight:700;letter-spacing:.04em;padding:2px 9px;border-radius:20px;
  background:var(--sun);color:var(--sun-ink);margin-right:4px;vertical-align:1px;}}
.tag-exp{{font-size:10.5px;font-weight:700;padding:1px 7px;border-radius:20px;background:var(--sun);color:var(--sun-ink);white-space:nowrap;}}
.tag-off{{font-size:10.5px;font-weight:700;padding:1px 7px;border-radius:20px;background:var(--sea);color:var(--sea-ink);white-space:nowrap;}}
</style>
</head>
<body data-roadmap="rcf-mt-it">
<div class="scrim"></div>
<button class="icon-btn" id="reopen" title="Show sidebar ([)" aria-label="Show sidebar">☰</button>
<div class="layout">

<aside>
  <div class="sidebar-head">
    <a class="back-link" href="../index.html">← All topics</a>
    <button class="icon-btn" id="collapseBtn" title="Hide sidebar ([)" aria-label="Hide sidebar">‹</button>
  </div>
  <input id="search" type="text" placeholder="Filter…" autocomplete="off">
  <h2>Start</h2>
  <nav>
    <a href="#start">Exam &amp; Strategy</a>
  </nav>
  <h2>Plan</h2>
  <nav>
    {chr(10).join("    " + s for s in side).strip()}
  </nav>
</aside>

<main>
<nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="../index.html">Home</a></li><li><a href="../index.html#govt">Government Exams</a></li><li><span aria-current="page">RCF MT (IT) Plan</span></li></ol></nav>
<header class="top">
  <h1>RCF Management Trainee (IT) — 30-Day Plan</h1>
  <div class="top-actions">
    <button class="ghost" id="menuBtn">☰ Plan</button>
    <a class="ghost-link" href="govt-it-officer.html">IT notes</a>
    <button class="ghost" id="theme">Dark mode</button>
  </div>
</header>
<p class="sub">A day-by-day plan to crack the RCF MT (Information Technology) online test, starting now. The IT part links to the IT Officer notes; aptitude links to the aptitude notes. Researched 1 Nov 2026.</p>

<section id="start">
<div class="plain">
<span class="plain-label">Where you stand</span>
<p>You have applied (Registration No. 785035473). The online test date will come on rcfltd.com and the admit card. The pre-recruitment awareness programme on <b>5 Nov 2026</b> in Chembur, Mumbai, is <b>optional</b>. The same sample mock is on the website, so you lose nothing by not travelling.</p>
<p class="analogy">The key fact: <b>discipline questions carry 2 marks each and make up two-thirds of the paper</b>. Every IT topic you master is worth twice an aptitude question.</p>
</div>

<h4>Exam at a glance</h4>
<div class="table-wrap"><table>
<tr><th>Item</th><th>Details</th></tr>
<tr><td>Online test</td><td>100 questions in 90 minutes <span class="tag-exp">As reported for 2026</span></td></tr>
<tr><td>Part A · Discipline (IT)</td><td>50 questions × 2 marks = 100 marks</td></tr>
<tr><td>Part B · Aptitude</td><td>50 questions × 1 mark = 50 marks: quant, reasoning, English, general awareness</td></tr>
<tr><td>Negative marking</td><td>Yes. The rate is not confirmed (prep sites say 1/4); check the admit card or instructions</td></tr>
<tr><td>Final merit</td><td>Online test 80% + interview 20%. Nil or negative test marks make you ineligible for the interview</td></tr>
<tr><td>Medium</td><td>Hindi and English</td></tr>
<tr><td>Test date</td><td>Not announced. Expected roughly late Nov – Dec 2026, judging by the awareness programme on 5 Nov <span class="tag-exp">Expected</span></td></tr>
<tr><td>Pay</td><td>₹60,000 a month stipend during 1-year training, then E1 grade (about ₹86,000 gross a month, as reported)</td></tr>
</table></div>
<p class="tip">The pattern comes from news and prep-site reports of the 2026 advertisement. The 2024 paper was different (150 questions, 100 of them technical). Confirm against the official notice and the sample mock on rcfltd.com.</p>

<h4>How to score: time and attempt strategy</h4>
<ul>
<li><b>Split your time:</b> about 55 min for the 50 IT questions, 35 min for the 50 aptitude questions.</li>
<li><b>Do IT first.</b> At 2 marks each it is where your CS background pays off, so bank those marks while you are fresh.</li>
<li><b>Negative marking:</b> answer if you can eliminate two options; skip pure guesses. A wrong 2-mark answer can cost you marks too.</li>
<li><b>Aptitude:</b> GA and English are fastest, then reasoning, and leave lengthy quant to the end.</li>
<li><b>Daily rhythm:</b> 3 h IT + 1–1.25 h aptitude + 20 min GA = about 4.5 h a day.</li>
</ul>

<h4>If the date comes sooner</h4>
<p>With under 3 weeks, do two days' IT topics per day in Weeks 1–2. Skip compiler/TOC, keep Week 4's mocks and do at least 3 of them.</p>

<div class="progress rm-total"><div class="bar"><div class="fill"></div></div><span class="count"></span></div>
<div class="qa-tools rm-tools">
  <button class="ghost" id="rmExpand">Expand all</button>
  <button class="ghost" id="rmHideDone" aria-pressed="false">Hide done</button>
  <button class="ghost" id="rmReset">Reset ticks</button>
</div>
<div class="rm-map" id="rmMap"></div>
</section>

{chr(10).join(body)}

<p class="tip" style="margin-top:28px"><b>Sources</b> (checked 1 Nov 2026): RCF call letter for the awareness programme (29 Oct 2026) ·
<a href="https://www.careerindia.com/news/rcf-management-trainee-2026-recruitment-apply-online-exam-pattern-salary-011-65323.html" target="_blank" rel="noopener">CareerIndia – RCF MT 2026 pattern &amp; pay</a> ·
<a href="https://govtjobsalert.in/rcfl-management-trainee-recruitment-2026/" target="_blank" rel="noopener">GovtJobsAlert – RCF MT 2026</a> ·
<a href="https://syllabus4u.com/rcfl-mt-syllabus/" target="_blank" rel="noopener">Syllabus4u – RCFL MT pattern</a> ·
<a href="https://www.pw.live/ae-je/exams/rcfl-mt-syllabus" target="_blank" rel="noopener">PW – 2024 pattern</a> ·
<a href="https://www.rcfltd.com" target="_blank" rel="noopener">rcfltd.com (official)</a></p>

</main>
</div>

<script src="../assets/notes.js"></script>
</body>
</html>
'''

with open(OUT, "w", encoding="utf-8") as f:
    f.write(html)
print(f"wrote {os.path.relpath(OUT)} — {n} days + interview")
