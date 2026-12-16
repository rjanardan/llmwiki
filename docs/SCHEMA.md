---
title: "Wiki schema and conventions"
---

# Wiki schema and conventions


This file is the contract an agent follows when maintaining this wiki. It is the analogue of `CLAUDE.md` / `AGENTS.md` in Karpathy's pattern, with one addition from Google's Open Knowledge Format (OKF): typed pages and typed edges, so the same files can later be exported as a knowledge bundle without re-reading them.

Domain: **platform engineering** (infrastructure, site reliability, DevOps, cloud management, Kubernetes, observability). The wiki is expected to grow by domain: add a new domain under `pages/` and a new SCHEMA section, do not rewrite this one.

Spec sources this schema borrows from:
- Karpathy's LLM Wiki gist: https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
- Open Knowledge Format v0.3: https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md

## Layers

| Layer | Path | Who writes | Rule |
|---|---|---|---|
| Raw sources | `raw/articles/<source-id>.md` | ingest only | immutable; frontmatter carries `source_id`, `source_url`, `title`, `org`, `ingested`, `sha256` of the body |
| Wiki | `pages/<dir>/<slug>.md` | LLM agent | every page carries frontmatter and links to at least two other pages |
| Schema | `SCHEMA.md` (this file) | human + LLM, co-evolved | changes require a `log.md` entry |
| Registry | `sources.yaml` | agent, on ingest | canonical metadata for every source id; never duplicate a URL under two ids |
| Navigation | `index.md`, `graph.json` | generated | produced by `scripts/build_index.py`; never hand-edited |
| History | `log.md` | agent | append-only, one entry per operation |

## Directory layout

```
pages/workflows/     13  one page per workflow (how work gets done)
pages/capabilities/  11  platform capabilities and disciplines
pages/leadership/    13  director-level operating model, money, risk, people, strategy (12 pages + 1 briefing)
pages/tools/         10  products and open-source projects
pages/companies/     10  organisations building or buying the above
pages/outlook/        1  cross-workflow forecast for the quarter
```

`pages/leadership/` is the management layer for the same domain: it answers the questions a director of platform engineering is accountable for (operating model, budget and unit economics, organisation and skills, vendor and build-versus-buy, roadmap and prioritisation, governance and risk, executive reporting, adoption and ROI, AI strategy, sourcing and managed services, multi-cloud and sovereignty, transformation programme) and adds one neutral `leadership-briefing` page: twenty-two director-level questions with short sourced answers and links. The briefing is industry-level and public-facing by design — no curriculum vitae material, no interview framing, no personal references.

A page lives in exactly one directory; the directory is determined by `type`.

## Frontmatter

```yaml
---
title: "Platform upgrade: versions, nodes and hardware refresh"   # quote if it contains ": "
type: Workflow                 # Workflow | Capability | Leadership | Tool | Company | Outlook
slug: platform-upgrade         # must equal the filename without .md, unique across the wiki
summary: "One sentence, used as the index line and the page's lead quote."
created: 2026-12-16
updated: 2026-12-16
status: stable                 # stable | draft | superseded (add superseded_by in the body)
tags: [workflow, upgrade, kubernetes, lifecycle]   # from the taxonomy below, nothing else
sources: [k8s-docs, cncf-heterogeneous]            # ids from sources.yaml
relations:
  - type: depends-on
    target: /pages/capabilities/kubernetes-platform.md
---
```

Rules:

- Only `type` is mandatory in OKF; here `title`, `type`, `slug`, `summary`, `created`, `updated`, `status`, `tags`, `sources` are all mandatory because navigation and linting depend on them.
- `relations[].target` is bundle-absolute (`/pages/<dir>/<slug>.md`), following OKF's path convention.
- Bodies use `[[slug]]` wikilinks for inline reading; `relations` is the machine-readable edge and must agree with the prose.
- Every number or contested claim carries an inline footnote `[^source-id]`, and the definition line is auto-generated under `## Sources` by the page builder. Do not hand-write the Sources block.
- Do not write credibility or confidence scores per source (OKF §5.1 prohibits stored credibility scores). Confidence belongs in an Outlook page, as the wiki's own labelled judgement.

