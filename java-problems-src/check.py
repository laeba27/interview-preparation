"""Compiles and runs every answer, and saves the real output for the page.

    python3 check.py                 # all levels
    python3 check.py level2 level3   # only these
    python3 check.py --work DIR ...  # where to put the .java/.class files (default: a temp dir)

Each program's `public class Main` is renamed to P<n> so a whole level compiles in one javac call.
Outputs go to out/<level>.json, which build.py reads.
"""
import json
import os
import re
import subprocess
import sys
import tempfile

from build import HERE, ORDER, problems
import importlib


def check(name, work):
    L = importlib.import_module(name).LEVEL
    d = os.path.join(work, name)
    os.makedirs(d, exist_ok=True)
    probs = list(problems(L))
    files, bad = [], []
    for p in probs:
        code = p["code"]
        if not re.search(r"\bpublic class Main\b", code):
            bad.append((p["n"], "no `public class Main`"))
            continue
        # rename the class and code references to it, but not the word inside "..." text
        code = re.sub(r"\b(class|new) Main\b", rf"\1 P{p['n']}", code)
        code = re.sub(r"(?<![\w\"])Main(?=\.|::)", f"P{p['n']}", code)
        f = os.path.join(d, f"P{p['n']}.java")
        with open(f, "w") as fh:
            fh.write(code)
        files.append(f)
    r = subprocess.run(["javac", "-nowarn", "-d", d, *files], capture_output=True, text=True)
    if r.returncode:
        print(f"[{name}] COMPILE ERRORS\n{r.stderr}")
        return False
    outs = {}
    for p in probs:
        try:
            r = subprocess.run(["java", "-cp", d, f"P{p['n']}"], input=p.get("stdin", ""),
                               capture_output=True, text=True, timeout=10)
        except subprocess.TimeoutExpired:
            bad.append((p["n"], "timed out (waiting for input? add stdin)"))
            continue
        if r.returncode:
            bad.append((p["n"], f"exit {r.returncode}: {r.stderr.strip()[:300]}"))
            continue
        if not r.stdout.strip():
            bad.append((p["n"], "printed nothing"))
            continue
        outs[str(p["n"])] = r.stdout
    os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
    with open(os.path.join(HERE, "out", f"{name}.json"), "w") as fh:
        json.dump(outs, fh, indent=1)
    for n, why in bad:
        print(f"[{name}] #{n}: {why}")
    print(f"[{name}] {len(outs)}/{len(probs)} ran OK")
    return not bad


def main():
    args = sys.argv[1:]
    work = None
    if "--work" in args:
        i = args.index("--work")
        work = args[i + 1]
        del args[i:i + 2]
    work = work or tempfile.mkdtemp(prefix="javaprob-")
    names = args or [n for n in ORDER if os.path.exists(os.path.join(HERE, n + ".py"))]
    ok = all([check(n, work) for n in names])
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
