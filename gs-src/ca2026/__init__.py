"""Current affairs, January – December 2026, month by month in detail (notes/current-affairs-2026.html).

One module per pair of months (m01_02 = January and February, …); each exports PARTS = [(PART, NAV, SECTIONS), ...].
intro.py is the start page; revision.py holds the topic-wise revision part. Researched Dec 2026.
"""
import importlib

OUT = "current-affairs-2026.html"
TITLE = "Current Affairs 2026 — Everything from January to December, Month by Month"
H1 = "Current Affairs 2026 — Month by Month"
CRUMB = "Current Affairs 2026"
SUB = ("Everything that happened from <b>January 2026 to December 2026</b>, month by month, in detail: national news, "
       "economy and banking, international relations and summits, science, space and defence, environment and agriculture, awards, "
       "appointments, deaths and books, sports and important days — each story explained with its numbers, its significance and the static "
       "facts linked to it, in {n} sections. Useful for any exam (SSC, banking, PSU, state PSC, UPSC) and for general reading. Facts were checked against PIB, All India Radio and official sites. Print this page for a PDF.")

MODULES = ["intro", "m01_02", "m03_04", "m05_06", "m07_08", "m09_10", "m11_12", "revision"]

PARTS = []
for _name in MODULES:
    try:
        _m = importlib.import_module(f".{_name}", __name__)
    except ModuleNotFoundError as _e:
        if _e.name != f"{__name__}.{_name}":
            raise
        continue
    PARTS += getattr(_m, "PARTS", None) or [(_m.PART, _m.NAV, _m.SECTIONS)]