## Edge vocabulary

Frozen. New edge types must be added here first, with a `log.md` entry.

| Edge | Direction | Meaning |
|---|---|---|
| `uses` | Workflow/Capability → Tool/Capability | depends on this to work |
| `depends-on` | any → Capability/Workflow | a prerequisite |
| `used-by` | Tool → Capability/Workflow | inverse of `uses` |
| `follows` | Workflow → Workflow | comes later in the lifecycle |
| `competes-with` | Tool/Company → Tool/Company | overlapping product |
| `synthesises` | Outlook → any | page is an input to the forecast |

Mirror rule: `uses`/`used-by` and `depends-on`/`used-by` pairs are one relationship; a consumer counting edges should collapse them.

## Tag taxonomy

Frozen list (34). Add here before use; the linter rejects anything else.

`workflow` `capability` `leadership` `tool` `company` `outlook` · `kubernetes` `gitops` `infrastructure-as-code` `observability` `telemetry` `aiops` `ai-sre` `sre` `incident` `finops` `cost` `security` `identity` `secrets` `policy` `networking` `portal` `catalog` `ai` `gpu` `funding` `vendor` `cloud` `open-source` `lifecycle` `upgrade` `reliability` `developer-experience` `platform` · `strategy` `governance` `budget` `org-design` `sourcing` `risk` `transformation` `sovereignty` `roi` `briefing`

## Section contract

Every content page uses the same section order so pages stay diffable and machine-readable.

Workflow, Capability (headings as actually used by the 45 pages):

1. `## What exists today` — present state, named facts with citations
2. `## Where AI changes the workflow` (Capability: `## Where AI changes it`) — concrete mechanisms and failure modes
3. `## Research in progress` — open problems, standards work, papers, working groups
4. `## Companies piloting` — named pilots only; state "not found" when nothing verifiable exists
5. `## Funding and market` — rounds, market sizes, label analyst estimates as estimates
6. `## Expected in the next 3-4 months (to April 2027)` (Tool/Company: `## Next 3-4 months (to April 2027)`) — explicitly labelled inference, not vendor commitments
7. `## Open questions` — what the page cannot answer

Tool: `## What it is` · `## How AI changes it` · `## Research in progress` · `## Companies piloting` · `## Funding and market` · `## Next 3-4 months (to April 2027)` · `## Open questions`.
Company: `## What it is` · `## Where AI sits in the product` · `## Pilots and named customers` · `## Funding and market` · `## Next 3-4 months (to April 2027)` · `## Open questions`.

Leadership pages use the same seven headings as Workflow/Capability, with the leadership lens: what a director owns today (operating model, money, controls, people), where AI changes that, research and frameworks, named pilots, budget and market context, the next 3-4 months, open questions. They cite frameworks (CNCF Platforms White Paper, maturity model, Team Topologies, NIST AI 600-1, DORA, FinOps, Flexera, Gartner) and stay at industry level — no organisation-specific or personal material.

The `leadership-briefing` page is the exception to the section contract: it is a question-and-answer page (grouped by theme, questions numbered, answers short with a source and a link), plus "What a strong answer includes" and "Where these answers come from".

Outlook pages replace 1-6 with: corpus summary, forecast table with confidence, what would change the picture, money, what the outlook refuses to claim, questions to carry forward.

**The forecast window is a rolling date.** When a page is revised in a new quarter, rewrite the heading and re-derive the call; do not leave a stale horizon in place.

## Honesty rules (non-negotiable)

