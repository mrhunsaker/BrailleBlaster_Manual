#!/usr/bin/env python3
"""Rebuild data/shortcuts.json and data/menus.json from the Manual and the User Guide.

Usage: python3 verification/refresh_canonical.py /path/to/brailleblaster-docs/source

Each entry records where it comes from: "guide" (in the 3.3 guide), "guide-partial" (the item is in the
guide but the guide words the path differently), "maintainer" (confirmed by the manual's maintainer),
"external" (a key of another program, such as Word or NVDA), "training" (only in the Training course),
or "removed-claim" (a claim the manual no longer makes, mentioned on the verification page).
Review the diff before you commit. Existing hand-set sources are kept.
"""
import json, re, sys, collections
from pathlib import Path

root = Path(sys.argv[1])
ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "my-book" / "src"
G = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", (root / "index.md").read_text(encoding="utf-8") + "\n" + (root / "command_line.md").read_text(encoding="utf-8"))
def flat(s): return re.sub(r"\s+", " ", s.replace("\\>", ">").replace("\\*", "*").replace("**", "").replace("`", "").replace("’", "'").replace("‘", "'")).lower()
GF = flat(G)
def strip_code(t): return re.sub(r"(?ms)^\s*(`{3,}|~{3,}).*?^\s*\1\s*$", "", t)
def nk(s): return re.sub(r"\s*\+\s*", "+", s.strip().replace("Control", "Ctrl").replace("CTRL", "Ctrl")).lower()

KEY = r"(?:Page ?Down|Page ?Up|Home|End|Enter|Space|Click|Down|Up|Left|Right|Tab|Esc|F\d{1,2}|Ctrl|Alt|Shift|Control|[A-Za-z0-9`+-])"
guide_keys = {nk(m.group(1)) for m in re.finditer(r"((?:Ctrl|Alt|Shift|Control|CTRL)(?: ?\+ ?" + KEY + r")+)", G)} | {m.group(1).lower() for m in re.finditer(r"\b(F\d{1,2})\b", G)}
EXTERNAL = {"alt+ctrl+shift+s", "ctrl+alt+f", "f11", "f5", "shift+f1", "shift+h", "shift+tab", "ctrl+alt+1", "ctrl+alt+2", "ctrl+alt+3", "ctrl+alt+4", "ctrl+alt+5", "ctrl+alt+6",
            "ctrl+shift+n", "ctrl+shift+8", "ctrl+shift+7", "ctrl+1", "ctrl+2", "ctrl+3", "alt+=", "ctrl+shift+s", "nvda+n", "nvda+f7", "ctrl+alt"}
MAINTAINER = {f"alt+{c}" for c in "fenvthsalim"}
TRAINING = {"ctrl+shift+`"}
REMOVED = {"f7"}
shortcuts = {}
old = json.loads((ROOT / "data" / "shortcuts.json").read_text(encoding="utf-8"))["shortcuts"] if (ROOT / "data" / "shortcuts.json").is_file() else {}
for f in sorted(SRC.glob("*.md")):
    t = strip_code(f.read_text(encoding="utf-8"))
    found = [nk(m.group(1)) for m in re.finditer(r"`((?:Ctrl|Alt|Shift|NVDA)(?:\+" + KEY + r")+)`", t)] + [m.group(1).lower() for m in re.finditer(r"`(F\d{1,2})`", t)]
    for k in found:
        if re.search(r"\+[1-8]$", k) and k.startswith(("alt+", "shift+alt+")): src = "guide"
        elif k in old: src = old[k]["source"]
        elif k in guide_keys: src = "guide"
        elif k in MAINTAINER: src = "maintainer"
        elif k in TRAINING: src = "training"
        elif k in REMOVED: src = "removed-claim"
        elif k in EXTERNAL or k.startswith("nvda+"): src = "external"
        else: src = "unreviewed"
        shortcuts[k] = {"source": src}
paths = collections.defaultdict(set)
for f in sorted(SRC.glob("*.md")):
    t = strip_code(f.read_text(encoding="utf-8"))
    for m in re.finditer(r"\*\*([A-Z][A-Za-z ]+(?: > [^*\n]+?)+)\*\*", t):
        paths[m.group(1).strip().rstrip(".")].add(f.name)
oldm = json.loads((ROOT / "data" / "menus.json").read_text(encoding="utf-8"))["paths"] if (ROOT / "data" / "menus.json").is_file() else {}
menus = {}
for p in sorted(paths):
    n = flat(p); segs = [x.strip() for x in n.split(">")]
    if p in oldm: src = oldm[p]["source"]
    elif n in GF: src = "guide"
    elif " > ".join(segs[-2:]) in GF or segs[-1] in GF: src = "guide-partial"
    else: src = "unreviewed"
    menus[p] = {"source": src}
(ROOT / "data").mkdir(exist_ok=True)
(ROOT / "data" / "shortcuts.json").write_text(json.dumps({"note": "Every shortcut the manual uses, with its source. The checker fails on any shortcut not listed. Review changes before committing.", "shortcuts": dict(sorted(shortcuts.items()))}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
(ROOT / "data" / "menus.json").write_text(json.dumps({"note": "Every Menu > Item path the manual uses, with its source. The checker fails on any path not listed. Review changes before committing.", "paths": dict(sorted(menus.items()))}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
for name, d in (("shortcuts", shortcuts), ("menu paths", menus)):
    c = collections.Counter(v["source"] for v in d.values())
    print(f"{name}: {len(d)} | " + ", ".join(f"{k} {v}" for k, v in sorted(c.items())))
for k, v in list(shortcuts.items()) + list(menus.items()):
    if v["source"] == "unreviewed": print("  unreviewed:", k)
