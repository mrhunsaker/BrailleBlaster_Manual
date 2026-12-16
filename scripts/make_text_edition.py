#!/usr/bin/env python3
"""Build a plain-text edition of the manual in book order.

Output: my-book/docs/text/brailleblaster-manual.txt (or the path given).
Each paragraph is one line, so BrailleBlaster can open the file as plain text
and save a BRF. Headings are plain lines with an underline. Tables become
one line per row. Links keep their text; external links add the address.

Usage: python3 scripts/make_text_edition.py [output_path]
"""
from pathlib import Path
import re, sys

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "my-book" / "src"
out_path = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "my-book" / "docs" / "text" / "brailleblaster-manual.txt"

order = re.findall(r"\]\(([^)]+\.md)\)", (SRC / "SUMMARY.md").read_text(encoding="utf-8"))

def inline(t):
    t = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r"\1 (\2)", t)   # external: keep address
    t = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t)                      # internal: text only
    t = re.sub(r"``\s*([^`]+?)\s*``", r"\1", t)
    t = re.sub(r"`([^`]*)`", r"\1", t)
    t = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"\1", t)   # italics first, so they can sit inside bold
    t = re.sub(r"\*\*([^*]+)\*\*", r"\1", t)
    t = t.replace("\\|", "|")
    return t

def convert(md):
    lines, in_code, out = md.split("\n"), False, []
    for raw in lines:
        if re.match(r"^\s*(```|~~~)", raw):
            in_code = not in_code
            if not in_code: out.append("")
            continue
        if in_code:
            out.append("    " + raw); continue
        if raw.startswith("Report a problem with this page"):
            continue
        if raw.strip().startswith("<!--") or not raw.strip():
            out.append(""); continue
        m = re.match(r"^(#{1,6}) (.+)$", raw)
        if m:
            title = inline(m.group(2)).strip()
            mark = {1: "=", 2: "-", 3: "~"}.get(len(m.group(1)), ".")
            out += ["", title.upper() if len(m.group(1)) == 1 else title, mark * min(len(title), 70), ""]
            continue
        if re.match(r"^\|\s*-+", raw) or re.match(r"^\|[\s:|-]+\|$", raw):
            continue
        if raw.startswith("|"):
            cells = [inline(c.strip()) for c in raw.strip().strip("|").split("|")]
            out.append(" | ".join(cells)); continue
        q = re.match(r"^>\s?(.*)$", raw)
        if q:
            body = q.group(1)
            n = re.match(r"\[!(\w+)\]", body)
            out.append((n.group(1) + ":") if n else inline(body)); continue
        out.append(inline(raw.rstrip()))
    return out

parts = []
for name in order:
    p = SRC / name
    if p.is_file(): parts += convert(p.read_text(encoding="utf-8")) + ["", ""]
text = re.sub(r"\n{3,}", "\n\n", "\n".join(parts)).strip() + "\n"
out_path.parent.mkdir(parents=True, exist_ok=True)
out_path.write_text(text, encoding="utf-8")
print(f"Wrote {out_path} ({len(text.splitlines())} lines, {len(text):,} characters)")
