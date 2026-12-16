---
title: "Budgeting and unit economics"
type: Leadership
slug: leadership-budgeting-and-unit-economics
summary: "How to fund a platform and prove its value: cost pools, allocation, unit costs and the numbers a director is asked for."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [leadership, budget, cost, finops, strategy]
sources: [finops-2026, flexera-blog-2026, prosperops-flexera-2026, gartner-it-spending-2027, splunk-downtime, dora-2025, emergen-platform-market]
relations:
  - type: depends-on
    target: /pages/capabilities/finops.md
  - type: uses
    target: /pages/workflows/cost-management.md
  - type: uses
    target: /pages/workflows/capacity-planning.md
  - type: uses
    target: /pages/leadership/leadership-operating-model.md
---

# Budgeting and unit economics

> How to fund a platform and prove its value: cost pools, allocation, unit costs and the numbers a director is asked for.

## What exists today

Platform funding usually arrives as a line item plus a cloud bill, with no allocation back to the teams consuming the platform. The more defensible pattern is three numbers: the platform cost pool (people, licences, tooling, cloud overhead), allocation of that pool to consuming teams by a stated rule, and unit costs for the services that matter (cost per environment, per deployment, per thousand requests, per accelerator-hour).[^finops-2026]

The external backdrop constrains every budget conversation. Gartner forecasts worldwide IT spending of USD 7.35 trillion in 2027, up 15% from 2026, with data-centre systems at USD 879 billion in 2026 and memory prices more than doubling, an effect the release says is expected to persist through 2027.[^gartner-it-spending-2027] Flexera's 2026 survey of enterprise cloud spending finds 76% of large enterprises spend more than USD 5 million per month on cloud, 68% still rank cost optimisation as their top priority, estimated waste flat at 29% (30% in 2021), and 49% now using unit economics (up from 40%).[^flexera-blog-2026][^prosperops-flexera-2026]

## Where AI changes the operating model

Two new cost pools and one new saving. The pools: AI spend (98% of FinOps practitioners manage it, up from 31% two years earlier) and licence costs (64% manage them) — both usually owned outside the platform team and billed to it.[^finops-2026] The saving: agent-assisted investigation and toil reduction claims, which vendors price per investigation or per agent-second; those are operational savings that land in the platform's numbers but are asserted, not measured, today.

A director should insist on the denominator: cost per unit only means something if the unit is stable (per service, per deployment, per token). Inference prices fell sharply in 2025-2026, so any unit forecast older than two quarters is stale.

## Research and frameworks

The FinOps Framework (inform, optimise, operate) is the operating discipline; the 2026 State of FinOps survey is the benchmark data (78% of FinOps teams now report to the CTO or CIO, and teams of 8-10 practitioners cover organisations spending over USD 100 million).[^finops-2026] DORA's finding that platform quality correlates with AI value gives a defensible second argument when cost-only cases stall.[^dora-2025]

## Companies piloting

Cloud providers and FinOps vendors ship cost assistants and unit-economics views; no named enterprise is publicly running agent-driven cost remediation with published results.

## Funding and market

The platform engineering market is estimated at USD 7.30 billion for 2026 rising to USD 36.28 billion by 2035, a vendor-adjacent projection.[^emergen-platform-market] Treat it as context, not as a budget benchmark.

## Expected in the next 3-4 months (to April 2027)

*Inference, not vendor commitments.*

- Token and accelerator-hour allocation appear as standard report lines in commercial cost tools.
- Expect hardware cost pressure (memory and accelerator pricing) to appear as a 2027 re-forecast request in infrastructure budgets.[^gartner-it-spending-2027]
- More organisations move from showback to chargeback as unit economics adoption crosses half the market.[^prosperops-flexera-2026]

## Open questions

- What is a defensible allocation rule for shared platform overhead? No public standard.
- How should an agent's token spend be attributed when it acts on behalf of several teams? Unsolved in practice.

## Sources

[^finops-2026]: FinOps Foundation / Linux Foundation, "State of FinOps Survey: AI Value and Skills Top Priorities as FinOps Matures Across Technology Value", https://www.linuxfoundation.org/press/state-of-finops-survey-ai-value-and-skills-top-priorities-as-finops-matures-across-technology-value-98-manage-ai-90-saas-64-licensing-48-data-center-1. Published 2026-02-19. Retrieved 2026-12-16 (research).
[^flexera-blog-2026]: Flexera, "Cloud cost management isn't just about cutting waste: What 5 years of Flexera's State of the Cloud data reveals", https://www.flexera.com/blog/finops/cloud-cost-management-trends/. Retrieved 2026-12-16 (secondary).
[^prosperops-flexera-2026]: ProsperOps, "Flexera's 2026 State of the Cloud Report: 5 Essential FinOps Takeaways", https://www.prosperops.com/blog/flexeras-2026-state-of-the-cloud-report-takeaways/. Published 2026. Retrieved 2026-12-16 (secondary).
[^gartner-it-spending-2027]: Gartner, "Gartner Forecasts Worldwide IT Spending to Grow 15% in 2027, Totaling $7.35 Trillion", https://www.gartner.com/en/newsroom/press-releases/2026-10-21-gartner-forecasts-worldwide-it-spending-to-grow-15-percent-in-2027-totaling-7-point-35-trillion. Published 2026-10-21. Retrieved 2026-12-16 (secondary).
[^splunk-downtime]: Splunk (via Traversal citation; gated PDF not read), "The Hidden Costs of Downtime (2026)", https://www.splunk.com/en_us/pdfs/gated/ebooks/the-hidden-costs-of-downtime-2026.pdf. Published 2026. Retrieved 2026-12-16 (secondary).
[^dora-2025]: Google Cloud (DORA), "Announcing the 2025 DORA Report: State of AI-Assisted Software Development", https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report. Published 2025-09-23. Retrieved 2026-12-16 (research).
[^emergen-platform-market]: Emergen Research, "Platform Engineering Market Size, Share & Trends (2025-2035)", https://www.emergenresearch.com/industry-report/platform-engineering-market. Retrieved 2026-12-16 (secondary).

## Related pages

- `depends-on` → [finops](../capabilities/finops.md)
- `uses` → [cost-management](../workflows/cost-management.md)
- `uses` → [capacity-planning](../workflows/capacity-planning.md)
- `uses` → [leadership-operating-model](leadership-operating-model.md)
