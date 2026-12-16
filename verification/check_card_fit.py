#!/usr/bin/env python3
"""Check that each quick-reference card fits one printed page and one embossed page.

Print: renders my-book/src/cards/<id>.html with WeasyPrint and counts pages (needs weasyprint, pypdf).
Braille: translates every line of my-book/src/cards/<id>.txt with LibLouis (UEB grade 2) and measures
the cells. A line over the cell limit wraps, so the script counts wrapped lines and compares the total
with the line limit in data/cards.json. Set LOUIS_LIB_DIR and LOUIS_TABLEPATH to a LibLouis install, or
have lou_translate on your PATH. This is a measurement of the translation, not of BrailleBlaster's
own formatting, so confirm in the Braille Preview.
"""
import json, math, os, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
data = json.loads((ROOT / "data" / "cards.json").read_text(encoding="utf-8"))
CELLS, LINES = data["limits"]["max_cells_per_line"], data["limits"]["max_lines"]
fail = 0

print("PRINT (one letter-size page)")
try:
    import weasyprint
    from pypdf import PdfReader
    import io
    for c in data["cards"]:
        pdf = weasyprint.HTML(filename=str(ROOT / "my-book" / "src" / "cards" / f"{c['id']}.html")).write_pdf()
        n = len(PdfReader(io.BytesIO(pdf)).pages)
        print(f"  {'ok  ' if n == 1 else 'FAIL'} {c['id']}: {n} page(s)")
        fail += n != 1
except ImportError:
    print("  skipped: install weasyprint and pypdf")

print("BRAILLE (UEB grade 2, Braille ASCII)")
exe = os.environ.get("LOU_TRANSLATE", "lou_translate")
env = dict(os.environ)
if os.environ.get("LOUIS_LIB_DIR"): env["LD_LIBRARY_PATH"] = os.environ["LOUIS_LIB_DIR"]
try:
    for c in data["cards"]:
        lines = [c["title"]]
        for g in c["groups"]:
            if g["heading"]: lines.append(g["heading"])
            lines += [i["text"] for i in g["items"]]
        out = subprocess.run([exe, "en-us-brf.dis,en-ueb-g2.ctb"], input="\n".join(lines) + "\n",
                             capture_output=True, text=True, env=env, check=True).stdout.rstrip("\n").split("\n")
        cells = [len(x) for x in out]
        wrapped = sum(math.ceil(n / CELLS) for n in cells)
        ok = wrapped <= LINES
        print(f"  {'ok  ' if ok else 'FAIL'} {c['id']}: {len(lines)} entries, widest {max(cells)} cells, about {wrapped} lines (limit {LINES} lines of {CELLS} cells)")
        fail += not ok
except (FileNotFoundError, subprocess.CalledProcessError) as e:
    print("  skipped: LibLouis lou_translate not available (" + type(e).__name__ + ")")
sys.exit(1 if fail else 0)
