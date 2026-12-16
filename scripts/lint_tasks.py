#!/usr/bin/env python3
"""Report lookup-usability metrics for every task in the task chapters.

A task is an H2 section. Metrics: numbered steps, whether it has a Check line,
whether it has Watch out notes, and whether the title starts with a verb or a
question-shaped phrase. Use --strict to fail when limits are broken.
"""
from pathlib import Path
import re, sys

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "my-book" / "src"
CHAPTERS = ["install-and-help", "interface-and-files", "open-and-import", "source-prep", "emphasis-and-styles",
            "page-control", "math", "translation-and-editing", "tables-images-notes",
            "volumes-toc-tpages", "output-and-embossing", "proofreading", "job-management"]
MAX_STEPS = 9
# Tasks that only change what you see, or only record a decision, and have no
# real way to go wrong. Keep this list short and justified.
# Tasks that carry a short worked example (source, steps, result). Keep each to 12 lines.
REQUIRE_EXAMPLE = {
    "Apply heading levels", "Apply list styles", "Create a table", "Flag text as math",
    "Build an equation in the ASCII Math Hub", "Insert a volume break", "Build a TOC by hand",
    "Build T-pages by hand", "Relax contractions for a learner", "Correct a translation",
    "Add line numbers", "Add print page numbers", "Reserve space for a graphic",
    "Convert files from the command line", "Find and replace text", "Add a transcriber's note",
}
MAX_EXAMPLE_LINES = 12

WATCH_OPTIONAL = {
    "Turn Breadcrumbs on or off", "Show braille as ASCII or as cells", "Open the Braille Preview",
    "Make the screen comfortable", "Show the Debug menu", "Rank a source", "Insert a non-breaking space",
    "Review page-number changes", "Choose the code and the math table", "Add numeric spaces to a series",
    "Edit an equation you already entered", "Check your math", "Close a job", "Review any import",
    "Triage a PDF", "Inspect a source file", "Plan volume breaks", "Set where braille page numbers appear",
}
VERBS = {"add","apply","ask","build","change","check","choose","clean","convert","correct","create","decide",
 "describe","edit","emboss","estimate","export","extract","find","fix","flag","format","get","handle","inspect","install","update",
 "insert","keep","know","make","manage","move","open","paste","plan","prepare","protect","put","rank","relax",
 "break","proofread","report","remove","reserve","review","run","set","show","size","start","take","triage","turn","type","use","work","write","close","wrap","reach","tell","write"}

def strip_code(t):
    return re.sub(r"(?ms)^\s*(`{3,}|~{3,}).*?^\s*\1\s*$", "", t)

rows = []
for ch in CHAPTERS:
    text = strip_code((SRC / f"{ch}.md").read_text(encoding="utf-8"))
    parts = re.split(r"^##(?!#) ", text, flags=re.M)[1:]
    for part in parts:
        title, _, body = part.partition("\n")
        body = re.split(r"^Further reading:", body, flags=re.M)[0]
        # Each H3 procedure inside a task is measured on its own.
        subs = re.split(r"^### ", body, flags=re.M)
        units = [(title.strip(), subs[0])] + [(f"{title.strip()} / {x.partition(chr(10))[0].strip()}", x) for x in subs[1:]]
        for name, unit in units:
            steps = len(re.findall(r"^\d+\. ", unit, re.M))
            ex = re.search(r"\*\*Example:\*\*\n\n((?:.+\n?)+)", body if name == title.strip() else unit)
            rows.append(dict(ch=ch, title=name, steps=steps,
                example=bool(ex), example_lines=len(ex.group(1).strip().split("\n")) if ex else 0,
                check=bool(re.search(r"\*\*(Check|Done when)\b", body if name == title.strip() else unit)),
                watch="**Watch out" in body,
                words=len(unit.split()),
                verb=re.sub(r"[^a-z]", "", title.split()[0].lower()) in VERBS))
if "--csv" in sys.argv:
    for r in rows: print(",".join(str(r[k]) for k in ("ch","title","steps","check","watch","words","verb")))
    sys.exit(0)
bad = 0
for r in rows:
    flags = []
    if r["steps"] > MAX_STEPS: flags.append(f"{r['steps']} steps")
    if r["steps"] and not r["check"]: flags.append("no Check")
    if r["steps"] and not r["watch"] and r["title"] not in WATCH_OPTIONAL: flags.append("no Watch out")
    if not r["verb"]: flags.append("title not verb-first")
    if r["title"] in REQUIRE_EXAMPLE and not r["example"]: flags.append("no Example")
    if r["example_lines"] > MAX_EXAMPLE_LINES: flags.append(f"Example over {MAX_EXAMPLE_LINES} lines")
    if flags:
        bad += 1
        print(f"{r['ch']}: {r['title']} -> {', '.join(flags)}")
print(f"\n{len(rows)} tasks, {sum(1 for r in rows if r['steps'])} with steps, {bad} with issues.")
if "--strict" in sys.argv and bad: sys.exit(1)
