"""Indian History page (notes/indian-history.html)."""
from . import ancient, culture, events_people, medieval, modern, revision

OUT = "indian-history.html"
TITLE = "Indian History — Notes for UPSC, SSC &amp; ICAR"
H1 = "Indian History"
CRUMB = "Indian History"
SUB = ("One set of notes for the history part of <b>UPSC Prelims, SSC (CGL, CHSL, MTS, CPO), ICAR / ASRB</b> and other "
       "government exams: ancient, medieval and modern India, art and culture, and agriculture history, in {n} sections. "
       "Each one has the key facts in tables and boxes for the mix-ups exams like to test. Print this page for a PDF.")

PARTS = [
    (revision.INTRO_PART, revision.INTRO_NAV, revision.INTRO_SECTIONS),
    (ancient.PART, ancient.NAV, ancient.SECTIONS),
    (medieval.PART, medieval.NAV, medieval.SECTIONS),
    (modern.PART, modern.NAV, modern.SECTIONS),
    (modern.FREEDOM_PART, modern.FREEDOM_NAV, modern.FREEDOM_SECTIONS),
    (events_people.EVENTS_PART, events_people.EVENTS_NAV, events_people.EVENTS_SECTIONS),
    (events_people.PEOPLE_PART, events_people.PEOPLE_NAV, events_people.PEOPLE_SECTIONS),
    (culture.PART, culture.NAV, culture.SECTIONS),
    (revision.PART, revision.NAV, revision.SECTIONS),
]
