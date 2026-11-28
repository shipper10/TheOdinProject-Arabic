#!/usr/bin/env python3
"""Integration test: run the REAL Odin MarkdownConverter on every translated file and its English source.

Checks (per file): same ordered h3/h4 ids, same level sequence, same <section data-title> list, no duplicate ids.
  --app-baseline DIR   checkout of upstream theodinproject (unmodified)  -> used for the English side
  --app-candidate DIR  same checkout + the proposed converter patch      -> used for the Arabic side
  --rb DIR             dir containing clones: kramdown, parser-gfm, i18n, cr (concurrent-ruby), rails (sparse activesupport)
Exit code 1 if any mismatch.
"""
import argparse, json, os, subprocess, sys
ap = argparse.ArgumentParser()
ap.add_argument("--app-baseline", required=True); ap.add_argument("--app-candidate", required=True)
ap.add_argument("--rb", required=True); ap.add_argument("--files", nargs="*")
a = ap.parse_args()
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
probe = os.path.join(ROOT, "tests", "converter", "probe.rb")
ar_root, en_root = os.path.join(ROOT, "curriculum", "ar"), os.path.join(ROOT, "curriculum", "en")
files = a.files or sorted(os.path.relpath(os.path.join(d, f), ar_root) for d, _, fs in os.walk(ar_root) for f in fs if f.endswith(".md"))
rb = a.rb
inc = [f"-I{rb}/kramdown/lib", f"-I{rb}/parser-gfm/lib", f"-I{rb}/i18n/lib", f"-I{rb}/cr/lib/concurrent-ruby", f"-I{rb}/rails/activesupport/lib"]
env = dict(os.environ, LANG="C.UTF-8", LC_ALL="C.UTF-8")

def run(app, paths):
    r = subprocess.run(["ruby", *inc, probe, *paths], cwd=app, env=env, capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-1500:]); sys.exit(2)
    return json.loads(r.stdout)

en = run(a.app_baseline, [os.path.join(en_root, f) for f in files])
ar = run(a.app_candidate, [os.path.join(ar_root, f) for f in files])
bad = 0
for f in files:
    e, r = en[os.path.join(en_root, f)], ar[os.path.join(ar_root, f)]
    probs = []
    if e["headings"] != r["headings"]: probs.append("heading ids/levels differ")
    if e["sections"] != r["sections"]: probs.append(f"section data-title differ en={e['sections'][:4]} ar={r['sections'][:4]}")
    ids = [i for _, i in r["headings"]]
    if len(ids) != len(set(ids)): probs.append("duplicate ids in Arabic output")
    if probs:
        bad += 1; print("FAIL", f, "; ".join(probs))
    else:
        print("OK  ", f, f"({len(ids)} headings, {len(r['sections'])} sections)")
print(f"{len(files)-bad}/{len(files)} files OK")
sys.exit(1 if bad else 0)
