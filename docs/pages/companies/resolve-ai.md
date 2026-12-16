---
title: "Resolve AI"
type: Company
slug: resolve-ai
summary: "AI SRE startup that launched a 27-billion-parameter incident model (SRE-1) and a Primary On-call agent service."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [company, ai-sre, funding]
sources: [resolve-sre1, splunk-downtime]
relations:
  - type: competes-with
    target: /pages/companies/traversal.md
  - type: competes-with
    target: /pages/tools/datadog.md
  - type: uses
    target: /pages/workflows/incident-response.md
---

# Resolve AI

> AI SRE startup that launched a 27-billion-parameter incident model (SRE-1) and a Primary On-call agent service.

## What it is

A venture-backed incident remediation company running AI agents that triage alerts and investigate production incidents.[^resolve-sre1]

## Where AI sits in the product

In November 2026 it announced SRE-1, a 27-billion-parameter open-weights model trained with reinforcement learning on incident investigations (16 researchers, final run 7.4 days on up to 512 GPUs), and Primary On-call, a service where agents take the first on-call position. Company-reported results: single-investigation pass rate from 6.9% to 38.8% on its own incidents, up to 80% of paged alerts handled without escalation, up to 95% root-cause accuracy, tenfold mean-time-to-resolution improvement.[^resolve-sre1]

## Pilots and named customers

Salesforce's CRM Analytics team ran a dark launch and reported over 70% of its paging alerts closed without waking an engineer (company-reported, first weeks).[^resolve-sre1]

## Funding and market

More than USD 190 million raised, including a USD 40 million extension in April 2026 at a USD 1.5 billion valuation led by DST Global and Salesforce Ventures.[^resolve-sre1]

## Next 3-4 months (to April 2027)

*Inference, not announcements.*

- Independent verification of the pass-rate numbers is the thing to watch; vendor evaluation on vendor incidents is not comparable.[^resolve-sre1]
- Expect pressure on pricing from bundled incumbent agents, given outage-cost figures vendors use in their pitches.[^splunk-downtime]
- More published customer case studies if the Salesforce pilot converts.

## Open questions

- How does the model generalise to estates unlike its training incidents?
- What are the safety limits on remediation actions agents may take?

## Sources

[^resolve-sre1]: SiliconANGLE, "Resolve AI's SRE-1 model finds root causes of production alerts as AI agents go on call", https://siliconangle.com/2026/11/19/resolve-ais-sre-1-model-finds-root-causes-of-production-alerts-as-ai-agents-go-on-call/. Published 2026-11-19. Retrieved 2026-12-16 (secondary).
[^splunk-downtime]: Splunk (via Traversal citation; gated PDF not read), "The Hidden Costs of Downtime (2026)", https://www.splunk.com/en_us/pdfs/gated/ebooks/the-hidden-costs-of-downtime-2026.pdf. Published 2026. Retrieved 2026-12-16 (secondary).

## Related pages

- `competes-with` → [traversal](traversal.md)
- `competes-with` → [datadog](../tools/datadog.md)
- `uses` → [incident-response](../workflows/incident-response.md)
