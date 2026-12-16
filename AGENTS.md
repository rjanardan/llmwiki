# AGENTS.md — instructions for any agent reading or editing this repository

This repository is **public** and is published as a website through GitHub Pages. Everything in it — pages, sources, raw captures, logs, commit messages, git history — is readable by anyone, forever. Read `SCHEMA.md` before changing anything: it holds the page contract, the tag taxonomy, the edge vocabulary, the ingest procedure and the honesty rules. This file adds the boundary rules that apply on top of it.

The `pages/leadership/` layer and the `leadership-briefing` page are industry-level and public-facing by design: they carry frameworks, survey data and sourced answers about the discipline. They must never contain curriculum vitae material, interview framing, a personal career narrative, or a reference to the maintainer's own experience — a question-and-answer page is glossary-grade material, not preparation notes.

If you are here to improve the wiki, follow `SCHEMA.md`. If you are here to answer a question from it, cite page slugs and return to the reader; do not write anything to the repository unless asked.

## Hard boundary: what is never published here

Never add, quote, cite, link or paraphrase any of the following, even if the maintainer supplied it in conversation or it exists on this machine:

1. **Personal identity and life.** The maintainer's name, email, phone, home address, city, family, health, finances, job applications, interviews, salary, career history, or any detail about where they live or work. No page may be written "about the maintainer". Do not add an author page, a personal "about" section, or an acknowledgement naming a person without their public-source reason.
2. **Employment and internal work.** The employer's name, org charts, internal project, product, customer or architecture details, incident stories, internal metrics, internal URLs, internal document names, ticket identifiers, code names, or anything learned from a workplace conversation or document.
3. **Private notes.** Anything from the maintainer's Obsidian vault, personal notes, journals, emails, chats, CVs or drafts. These may be used **only to choose which public topics are worth covering** and to judge relevance. They are never a source, never a quotation, never a footnote, and never a phrase that could be traced back.
4. **Machine and session leakage.** Absolute local paths (`/home/...`, `/Users/...`), home-directory names, <!-- leak-scan:ignore --> hostnames, shell history, credentials, tokens, API keys, `.env` contents, internal cache paths, browser output, screenshots of the desktop, or tool output that contains any of the above. Web-capture footers often carry local paths — strip them before committing a capture.
5. **Third-party private data.** Customer names that are not already public in the source, private messages, unannounced deals, anything under a non-disclosure agreement.

If a fact the wiki needs can only come from one of these sources, write "not found in public sources as of <date>" instead. That sentence is the correct output, not a gap to fill.

## What may be used privately

Private context is legitimate for **choosing direction**: which workflows matter, which tools are worth a page, what a reader in this field will actually search for. The output of that choice must stand on public evidence alone: a resolvable URL, a press release, a standards document, a survey, a published case study. Apply this test before saving a page — *could a stranger with only the citations have written this?* If not, the sentence is not ready.

## Before every commit

```bash
python3 scripts/build_index.py     # regenerates index.md and graph.json
python3 scripts/lint.py            # 0 errors required; includes the leak scan below
git diff --cached | grep -nE '/home/|/Users/|\.hermes|@gmail\.com|BEGIN [A-Z ]*PRIVATE KEY' || echo "leak scan clean"
```

The linter fails on local-path and credential patterns in tracked markdown. It also reads an optional **private term list** at `~/.config/llmwiki/private-terms.txt` (one term per line, not in this repository) and reports any page, doc or capture containing a term, so a name or employer never lands by accident. If that file is absent, the scan is skipped — keep it present on any machine where the wiki is edited.

## Change procedure

- One logical change per commit; the message names the source or the correction, and never a private detail.
- New source: register it in `sources.yaml`, capture it to `raw/articles/<id>.md` if you read it in full, then edit pages, then rebuild, lint and append `log.md`.
- New tag: add it to `SCHEMA.md` first. The linter rejects tags outside the taxonomy.
- Never invent a URL, a funding figure, a customer name or a benchmark number. Label vendor-reported figures as company-reported and every forward-looking claim as inference, with the window dated.
- Do not hand-edit `index.md` or `graph.json`; they are generated.
- A page that has gone stale is revised in place with `updated` bumped; a corrected forecast is kept with its outcome ("Outlook retrospective"), never deleted.

## The published site

The website (https://rjanardan.github.io/llmwiki/) is generated from `docs/`, which is built by `scripts/build_pages.py` from `pages/`, `index.md`, `README.md`, `SCHEMA.md` and `AGENTS.md` (wikilinks converted to relative links; `raw/`, `scripts/`, `skills/`, `sources.yaml` excluded). After editing any page, run `python3 scripts/build_pages.py` and commit `docs/` with the change; do not edit `docs/` by hand.

## If you are publishing a site (GitHub Pages)

Pages serves the repository as-is. Before enabling it: confirm `README.md`, `SCHEMA.md`, `log.md`, `raw/articles/` and the git history contain nothing from the list above; check commit authors' email addresses; remember that deleting a file later does not remove it from history or from caches. When in doubt, do not publish the folder to a static site generator — link to the GitHub view instead.
