from h import S, plain, key, trap, note, h, p, ul, table

TABLES = '<a href="aptitude-tables.html">tables page</a>'

# ---------------------------------------------------------------- targets (40 h a week)
TARGETS = table(["Subject", "Done by 31 Dec", "Hours a week", "Notes to use"],
  ["Quant", "<b>100%</b> + sectional tests", "9", '<a href="aptitude-quant.html">Quant</a> · <a href="aptitude-tables.html">Tables</a>'],
  ["IT / Computer Science", "<b>90–100%</b>", "9", '<a href="govt-it-officer.html">IT officer notes</a>'],
  ["GK + current affairs", "<b>90%</b>", "6", '<a href="indian-polity.html">Polity</a> · <a href="indian-economy.html">Economy</a> · <a href="indian-geography.html">Geography</a> · <a href="indian-history.html">History</a>'],
  ["English", "<b>100%</b>", "4", '<a href="aptitude-verbal.html">Verbal</a>'],
  ["General agriculture", "<b>75–80%</b>", "4", '<a href="indian-geography.html#g-agri">Agriculture (geography)</a> · <a href="indian-economy.html#e-schemes-growth">Farm schemes</a>'],
  ["Reasoning", "<b>65–70%</b>", "3", '<a href="aptitude-reasoning.html">Reasoning</a>'],
  ["Calculation, revision, backlog", "—", "4", ""])

ROUTINE = table(["Day", "Time", "Blocks"],
  ["<b>Mon–Thu</b>", "4 h", "Calculation 15 min · Current affairs 30 min · Quant 1 h (30 questions) · IT 1 h (+15 MCQs) · rotating 1 h (Mon English, Tue Agriculture, Wed English, Thu GK) · review the day 15 min"],
  ["<b>Friday</b>", "3 h", "Calculation 15 min · Current affairs 30 min · Reasoning 1 h (30 questions) · Agriculture 45 min · revise the week's notes 30 min"],
  ["<b>Saturday</b>", "10 h", "Quant 2½ h (80 questions or a sectional test) · Reasoning 2 h · GK 2 h · IT 2 h (30 MCQs) · current-affairs weekly revision 30 min · <b>backlog 1 h</b>"],
  ["<b>Sunday</b>", "10 h", "Quant 2½ h (new chapters + 60 questions) · IT 3 h (new topic + 30 MCQs) · Agriculture 2 h · English 2 h · plan the coming week 30 min"])

QUESTIONS = table(["", "Per day", "Per week"],
  ["Quant", "30 on Mon–Thu · 80 on Sat · 60 on Sun", "<b>about 260</b>"],
  ["IT", "15 MCQs on Mon–Thu · 30 on Sat and Sun", "<b>about 120</b>"],
  ["Reasoning", "30 on Friday · 60 on Saturday", "<b>about 90</b>"],
  ["English", "1 practice set (25 questions) on Mon and Wed · 40 on Sunday · 30 new words a week", "<b>about 90 + 30 words</b>"],
  ["Agriculture", "20 MCQs after each agriculture session", "<b>about 60</b>"])

CALC = table(["Week", "Daily calculation drill (15 min)"],
  ["1", "Tables 1–30 · squares 1–30"],
  ["2", "Squares 31–50 · cubes 1–25"],
  ["3", "Fraction ↔ percentage (1/2 to 1/20) · square roots and cube roots"],
  ["4", "Quick multiplication (×11, ×5, near 100) · approximation"],
  ["5", "Mixed: 30 simplification questions in 15 minutes"],
  ["6", "Mixed speed drill before each mock"])

