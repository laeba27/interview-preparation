"""Computer Networks for competitive exams (notes/cn-competitive.html), aimed at the RCF MT (IT) paper.

One module per part; each exports PART, NAV, SECTIONS. Section ids start with 'n-'. Cross-references are written [[n-id]].
Worked numericals were checked with Python when written (Dec 2026).
"""
import importlib

OUT = "cn-competitive.html"
TITLE = "Computer Networks for the RCF MT (IT) Exam — Detailed Notes"
H1 = "Computer Networks — RCF MT (IT)"
CRUMB = "Computer Networks — Exam Notes"
SUB = ("In-depth computer networks for the IT paper of the <b>RCF Management Trainee (IT)</b> test (also fits IBPS SO IT, BHEL, ASRB and other PSU IT papers): "
       "reference models, physical layer, data link layer, IP addressing and subnetting, routing, TCP and UDP, application protocols, network security, "
       "wireless and modern networks, with every standard numerical worked step by step, in {n} sections. Print this page for a PDF.")

MODULES = ["intro", "basics", "physical", "datalink", "addressing", "routing", "transport", "application", "security", "modern", "revision"]

PARTS = []
for _name in MODULES:
    try:
        _m = importlib.import_module(f".{_name}", __name__)
    except ModuleNotFoundError as _e:
        if _e.name != f"{__name__}.{_name}":
            raise
        continue
    PARTS.append((_m.PART, _m.NAV, _m.SECTIONS))
