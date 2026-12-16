# llmwiki — an LLM-maintained knowledge wiki for platform engineering

**Read the wiki as a website: https://rjanardan.github.io/llmwiki/** — GitHub Pages; the site is unpublished while this repository is private and returns when it is made public again.

A Karpathy-style **LLM Wiki**: a git repository of interlinked markdown pages that an LLM agent builds and maintains, sitting between you and the raw sources. Read it in Obsidian, GitHub, or any editor. Cross-references are already there; contradictions are flagged; the synthesis reflects every source ingested.

The pattern comes from Andrej Karpathy's [LLM Wiki gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f). The format borrows the load-bearing conventions of Google's [Open Knowledge Format v0.3](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md) so the same files can later be exported as a knowledge bundle without rewriting them.

**First edition: platform engineering** — two layers over one domain. The technical layer covers infrastructure, site reliability, DevOps, cloud management, Kubernetes and observability through 13 workflows. The leadership layer covers what a director of platform engineering is accountable for: operating model, budget and unit economics, organisation and skills, vendor strategy, roadmap, governance and risk, executive reporting, adoption and ROI, AI strategy, sourcing, multi-cloud, transformation — plus a neutral question-and-answer briefing for director-level discussions. Later domains (AI, LLMs, AGI, knowledge formats) are added as new `pages/<domain>/` trees, not as edits to this one.

## Public repository: what is never in it

This repository is public and is published as a website through GitHub Pages. Everything committed here — pages, sources, raw captures, logs, commit messages, git history — is readable by anyone. The boundary rules are binding for every agent and human that edits it; they live in [`AGENTS.md`](AGENTS.md) and [`SCHEMA.md`](SCHEMA.md) ("Public boundary").

Never published here:

1. **Personal life** — the maintainer's name, contact details, city, family, health, finances, job search, interviews, salary or career history. No page is written about the maintainer.
2. **Employment** — the employer's name, internal projects, products, customers, incidents, metrics, URLs, documents or code names.
3. **Private notes** — anything from the Obsidian vault, journals, emails, chats, CVs or drafts. Private material is used **only to choose which public topics are worth covering**; it is never a source, never quoted, never paraphrased into a citable claim.
4. **Machine leakage** — local paths, hostnames, credentials, tokens, environment files, cache paths, screenshots of the desktop.
5. **Third-party private data** — customer names not public in the source, private messages, anything under a non-disclosure agreement.

The test applied to every sentence: *could a stranger with only the cited URLs have written it?* If not, the sentence stays out. When a fact can only come from private context, the page says "not found in public sources as of <date>" — that is the correct output.

`scripts/lint.py` fails the build on local-path or credential patterns in tracked markdown, and reads an optional private term list at `~/.config/llmwiki/private-terms.txt` (kept outside the repository) so a name, employer or project term cannot land by accident. The list never enters git; only that it exists is documented here.

## What is in the first edition

| | Count | Where |
|---|---|---|
| Workflows | 13 | `pages/workflows/` — provision a new service, application lifecycle, cluster provisioning, platform upgrade, change management, incident response, observability onboarding, capacity planning, cost management, secrets and identity, backup and recovery, AI workload onboarding, deprecation and decommission |
| Capabilities | 11 | `pages/capabilities/` — platform engineering, internal developer platform, golden path, Kubernetes platform, GitOps, infrastructure as code, observability, SRE, service mesh, FinOps, AIOps |
| Leadership | 13 | `pages/leadership/` — operating model, budgeting and unit economics, org design and skills, vendor and build-versus-buy, roadmap and prioritisation, governance and risk, executive reporting, adoption and ROI, AI strategy, sourcing and managed services, multi-cloud and sovereignty, transformation programme, plus `leadership-briefing` (22 director-level questions with sourced answers) |
| Tools | 10 | `pages/tools/` — Kubernetes, Terraform, Argo CD, Backstage, Prometheus and Grafana, OpenTelemetry, Crossplane, Kyverno, Vault, Datadog |
| Companies | 10 | `pages/companies/` — Google Cloud, AWS, Azure, Red Hat, HashiCorp, Dynatrace, PagerDuty, Resolve AI, Traversal, Port |
| Outlook | 1 | `pages/outlook/outlook-next-3-4-months.md` — the quarter's cross-workflow forecast, with confidence and falsifiers |
| Sources | 47 | `sources.yaml` registry; 22 captured in `raw/articles/` with SHA-256 |

Every content page has the same shape: **what exists today**, then how AI changes it, research in progress, companies piloting, funding and market, what to expect in the next 3–4 months (to April 2027), and open questions. The `leadership-briefing` page is the exception: a numbered question-and-answer set grouped by theme, each answer short with evidence and a link.

## Repository layout

```
SCHEMA.md            the agent contract: conventions, frontmatter, tags, sections, honesty rules
AGENTS.md            instructions every agent reads first: the public boundary, commit checklist
README.md            this file
sources.yaml         canonical source registry (id, title, org, url, kind, published, retrieved)
index.md             generated catalog of every page with a one-line summary
graph.json           generated nodes + edges (relations and wikilinks), for tooling
log.md               append-only history of ingests, edits, lint passes
raw/articles/        immutable captures of key sources, with sha256
pages/               the wiki: workflows, capabilities, tools, companies, outlook
scripts/             build_index.py, lint.py, search.py (stdlib only, no dependencies)
skills/              the reusable skill for generating this kind of wiki in a new domain
```

## Using it

