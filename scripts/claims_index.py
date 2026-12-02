#!/usr/bin/env python3
"""claims_index.py -- keeps the written record and the certificates in step (external review, October 2026).

The certificate workflow skips changes that touch only text, to save Actions minutes. This check is cheap and runs on
every change, text included. It reads the documents and the workflow and fails if:

  1. a document cites a program under scripts/ that does not exist (unless docs/README.md lists it under
     "Not in this repository");
  2. a program the workflow runs does not exist;
  3. a program in scripts/ is not run by the workflow;
  4. a supplement of Master 12 cites a program that the workflow does not run;
  5. a withdrawn statement (Supplements 42-43) appears on a line that does not mark it as corrected or quoted.

It prints, for each supplement of Master 12, the programs it cites: a claim-to-certificate index. Standard library
only, under a second. Exit 0 iff every check passes.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
ok = True


def check(label, got, want=True):
    global ok
    good = got == want
    ok &= good
    print(f"[{'PASS' if good else 'FAIL'}] {label}: {got}")


docs = sorted(ROOT.glob('docs/*.md')) + [ROOT / 'README.md', ROOT / 'scripts' / 'README.md']
cited = {}
for p in docs:
    for name in re.findall(r'scripts/([A-Za-z0-9_]+\.(?:py|gp))', p.read_text(encoding='utf-8')):
        cited.setdefault(name, set()).add(p.relative_to(ROOT).as_posix())

readme = (ROOT / 'docs' / 'README.md').read_text(encoding='utf-8')
m = re.search(r'## Not in this repository\n(.*?)\n## ', readme, re.S)
absent = set(re.findall(r'scripts/([A-Za-z0-9_]+\.(?:py|gp))', m.group(1))) if m else set()

present = {p.name for p in (ROOT / 'scripts').iterdir() if p.suffix in ('.py', '.gp')}
workflow = (ROOT / '.github' / 'workflows' / 'verify.yml').read_text(encoding='utf-8')
in_ci = set(re.findall(r'python3 scripts/([A-Za-z0-9_]+\.py)', workflow))

missing = sorted(n for n in cited if n not in present and n not in absent)
check("1. every program the documents cite exists (or is listed as not in this repository)",
      [(n, sorted(cited[n])) for n in missing], [])
check("   listed as not in this repository, yet present (remove from the list)", sorted(absent & present), [])
check("2. every program the workflow runs exists", sorted(in_ci - present), [])
check("3. every Python program in scripts/ is run by the workflow", sorted(n for n in present if n.endswith('.py') and n not in in_ci), [])

master = (ROOT / 'docs' / 'FREEHAHN-MASTER-12.md').read_text(encoding='utf-8')
sections = re.split(r'\n(?=## )', master)
index, not_run = [], []
for sec in sections:
    head = sec.splitlines()[0]
    sm = re.match(r'## (\d+)\. Supplement', head)
    if not sm:
        continue
    certs = re.findall(r'scripts/([A-Za-z0-9_]+\.py)', sec)
    certs = sorted(set(certs))
    if certs:
        index.append((int(sm.group(1)), certs))
        not_run += [(int(sm.group(1)), c) for c in certs if c not in in_ci]
check("4. every program cited by a supplement of Master 12 is run by the workflow", not_run, [])

# 5. withdrawn statements stay withdrawn: each phrase may appear only on a line that also marks it as corrected,
#    withdrawn or quoted from an earlier version (Supplements 42-43).
WITHDRAWN = {
    "reduced to Type C": "43.5",
    "not a separate family": "43.5",
    "Equivalent to Brocard by Lemma 5.1": "43.4",
    "rank of 71 is 48": "43.6",
    "ordered phase": "42.3",
}
MARKERS = ("Correction", "orrect", "ithdr", "not reduced", "Old", "Claimed", "said", " say ", "used to", "earlier",
           "Refuted", "superseded")
# The experiments/ README exists only in the working repository (freehahn-portfolio); skip it where absent.
scope = docs + [p for p in [ROOT / 'experiments' / 'iterative-signal-decay' / 'README.md'] if p.exists()]
unmarked = []
for p in scope:
    for i, line in enumerate(p.read_text(encoding='utf-8').splitlines(), 1):
        for phrase, ref in WITHDRAWN.items():
            if phrase in line and not any(mk in line for mk in MARKERS):
                unmarked.append((p.relative_to(ROOT).as_posix(), i, phrase, ref))
check("5. withdrawn statements appear only where they are marked as corrected or quoted", unmarked, [])
print("\nSupplement -> programs cited (all run in CI):")
for num, certs in index:
    print(f"  {num:3d}  {', '.join(certs)}")

print("\nCLAIMS INDEX CONSISTENT" if ok else "\nCLAIMS INDEX INCONSISTENT")
sys.exit(0 if ok else 1)
