# Wiki log

> Append-only record of wiki actions. Format: `## [YYYY-MM-DD] action | subject`
> Actions: create, ingest, update, query, lint, outlook. Newest at the bottom.

## [2026-12-16] create | Wiki initialised for platform engineering
- Domain: platform engineering (infrastructure, SRE, DevOps, cloud management, Kubernetes, observability)
- Structure: `SCHEMA.md`, `sources.yaml`, `raw/articles/`, `pages/{workflows,capabilities,tools,companies,outlook}/`, `scripts/`
- Borrowed from Karpathy's LLM Wiki (three layers, index, log) and OKF v0.3 (typed pages, typed relations, source registry, reserved index/log names)
- Decisions defaulted without user confirmation: public repo, 13 workflows / 45 pages, per-page sources with inline footnotes on numbers, OKF-flavoured frontmatter (not full conformance), repo tooling included. Recorded in README so each can be reversed.

## [2026-12-16] ingest | First source batch (15 captures, 40 registered)
- Sources registered in `sources.yaml`: CNCF Annual Cloud Native Survey 2025-26; platformengineering.org maturity 2026; CNCF platform maturity model; FinOps State of FinOps 2026; Datadog Bits AI SRE GA; AWS DevOps Agent GA; Azure SRE Agent docs; Gemini Cloud Assist; Resolve AI SRE-1 (SiliconANGLE); Traversal Series B; Mezmo AI SRE market map; Kubesense AI SRE comparison; OpenTelemetry GenAI observability; Kubernetes WG Device Management; CNCF CPU+GPU platform post; CNCF Kubernetes-for-AI post; CNCF Meta Argo CD + Kargo; Backstage MCP Actions docs; product docs for Kubernetes, Terraform, Argo CD, Kargo, Backstage, OpenTelemetry, Prometheus, Kyverno, Vault, Crossplane, Velero, Istio, Linkerd, FinOps Framework, SRE book, Port, Red Hat OpenShift, Dynatrace, PagerDuty.
- Captured to `raw/articles/` with SHA-256: the 15 news/research/vendor-blog sources actually read in full text. Product documentation pages are registered but not captured (stable reference pages, not claim sources).

## [2026-12-16] update | First edition written
- 13 workflow pages, 11 capability pages, 10 tool pages, 10 company pages, 1 outlook page (45 total)
- Edge vocabulary frozen in `SCHEMA.md`: uses, depends-on, used-by, follows, competes-with, synthesises
- Tag taxonomy reduced to 34 canonical tags; page tags remapped to it

## [2026-12-16] lint | Clean
- `scripts/build_index.py`: 45 nodes, 322 edges
- `scripts/lint.py`: 45 pages, 40 sources, 0 errors, 0 warnings

## [2026-12-16] update | README, skill and CI added
- README with usage, ingest procedure, honesty rules, defaulted decisions, OKF export path
- `skills/llm-wiki-generator/SKILL.md` for building another domain the same way
- `ci/github-workflow-lint.yml` is the CI definition (rebuild index, fail on stale index, lint). It lives outside `.github/` because the gh token used for the first push lacked the `workflow` scope; copy it to `.github/workflows/lint.yml` to enable on GitHub.

## [2026-12-16] update | Public boundary enforced before GitHub Pages publication
- Added `AGENTS.md` (rules every agent reads first), a `## Public boundary` section in `SCHEMA.md`, and a README section on what is never published
- Rule: private material (Obsidian vault, CVs, work documents, conversations) may choose which public topics are covered and never appears as source, quote, citation or paraphrase; every claim resolves to a public URL
- `scripts/lint.py`: E11 leak scan (local paths, personal email domains, private-key headers, token prefixes) over every tracked text file; E12 optional private-term denylist read from `~/.config/llmwiki/private-terms.txt`, outside the repository
- Privacy scrub of `raw/articles/`: 11 captures carried extractor footers with local cache paths; footers removed, a neutral capture note left in place, sha256 recomputed for each
- Genericized repository-local identifiers: LICENSE holder is `llmwiki contributors`; vendored skill uses `~/github/llmwiki` and `<owner>/<repo>`
- Verified the scanners on a scratch copy (a planted name and a planted local path each raised errors); corpus lint clean with 16 private terms checked

## [2026-12-16] create | Leadership layer added for a director-level audience
- New type `Leadership`, directory `pages/leadership/`, 13 pages: operating model; budgeting and unit economics; organisation design and skills; vendor and build-versus-buy; roadmap and prioritisation; governance and risk; executive reporting; adoption and ROI; AI strategy; sourcing and managed services; multi-cloud and sovereignty; transformation programme; `leadership-briefing` (22 director-level questions with sourced answers and links)
- Frameworks added as sources: CNCF Platforms White Paper, CNCF platform engineering maturity model, Team Topologies, NIST AI 600-1, DORA 2025 report, Gartner IT spending forecast (Oct 2026), Flexera 2026 cloud data
- Schema: type `Leadership` added to `directories` and section contract; tag taxonomy extended with strategy, governance, budget, org-design, sourcing, risk, transformation, sovereignty, roi, briefing
- Public boundary check: leadership pages cite only frameworks, surveys and named public vendors; the briefing page is industry-level with no CV, interview or personal framing (recorded in `AGENTS.md` and `SCHEMA.md`)
- Rebuilt index: 58 pages, 47 sources, 446 edges; lint clean with 16 private terms checked

## [2026-12-16] update | GitHub Pages site published from docs/
- Live: https://rjanardan.github.io/llmwiki/ (Pages source: main branch, /docs folder)
- `scripts/build_pages.py`: copies pages/, index.md, README.md, SCHEMA.md and AGENTS.md into `docs/`, converts [[slug]] to relative Markdown links, strips the duplicated H1, writes `_config.yml` (minima theme, header nav = About / Schema / Agents); jekyll-relative-links renders the links as .html
- `raw/`, `scripts/`, `skills/` and `sources.yaml` are not published on the site (still in the public repo)
- Verified: index 200 with 116 page links; incident-response, leadership-briefing and leadership-executive-reporting pages 200; wikilinks fully converted (no literal `[[`); footnotes rendered
- README and AGENTS.md updated with the site URL and the rebuild step

## [2026-12-16] update | Repository set private for review
- Visibility changed to private; GitHub Pages unpublished the site for a private repository on this plan (public URL returned 404 immediately after the change)
- Pages source configuration (branch main, /docs) retained; flipping the repository back to public re-exposes the site from the same source
- README updated to say the site link is inactive while private

## [2026-12-16] update | Repository made public again; Pages re-enabled
- Visibility: private → public (review period ended after browser access requested)
- Making the repository private had removed the Pages site (API returned 404, public URL 404); re-enabled with source branch main, path /docs
- Site rebuilt and verified at https://rjanardan.github.io/llmwiki/

## [2026-12-16] update | Reference URLs made clickable on the website
- Cause: Jekyll's kramdown does not autolink bare URLs, so footnote definitions and bare links rendered as text
- Fix: footnote definition lines now wrap the URL in angle brackets in all 58 pages (`<https://…>`), the page builder emits the same form, and `scripts/build_pages.py` autolinks any remaining bare URL in docs/ (trailing punctuation kept outside the link)
- Rebuilt docs/ and pushed; lint clean
