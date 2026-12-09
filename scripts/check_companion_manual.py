#!/usr/bin/env python3
"""Structural quality gate for the BrailleBlaster companion manual.

This validates manuscript coverage and internal structure. It does not prove
application accuracy, screen-reader usability, or live BrailleBlaster behavior.
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "my-book" / "src"
errors = []

def read(name):
    return (SRC / name).read_text(encoding="utf-8")

def sections(text):
    return re.split(r"(?=^## \d{2} — )", text, flags=re.M)[1:]

# Each lesson number must appear exactly once and in its assigned unit.
all_ids = []
ranges = {1: (1, 13), 2: (14, 19), 3: (20, 24), 4: (25, 32), 5: (33, 54)}
for unit, (first, last) in ranges.items():
    name = f"unit-{unit}.md"
    ids = [int(value) for value in re.findall(r"^## (\d{2}) — ", read(name), re.M)]
    all_ids.extend(ids)
    expected = list(range(first, last + 1))
    if ids != expected:
        errors.append(f"{name}: expected lesson IDs {expected}; found {ids}")
if sorted(all_ids) != list(range(1, 55)) or len(all_ids) != 54:
    errors.append("Expected each lesson ID 01–54 exactly once.")

# Units 1–4 are the operational curriculum. Every lesson needs both routes
# and exactly one completion-check section, with a distinct, task-specific
# acceptance criterion rather than a repeated generic instruction.
completion_checks = []
for unit in range(1, 5):
    name = f"unit-{unit}.md"
    for section in sections(read(name)):
        match = re.search(r"^## (\d{2}) — ", section, re.M)
        lesson = match.group(1) if match else "unknown"
        for required in ("**Toolbar / pointer", "**Screen-reader / keyboard", "**Completion check**"):
            if required not in section:
                errors.append(f"{name} lesson {lesson}: missing {required}")
        if section.count("**Completion check**") != 1:
            errors.append(f"{name} lesson {lesson}: completion-check heading must appear once.")
        if re.search(r"(?m)^> \*\*Completion check:", section):
            errors.append(f"{name} lesson {lesson}: legacy duplicate completion callout.")
        check = re.search(r"\*\*Completion check\*\*\s*\n\s*-\s*(.+)", section)
        if check:
            text = re.sub(r"\s+", " ", check.group(1)).strip().lower()
            completion_checks.append((name, lesson, text))
            generic_starts = (
                "verify the named result in the appropriate",
                "inspect style view and breadcrumbs for the intended style",
                "verify symbols, grouping, spacing, row/column relationships",
                "compare the imported document with its source.",
            )
            if text.startswith(generic_starts):
                errors.append(f"{name} lesson {lesson}: generic completion check; specify task acceptance criteria.")

if len(completion_checks) != 32:
    errors.append(f"Expected 32 completion checks in Units 1–4; found {len(completion_checks)}.")
seen_checks = {}
for name, lesson, check in completion_checks:
    if check in seen_checks:
        errors.append(f"{name} lesson {lesson}: completion check duplicates {seen_checks[check]}.")
    else:
        seen_checks[check] = f"{name} lesson {lesson}"

# Unit 5 is explicitly a reference handbook, not an untested procedure set.
unit5 = read("unit-5.md")
if "not executable BrailleBlaster procedures" not in unit5:
    errors.append("Unit 5 must explicitly identify itself as reference-only.")
for section in sections(unit5):
    if "**Reference review**" not in section:
        errors.append("A Unit 5 lesson is missing its Reference review checklist.")
    if "**Toolbar / pointer path**" in section or "**Screen-reader / keyboard path**" in section:
        errors.append("Unit 5 must not present generic paths as executable procedures.")

# All nine labs must have prerequisites, actions, expected results, keyboard
# alternatives, and QA checks; capstone has equivalent acceptance criteria.
labs = read("labs-capstone.md")
for number in range(1, 10):
    match = re.search(rf"^## Lab {number} — .+?(?=^## |\Z)", labs, re.M | re.S)
    if not match:
        errors.append(f"Missing Lab {number}.")
        continue
    body = match.group(0)
    for required in ("**Prerequisites and inputs:**", "**Procedure:**", "**Expected result:**", "**Keyboard route:**", "**QA checklist:**"):
        if required not in body:
            errors.append(f"Lab {number}: missing {required}")
if not re.search(r"^## Capstone — ", labs, re.M):
    errors.append("Missing capstone.")
else:
    capstone = labs.split("## Capstone — ", 1)[1]
    for required in ("**Prerequisites and inputs:**", "**Expected result:**", "**Keyboard route:**", "**QA checklist:**"):
        if required not in capstone:
            errors.append(f"Capstone: missing {required}")
if "BrailleBlaster_Training" not in labs:
    errors.append("Labs must link to the source curriculum/sample-material repository.")
if "Complete intake, source assessment, import, structural repair" in labs:
    errors.append("Remove the redundant capstone summary sentence.")

# Resolve relative Markdown links. External links are left to a separate link checker.
files = list(SRC.rglob("*.md"))
headings = {}
for path in files:
    text = path.read_text(encoding="utf-8")
    headings[path.resolve()] = {
        re.sub(r"[^\w -]", "", heading.lower()).replace(" ", "-")
        for heading in re.findall(r"^#{1,6} (.+)$", text, re.M)
    }
for path in files:
    rel = path.relative_to(SRC).as_posix()
    text = path.read_text(encoding="utf-8")
    text = re.sub(r"(?ms)^\s*\x60{3,}.*?^\s*\x60{3,}\s*$", "", text)
    for target in re.findall(r"\]\(([^)\s]+)\)", text):
        if re.match(r"^[A-Za-z][A-Za-z0-9+.-]*:", target):
            continue
        destination, _, anchor = target.partition("#")
        resolved = (path.parent / destination).resolve() if destination else path.resolve()
        if not resolved.exists():
            errors.append(f"{rel}: broken link {target}")
        elif anchor and resolved.suffix == ".md" and anchor not in headings.get(resolved, set()):
            errors.append(f"{rel}: broken anchor {target}")

print("Checked 54 lesson IDs, both core access paths, Unit 5 reference scope, nine labs, capstone, and local links.")
for error in errors:
    print("ERROR:", error)
print(f"{len(errors)} error(s).")
sys.exit(1 if errors else 0)
