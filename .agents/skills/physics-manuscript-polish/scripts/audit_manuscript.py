#!/usr/bin/env python3
"""Pre-delivery manuscript audit (style + reference integrity).

Usage:
    python audit_manuscript.py file1.tex [file2.md ...]

Checks per file:
  - no em dashes: literal '---' outside comment-ruler lines, and U+2014 anywhere
  - no banned words (case-insensitive): 'surrogate'
For .tex files additionally (best-effort, single-file heuristics):
  - orphan \\bibitem keys (defined but never \\cite'd)
  - orphan float labels (fig:/tab: \\label without any \\ref)

Exit 0 = all PASS, exit 1 = violations found. Prints a PASS/FAIL report.
"""
import re
import sys
import pathlib

BANNED_WORDS = ["surrogate"]

def audit_file(path: pathlib.Path):
    problems = []
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError as e:
        return [f"unreadable: {e}"]

    for i, line in enumerate(text.splitlines(), 1):
        stripped = line.lstrip()
        # comment-ruler lines (%==== / %----) are exempt from the --- check
        is_comment = stripped.startswith("%")
        if "—" in line:
            problems.append(f"line {i}: em dash character (U+2014)")
        if not is_comment and "---" in line:
            problems.append(f"line {i}: '---' (use spaced ' -- ')")
        low = line.lower()
        for w in BANNED_WORDS:
            if w in low:
                problems.append(f"line {i}: banned word '{w}'")

    if path.suffix.lower() == ".tex":
        bibkeys = set(re.findall(r"\\bibitem\{([^}]+)\}", text))
        cited = set()
        for grp in re.findall(r"\\cite[tp]?\{([^}]+)\}", text):
            cited.update(k.strip() for k in grp.split(","))
        for k in sorted(bibkeys - cited):
            problems.append(f"orphan bibitem never cited: {k}")
        labels = set(re.findall(r"\\label\{((?:fig|tab):[^}]+)\}", text))
        refs = set(re.findall(r"\\ref\{((?:fig|tab):[^}]+)\}", text))
        for l in sorted(labels - refs):
            problems.append(f"float labeled but never referenced: {l}")
    return problems

def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    failed = False
    for arg in argv[1:]:
        p = pathlib.Path(arg)
        probs = audit_file(p)
        if probs:
            failed = True
            print(f"FAIL  {p}")
            for msg in probs:
                print(f"      - {msg}")
        else:
            print(f"PASS  {p}")
    print("\nOVERALL:", "FAIL" if failed else "PASS")
    return 1 if failed else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv))
