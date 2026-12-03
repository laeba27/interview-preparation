"""Indian Economy page (notes/indian-economy.html)."""
from . import banking, basics, budget, income, inflation, poverty, rbi, revision, schemes, tax

OUT = "indian-economy.html"
TITLE = "Indian Economy — Notes for UPSC, SSC &amp; ICAR"
H1 = "Indian Economy"
CRUMB = "Indian Economy"
SUB = ("One set of notes for the economy part of <b>UPSC Prelims, SSC (CGL, CHSL, MTS, CPO), ICAR / ASRB</b> and other "
       "government exams, following the syllabus: basic economics, GDP and national income, inflation, banking, the RBI, "
       "the Budget, taxation, poverty and unemployment, and government schemes, in {n} sections. "
       "Figures are as of November 2026. Print this page for a PDF.")

PARTS = [
    (basics.INTRO_PART, basics.INTRO_NAV, basics.INTRO_SECTIONS),
    (basics.PART, basics.NAV, basics.SECTIONS),
    (income.PART, income.NAV, income.SECTIONS),
    (inflation.PART, inflation.NAV, inflation.SECTIONS),
    (banking.PART, banking.NAV, banking.SECTIONS),
    (rbi.PART, rbi.NAV, rbi.SECTIONS),
    (budget.PART, budget.NAV, budget.SECTIONS),
    (tax.PART, tax.NAV, tax.SECTIONS),
    (poverty.PART, poverty.NAV, poverty.SECTIONS),
    (schemes.PART, schemes.NAV, schemes.SECTIONS),
    (revision.PART, revision.NAV, revision.SECTIONS),
]
