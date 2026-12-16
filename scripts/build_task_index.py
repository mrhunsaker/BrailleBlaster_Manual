#!/usr/bin/env python3
"""Build the 'All tasks by chapter' index in find-a-task.md from the headings.

Every H2 (and H3 under it) in the task chapters, the job recipes and the
decision guides is listed, so no task is unreachable from find-a-task.md.
Run with --check to fail when the index is out of date (CI uses this).
"""
from pathlib import Path
import re, sys

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "my-book" / "src"
FILES = ["install-and-help", "interface-and-files", "open-and-import", "source-prep", "emphasis-and-styles",
         "page-control", "math", "translation-and-editing", "tables-images-notes", "volumes-toc-tpages",
         "output-and-embossing", "proofreading", "job-management", "job-recipes", "decision-guides"]
BEGIN, END = "<!-- BEGIN ALL TASKS -->", "<!-- END ALL TASKS -->"

def slug(h): return re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-")
def strip_code(t): return re.sub(r"(?ms)^\s*(`{3,}|~{3,}).*?^\s*\1\s*$", "", t)

def build():
    out = []
    for f in FILES:
        text = strip_code((SRC / f"{f}.md").read_text(encoding="utf-8"))
        title = re.search(r"^# (.+)$", text, re.M).group(1).strip()
        out.append(f"### {title}\n")
        for m in re.finditer(r"^(##|###) (.+)$", text, re.M):
            level, h = m.group(1), m.group(2).strip()
            indent = "" if level == "##" else "  "
            out.append(f"{indent}- [{h}]({f}.md#{slug(h)})")
        out.append("")
    return "\n".join(out).rstrip("\n")

path = SRC / "find-a-task.md"
text = path.read_text(encoding="utf-8")
new_block = f"{BEGIN}\n\n{build()}\n\n{END}"
if BEGIN in text:
    current = text[text.index(BEGIN): text.index(END) + len(END)]
else:
    current = None
if "--check" in sys.argv:
    if current != new_block:
        print("find-a-task.md 'All tasks by chapter' is out of date. Run: python3 scripts/build_task_index.py")
        sys.exit(1)
    print("Task index is current.")
    sys.exit(0)
if current is None:
    text = text.rstrip("\n") + "\n\n## All tasks by chapter\n\nEvery task in the manual, in chapter order.\n\n" + new_block + "\n"
else:
    text = text.replace(current, new_block)
path.write_text(text, encoding="utf-8")
print("Task index written.")
