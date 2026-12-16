#!/usr/bin/env python3
"""Lint the wiki. Stdlib only. Exit 1 on errors, 0 with warnings otherwise.

Checks:
  E1 frontmatter present and parseable, required keys, type matches directory
  E2 slug matches filename and is unique
  E3 every source id resolves in sources.yaml
  E4 every [^id] in the body has a definition line in ## Sources and a sources: entry
  E5 every declared source is cited in the body (warning if not)
  E6 every [[wikilink]] resolves to a page slug
  E7 every relations target resolves to a file
  E8 page listed in index.md
  E9 page has at least 2 outgoing links (wikilink or relation)
  W1 page > 200 lines; W2 zero wikilinks; W3 stale updated date (>90 days); W4 raw sha mismatch
"""
import os, re, sys, hashlib, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from build_index import parse_frontmatter, load_pages, SECTIONS  # noqa: E402

TODAY = datetime.date(2026, 12, 16)
REQUIRED = ["title", "type", "slug", "summary", "created", "updated", "status", "tags", "sources"]
TAGS = set("""workflow capability tool company outlook kubernetes gitops infrastructure-as-code observability telemetry
aiops ai-sre sre incident finops cost security identity secrets policy networking portal catalog ai gpu funding vendor
cloud open-source lifecycle upgrade reliability developer-experience platform""".split())


def load_source_ids():
    ids, cur = set(), None
    for line in open(os.path.join(ROOT, "sources.yaml"), encoding="utf-8"):
        m = re.match(r"^  ([a-z0-9-]+):\s*$", line)
        if m:
            ids.add(m.group(1))
    return ids


def main():
    errors, warnings = [], []
    ok_sources = load_source_ids()
    pages = load_pages()
    slugs = {}
    dir_by_type = {t: d for t, d, _ in SECTIONS}
    index_text = open(os.path.join(ROOT, "index.md"), encoding="utf-8").read() if os.path.exists(os.path.join(ROOT, "index.md")) else ""

    for p in pages:
        name = p.get("_path")
        if not p.get("title"):
            errors.append(f"E1 {name}: no frontmatter or unparseable frontmatter")
            continue
        for k in REQUIRED:
            if not p.get(k):
                errors.append(f"E1 {name}: missing required key {k}")
        for tg in (p.get("tags") or []):
            if tg not in TAGS:
                errors.append(f"E10 {name}: tag '{tg}' not in SCHEMA taxonomy")
        d = name.split("/")[1]
        if dir_by_type.get(p.get("type")) != d:
            errors.append(f"E1 {name}: type {p.get('type')} does not match directory {d}")
        fn_slug = os.path.basename(name)[:-3]
        if p.get("slug") != fn_slug:
            errors.append(f"E2 {name}: slug {p.get('slug')} != filename {fn_slug}")
        if fn_slug in slugs:
            errors.append(f"E2 {name}: duplicate slug {fn_slug} (also {slugs[fn_slug]})")
        slugs[fn_slug] = name

    for p in pages:
        name = p.get("_path"); body = p.get("_body", "")
        if not p.get("title"):
            continue
        cited = set(re.findall(r"\[\^([a-z0-9-]+)\]", body))
        defined = set(re.findall(r"^\[\^([a-z0-9-]+)\]:", body, flags=re.M))
        declared = set(p.get("sources") or [])
        for s in declared | cited:
            if s not in ok_sources:
                errors.append(f"E3 {name}: unknown source id {s}")
        for s in cited - defined:
            errors.append(f"E4 {name}: cited [^{s}] has no definition line")
        for s in defined - cited:
            warnings.append(f"E4 {name}: definition [^{s}] is never cited")
        for s in declared - cited:
            warnings.append(f"E5 {name}: declared source {s} is not cited in body")
        for s in cited - declared:
            warnings.append(f"E5 {name}: cited source {s} missing from sources:")
        for wl in re.findall(r"\[\[([A-Za-z0-9_ -]+)\]\]", body):
            if wl not in slugs:
                errors.append(f"E6 {name}: wikilink [[{wl}]] does not resolve")
        for r in p.get("relations") or []:
            tgt = (r.get("target") or "").lstrip("/")
            if tgt.endswith(".md"):
                tgt = tgt[:-3]
            if not os.path.exists(os.path.join(ROOT, tgt + ".md")):
                errors.append(f"E7 {name}: relation target {r.get('target')} does not exist")
        if f"[[{p['slug']}]]" not in index_text:
            errors.append(f"E8 {name}: not listed in index.md (run scripts/build_index.py)")
        out = len(re.findall(r"\[\[[A-Za-z0-9_ -]+\]\]", body)) + len(p.get("relations") or [])
        if out < 2:
            errors.append(f"E9 {name}: fewer than 2 outgoing links ({out})")
        if len(body.split("\n")) > 200:
            warnings.append(f"W1 {name}: {len(body.split(chr(10)))} lines (>200), consider splitting")
        if not re.search(r"\[\[", body):
            warnings.append(f"W2 {name}: no inline wikilinks")
        try:
            upd = datetime.date.fromisoformat(p.get("updated", ""))
            if (TODAY - upd).days > 90:
                warnings.append(f"W3 {name}: updated {upd} is more than 90 days old")
        except ValueError:
            errors.append(f"E1 {name}: updated date is not ISO")

    # raw/ sha256 drift
    for fn in sorted(os.listdir(os.path.join(ROOT, "raw", "articles"))):
        if not fn.endswith(".md"):
            continue
        text = open(os.path.join(ROOT, "raw", "articles", fn), encoding="utf-8").read()
        m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, flags=re.S)
        if not m:
            warnings.append(f"W4 raw/articles/{fn}: no frontmatter")
            continue
        sha = re.search(r"sha256: ([0-9a-f]{64})", m.group(1))
        if sha and hashlib.sha256(m.group(2).strip().encode()).hexdigest() != sha.group(1):
            warnings.append(f"W4 raw/articles/{fn}: sha256 mismatch (raw source was edited)")

    print(f"pages: {len(pages)}  sources: {len(ok_sources)}  errors: {len(errors)}  warnings: {len(warnings)}")
    for e in errors: print("ERROR  ", e)
    for w in warnings: print("warn   ", w)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
