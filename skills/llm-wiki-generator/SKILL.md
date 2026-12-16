---
name: llm-wiki-generator
description: "Build a domain LLM wiki repo (Karpathy + OKF habits)."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [wiki, knowledge-base, okf, karpathy, generation]
    category: research
    related_skills: [llm-wiki, okf-knowledge-bundles, grounded-citations]
---

# LLM wiki generator

How to build a new domain edition of the `llmwiki` pattern: Karpathy's three-layer
LLM wiki with OKF v0.3-style typed pages, typed edges and a canonical source registry,
so the repo can be exported as a Google OKF knowledge bundle later without rewriting.

Reference implementation: `~/github/llmwiki` (public repo; see its README) (platform engineering edition,
13 workflows / 45 pages / 40 sources). Reuse `scripts/build_index.py`,
`scripts/lint.py`, `scripts/search.py` and `SCHEMA.md` from there verbatim; adapt the
tag taxonomy and the domain spine.

For plain Karpathy ingest/query/lint mechanics see the `llm-wiki` skill. This skill is
about generating a whole new domain repo in one sitting.

## When to use

- User asks for a new domain edition (AI, LLMs, AGI, knowledge formats…) under
  `~/github/llmwiki/pages/<domain>/`, or a brand-new repo.
- User wants a wiki where every page carries both "what exists today" and a forward
  view (AI transformation, research, pilots, funding, 3-4 month outlook).

## Ask first, default second

Five scope decisions change the build and cost little to ask: repo visibility, whether it
will be served as a website (GitHub Pages), first release page count, citation strictness
(per-page sources vs footnote per claim), how OKF-conformant day one, repo tooling yes/no.
Ask in ONE clarify call with recommended options. If it times out or is skipped, proceed on
the defaults and record them in a README table ("Decisions taken by default") so each is
reversible in one commit.

## Public boundary (assume the repo is public from commit one)

A wiki that might be published is a published wiki: git history, `raw/`, `log.md` and
commit messages are as readable as `pages/`. Write these rules into the repo itself so any
agent that later enhances it inherits them: a `## Public boundary` section in `SCHEMA.md`,
a root `AGENTS.md` (agents read that file first), a README section, and a linter check.

What is never published:

1. **The maintainer's life** — name, email, city, family, health, finances, job search,
   interviews, salary, career history. Never write a page about the maintainer, no author
   page, no acknowledgement naming them.
2. **Employment** — employer name, org chart, internal projects, products, customers,
   incidents, metrics, internal URLs, document names, code names.
3. **Private notes** — Obsidian vault, journals, emails, chats, CVs, drafts. These may
   choose *which public topics* to cover and how to frame them; they are never a source,
   never quoted, never footnoted, never paraphrased into a citable claim.
4. **Machine leakage** — local absolute paths, hostnames, credentials, tokens, `.env`
   contents. Web-capture footers from extractors routinely carry local cache paths: strip
   everything from the truncation marker onward and recompute the raw file's sha256.
5. **Third-party private data** — customer names not public in the source, private
   messages, anything under an NDA.

Test to apply to every sentence: could a stranger with only the cited URLs have written
it? If not, it is not ready. When a fact exists only in private context, the correct
output is "not found in public sources as of <date>".

Mechanical enforcement, all three tiers:

- **Lint (E11)** — regex scan of every tracked text file for `/home/<user>`, `/Users/<user>`,
  `.hermes/`, `file:///`, personal email domains, private-key headers, GitHub and AWS token  <!-- leak-scan:ignore -->
  prefixes. Inline waiver `leak-scan:ignore` for lines that document the patterns; the
  linter's own pattern table carries the waiver.
- **Lint (E12)** — an optional denylist at `~/.config/llmwiki/private-terms.txt` (one term
  per line, case-insensitive, word-boundary) kept **outside** the repo and never committed.
  Create it on the editing machine with the user's name, city, employers and private
  project names; the linter reports any hit as an error. Prove it works: copy the repo to
  scratch, add a scratch line containing a listed term, run lint with `HOME=<fake home>`
  and confirm E12 fires.
- **Delivery** — also genericize identifiers in the repo itself: vendored skill paths
  (`~/github/llmwiki`, not `/home/<user>/...`), `<owner>/<repo>` instead of the real
  handle, and check `git log --format='%an <%ae>'` before pushing (the author email is
  public; flag it to the user, since rewriting history to change it is their call).