# ---------------------------------------------------------------- weeks
WEEKS = [
  dict(sid="w1", title="Week 1 · 22–28 Nov", sun="22 Nov", sat="28 Nov",
       quant="Number system · simplification &amp; approximation · percentage · ratio &amp; proportion",
       it="Computer fundamentals (generations, hardware, memory) · number systems and digital logic basics · MS Office and shortcuts",
       eng="Parts of speech · nouns, pronouns, articles · adjectives and adverbs",
       agri="Indian agriculture overview · crop seasons (kharif, rabi, zaid) · major crops and top states · cropping systems",
       gs="Polity: Constitution, Preamble, rights, duties, DPSP, President, PM, Parliament · important days · CA: September 2026",
       reason="Alphabet and number series · coding-decoding · analogy and classification"),
  dict(sid="w2", title="Week 2 · 29 Nov – 5 Dec", sun="29 Nov", sat="5 Dec",
       quant="Partnership · average · ages · profit, loss &amp; discount · simple &amp; compound interest",
       it="Operating systems (processes, scheduling, deadlock, memory, file systems) · computer organisation (CPU, memory hierarchy, cache)",
       eng="Tenses · subject–verb agreement · prepositions, conjunctions, modals · error spotting",
       agri="Soils (types, properties) · plant nutrients · fertilisers and manures · organic farming",
       gs="Polity: courts, Election Commission, amendments · Economy: GDP, inflation · CA: October 2026",
       reason="Blood relations · direction sense · order and ranking"),
  dict(sid="w3", title="Week 3 · 6–12 Dec", sun="6 Dec", sat="12 Dec",
       quant="Mixture &amp; alligation · time &amp; work · pipes &amp; cisterns · time, speed &amp; distance · trains · boats &amp; streams",
       it="DBMS and SQL (ER model, keys, normalisation, queries, transactions, indexing)",
       eng="Sentence improvement · fillers · cloze test · active–passive · direct–indirect speech",
       agri="Irrigation and water management · seeds and high-yielding varieties · Green Revolution · farm machinery",
       gs="Economy: banking, RBI, Budget, taxation, schemes · CA: November 2026",
       reason="Syllogism · inequality · Venn diagrams"),
  dict(sid="w4", title="Week 4 · 13–19 Dec", sun="13 Dec", sat="19 Dec",
       quant="Number series · quadratic equations · mensuration (2D, 3D) · data interpretation (table, bar, pie, line)",
       it="Computer networks (OSI, TCP/IP, protocols, IP addressing, devices) · information security",
       eng="Reading comprehension (3 passages a session) · para jumbles · synonyms, antonyms, one-word substitution, idioms",
       agri="Plant protection (pests, diseases, IPM) · weed management · horticulture",
       gs="Geography (India and world basics) · modern history and freedom struggle",
       reason="Seating arrangement (linear and circular) · clock and calendar"),
  dict(sid="w5", title="Week 5 · 20–26 Dec", sun="20 Dec", sat="26 Dec",
       quant="Probability and P&amp;C · algebra · geometry · trigonometry basics · statistics · data sufficiency",
       it="Data structures and algorithms · programming and OOP · software engineering",
       eng="Mixed practice sets · spelling · phrase replacement · 2 sectional tests",
       agri="Dairy and animal husbandry · fisheries and forestry basics · ICAR institutes and international research bodies · farm schemes and MSP",
       gs="Ancient and medieval history · art and culture · general science (physics, chemistry, biology) · books, headquarters, awards",
       reason="Simple puzzles (floor, box) · input–output basics"),
]


def week(w):
    targets = table(["This week's target", ""],
      ["Quant", f"{w['quant']} — about 260 questions"],
      ["IT", f"{w['it']} — about 120 MCQs"], ["English", w["eng"]], ["Agriculture", w["agri"]],
      ["GK / current affairs", w["gs"]], ["Reasoning", f"{w['reason']} — about 90 questions"])
    days = table(["Day", "Plan"],
      [f"<b>Sun {w['sun']}</b>", "<b>Quant 2½ h</b>: learn this week's chapters + 60 Q · <b>IT 3 h</b>: this week's topic + 30 MCQs · <b>Agriculture 2 h</b> · <b>English 2 h</b> · plan the week 30 min"],
      ["<b>Mon</b>", "Calculation · Current affairs · Quant 30 Q · IT 1 h + 15 MCQs · English 1 h (practice set)"],
      ["<b>Tue</b>", "Calculation · Current affairs · Quant 30 Q · IT 1 h + 15 MCQs · Agriculture 1 h + 20 MCQs"],
      ["<b>Wed</b>", "Calculation · Current affairs · Quant 30 Q · IT 1 h + 15 MCQs · English 1 h (practice set + new words)"],
      ["<b>Thu</b>", "Calculation · Current affairs · Quant 30 Q · IT 1 h + 15 MCQs · GK 1 h"],
      ["<b>Fri</b>", "Calculation · Current affairs · Reasoning 30 Q · Agriculture 45 min · revise the week's notes"],
      [f"<b>Sat {w['sat']}</b>", "<b>Quant 2½ h</b>: 80 mixed Q · <b>Reasoning 2 h</b> · <b>GK 2 h</b> · <b>IT 2 h</b>: 30 MCQs · Current affairs: revise the week · <b>Backlog 1 h</b>"])
    extra = ""
    if w["sid"] in ("w3", "w4", "w5"):
        extra += note("Saturday: make the first hour of quant a <b>sectional test</b> (25 questions in 20 minutes), then analyse it.")
    if w["sid"] == "w5":
        extra += note("Fri 25 Dec is Christmas. If you have the day off, use it as a backlog day, not a new-topic day.")
    return S(w["sid"], w["title"], h("Targets") + targets + h("Day by day") + days + extra)


