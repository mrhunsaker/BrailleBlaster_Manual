#!/usr/bin/env python3
"""Approximate the mdBook search to test findability with plain-word queries.

Models the book's settings (AND across terms, prefix expansion, title boost 2,
breadcrumbs and body boost 1) with a crude stemmer. It is an approximation, not
the real elasticlunr, so use it to compare before and after, not as proof.

Usage: python3 scripts/search_probe.py [html_dir] [--top N]
"""
import ast, glob, json, math, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
html = Path(sys.argv[1]) if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else ROOT / "my-book" / "docs" / "html"
TOP = 3
if "--top" in sys.argv: TOP = int(sys.argv[sys.argv.index("--top") + 1])
STOP = set("a an and are as at be but by for if in into is it no not of on or such that the their then there these they this to was will with i my me we you your do does how can what when where which who would should could from".split())

def stem(w):
    w = w.lower()
    for suf in ("ing", "ed", "es", "ly", "s"):
        if w.endswith(suf) and len(w) > len(suf) + 2:
            return w[: -len(suf)]
    return w

def tokens(text):
    return [stem(t) for t in re.split(r"[^A-Za-z0-9]+", text) if t and t.lower() not in STOP]

f = glob.glob(str(html / "searchindex-*.js")) or glob.glob(str(html / "searchindex.js"))
raw = open(f[0], encoding="utf-8").read()
lit = re.search(r"JSON\.parse\('(.*)'\)\)", raw, re.S).group(1)
idx = json.loads(ast.literal_eval("'" + lit + "'"))
urls = idx["doc_urls"]
docs = idx["index"]["documentStore"]["docs"]
fields = {"title": 2, "breadcrumbs": 1, "body": 1}
N = len(docs)
toks = {i: {fl: tokens(d.get(fl, "")) for fl in fields} for i, d in docs.items()}
df = {}
for i in toks:
    seen = set()
    for fl in fields: seen.update(toks[i][fl])
    for t in seen: df[t] = df.get(t, 0) + 1

def search(q):
    qt = tokens(q)
    scores = {}
    for i in toks:
        total = 0.0
        ok = True
        for t in qt:
            s = 0.0
            for fl, boost in fields.items():
                tf = sum(1 for w in toks[i][fl] if w.startswith(t))
                if tf:
                    idf = math.log(1 + N / max(1, df.get(t, 1)))
                    s += boost * (1 + math.log(tf)) * idf
            if s == 0: ok = False; break
            total += s
        if ok: scores[i] = total
    return sorted(scores, key=lambda k: -scores[k])

queries = json.load(open(ROOT / "verification" / "search-queries.json", encoding="utf-8"))
hits = 0
for item in queries:
    res = [urls[int(i)] for i in search(item["query"])]
    pages = []
    for u in res:
        if u not in pages: pages.append(u)
    rank = next((n + 1 for n, u in enumerate(pages) if any(a in u for a in item["expect"])), None)
    ok = rank is not None and rank <= TOP
    hits += ok
    print(f"{'PASS' if ok else 'FAIL'}  rank={rank}  \"{item['query']}\"")
    if not ok: print("      top:", ", ".join(pages[:3]) or "no results")
print(f"\n{hits}/{len(queries)} queries reach the expected task in the top {TOP} results.")