If the wiki will be served as a site: GitHub Pages serves the repository as-is. Flag the
`raw/` captures — they are third-party article text, and republishing them is a
redistribution the user may not want; the safe public configuration is `sources.yaml`
metadata only. Raise it before Pages is enabled, because removing files later does not
undo a redistribution or clear caches.

## Repository anatomy

```
SCHEMA.md          agent contract: conventions, frontmatter, tag taxonomy, section order, honesty rules
sources.yaml       canonical registry: id, title, org, url, kind, published, retrieved
index.md          GENERATED catalog (never hand-edit)
graph.json        GENERATED nodes + edges (relations + wikilinks)
log.md            append-only; one entry per operation
raw/articles/     immutable source captures with source_id + sha256 of the body
pages/<domain>/{workflows,capabilities,tools,companies,outlook}/
scripts/          build_index.py, lint.py, search.py - stdlib only
skills/           this skill, vendored into the repo
```

## Spine first, then a second layer for a leadership audience

A domain wiki organised by concepts reads as a glossary; organised by workflow it reads
as an operating manual. Build the spine from the work people do (for platform
engineering: provision a service, lifecycle, cluster provisioning, upgrade, change
management, incident, observability onboarding, capacity, cost, secrets, backup, AI
workload onboarding, decommission), then hang capabilities, tools and companies off it
with typed edges. Every workflow page's forward section is where the research happens.

When the user's purpose is preparation for a **director / leadership role** in the domain,
add a second layer rather than rewriting the technical one:

- New type `Leadership`, directory `pages/leadership/`, same seven-heading contract with
a leadership lens (what the director owns today / where AI changes that / research and
frameworks / named pilots / budget and market context / next 3-4 months / open
questions). Twelve pages that work for platform engineering: operating model, budgeting
and unit economics, org design and skills, vendor and build-versus-buy, roadmap and
prioritisation, governance and risk, executive reporting, adoption and ROI, AI strategy,
sourcing and managed services, multi-cloud and sovereignty, transformation programme.
- One `leadership-briefing` page: a numbered question-and-answer set (about 20-25
questions grouped by theme), each answer 2-4 sentences with a figure, a source and a
link to the deeper page; close with "what a strong answer includes" and "where these
answers come from". It is the one page that breaks the section contract, so say so in
SCHEMA.
- Leadership pages lean on framework and survey sources, not vendor blogs: CNCF
Platforms White Paper and maturity model, Team Topologies, DORA, State of FinOps,
Flexera cloud data, Gartner spending forecasts, NIST AI 600-1 for AI governance. Funding
and vendor-capital facts still come from announcements.
- These pages are where the public-boundary risk is highest: a leadership wiki invites
CV material, interview framing and anecdotes. Keep the layer industry-level (see the
public boundary below) — the briefing is glossary-grade knowledge, never preparation
notes about a person.
- Reuse the same tag discipline: add `leadership`, `strategy`, `governance`, `budget`,
`org-design`, `sourcing`, `risk`, `transformation`, `sovereignty`, `roi`, `briefing` to
the taxonomy and to the linter's TAGS set, and add `Leadership` to SECTIONS in
`build_index.py` and to `DIR_BY_TYPE` in the page builder. Relation targets need the
`leadership/` directory prefix — forgetting it is the first lint failure of this layer.

## Page contract (frozen section order)

- Workflow/Capability: What exists today / Where AI changes the workflow / Research in
  progress / Companies piloting / Funding and market / Expected in the next 3-4 months
  (dated window) / Open questions.
- Tool: What it is / How AI changes it / Research / Companies piloting / Funding /
  Next 3-4 months / Open questions.
- Company: What it is / Where AI sits in the product / Pilots and named customers /
  Funding and market / Next 3-4 months / Open questions.
- Outlook (one per domain): corpus summary, forecast table with confidence + basis,
  what would falsify it, money, what the outlook refuses to claim.

Frontmatter: title, type, slug (= filename), summary, created, updated, status, tags
(frozen taxonomy), sources (ids), relations (bundle-absolute `/pages/<dir>/<slug>.md`).

## Build it with a page builder, not by hand

