"""ASRB–ICAR T-3 / T-4 GK: Indian geography in depth (notes/asrb-geography.html).

One module per syllabus line the user pasted: rivers, climate and monsoon, soils, crops and states,
national parks, minerals, neighbours. intro.py holds the 'syllabus → where it is' map.
"""
import importlib

from . import intro

OUT = "asrb-geography.html"
TITLE = "Geography for ASRB–ICAR T-3 / T-4 GK — Rivers, Monsoon, Soils, Crops, National Parks, Minerals, Neighbours"
H1 = "Geography for ASRB–ICAR (T-3 / T-4)"
CRUMB = "Geography — ASRB–ICAR"
SUB = ("In-depth geography for the General Knowledge paper of the <b>ASRB–ICAR T-3 / T-4 technical posts</b> "
       "(useful for other ICAR and SSC papers too), with an agriculture slant: rivers, climate and monsoon, soils, crops and their "
       "states, national parks and wildlife, minerals, and India's neighbours, in {n} sections. Facts that change "
       "(counts, rankings) are dated. Keep an atlas open. Print this page for a PDF.")

MODULES = ["rivers", "climate", "soils", "crops", "parks", "minerals", "neighbours"]

PARTS = [(intro.PART, intro.NAV, intro.SECTIONS)]
for _name in MODULES:
    try:
        _m = importlib.import_module(f".{_name}", __name__)
    except ModuleNotFoundError:
        continue
    for _attr in ("PARTS",):
        if hasattr(_m, _attr):
            PARTS += _m.PARTS
            break
    else:
        PARTS.append((_m.PART, _m.NAV, _m.SECTIONS))
