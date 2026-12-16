#!/usr/bin/env python3
"""Naive keyword search over wiki pages. Stdlib only.

Usage:
  python3 scripts/search.py "incident triage"          # rank pages by term frequency
  python3 scripts/search.py --tag workflow             # pages carrying a tag
  python3 scripts/search.py --type Tool                # pages of a type
  python3 scripts/search.py --source traversal-series-b  # pages citing a source
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from build_index import load_pages  # noqa: E402


def main(argv):
    pages = load_pages()
    if not argv:
        print(__doc__); return 1
    if argv[0].startswith("--"):
        flag, val = argv[0], argv[1]
        key = {"--tag": "tags", "--type": "type", "--source": "sources"}.get(flag)
        if not key:
            print(__doc__); return 1
        hits = [p for p in pages if val in (p.get(key) or [])]
        for p in sorted(hits, key=lambda x: x["slug"]):
            print(f"{p['slug']:40s} {p['type']:12s} {p.get('summary','')[:80]}")
        print(f"\n{len(hits)} pages")
        return 0
    terms = [t.lower() for t in " ".join(argv).split()]
    scored = []
    for p in pages:
        text = (p.get("title", "") + " " + p.get("summary", "") + " " + p.get("_body", "")).lower()
        score = sum(text.count(t) for t in terms)
        if all(t in text for t in terms):
            scored.append((score, p))
    for score, p in sorted(scored, key=lambda x: (-x[0], x[1]["slug"])):
        body = p["_body"]
        first = None
        for para in body.split("\n"):
            if any(t in para.lower() for t in terms) and not para.startswith("[^"):
                first = para.strip()[:160]; break
        print(f"{score:4d}  {p['slug']:40s} {first or p.get('summary','')}")
    print(f"\n{len(scored)} pages match all terms")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
