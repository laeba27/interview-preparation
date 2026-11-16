"""Runs every answer with Node and saves the real output for the page.

    python3 check.py                 # all parts
    python3 check.py strings arrays  # only these

Outputs go to out/<part>.json, which build.py reads.
"""
import importlib
import json
import os
import subprocess
import sys
import tempfile

from build import HERE, ORDER, problems


def check(name, work):
    L = importlib.import_module(name).LEVEL
    probs = list(problems(L))
    outs, bad = {}, []
    for p in probs:
        f = os.path.join(work, f"p{p['n']}.js")
        with open(f, "w") as fh:
            fh.write(p["code"])
        try:
            r = subprocess.run(["node", f], capture_output=True, text=True, timeout=10)
        except subprocess.TimeoutExpired:
            bad.append((p["n"], "timed out"))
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
        json.dump(outs, fh, indent=1, ensure_ascii=False)
    for n, why in bad:
        print(f"[{name}] #{n}: {why}")
    print(f"[{name}] {len(outs)}/{len(probs)} ran OK")
    return not bad


def main():
    names = sys.argv[1:] or ORDER
    work = tempfile.mkdtemp(prefix="jsprob-")
    ok = all([check(n, work) for n in names])
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
