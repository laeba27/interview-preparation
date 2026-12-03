"""Computer Organisation & Architecture and Digital Logic for competitive exams (notes/coa-competitive.html).

One module per part; each exports PART, NAV, SECTIONS. Section ids start with 'co-'; cross-references are written [[co-id]].
Worked numericals were checked with Python when written (Dec 2026).
"""
import importlib

OUT = "coa-competitive.html"
TITLE = "Computer Organisation &amp; Digital Logic for Competitive Exams — Detailed Notes"
H1 = "COA &amp; Digital Logic — Competitive Exams"
CRUMB = "COA &amp; Digital Logic — Exam Notes"
SUB = ("In-depth computer organisation and architecture with digital logic for the IT papers of <b>RCF MT (IT), BHEL ET, IBPS SO IT, ASRB</b> and other "
       "PSU and GATE-style exams: number systems and IEEE 754, Boolean algebra and K-maps, combinational and sequential circuits, CPU and instructions, "
       "addressing modes, control unit, computer arithmetic, pipelining, cache and memory, I/O, buses and microprocessors, with every standard numerical "
       "worked step by step, in {n} sections. Print this page for a PDF.")

MODULES = ["intro", "numbers", "boolean", "combinational", "sequential", "cpu", "pipeline", "memory", "io", "revision"]

PARTS = []
for _name in MODULES:
    try:
        _m = importlib.import_module(f".{_name}", __name__)
    except ModuleNotFoundError as _e:
        if _e.name != f"{__name__}.{_name}":
            raise
        continue
    PARTS.append((_m.PART, _m.NAV, _m.SECTIONS))
