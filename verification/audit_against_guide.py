#!/usr/bin/env python3
"""Check the Manual against the BrailleBlaster User Guide source (aphtech/brailleblaster-docs).

Usage: python3 verification/audit_against_guide.py /path/to/brailleblaster-docs/source

Checks: (1) every **Menu > Item** path in the Manual appears in the guide, (2) every
shortcut in the Manual appears in the guide, (3) every Appendix B shortcut appears in
the Manual, (4) list, exercise, poetry, glossary and index margins in Appendix A follow
the formula first = 2k-1, runover = 2n+1. It reports differences. It does not fail,
because some Manual content is deliberately from the Training or from other sources.
"""
import re, sys, glob, collections
from pathlib import Path

root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()
SRC = Path(__file__).resolve().parents[1] / "my-book" / "src"
guide_raw = (root / "index.md").read_text(encoding="utf-8")
cli_raw = (root / "command_line.md").read_text(encoding="utf-8") if (root / "command_line.md").is_file() else ""
G = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", guide_raw + "\n" + cli_raw)

def flat(s):
    return re.sub(r"\s+", " ", s.replace("\\>", ">").replace("\\*", "*").replace("**", "").replace("`", "")
                  .replace("’", "'").replace("‘", "'")).lower()
GF = flat(G)

def strip_code(t): return re.sub(r"(?ms)^\s*(`{3,}|~{3,}).*?^\s*\1\s*$", "", t)

# 1. menu paths
paths = collections.defaultdict(set)
for f in SRC.glob("*.md"):
    t = strip_code(f.read_text(encoding="utf-8"))
    for m in re.finditer(r"\*\*([A-Z][A-Za-z ]+(?: > [^*\n]+?)+)\*\*", t):
        paths[m.group(1).strip()].add(f.name)
exact = partial = none = 0
unmatched = []
for p, fs in sorted(paths.items()):
    n = flat(p)
    if n in GF: exact += 1; continue
    segs = [x.strip() for x in n.split(">")]
    if " > ".join(segs[-2:]) in GF or segs[-1] in GF: partial += 1
    else: none += 1; unmatched.append((p, sorted(fs)[0]))
print(f"Menu paths: {len(paths)} distinct | exact match {exact} | item or tail found {partial} | not found {none}")
for p, f in unmatched: print("   not in guide:", p, f"({f})")

# 2 and 3. shortcuts
KEY = r"(?:Page ?Down|Page ?Up|Home|End|Enter|Space|Click|Down|Up|Left|Right|Tab|Esc|F\d{1,2}|Ctrl|Alt|Shift|Control|[A-Za-z0-9`+-])"
def nk(s): return re.sub(r"\s*\+\s*", "+", s.strip().replace("Control", "Ctrl").replace("CTRL", "Ctrl")).lower()
guide_keys = {nk(m.group(1)) for m in re.finditer(r"((?:Ctrl|Alt|Shift|Control|CTRL)(?: ?\+ ?" + KEY + r")+)", G)}
guide_keys |= {m.group(1).lower() for m in re.finditer(r"\b(F\d{1,2})\b", G)}
man_keys = collections.defaultdict(set)
for f in SRC.glob("*.md"):
    t = strip_code(f.read_text(encoding="utf-8"))
    for m in re.finditer(r"`((?:Ctrl|Alt|Shift)(?:\+" + KEY + r")+)`", t): man_keys[nk(m.group(1))].add(f.name)
    for m in re.finditer(r"`(F\d{1,2})`", t): man_keys[m.group(1).lower()].add(f.name)
skip = lambda k: re.search(r"\+[1-8]$", k) or k in ("alt+number", "ctrl+shift", "ctrl+alt")
extra = [k for k in sorted(man_keys) if k not in guide_keys and not skip(k)]
print(f"\nShortcuts: {len(man_keys)} distinct in the Manual | not in guide {len(extra)}")
for k in extra: print("   not in guide:", k, sorted(man_keys[k])[:2])
sec = guide_raw[guide_raw.index("## Appendix B"):]
sec = sec[:sec.index("## Appendix C")] if "## Appendix C" in sec else sec
man_text = re.sub(r"\s*\+\s*", "+", " ".join(f.read_text(encoding="utf-8").lower().replace("`", "") for f in SRC.glob("*.md")))
gaps = [k for k, _ in re.findall(r"^\|\s*([^|]+?)\s*\|\s*([^|]*?)\s*\|\s*$", sec, re.M)
        if not k.isupper() and not set(k) <= set("-") and k != "Key Combination" and nk(k) not in man_text]
print(f"Appendix B shortcuts the Manual does not mention: {len(gaps)} {gaps}")

# 4. margin formula
rows = re.findall(r"^\|\s*(List|Exercise|Poetry|Glossary|Index) (\d)([a-e]?)\s*\|[^|]*\|\s*(\d+)-(\d+)\s*\|", guide_raw, re.M)
bad = [(k, d, l, a, b) for k, d, l, a, b in rows
       if (int(a), int(b)) != (2 * ((ord(l) - 96) if l else 1) - 1, 2 * int(d) + 1)]
print(f"\nMargin formula: {len(rows)} Appendix A rows checked, {len(bad)} differ {bad}")