W6 = S("w6", "Week 6 · 27–31 Dec (mocks + revision)", (
h("Targets")
+ table(["This week's target", ""],
  ["Mocks", "<b>2 full mocks</b> of your February paper + 1 full IT practice paper (100 questions)"],
  ["Quant", "Revise every chapter: 20 mixed questions each"],
  ["IT", "Web basics, cloud and emerging technology · revise OS, DBMS, networks"],
  ["English", "Mixed sets · revise all vocabulary"],
  ["Agriculture", "Revise weeks 1–5"],
  ["GK / current affairs", "CA: December 2026 · revise polity, economy, science"],
  ["Reasoning", "Revise weeks 1–5"])
+ h("Day by day")
+ table(["Day", "Plan"],
  ["<b>Sun 27 Dec</b>", "<b>Full mock 1</b> (1 h) + analysis (1 h) · IT 3 h: web, cloud, emerging technology · Quant 2 h: formula revision + weak chapters · Agriculture 1½ h revision · backlog 1½ h"],
  ["<b>Mon 28</b>", "Calculation · Current affairs · Quant 30 mixed Q · IT revision 1 h (OS) · English practice set"],
  ["<b>Tue 29</b>", "Calculation · Current affairs · <b>IT practice paper</b> (100 Q, 2 h) + check answers"],
  ["<b>Wed 30</b>", "Calculation · Current affairs · Quant 30 mixed Q · IT revision 1 h (DBMS, networks) · GK: science revision"],
  ["<b>Thu 31</b>", "<b>Full mock 2</b> + analysis · backlog only after that"])
))

PARTS = [
  ("Overview", "Overview", [
    S("plan-targets", "Targets by 31 December", (
      TARGETS
      + h("Weekly routine (about 39 hours)")
      + ROUTINE
      + h("Questions to solve")
      + QUESTIONS
      + h("Revision and backlog")
      + table(["When", "What"],
        ["Every day, last 15 min (Mon–Thu)", "Look over what you did today"],
        ["Every Friday", "30 minutes: re-read this week's notes and formulas"],
        ["Every Saturday, last hour", "Backlog — anything skipped on weekdays"],
        ["Every Sunday, last 30 minutes", "Tick off last week, look at this week's targets"],
        ["Week 6", "No new topics except the IT leftovers — mocks and revision"])
    )),
    S("plan-calc", "Calculation Practice (15 min, every day)", (
      CALC + p(f"Use the {TABLES}. Say the table aloud or write it once; do not just read it.")
    )),
  ]),
  ("Weekly Plan", "Weeks", [week(w) for w in WEEKS] + [W6]),
  ("After December", "January", [
    S("plan-jan", "January", (
      table(["Subject", "What is left"],
        ["Agriculture", "The last 20–25%: agricultural extension, agro-forestry, crop-wise details, farm economics in depth"],
        ["Reasoning", "Hard puzzles (scheduling, multi-variable) · critical reasoning · input–output in depth"],
        ["All subjects", "From 1 Jan: one full mock every weekend, previous papers, weekly current affairs, weak chapters"])
      + note("If you fall behind, drop topics in this order first: reasoning puzzles → trigonometry and statistics → the last agriculture topics. Keep quant, English, IT and current affairs on track.")
    )),
  ]),
]
