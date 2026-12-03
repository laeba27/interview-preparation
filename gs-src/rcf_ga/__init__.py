"""RCF Management Trainee (IT) — General Awareness notes (notes/rcf-ga.html).

Company (rcf.py), fertilizer sector (fert.py), PSU and business (psu.py), current affairs (current.py, shares facts with
asrb_gk), IT awareness (tech.py), chemistry and static GK (static.py). Dated facts as of 2 Dec 2026.
"""
from . import intro, rcf, fert, psu, current, tech, static

OUT = "rcf-ga.html"
TITLE = "RCF Management Trainee (IT) — General Awareness Notes"
H1 = "RCF MT (IT) — General Awareness"
CRUMB = "RCF MT — General Awareness"
SUB = ("General awareness for the <b>RCF Management Trainee (IT)</b> online test and interview: the company (history, Navratna status, CMD, plants, brands, "
       "results, projects), India's fertilizer sector (policy, subsidy, imports, nano fertilizers, new plants), PSU and business news, current affairs, "
       "IT and technology awareness, and the chemistry behind fertilizers, in {n} sections. Facts are dated 2 December 2026. "
       "The IT syllabus is on <a href=\"govt-it-officer.html\">IT Officer notes</a> and the day plan on <a href=\"rcf-mt-it.html\">RCF MT 30-Day Plan</a>. Print this page for a PDF.")

PARTS = [(m.PART, m.NAV, m.SECTIONS) for m in (intro, rcf, fert, psu, current, tech, static)]
