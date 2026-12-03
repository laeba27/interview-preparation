"""Previous-year questions (PYQs) for CS / IT in competitive exams, with solutions (notes/cs-pyq.html).

One module per subject; each exports PART, NAV, SECTIONS (sections hold details.qa questions built with qh.q).
Section ids start with 'p-'. Questions come from official papers (GATE CS, ISRO Scientist/Engineer CS, UGC NET CS)
or clearly labelled memory-based papers (IBPS SO IT etc.); answers follow the official key, with disputes noted.
"""
import importlib

OUT = "cs-pyq.html"
TITLE = "CS / IT Previous-Year Questions with Solutions — GATE, ISRO, UGC NET, IBPS SO, PSU"
H1 = "CS / IT Previous-Year Questions (with Solutions)"
CRUMB = "CS PYQs with Solutions"
SUB = ("Real previous-year questions for the IT paper of <b>RCF MT (IT), BHEL ET, IBPS SO IT</b> and other PSU tests, taken from "
       "<b>ISRO Scientist/Engineer (CS)</b>, <b>UGC NET CS</b>, <b>GATE CS</b> and memory-based <b>IBPS SO IT</b> papers, arranged by subject, "
       "each with the official answer and a step-by-step solution, in {n} sections. Try each question first, then open it. Print this page for a PDF.")

MODULES = ["intro", "dbms", "networks", "os", "dsa", "programming", "coa", "theory"]

PARTS = []
for _name in MODULES:
    try:
        _m = importlib.import_module(f".{_name}", __name__)
    except ModuleNotFoundError as _e:
        if _e.name != f"{__name__}.{_name}":
            raise
        continue
    PARTS.append((_m.PART, _m.NAV, _m.SECTIONS))
