"""ASRB–ICAR Technical Assistant GK (notes/asrb-gk.html), following the coaching slide 'GK: what to study (1/2)':
current events, geography, economic science. Geography is a one-page revision that links to asrb-geography.html.
Dated facts are as of 1 Dec 2026; numbers.py and current.py/schemes.py hold everything that needs refreshing.
"""
from . import intro, current, schemes, geo, econ, numbers

OUT = "asrb-gk.html"
TITLE = "GK for ASRB–ICAR Technical Assistant — Current Events, Geography, Economic Science"
H1 = "GK for ASRB–ICAR (Technical Assistant)"
CRUMB = "GK — ASRB–ICAR"
SUB = ("General Knowledge notes for the <b>ASRB–ICAR Technical Assistant</b> prelims, built on the 'what to study' slide: "
       "<b>current events</b> (April – November 2026: awards, sports, appointments, Budget and schemes, PM-KISAN, PMFBY, e-NAM, "
       "summits and days), <b>geography</b> (rivers, monsoon, soils, crops, parks, minerals, neighbours) and <b>economic science</b> "
       "(GDP, inflation, fiscal and monetary policy, Budget, GST, RBI, NABARD, NITI Aayog, revolutions, MSP), in {n} sections. "
       "Changing facts are dated 1 December 2026. Print this page for a PDF.")

PARTS = [
    (intro.PART, intro.NAV, intro.SECTIONS),
    (current.PART, current.NAV, current.SECTIONS[:3] + schemes.SECTIONS + current.SECTIONS[3:] + schemes.REFRESH),
    (geo.PART, geo.NAV, geo.SECTIONS),
    (econ.PART, econ.NAV, econ.SECTIONS + numbers.SECTIONS),
]