```bash
# browse
python3 scripts/search.py "incident triage island"   # keyword search, ranked
python3 scripts/search.py --tag ai-sre               # filter by tag
python3 scripts/search.py --type Workflow            # filter by page type
python3 scripts/search.py --source traversal-series-b # pages citing a source

# maintain (run both before every commit)
python3 scripts/build_index.py    # rewrites index.md and graph.json
python3 scripts/lint.py           # must print "errors: 0"
```

In Obsidian: open the folder as a vault. `[[wikilinks]]` resolve, graph view shows hubs (try `outlook-next-3-4-months`), and the frontmatter supports Dataview queries.

No dependencies: scripts use the Python 3 standard library only.

### What the linter enforces

Frontmatter presence and required keys; `type` matches directory; slug equals filename and is unique; tags are in the SCHEMA taxonomy; every source id resolves in `sources.yaml`; every `[^id]` has a definition line and is in `sources:`; every `[[wikilink]]` resolves; every `relations` target exists; the page is in `index.md`; at least two outgoing links; plus warnings for pages over 200 lines, missing inline links, a `updated` date older than 90 days, and raw-source SHA-256 drift.

### Ingesting a new source

1. Read the source. Capture it to `raw/articles/<source-id>.md`; add an entry to `sources.yaml`.
2. Check `index.md` and `search.py` for existing pages before creating one — the wiki grows by updating pages, not by piling up duplicates.
3. Edit the affected pages. Every number gets `[^source-id]`. Follow the section contract and the honesty rules in `SCHEMA.md`.
4. `python3 scripts/build_index.py && python3 scripts/lint.py`.
5. Append a `log.md` entry listing every file touched.
6. One commit per ingest, message naming the source.

The page-building workflow that produced the first edition is captured in `skills/llm-wiki-generator/SKILL.md`.

## Honesty rules

The wiki distinguishes, in the text, between a reported fact and an inference. Numbers carry footnotes; vendor-reported figures are labelled company-reported; "expected in the next 3–4 months" is labelled inference; a named pilot is written only when a source names it, otherwise the page says "not found in public sources as of December 2026". Guessing a funding figure or a customer name is treated as the worst failure mode in the repository.

Known limits of this edition: forward-looking claims rest on a small source set (15 captured sources, 40 registered); adoption evidence in the agent space is vendor-reported; no independent benchmark of AI SRE products exists in the sources read.

## Decisions taken by default (easy to reverse)

The build was commissioned without answers to five scoping questions, so these defaults were applied. Each is a one-commit change if you want it different:

| Decision | Default | How to reverse |
|---|---|---|
| Repository visibility | public | `gh repo edit <owner>/llmwiki --visibility private` |
| First release scope | 13 workflows, 45 pages | add or remove files in `pages/`; rebuild index |
| Citation strictness | per-page `sources[]`; inline footnotes on numbers and contested claims | add footnotes page by page, or run a stricter pass |
| OKF shape | three-layer wiki + OKF frontmatter and typed relations, not full v0.3 conformance | see "Future OKF export" |
| Repo tooling | index builder, linter, search script included | delete `scripts/`; `index.md` still works |

## Publishing as a website (GitHub Pages)

Live at **https://rjanardan.github.io/llmwiki/** (Pages source: branch `main`, folder `/docs`). GitHub Pages runs Jekyll, which turns any `.md` with YAML front matter into `.html`; wikilinks are not supported by Jekyll, so the site is built from a converted copy.

```bash
python3 scripts/build_pages.py    # writes docs/ from pages/, index.md, README.md, SCHEMA.md, AGENTS.md
```

- `docs/` holds the published Markdown with `[[slug]]` converted to relative links (Jekyll's `jekyll-relative-links` turns them into `.html`), plus `_config.yml` (minima theme, nav = About / Schema / Agents). Never edit `docs/` by hand; rebuild it after changing any page, then commit and push.
- The wiki source keeps `[[wikilinks]]` for Obsidian; `docs/` is the web rendering of the same content.
- `raw/`, `scripts/`, `skills/` and `sources.yaml` are not copied into `docs/`, so they are not served by the site — they remain in the public repository, so the boundary rules and the copyright note below still apply to them.
- Before a release: `python3 scripts/lint.py` clean, no personal detail in new text, and the private term list up to date on the editing machine.

Copyright note on `raw/`: those captures are third-party text (vendor pages, news articles, survey announcements) kept for provenance for readers of the repository. The site does not serve them; the repository still contains them.

## Future OKF export

This wiki already has OKF's load-bearing properties: a `type` on every page, bundle-absolute `relations` targets, typed edges, per-page sources traceable to a canonical registry, frozen conventions in `SCHEMA.md`, reserved `index.md` / `log.md` names, and a generated graph.

To convert to a conformant bundle later:

1. Copy `pages/*` to the bundle root; promote `summary` into the H1 lead and keep `type` as-is.
2. Inline each page's `sources:` ids into OKF `sources[]` objects using `sources.yaml`; convert existing `[^id]` footnotes into definition lines at the footer; add definitions where a claim lacks one.
3. Keep `relations[]` as-is (targets already bundle-absolute).
4. Add `verified` events only when a human signs off a batch (OKF §5.3); never self-certify.
5. Regenerate `index.md` / `log.md` in OKF's reserved form and record the bundle's `okf_version: "0.3"` in the root index frontmatter.

Known gaps: source objects are indirections rather than inline; not every claim has a footnote; no verification events; `stale_after` is expressed as a lint window rather than a per-page field.

## License

MIT for the text and scripts in this repository. Quoted source material remains under its original terms; every quotation is attributed in `sources.yaml`.
