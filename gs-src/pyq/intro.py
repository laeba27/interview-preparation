from h import S, plain, key, trap, note, h, p, ul, table
from .qh import tools, STYLE

PART = "Part 0 — How to Use These PYQs"
NAV = "Start Here"

SECTIONS = [

S("p-how", "Where These Questions Come From and How to Practise", (
STYLE
+ plain("These are <b>real questions from past papers</b>, arranged by subject and topic. Each one shows the exam and year. "
        "Read the question, choose your answer, and only then tap it to see the official answer and a step-by-step solution.",
        analogy="Previous papers are like a cricket team studying old match videos: the same bowlers repeat the same deliveries. "
                "Once you have seen a type of question twice, the third time is easy.")
+ table(["Source", "Why it is here", "How it is tagged"],
  ["<b>ISRO Scientist/Engineer 'SC' (CS)</b>", "80 objective MCQs on the full CS syllabus — the closest match to a PSU IT paper like RCF MT", "ISRO 2017, ISRO 2020 …"],
  ["<b>UGC NET Computer Science</b>", "Objective MCQs with official keys; theory-heavy, like PSU papers", "UGC NET CS Dec 2018 …"],
  ["<b>GATE CS</b>", "The standard source for numericals (subnetting, CRC, scheduling, cache, normal forms…). BHEL ET is GATE-like", "GATE CS 2019, GATE CS 2016 (Set 2) …"],
  ["<b>IBPS SO IT Officer</b> and other bank/PSU tests", "Memory-based papers (candidates recall them after the exam); wording may differ slightly from the real paper", "IBPS SO IT 2022 (memory-based)"])
+ h("How to practise")
+ ul("Do one topic at a time: attempt all its questions on paper, then open the answers. Mark the ones you got wrong and revisit them after two days.",
     "Time yourself: facts in 20–30 seconds, numericals in 1–2 minutes — that is the pace an RCF or IBPS paper needs.",
     "Each solution links to the notes section that teaches the idea (DBMS, networks and IT-officer notes).",
     "The tag colour shows difficulty: grey = easy, green = medium, orange = hard.",
     "Use <b>Expand all</b> below to open every answer (for revision or printing).")
+ note("Answers follow the official answer key. Where a key was disputed or changed, the solution says so and gives the technically correct answer.")
+ tools()
)),
]