- A fact that no source states is written as "not found" or omitted. Guessing a funding figure, a customer name, a benchmark number or a URL is the worst failure mode in this repo.
- Vendor-reported numbers (accuracy, deployment time, outage cost) are labelled as company-reported in the sentence that uses them.
- "Expected in the next 3-4 months" is inference. Mark it every time.
- Distinguish primary (vendor docs, standards body, peer project) from secondary (press, analyst, vendor blog). The registry records `kind`.
- If a URL returned a paywall or was only read as a snippet, say so in the source registry entry, not in a footnote nobody reads.
- No credential, no customer name, no private incident detail. Public sources only.

## Public boundary (binding, see AGENTS.md)

This repository is public and is published as a website. The maintainer's private notes (Obsidian vault, CVs, work documents, conversations) may inform **which topics are covered and how they are framed**, and never appear in a page, a source, a citation, a commit message or a capture.

- A private note is not a source: never cite, quote or paraphrase it. Every claim resolves to a public URL in `sources.yaml`.
- Never write about the maintainer: no name, employer, city, career history, job search, salary, or an "about" page.
- Never write about a named employer's internal projects, customers, incidents, metrics or documents.
- Never commit local paths, hostnames, credentials, tokens, `.env` contents or tool output that carries them. Web captures are scrubbed of local-path footers before commit.
- Test before saving a sentence: could a stranger with only the cited URLs have written it? If not, it is not ready.
- `scripts/lint.py` scans tracked text for local-path and credential patterns and, when `~/.config/llmwiki/private-terms.txt` exists on the editing machine (never in this repo), for a private term list.

## Page thresholds

- Create a page when a subject appears in two or more sources, or is the subject of one primary source and connects to two existing pages.
- A passing mention gets a link to an existing page, not a new page.
- Split a page over 200 body lines; the linter warns at that line.
- Retire a page (`status: superseded`) rather than silently rewriting when a claim is disproven; note the correction in `log.md`.

## Update policy

1. New source, new fact: update the affected page(s), bump `updated`, append a `log.md` entry listing every file touched.
2. Contradiction: record both claims with dates and sources; set `status: draft` until resolved; flag in the next lint pass.
3. A forecast that did not happen: do not delete the call. Move it to an "Outlook retrospective" section with the observed outcome. That is the wiki's accuracy record.
4. Price, funding, adoption and headcount facts go stale in about 90 days (OKF's `stale_after` idea). The linter warns when `updated` is older than 90 days.

## Operations

| Operation | Command / procedure |
|---|---|
| Ingest | save capture to `raw/articles/<id>.md`, register in `sources.yaml`, edit or add pages, run `scripts/build_index.py`, run `scripts/lint.py`, append `log.md` |
| Query | `python3 scripts/search.py "terms"` or `--tag` / `--type` / `--source`, read the pages, file a valuable answer as a page |
| Lint | `python3 scripts/lint.py`; fix errors, review warnings |
| Rebuild | `python3 scripts/build_index.py` then `python3 scripts/lint.py` (both must be clean before a commit) |
| Export | `graph.json` is the current export; OKF bundle export is a later step (see README) |

## Adding a new domain (AI, LLMs, AGI, knowledge formats, …)

1. Add `pages/<domain>/` with the same five types, or a domain-specific type added to `type` in this file and to `DIR_BY_TYPE` in `scripts/build_index.py`.
2. Add the domain's tags to the taxonomy; do not reuse platform-engineering tags for unrelated concepts.
3. Add a short `## Domain: <name>` section to this SCHEMA stating the spine (workflows) and the sources of record.
4. Keep `sources.yaml` global; prefix ids with the domain when names would collide (`cncf-…`, `neurips-…`).
5. Rebuild and lint. A new domain that leaves the linter clean needs no other wiring.

## Converting to an OKF bundle later

This wiki already carries the OKF-load-bearing fields: `type` on every page, bundle-absolute `relations` targets, a per-page `sources` list resolvable to a registry, frozen conventions, `index.md` / `log.md` reserved names. The conversion steps are in README.md ("Future OKF export"). Known gaps against full OKF v0.3 conformance: sources are ids into a registry rather than inline `sources[]` objects; footnotes are not attached to every claim; `verified` events are absent (no human sign-off recorded yet).
