"""Helpers for the PYQ page: one collapsible question with exam tag, options, answer and solution.

Uses the site's details.qa component (assets/notes.css); notes.js wires the 'Expand all' button (#toggleAll)
and the question count (#qaCount).
"""


def q(tag, question, options=None, answer="", solution="", level="i"):
    """tag: exam and year, e.g. 'GATE CS 2019' or 'IBPS SO IT 2023 (memory-based)'.
    question: HTML text. options: list of 4 strings (omit for numerical-answer questions).
    answer: e.g. '(c) 8' or '24'. solution: HTML (use h.* helpers or plain <p>, <table>, <pre>).
    level: 'b' easy, 'i' medium, 'a' hard (only changes the tag colour)."""
    opts = ""
    if options:
        letters = "abcdefgh"
        opts = '<ol class="pyq-opts">' + "".join(f"<li><b>({letters[i]})</b> {o}</li>" for i, o in enumerate(options)) + "</ol>"
    return (f'<details class="qa"><summary><span class="lvl {level}">{tag}</span>{question}{opts}</summary>\n'
            f'<div class="answer"><p><b>Answer: {answer}</b></p>\n{solution}</div></details>\n')


def tools():
    """Expand-all button and question count; put once, at the top of the page."""
    return ('<div class="qa-tools"><button class="ghost" id="toggleAll">Expand all</button>'
            '<span class="count" id="qaCount"></span></div>\n')


STYLE = """<style>
ol.pyq-opts{list-style:none;padding:0;margin:8px 0 0;font-weight:400;display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:2px 18px;}
ol.pyq-opts li{margin:0;}
details.qa summary pre{font-weight:400;}
</style>
"""
