#!/usr/bin/env python3
"""Put the feedback line at the end of every page. Run with --check to fail when a page lacks it or it is stale."""
from pathlib import Path
import re, sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from feedback import feedback_line, PREFIX

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "my-book" / "src"
SKIP = {"SUMMARY.md"}
bad = []
for f in sorted(SRC.glob("*.md")):
    if f.name in SKIP: continue
    text = f.read_text(encoding="utf-8")
    title = re.search(r"^# (.+)$", text, re.M).group(1).strip()
    line = feedback_line(title, f.name)
    lines = [l for l in text.rstrip("\n").split("\n")]
    has = [i for i, l in enumerate(lines) if l.startswith(PREFIX)]
    if "--check" in sys.argv:
        if len(has) != 1 or lines[has[0]] != line or lines[-1] != line:
            bad.append(f.name)
        continue
    lines = [l for l in lines if not l.startswith(PREFIX)]
    while lines and lines[-1] == "": lines.pop()
    f.write_text("\n".join(lines) + "\n\n" + line + "\n", encoding="utf-8")
if "--check" in sys.argv:
    if bad: print("Feedback line missing or stale on: " + ", ".join(bad) + ". Run: python3 scripts/add_feedback_links.py"); sys.exit(1)
    print("Feedback lines are current.")
else:
    print("Feedback lines written.")