45 pages of consistent frontmatter, footnote definitions and a Sources block cannot be
kept consistent by hand. Write a 60-line `emit(page_dict)` helper in the scratch dir
(the reference build's `wk.py`) that:

1. folds every `[^id]` found in the body into the page's `sources:` list (order preserved);
2. raises if any id is missing from `sources.yaml` - catches invented source ids early;
3. emits frontmatter, H1, lead quote from `summary`, body, generated `## Sources`
   definition lines (org, title, url, published, retrieved, kind) and `## Related pages`.

Write content in batches of 4-6 pages per script file so a failure loses little, then
re-run all batch files after any builder change (the output is deterministic).

## Research discipline for the forward sections

- Fetch real anchors: standards bodies, CNCF/vendor announcements, funding announcements,
  survey reports. Save captures to `raw/articles/<id>.md` with sha256.
- "Companies piloting" names only what a source names. Otherwise write "not found in
  public sources as of <date>". This sentence is expected, not a failure.
- Funding figures only from an announcement or a named report; label analyst market
  sizes as vendor-adjacent estimates; label company-reported accuracy/uptime numbers
  as company-reported.
- The 3-4 month section is marked "*Inference from the sources above, not vendor
  commitments.*" on every page, and the window is dated in the heading.
- One sentence per number with `[^id]`; every page should carry 4-8 footnotes.
- Product documentation pages (Kubernetes docs, Terraform docs, vendor product pages)
  are registered in `sources.yaml` (`kind: primary`) but need not be captured to raw/.

## Lint gate

Run, in order, and do not commit before both are clean:

```bash
python3 scripts/build_index.py   # rewrites index.md + graph.json
python3 scripts/lint.py          # must print errors: 0
```

Checks: frontmatter keys, type/directory match, slug=filename and unique, tags in
SCHEMA taxonomy, source ids resolve, `[^id]` has definition + sources entry, declared
sources cited, wikilinks resolve, relation targets exist, page in index.md, >=2 outgoing
links; warnings for >200 lines, no inline wikilinks, updated >90 days old, raw sha256
drift.

## Pitfalls (each hit once in the reference build)

- **No PyYAML in the sandbox or system python.** `scripts/*.py` and the builder must be
  stdlib only; parse `sources.yaml` and frontmatter with a 15-line indentation parser.
- **The builder writes `sources:` from the declared list; if footnotes are added later
  the frontmatter goes stale.** Emit the union of declared + cited ids, in the builder,
  before writing frontmatter - otherwise the linter reports E5 on half the corpus.
- **Slug collision between a tool and its vendor.** A `tools/datadog.md` page and a
  `companies/datadog.md` page would share a wikilink target. Pick one: the reference
  build keeps Datadog as a tool and does not have a Datadog company page. Check new
  slugs against the whole slug set first.
- **Wikilink text must be the slug, not the H1.** `[[service-reliability-engineering]]`
  resolved to nothing while the page was `site-reliability-engineering`. Lint catches it.
- **Tag sprawl is instant.** 45 pages produced 82 tags. Freeze ~30-35 canonical tags in
  SCHEMA first, map stray tags onto them when writing, and make lint reject unknown
  tags (E10).
- **Section headings drift between page types.** Decide the exact H2 strings per type
  before writing and put them in SCHEMA; add the "as actually used" note after the batch.
- **Typed relations and prose must agree.** When a body says "uses Terraform" the
  relation should exist too; the Related pages block is generated from `relations`, so a
  missing edge is visible to the reader.
- **A forward claim is unaware of its own staleness.** Stamp every forward section and
  the outlook page with the date it was written and the window it covers.
- **Quote titles containing `: `** in frontmatter (builder does this via `_q`).
- **Keep `sed` out of the loop.** Rewriting tags/frontmatter with a regex script is fine;
  use the patch tool for single-line fixes.

## GitHub delivery

- `gh auth status` first; repo is created under the owner's own account with
  HTTPS remotes (`gh repo create <owner>/<name> --public --source . --remote origin --push`).
- Commit in one or two logical commits (skeleton+pages, then tooling/docs) or one honest
  commit; never fabricate a clean split after the fact.
- Default branch `main`; the CI workflow runs the index rebuild (must be no-diff) and lint.
- Verify after push: `gh repo view --json url,visibility,defaultBranchRef` and
  `gh run list -R <owner>/<name> -L 1`.

## Verification before reporting

```bash
python3 scripts/build_index.py && python3 scripts/lint.py
python3 scripts/search.py --type Workflow   # spot-check one search
find pages -name '*.md' | wc -l             # must equal the count quoted in the reply
```
