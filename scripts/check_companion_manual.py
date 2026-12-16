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
import subprocess

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "my-book" / "src"
errors = []

TASK_CHAPTERS = [
    "install-and-help.md", "interface-and-files.md", "open-and-import.md", "source-prep.md",
    "emphasis-and-styles.md", "page-control.md", "math.md",
    "translation-and-editing.md", "tables-images-notes.md",
    "volumes-toc-tpages.md", "output-and-embossing.md", "proofreading.md",
    "job-management.md",
]
OTHER_PAGES = [
    "README.md", "find-a-task.md", "accessibility.md", "job-recipes.md",
    "decision-guides.md", "troubleshooting.md", "shortcuts-and-menus.md",
    "reference-tables.md", "glossary.md", "verification.md", "scope.md", "messages.md", "quick-cards.md",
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

# 4b. Markdown defects that read badly by ear: doubled bold markers.
for md in SRC.glob("*.md"):
    body = re.sub(r"(?ms)^\s*(`{3,}|~{3,}).*?^\s*\1\s*$", "", md.read_text(encoding="utf-8"))
    body = re.sub(r"`[^`\n]*`", "X", body)   # code spans stay as a placeholder, so **`x`** is not flagged
    if "****" in body:
        errors.append(f"{md.name}: doubled bold markers (****)")


# 4c. Screen-reader cost: long table cells, vague link text, and bare URLs.
for md in SRC.glob("*.md"):
    body = re.sub(r"(?ms)^\s*(`{3,}|~{3,}).*?^\s*\1\s*$", "", md.read_text(encoding="utf-8"))   # fenced blocks only; inline code stays
    for row in re.findall(r"^\|.*\|\s*$", body, re.M):
        if re.match(r"^\|[\s:|-]+\|$", row):
            continue
        if any(len(c.strip()) > 120 for c in row.strip().strip("|").split("|")):
            errors.append(f"{md.name}: table cell over 120 characters (use a list): {row[:60]}...")
            break
    for text, url in re.findall(r"\[([^\]]*)\]\(([^)\s]+)\)", body):
        t = text.strip().lower()
        if re.fullmatch(r"\d+", t) or t in ("here", "link", "this page", "click here", "more", "read more"):
            errors.append(f"{md.name}: link text '{text}' does not say where it goes")
    plain = re.sub(r"\[[^\]]*\]\([^)]*\)", "", body)
    for url in re.findall(r"https?://[^\s)>\]]+", plain):
        errors.append(f"{md.name}: bare URL (write it as a link with descriptive text): {url}")


# 4d. The plain-text edition must build with no Markdown left in it.
txt = ROOT / "my-book" / "docs" / "text-check.txt"
made = subprocess.run([sys.executable, str(ROOT / "scripts" / "make_text_edition.py"), str(txt)],
                      capture_output=True, text=True)
if made.returncode != 0:
    errors.append("make_text_edition.py failed: " + made.stderr.strip()[:120])
else:
    plain_text = txt.read_text(encoding="utf-8")
    for pat, label in ((r"\*\*", "bold marks"), (r"\]\(", "link syntax"), (r"^#{1,6} ", "heading marks"), (r"\[!", "admonition marks")):
        if re.search(pat, plain_text, re.M):
            errors.append(f"text edition still has {label}")
    txt.unlink()
    try:
        txt.parent.rmdir()
    except OSError:
        pass


# 4e. Citations to Braille Formats must be sections that were read in the primary text.
cit_file = ROOT / "verification" / "verified-citations.json"
if cit_file.is_file():
    import json
    verified = set(json.loads(cit_file.read_text(encoding="utf-8"))["verified_sections"])
    for md in SRC.glob("*.md"):
        body = strip_code(md.read_text(encoding="utf-8"))
        if re.search(r"\bSec\. ?\d", body):
            errors.append(f"{md.name}: write section citations with the section sign (§), not 'Sec.'")
        for sec in re.findall(r"§\s*(\d+(?:\.\d+)*)", body):
            if sec not in verified:
                errors.append(f"{md.name}: cites §{sec}, which is not in verification/verified-citations.json")


# 4f. Every shortcut and menu path must be listed in data/ with a source (so a typo or an invented key cannot slip in).
import json as _json
def _keynorm(k):
    return re.sub(r"\s*\+\s*", "+", k.strip().replace("Control", "Ctrl").replace("CTRL", "Ctrl")).lower()
_sc_file, _mn_file = ROOT / "data" / "shortcuts.json", ROOT / "data" / "menus.json"
if _sc_file.is_file() and _mn_file.is_file():
    known_keys = set(_json.loads(_sc_file.read_text(encoding="utf-8"))["shortcuts"])
    known_paths = set(_json.loads(_mn_file.read_text(encoding="utf-8"))["paths"])
    _KEY = r"(?:Page ?Down|Page ?Up|Home|End|Enter|Space|Click|Down|Up|Left|Right|Tab|Esc|F\d{1,2}|Ctrl|Alt|Shift|Control|[A-Za-z0-9`+-])"
    for md in SRC.glob("*.md"):
        # Remove only fenced code blocks. strip_code() also removes inline code, which is where the keys are.
        body = re.sub(r"(?ms)^\s*(`{3,}|~{3,}).*?^\s*\1\s*$", "", md.read_text(encoding="utf-8"))
        for m in re.finditer(r"`((?:Ctrl|Alt|Shift|NVDA)(?:\+" + _KEY + r")+)`", body):
            if _keynorm(m.group(1)) not in known_keys:
                errors.append(f"{md.name}: shortcut `{m.group(1)}` is not in data/shortcuts.json (add it with its source)")
        for m in re.finditer(r"`(F\d{1,2})`", body):
            if m.group(1).lower() not in known_keys:
                errors.append(f"{md.name}: shortcut `{m.group(1)}` is not in data/shortcuts.json (add it with its source)")
        for m in re.finditer(r"\*\*([A-Z][A-Za-z ]+(?: > [^*\n]+?)+)\*\*", body):
            if m.group(1).strip().rstrip(".") not in known_paths:
                errors.append(f"{md.name}: menu path '{m.group(1)}' is not in data/menus.json (add it with its source)")


# 4g. No email addresses in the pages (privacy), including inside feedback links.
for md in SRC.glob("*.md"):
    for addr in re.findall(r"[\w.+-]+@[\w-]+\.[\w.-]+", md.read_text(encoding="utf-8")):
        errors.append(f"{md.name}: email address in the text ({addr}). Do not publish contact details")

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

# 6. Lookup-usability limits (steps, Check or Done when, Watch out, verb-first titles).
import subprocess
lint = subprocess.run([sys.executable, str(ROOT / "scripts" / "lint_tasks.py"), "--strict"],
                      capture_output=True, text=True)
if lint.returncode != 0:
    for line in lint.stdout.splitlines():
        if "->" in line:
            errors.append(f"task format: {line}")

# 7. The generated task index in find-a-task.md must be current.
idx = subprocess.run([sys.executable, str(ROOT / "scripts" / "build_task_index.py"), "--check"],
                     capture_output=True, text=True)
if idx.returncode != 0:
    errors.append("find-a-task.md: " + idx.stdout.strip())


# 7b. The quick-reference cards and their print and braille-ready files must be current.
cards = subprocess.run([sys.executable, str(ROOT / "scripts" / "build_cards.py"), "--check"],
                       capture_output=True, text=True)
if cards.returncode != 0:
    errors.append("cards: " + " ".join(cards.stdout.split())[:200])


# 7c. Page status must be current, and every caveat must have a matching unverified entry.
st = subprocess.run([sys.executable, str(ROOT / "scripts" / "build_status.py"), "--check"], capture_output=True, text=True)
if st.returncode != 0:
    for line in st.stdout.strip().splitlines():
        errors.append("status: " + line)


# 7d. Every page ends with the feedback line.
fb = subprocess.run([sys.executable, str(ROOT / "scripts" / "add_feedback_links.py"), "--check"], capture_output=True, text=True)
if fb.returncode != 0:
    errors.append("feedback: " + fb.stdout.strip())

print(f"Checked {len(TASK_CHAPTERS)} task chapters, {len(OTHER_PAGES)} other pages, cautions, and local links.")
for error in errors:
    print("ERROR:", error)
print(f"{len(errors)} error(s).")
sys.exit(1 if errors else 0)
