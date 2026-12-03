"""Small HTML helpers shared by the history content files.

Content is written as plain Python strings that may contain inline HTML
(<b>, <i>, <a>). Helpers wrap them in the site's components from
assets/notes.css (plain box, lc-box key/trap, note, table-wrap).
"""

def plain(*paras, analogy=None):
    body = "".join(f"<p>{p}</p>" for p in paras)
    if analogy:
        body += f'<p class="analogy">{analogy}</p>'
    return f'<div class="plain"><span class="plain-label">In plain words</span>\n{body}</div>\n'


def key(text, label="Remember"):
    return f'<div class="lc-box key"><span class="lc-label">{label}</span><p>{text}</p></div>\n'


def trap(text, label="Exam trap"):
    return f'<div class="lc-box trap"><span class="lc-label">{label}</span><p>{text}</p></div>\n'


def note(text):
    return f'<div class="note">{text}</div>\n'


def h(text):
    return f"<h4>{text}</h4>\n"


def p(text):
    return f"<p>{text}</p>\n"


def ul(*items):
    return "<ul>\n" + "".join(f"<li>{i}</li>\n" for i in items) + "</ul>\n"


def table(head, *rows):
    th = "".join(f"<th>{c}</th>" for c in head)
    body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>\n" for r in rows)
    return f'<div class="table-wrap"><table>\n<tr>{th}</tr>\n{body}</table></div>\n'


class S:
    """One section of the page."""

    def __init__(self, sid, title, body):
        self.sid, self.title, self.body = sid, title, body


def ol(*items):
    return "<ol>\n" + "".join(f"<li>{i}</li>\n" for i in items) + "</ol>\n"


def code(text):
    """A code block; the text is escaped, so write SQL as-is."""
    import html
    return f"<pre><code>{html.escape(text.strip())}</code></pre>\n"


def example(text, label="Worked example"):
    return key(text, label)
