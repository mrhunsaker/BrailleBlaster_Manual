#!/usr/bin/env python3
"""Structural quality gate for the BrailleBlaster Manual (lookup guide).

Validates that every chapter is in the table of contents, that each task page
keeps the lookup structure (a task list and task headings with numbered steps),
that safety-critical caveats are present, and that local links and anchors
resolve. It does not prove application accuracy or screen-reader usability.
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "my-book" / "src"
errors = []

TASK_CHAPTERS = [
    "interface-and-files.md", "open-and-import.md", "source-prep.md",
    "emphasis-and-styles.md", "page-control.md", "math.md",
    "translation-and-editing.md", "tables-images-notes.md",
    "volumes-toc-tpages.md", "output-and-embossing.md", "proofreading.md",
    "job-management.md",
]
OTHER_PAGES = [
    "README.md", "find-a-task.md", "accessibility.md", "job-recipes.md",
    "decision-guides.md", "troubleshooting.md", "shortcuts-and-menus.md",
    "reference-tables.md", "glossary.md", "verification.md",
]


def strip_code(text):
    text = re.sub(r"(?ms)^\s*(`{3,}|~{3,}).*?^\s*\1\s*$", "", text)
    return re.sub(r"`[^`\n]*`", "", text)


def slug(heading):
    return re.sub(r"[^\w -]", "", heading.lower()).replace(" ", "-")


# 1. Every page exists and is listed in SUMMARY.md.
summary = (SRC / "SUMMARY.md").read_text(encoding="utf-8")
listed = set(re.findall(r"\]\(([^)]+\.md)\)", summary))
for name in TASK_CHAPTERS + OTHER_PAGES:
    if not (SRC / name).is_file():
        errors.append(f"Missing page: {name}")
    elif name not in listed:
        errors.append(f"{name}: not listed in SUMMARY.md")
for md in SRC.glob("*.md"):
    if md.name != "SUMMARY.md" and md.name not in listed:
        errors.append(f"{md.name}: not reachable from SUMMARY.md")

# 2. Task chapters keep the lookup structure.
for name in TASK_CHAPTERS:
    path = SRC / name
    if not path.is_file():
        continue
    text = path.read_text(encoding="utf-8")
    if len(re.findall(r"^# ", text, re.M)) != 1:
        errors.append(f"{name}: expected exactly one top-level heading")
    if "**Tasks in this chapter**" not in text:
        errors.append(f"{name}: missing the 'Tasks in this chapter' list")
    tasks = re.findall(r"^## (.+)$", text, re.M)
    if len(tasks) < 2:
        errors.append(f"{name}: fewer than two task headings")
    # Every task listed at the top must have a matching heading.
    head = text.split("\n## ", 1)[0]
    for label, anchor in re.findall(r"^- \[([^\]]+)\]\(#([^)]+)\)", head, re.M):
        if anchor not in {slug(t) for t in tasks}:
            errors.append(f"{name}: task list entry '{label}' has no heading")
    if not re.search(r"^1\. ", text, re.M):
        errors.append(f"{name}: no numbered steps")

# 3. Must-keep cautions (these prevent silent data loss or harm).
required = {
    "open-and-import.md": ["dropped", "silently"],
    "volumes-toc-tpages.md": ["Debug menu", "inside the generator"],
    "translation-and-editing.md": ["Save Translation Globally", "APH"],
    "output-and-embossing.md": ["replaced without warning", "File > Emboss"],
    "page-control.md": ["Lines Before"],
    "math.md": ["backslash"],
    "accessibility.md": ["NVDA"],
    "verification.md": ["pending"],
}
for name, needles in required.items():
    path = SRC / name
    if path.is_file():
        text = path.read_text(encoding="utf-8")
        for needle in needles:
            if needle not in text:
                errors.append(f"{name}: missing required caution text '{needle}'")

# 4. No leftover placeholders or curriculum scaffolding.
for md in SRC.glob("*.md"):
    text = md.read_text(encoding="utf-8")
    for bad in ("@L", "TODO", "TBD", "Answer Key", "Learning objectives", "Lesson at a glance"):
        if bad in text:
            errors.append(f"{md.name}: contains '{bad}'")

# 5. Local links and anchors resolve.
headings = {}
for md in SRC.rglob("*.md"):
    body = strip_code(md.read_text(encoding="utf-8"))
    headings[md.resolve()] = {slug(h) for h in re.findall(r"^#{1,6} (.+)$", body, re.M)}
for md in SRC.rglob("*.md"):
    body = strip_code(md.read_text(encoding="utf-8"))
    for target in re.findall(r"\]\(([^)\s]+)\)", body):
        if re.match(r"^[A-Za-z][A-Za-z0-9+.-]*:", target):
            continue
        dest, _, anchor = target.partition("#")
        resolved = (md.parent / dest).resolve() if dest else md.resolve()
        rel = md.relative_to(SRC).as_posix()
        if not resolved.exists():
            errors.append(f"{rel}: broken link {target}")
        elif anchor and resolved.suffix == ".md" and anchor not in headings.get(resolved, set()):
            errors.append(f"{rel}: broken anchor {target}")

print(f"Checked {len(TASK_CHAPTERS)} task chapters, {len(OTHER_PAGES)} other pages, cautions, and local links.")
for error in errors:
    print("ERROR:", error)
print(f"{len(errors)} error(s).")
sys.exit(1 if errors else 0)
