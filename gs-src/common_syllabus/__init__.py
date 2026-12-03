"""One common syllabus for all government exams + CAT (syllabus/common-syllabus.html).

Plain tables only: Topic | What to study | Priority | Asked in. No filters.
"""
from . import content

OUT = "common-syllabus.html"
DIR = "syllabus"
PARENT = ("Syllabus", "syllabus")
TITLE = "Common Syllabus — All Government Exams &amp; CAT"
H1 = "Common Syllabus"
CRUMB = "Common Syllabus"
SUB = ("Everything that bank, RBI, SEBI, NABARD, insurance, IT officer, SSC, railway, UPSC, defence, ICAR and CAT exams ask, "
       "merged into one list, in {n} tables. Each topic has a priority and the exams that ask it. "
       "For dates, patterns and marks of a single exam, open its own syllabus page.")

PARTS = content.PARTS
