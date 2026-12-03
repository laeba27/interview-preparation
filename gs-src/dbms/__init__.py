"""DBMS for competitive exams page (notes/dbms-competitive.html)."""
from . import advanced, basics, er, normalisation, relational, revision, sql, storage, transactions

OUT = "dbms-competitive.html"
TITLE = "DBMS for Competitive Exams — Detailed Notes (BHEL, IBPS SO, RCF, ASRB, GATE, UGC NET)"
H1 = "DBMS for Competitive Exams"
CRUMB = "DBMS — Competitive Exams"
SUB = ("Detailed database notes for the IT / CS papers of <b>BHEL Engineer Trainee, RCF MT (IT), IBPS SO IT Officer, "
       "SBI / RBI / NABARD IT, ASRB–ICAR, GATE CS and UGC NET</b>: ER model, relational model and algebra, SQL, "
       "functional dependencies and normal forms, indexing and B+ trees, query optimisation, transactions, concurrency "
       "control, recovery, distributed and NoSQL databases, security, data warehousing and data mining, with solved "
       "numericals and exam traps, in {n} sections. Print this page for a PDF.")

PARTS = [
    (basics.INTRO_PART, basics.INTRO_NAV, basics.INTRO_SECTIONS),
    (basics.PART, basics.NAV, basics.SECTIONS),
    (er.PART, er.NAV, er.SECTIONS),
    (relational.PART, relational.NAV, relational.SECTIONS),
    (sql.PART, sql.NAV, sql.SECTIONS),
    (normalisation.PART, normalisation.NAV, normalisation.SECTIONS),
    (storage.PART, storage.NAV, storage.SECTIONS),
    (transactions.PART, transactions.NAV, transactions.SECTIONS),
    (transactions.CC_PART, transactions.CC_NAV, transactions.CC_SECTIONS),
    (transactions.REC_PART, transactions.REC_NAV, transactions.REC_SECTIONS),
    (advanced.PART, advanced.NAV, advanced.SECTIONS),
    (advanced.DW_PART, advanced.DW_NAV, advanced.DW_SECTIONS),
    (revision.PART, revision.NAV, revision.SECTIONS),
]
