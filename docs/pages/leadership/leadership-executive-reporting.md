---
title: "Executive reporting and KPIs"
type: Leadership
slug: leadership-executive-reporting
summary: "The small set of measures and the narrative that tells a board or executive committee whether the platform is working."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [leadership, strategy, governance, observability]
sources: [cncf-platforms-whitepaper, platformeng-maturity-2026, dora-2025, finops-2026, flexera-blog-2026, gartner-it-spending-2027, cncf-survey-2025, prosperops-flexera-2026]
relations:
  - type: depends-on
    target: /pages/capabilities/platform-engineering.md
  - type: uses
    target: /pages/leadership/leadership-adoption-and-roi.md
  - type: uses
    target: /pages/leadership/leadership-budgeting-and-unit-economics.md
  - type: uses
    target: /pages/workflows/observability-onboarding.md
---

# Executive reporting and KPIs

> The small set of measures and the narrative that tells a board or executive committee whether the platform is working.

## What exists today

Directors present platform value in four measures or fewer, because anything longer is not read. The working set:

- **Adoption** — share of services on the golden path; share of deployments through the platform pipeline.
- **Throughput and stability** — deployment frequency, lead time for changes, change failure rate, mean time to restore (the DORA family).
- **Reliability** — services with a defined objective and an error budget, and the share that met it.
- **Cost** — cost per unit (per service, per thousand requests, per accelerator-hour), waste estimate, and allocation coverage.

The reason to keep the set small is empirical: 29.6% of platform teams measure no type of success, and another 24.2% cannot tell whether their metrics improved, so more measures usually means less clarity.[^platformeng-maturity-2026] The CNCF Platforms White Paper argues explicitly for measuring platform value against internal customers, not against engineering activity.[^cncf-platforms-whitepaper]

## Where AI changes it

Two additions are justified now, one caution. Additions: **AI cost per unit** (98% of FinOps practitioners already manage AI spend, so the number exists somewhere in the finance function) and **platform-supported AI services** (how many model-backed services run with an owner, an objective and an evaluation gate).[^finops-2026] The caution: agent-era claims such as "productivity up 80%" come from perception survey data — DORA 2025 reports more than 80% of respondents believing AI increased their productivity while 30% report little or no trust in AI-generated code — so any board slide should pair adoption with a trust or rework measure.[^dora-2025]

The context numbers a director needs for the investment conversation: worldwide IT spending projected at USD 7.35 trillion in 2027 (+15%), with hardware cost pressure from memory pricing; and enterprise cloud spend concentrated at scale (76% of large enterprises above USD 5 million per month).[^gartner-it-spending-2027][^flexera-blog-2026]

## Research and frameworks

DORA metrics for delivery; the CNCF maturity model's measurement dimension; FinOps unit economics. Kubernetes adoption baselines (82% production use; 66% of genAI hosts on Kubernetes; only 7% deploying models daily) give the technical context behind any platform slide.[^cncf-survey-2025]

## Companies piloting

Not applicable at this level; the observable pattern is that cloud providers publish agent-usage metrics for their own products rather than platform outcomes.

## Funding and market

Reporting the platform's own cost is part of the practice already: 78% of FinOps teams report to the CTO or CIO, which is where platform reporting lands.[^finops-2026]

## Expected in the next 3-4 months (to April 2027)

*Inference, not vendor commitments.*

- Expect a fifth measure to be proposed — trusted change share (proportion of changes with provenance and human approval) — as agent-authored change grows.
- Unit economics adoption crossing half the market makes cost-per-unit a default board line.[^prosperops-flexera-2026]
- Quarterly re-forecasts driven by hardware pricing.[^gartner-it-spending-2027]

## Open questions

- Which single measure best predicts platform value to the business? None is validated.
- How do you report the platform's role in AI outcomes without claiming credit for model gains?

## Sources

[^cncf-platforms-whitepaper]: CNCF TAG App Delivery, "CNCF Platforms White Paper", https://tag-app-delivery.cncf.io/whitepapers/platforms/. Retrieved 2026-12-16 (primary).
[^platformeng-maturity-2026]: platformengineering.org (State of Platform Engineering Vol. 4), "Platform engineering maturity in 2026: What the data tells us", https://platformengineering.org/blog/platform-engineering-maturity-in-2026. Published 2026-01-13. Retrieved 2026-12-16 (research).
[^dora-2025]: Google Cloud (DORA), "Announcing the 2025 DORA Report: State of AI-Assisted Software Development", https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report. Published 2025-09-23. Retrieved 2026-12-16 (research).
[^finops-2026]: FinOps Foundation / Linux Foundation, "State of FinOps Survey: AI Value and Skills Top Priorities as FinOps Matures Across Technology Value", https://www.linuxfoundation.org/press/state-of-finops-survey-ai-value-and-skills-top-priorities-as-finops-matures-across-technology-value-98-manage-ai-90-saas-64-licensing-48-data-center-1. Published 2026-02-19. Retrieved 2026-12-16 (research).
[^flexera-blog-2026]: Flexera, "Cloud cost management isn't just about cutting waste: What 5 years of Flexera's State of the Cloud data reveals", https://www.flexera.com/blog/finops/cloud-cost-management-trends/. Retrieved 2026-12-16 (secondary).
[^gartner-it-spending-2027]: Gartner, "Gartner Forecasts Worldwide IT Spending to Grow 15% in 2027, Totaling $7.35 Trillion", https://www.gartner.com/en/newsroom/press-releases/2026-10-21-gartner-forecasts-worldwide-it-spending-to-grow-15-percent-in-2027-totaling-7-point-35-trillion. Published 2026-10-21. Retrieved 2026-12-16 (secondary).
[^cncf-survey-2025]: CNCF, "Kubernetes Established as the De Facto 'Operating System' for AI as Production Use Hits 82% in 2025 (CNCF Annual Cloud Native Survey)", https://www.cncf.io/announcements/2026/01/20/kubernetes-established-as-the-de-facto-operating-system-for-ai-as-production-use-hits-82-in-2025-cncf-annual-cloud-native-survey/. Published 2026-01-20. Retrieved 2026-12-16 (research).
[^prosperops-flexera-2026]: ProsperOps, "Flexera's 2026 State of the Cloud Report: 5 Essential FinOps Takeaways", https://www.prosperops.com/blog/flexeras-2026-state-of-the-cloud-report-takeaways/. Published 2026. Retrieved 2026-12-16 (secondary).

## Related pages

- `depends-on` → [platform-engineering](../capabilities/platform-engineering.md)
- `uses` → [leadership-adoption-and-roi](leadership-adoption-and-roi.md)
- `uses` → [leadership-budgeting-and-unit-economics](leadership-budgeting-and-unit-economics.md)
- `uses` → [observability-onboarding](../workflows/observability-onboarding.md)
