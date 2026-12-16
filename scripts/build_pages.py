#!/usr/bin/env python3
"""Build the GitHub Pages site under docs/ from pages/, index.md and README.md.

Why a separate folder: GitHub Pages runs Jekyll in safe mode (whitelisted plugins only),
and Jekyll has no wiki-link support, so the published copy converts [[slug]] links to
relative Markdown links (the jekyll-relative-links plugin then turns those into .html
links). The wiki source keeps [[wikilinks]] for Obsidian.

Publishes Markdown only: raw/, scripts/, skills/ and sources.yaml stay in the repository
and out of the site. Stdlib only.

Usage: python3 scripts/build_pages.py   (then commit docs/ and push)
"""
import os, re, shutil, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "docs")
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from build_index import load_pages, parse_frontmatter, SECTIONS  # noqa: E402

CONFIG = """title: LLM Wiki — Platform Engineering
description: An LLM-maintained knowledge wiki for platform engineering (Karpathy pattern, OKF-shaped).
theme: minima
plugins:
  - jekyll-relative-links
  - jekyll-titles-from-headings
header_pages:
  - about.md
  - SCHEMA.md
  - AGENTS.md
relative_links:
  enabled: true
  collections: false
titles_from_headings:
  enabled: true
  strip_title: false
defaults:
  - scope:
      path: ""
    values:
      layout: page
markdown: kramdown
kramdown:
  input: GFM
  hard_wrap: false
"""



BARE_URL = re.compile(r'(?<![\("<])(https?://[^\s<>)\]]+)')


def autolink(text):
    """Wrap bare URLs in angle brackets so kramdown renders them as links.
    Trailing sentence punctuation is kept outside the link."""
    def repl(m):
        url = m.group(1)
        tail = ""
        while url and url[-1] in ".,;:*":
            tail = url[-1] + tail
            url = url[:-1]
        return "<%s>%s" % (url, tail)
    return BARE_URL.sub(repl, text)


def rel(from_rel, to_rel):
    """Relative path from one docs/ file (posix) to another, e.g. pages/workflows/x.md."""
    a = from_rel.split("/")[:-1]          # directory parts of the source file
    b = to_rel.split("/")                 # full path of the target file
    i = 0
    while i < min(len(a), len(b)) and a[i] == b[i]:
        i += 1
    return ("../" * (len(a) - i)) + "/".join(b[i:])


def main():
    pages = load_pages()
    # slug -> docs-relative path
    target = {}
    for p in pages:
        target[p["slug"]] = p["_path"]

    def convert(text, this_rel):
        def repl(m):
            slug = m.group(1).strip()
            if slug not in target:
                return m.group(0)
            return "[%s](%s)" % (slug, rel(this_rel, target[slug]))
        return autolink(re.sub(r"\[\[([A-Za-z0-9_ -]+)\]\]", repl, text))

    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)

    # wiki pages
    for p in pages:
        src = os.path.join(ROOT, p["_path"])
        raw = open(src, encoding="utf-8").read()
        raw = re.sub(r"(\n# .*?\n)", "\n", raw, count=1)   # title comes from front matter
        dst = os.path.join(OUT, p["_path"])
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        open(dst, "w", encoding="utf-8").write(convert(raw, p["_path"]))

    # catalog as the home page, with a pointer to the about page
    idx = open(os.path.join(ROOT, "index.md"), encoding="utf-8").read()
    idx = idx.replace("> Last built:", "> [About this wiki](about.md) · [Rules and conventions](SCHEMA.md) · Last built:", 1)
    idx = re.sub(r"^# .*?\n", "", idx, count=1)
    fm = '---\ntitle: "LLM Wiki — Platform Engineering"\n---\n\n'
    open(os.path.join(OUT, "index.md"), "w", encoding="utf-8").write(fm + convert(idx, "index.md"))

    # README as the about page
    readme = open(os.path.join(ROOT, "README.md"), encoding="utf-8").read()
    readme = re.sub(r"^# .*?\n", "", readme, count=1)
    about_fm = '---\ntitle: "About this wiki"\npermalink: /about/\n---\n\n'
    open(os.path.join(OUT, "about.md"), "w", encoding="utf-8").write(about_fm + convert(readme, "about.md"))

    # conventions visible on the site
    for fn, title in (("SCHEMA.md", "Wiki schema and conventions"), ("AGENTS.md", "Instructions for agents")):
        txt = open(os.path.join(ROOT, fn), encoding="utf-8").read()
        txt = re.sub(r"^# .*?\n", "", txt, count=1)
        open(os.path.join(OUT, fn), "w", encoding="utf-8").write(
            '---\ntitle: "%s"\n---\n\n' % (title,) + convert(txt, fn))

    open(os.path.join(OUT, "_config.yml"), "w", encoding="utf-8").write(CONFIG)
    n = sum(len(f) for _, _, f in os.walk(OUT))
    print(f"built docs/: {len(pages)} pages + index.md + about.md + _config.yml ({n} files)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
