#!/usr/bin/env python3
"""Build the 'Status by page' section of verification.md from data/status.json.

Run with --check to fail when the section is out of date or a page that carries a
'not in the 3.3 guide' caveat has no listed unverified items (the checker uses this).
"""
from pathlib import Path
import json, re, sys

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "my-book" / "src"
data = json.loads((ROOT / "data" / "status.json").read_text(encoding="utf-8"))
BEGIN, END = "<!-- BEGIN STATUS -->", "<!-- END STATUS -->"

def build():
    out = [f"Checked in {data['checked_on']}. \"Live test\" says whether someone has run the page in BrailleBlaster with NVDA. Nobody has yet unless a date is shown.", ""]
    for p in data["pages"]:
        live = "not yet tested" if not p["live_test"] else p["live_test"]
        un = "; ".join(p["unverified"]) if p["unverified"] else "nothing listed"
        out.append(f"- **{p['title']}.** Checked against: {p['checked_against']}. Live test: {live}. Not yet confirmed: {un}.")
    return "\n".join(out)

block = f"{BEGIN}\n\n{build()}\n\n{END}"
path = SRC / "verification.md"
text = path.read_text(encoding="utf-8")
current = text[text.index(BEGIN): text.index(END) + len(END)] if BEGIN in text else None
errors = []
CAVEAT = re.compile(r"not in the 3\.3 (?:guide|User Guide)|not described in the (?:BrailleBlaster )?3\.3|Training only|Training-only|Training reports|from the Training", re.I)
for p in data["pages"]:
    f = SRC / p["file"]
    if not f.is_file(): errors.append(f"status.json lists {p['file']}, which does not exist")
    elif CAVEAT.search(f.read_text(encoding="utf-8")) and not p["unverified"]:
        errors.append(f"{p['file']} carries a 'Training only' or 'not in the guide' caveat, but status.json lists nothing unverified for it")
listed = {p["file"] for p in data["pages"]}
for f in sorted(SRC.glob("*.md")):
    if f.name not in listed and f.name not in ("SUMMARY.md", "verification.md") and CAVEAT.search(f.read_text(encoding="utf-8")):
        errors.append(f"{f.name} carries a 'Training only' or 'not in the guide' caveat but is not listed in data/status.json")
if "--check" in sys.argv:
    if current != block: errors.append("verification.md 'Status by page' is out of date. Run: python3 scripts/build_status.py")
    if errors:
        print("\n".join(errors)); sys.exit(1)
    print("Status is current."); sys.exit(0)
if current is None:
    marker = "## Checked against APH's website"
    text = text.replace(marker, "## Status by page\n\n" + block + "\n\n" + marker, 1)
else:
    text = text.replace(current, block)
path.write_text(text, encoding="utf-8")
print("Status section written." + ("\n" + "\n".join(errors) if errors else ""))
