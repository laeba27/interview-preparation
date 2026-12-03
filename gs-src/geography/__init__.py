"""Indian Geography page (notes/indian-geography.html)."""
from . import basics, climate, drainage, economic, human, physical

OUT = "indian-geography.html"
TITLE = "Indian Geography — Notes for UPSC, SSC &amp; ICAR"
H1 = "Indian Geography"
CRUMB = "Indian Geography"
SUB = ("One set of notes for the geography part of <b>UPSC Prelims, SSC (CGL, CHSL, MTS, CPO), ICAR / ASRB</b> and other "
       "government exams: location, physical features, rivers, climate, soils, forests, agriculture, minerals, industry, "
       "transport and population, in {n} sections. Keep an atlas open while you read. Print this page for a PDF.")

PARTS = [
    (basics.PART, basics.NAV, basics.SECTIONS),
    (physical.PART, physical.NAV, physical.SECTIONS),
    (drainage.PART, drainage.NAV, drainage.SECTIONS),
    (climate.PART, climate.NAV, climate.SECTIONS),
    (economic.PART, economic.NAV, economic.SECTIONS),
    (human.PART, human.NAV, human.SECTIONS),
    (human.FACTS_PART, human.FACTS_NAV, human.FACTS_SECTIONS),
]
