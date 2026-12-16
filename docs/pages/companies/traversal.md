---
title: "Traversal"
type: Company
slug: traversal
summary: "AI SRE startup that raised a USD 120 million Series B at a USD 1 billion valuation in December 2026."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [company, ai-sre, funding]
sources: [traversal-series-b, splunk-downtime, resolve-sre1]
relations:
  - type: competes-with
    target: /pages/companies/resolve-ai.md
  - type: competes-with
    target: /pages/tools/datadog.md
  - type: uses
    target: /pages/workflows/incident-response.md
---

# Traversal

> AI SRE startup that raised a USD 120 million Series B at a USD 1 billion valuation in December 2026.

## What it is

An AI site reliability company positioning its agents as the "outer loop" of the software development lifecycle: production operation, complementing coding agents in the inner loop.[^traversal-series-b]

## Where AI sits in the product

Investigation and remediation of production issues, with the stated goal of closing the loop between writing code and keeping it running. The pitch rests on a cost argument: coding agents increased change volume, and unplanned outages cost Global 2000 companies a combined USD 600 billion in 2026, up 50% in two years (cited from a gated Splunk report).[^traversal-series-b][^splunk-downtime]

## Pilots and named customers

No named enterprise customer appeared in the funding announcement read.

## Funding and market

USD 120 million Series B at a USD 1 billion valuation, co-led by Kleiner Perkins, Redpoint Ventures and Khosla Ventures, announced December 2026 — the largest disclosed round in this wiki's scope.[^traversal-series-b] Resolve AI's raise of over USD 190 million cumulatively marks the segment as heavily capitalised.[^resolve-sre1]

## Next 3-4 months (to April 2027)

*Inference, not announcements.*

- Deployment case studies are the missing evidence for this company.
- Expect feature convergence with incumbents (investigation plus runbook plus change-risk checks).
- Capital in the segment makes acquisition of smaller AI SRE tools plausible.

## Open questions

- Does change-volume growth from coding agents actually translate into incident volume growth? The survey evidence is vendor-cited.[^traversal-series-b]
- What safety guarantees does the product make for autonomous remediation?

## Sources

[^traversal-series-b]: Traversal, "We've Raised $120M to Close the Outer Loop of the SDLC with a Superintelligent AI SRE", https://www.traversal.com/blog/traversal-series-b-120-million-ai-sre. Published 2026-12-06. Retrieved 2026-12-16 (primary).
[^splunk-downtime]: Splunk (via Traversal citation; gated PDF not read), "The Hidden Costs of Downtime (2026)", https://www.splunk.com/en_us/pdfs/gated/ebooks/the-hidden-costs-of-downtime-2026.pdf. Published 2026. Retrieved 2026-12-16 (secondary).
[^resolve-sre1]: SiliconANGLE, "Resolve AI's SRE-1 model finds root causes of production alerts as AI agents go on call", https://siliconangle.com/2026/11/19/resolve-ais-sre-1-model-finds-root-causes-of-production-alerts-as-ai-agents-go-on-call/. Published 2026-11-19. Retrieved 2026-12-16 (secondary).

## Related pages

- `competes-with` → [resolve-ai](resolve-ai.md)
- `competes-with` → [datadog](../tools/datadog.md)
- `uses` → [incident-response](../workflows/incident-response.md)
