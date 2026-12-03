"""Runs every output question and compares it with the answer written in outputs.py.

    python3 check.py

Plain JavaScript runs in Node. DOM questions (the ones with `html`) run in headless
Chrome. Spacing is ignored when comparing, because Node prints [ 1, 2 ] where
Chrome prints [1, 2]. Exits with 1 if any answer is wrong.
"""
import html as htmlmod
import json
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from outputs import CATEGORIES  # noqa: E402

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
ERR_RE = re.compile(r"^(\w*Error): (.*)$", re.M)


def norm(s):
    return re.sub(r"\s+", "", s)


def run_node(code, work):
    f = os.path.join(work, "q.js")
    with open(f, "w") as fh:
        fh.write(code)
    r = subprocess.run(["node", f], capture_output=True, text=True, timeout=10)
    out = r.stdout.rstrip("\n")
    if r.returncode:
        m = ERR_RE.search(r.stderr)
        err = f"Uncaught {m.group(1)}: {m.group(2)}" if m else "CRASH " + r.stderr[:200]
        out = (out + "\n" + err) if out else err
    return out


def run_dom(items, work):
    """One page runs every DOM question and writes the results into the page."""
    cases = [{"html": q["html"], "code": q["code"]} for q in items]
    page = """<!DOCTYPE html><html><body><div id="stage"></div><pre id="results"></pre><script>
const cases = %s, results = [];
for (const c of cases) {
  const stage = document.getElementById("stage");
  stage.innerHTML = c.html;
  const lines = [], log = console.log;
  console.log = (...a) => lines.push(a.map(v => v === null ? "null" : String(v)).join(" "));
  try { new Function(c.code)(); }
  catch (e) { lines.push("Uncaught " + e.name + ": " + e.message); }
  console.log = log;
  stage.innerHTML = "";
  results.push(lines.join("\\n"));
}
document.getElementById("results").textContent = JSON.stringify(results);
</script></body></html>""" % json.dumps(cases)
    f = os.path.join(work, "dom.html")
    with open(f, "w") as fh:
        fh.write(page)
    r = subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-first-run",
                        f"--user-data-dir={os.path.join(work, 'prof')}", "--dump-dom", "file://" + f],
                       capture_output=True, text=True, timeout=60)
    m = re.search(r'<pre id="results">(.*?)</pre>', r.stdout, re.S)
    return json.loads(htmlmod.unescape(m.group(1))) if m else None


def main():
    work = tempfile.mkdtemp(prefix="jsbank-")
    bad, total, n = [], 0, 0
    dom_items = []
    for cat in CATEGORIES:
        for q in cat["items"]:
            n += 1
            q["_n"] = n
            if q["html"] is not None:
                dom_items.append(q)
                continue
            total += 1
            got = run_node(q["code"], work)
            if norm(got) != norm(q["output"]):
                bad.append((n, q["title"], q["output"], got))
    if dom_items:
        if not os.path.exists(CHROME):
            print(f"Chrome not found: skipped {len(dom_items)} DOM questions")
        else:
            res = run_dom(dom_items, work)
            if res is None:
                print("Chrome run failed")
                sys.exit(1)
            for q, got in zip(dom_items, res):
                total += 1
                if norm(got) != norm(q["output"]):
                    bad.append((q["_n"], q["title"], q["output"], got))
    for num, title, want, got in bad:
        print(f"#{num} {title}\n  written: {want!r}\n  real:    {got!r}\n")
    print(f"{total - len(bad)}/{total} outputs match")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
