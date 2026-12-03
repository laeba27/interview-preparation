"""Indian Polity page (notes/indian-polity.html)."""
from . import constitution, elections, executive, judiciary, parliament, revision, rights

OUT = "indian-polity.html"
TITLE = "Indian Polity — Notes for UPSC, SSC &amp; ICAR"
H1 = "Indian Polity"
CRUMB = "Indian Polity"
SUB = ("One set of notes for the polity part of <b>UPSC Prelims, SSC (CGL, CHSL, MTS, CPO), ICAR / ASRB</b> and other "
       "government exams, following the syllabus: the Constitution, Fundamental Rights, Duties and Directive Principles, "
       "President and Vice-President, Prime Minister and ministers, Parliament, the courts, the Election Commission and "
       "amendments, in {n} sections. Print this page for a PDF.")

PARTS = [
    (constitution.INTRO_PART, constitution.INTRO_NAV, constitution.INTRO_SECTIONS),
    (constitution.PART, constitution.NAV, constitution.SECTIONS),
    (rights.PART, rights.NAV, rights.SECTIONS),
    (executive.PART, executive.NAV, executive.SECTIONS),
    (parliament.PART, parliament.NAV, parliament.SECTIONS),
    (judiciary.PART, judiciary.NAV, judiciary.SECTIONS),
    (elections.PART, elections.NAV, elections.SECTIONS),
    (elections.AMEND_PART, elections.AMEND_NAV, elections.AMEND_SECTIONS),
    (revision.PART, revision.NAV, revision.SECTIONS),
]
