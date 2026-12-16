---
title: "Roadmap and prioritisation"
type: Leadership
slug: leadership-roadmap-and-prioritisation
summary: "Choosing what the platform builds next: intake, weighted criteria, capacity split and saying no to named customers."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [leadership, strategy, governance, platform]
sources: [cncf-platforms-whitepaper, platformeng-maturity-2026, cncf-platform-maturity, dora-2025, finops-2026, cncf-meta-kargo]
relations:
  - type: depends-on
    target: /pages/capabilities/golden-path.md
  - type: uses
    target: /pages/leadership/leadership-operating-model.md
  - type: uses
    target: /pages/leadership/leadership-adoption-and-roi.md
  - type: uses
    target: /pages/workflows/application-lifecycle.md
---

# Roadmap and prioritisation

> Choosing what the platform builds next: intake, weighted criteria, capacity split and saying no to named customers.

## What exists today

Platform roadmaps fail in two recognisable ways: they are a wish list from the loudest product teams, or they are an engineering modernisation plan with no customer in it. The CNCF Platforms White Paper's framing is the corrective — capabilities, interfaces and value measured against internal customers — and the maturity model's "interfaces" and "adoption" dimensions are the diagnostic.[^cncf-platforms-whitepaper][^cncf-platform-maturity]

Three concrete instruments show up in practice: an intake form with a stated decision date, a scoring rule (reach, cost of delay, risk removed, engineering effort), and a declared capacity split (for example a majority to committed roadmap, a share to interruption and support, a share to platform reliability and debt). The last is the one leadership actually owns, because it is the only defence against platform teams becoming a ticket queue.

Evidence of the problem: 45.5% of platform teams are dedicated but reactive, and 29.6% measure no success at all, which makes prioritisation a matter of opinion.[^platformeng-maturity-2026]

## Where AI changes it

Two effects. First, demand arrives faster: with 90% of practitioners using AI at work, product teams ship more changes and the platform sees more requests of the "make this deployable" kind (DORA 2025).[^dora-2025] Second, the roadmap gains items that did not exist two years ago: agent access to platform actions, evaluation gates for models, accelerator capacity, observability of token spend — the same sources that make the platform core to AI value also expand its scope.[^dora-2025]

A director's useful discipline is to force every AI-related platform item to name its consumer and its measure; "AI-ready platform" as a roadmap line should be rejected in favour of "deployment lead time for GPU-backed services" or "evaluation gate shipped for three services".

## Research and frameworks

The maturity model's five dimensions, and the DORA finding that platform quality is correlated with realising AI value, are the two public frameworks available for arguing priority.[^cncf-platform-maturity][^dora-2025]

## Companies piloting

No public case of an enterprise platform roadmap with named AI items was found. Meta's published split (application delivery via Argo CD and Kargo, infrastructure via Terraform) is the closest evidence of a stable boundary that keeps roadmap negotiation bounded.[^cncf-meta-kargo]

## Funding and market

Roadmap choices show up as spend mix: 98% of FinOps practitioners manage AI spend and 48% data-centre costs, so the budget conversation now spans both platform engineering and AI capacity in the same forum.[^finops-2026]

## Expected in the next 3-4 months (to April 2027)

*Inference, not vendor commitments.*

- Roadmaps gain a standing "agent access" workstream, starting with read-only catalog and action exposure.
- Expect prioritisation frameworks to add an AI-cost dimension (per-token and per-accelerator-hour cost of the platform's own services).
- More platform teams publish a public "what we will not do" list as an adoption aid.

## Open questions

- How should platform capacity be split between product requests, reliability and AI enablement? No data supports a ratio.
- Who decides when a product team's AI feature depends on a platform capability that is not on the roadmap?

## Sources

[^cncf-platforms-whitepaper]: CNCF TAG App Delivery, "CNCF Platforms White Paper", https://tag-app-delivery.cncf.io/whitepapers/platforms/. Retrieved 2026-12-16 (primary).
[^platformeng-maturity-2026]: platformengineering.org (State of Platform Engineering Vol. 4), "Platform engineering maturity in 2026: What the data tells us", https://platformengineering.org/blog/platform-engineering-maturity-in-2026. Published 2026-01-13. Retrieved 2026-12-16 (research).
[^cncf-platform-maturity]: CNCF TAG App Delivery, "Platform Engineering Maturity Model", https://tag-app-delivery.cncf.io/whitepapers/platform-eng-maturity-model/. Retrieved 2026-12-16 (primary).
[^dora-2025]: Google Cloud (DORA), "Announcing the 2025 DORA Report: State of AI-Assisted Software Development", https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report. Published 2025-09-23. Retrieved 2026-12-16 (research).
[^finops-2026]: FinOps Foundation / Linux Foundation, "State of FinOps Survey: AI Value and Skills Top Priorities as FinOps Matures Across Technology Value", https://www.linuxfoundation.org/press/state-of-finops-survey-ai-value-and-skills-top-priorities-as-finops-matures-across-technology-value-98-manage-ai-90-saas-64-licensing-48-data-center-1. Published 2026-02-19. Retrieved 2026-12-16 (research).
[^cncf-meta-kargo]: CNCF, "Meta Wins CNCF End User Case Study Contest for Accelerating AI Infrastructure Deployments From Hours to Minutes", https://www.cncf.io/announcements/2026/11/11/meta-wins-cncf-end-user-case-study-contest-for-accelerating-ai-infrastructure-deployments-from-hours-to-minutes/. Published 2026-11-11. Retrieved 2026-12-16 (primary).

## Related pages

- `depends-on` → [golden-path](../capabilities/golden-path.md)
- `uses` → [leadership-operating-model](leadership-operating-model.md)
- `uses` → [leadership-adoption-and-roi](leadership-adoption-and-roi.md)
- `uses` → [application-lifecycle](../workflows/application-lifecycle.md)
