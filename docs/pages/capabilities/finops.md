---
title: "FinOps"
type: Capability
slug: finops
summary: "The practice of making technology spend visible, attributable and optimised, now extended to AI and data-centre costs."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [capability, finops, cost, lifecycle]
sources: [finops-framework, finops-2026, ai-sre-market-map, emergen-platform-market]
relations:
  - type: uses
    target: /pages/workflows/cost-management.md
  - type: uses
    target: /pages/workflows/capacity-planning.md
---

# FinOps

> The practice of making technology spend visible, attributable and optimised, now extended to AI and data-centre costs.

## What exists today

FinOps is a framework (inform, optimise, operate) with a practitioner community and an annual survey. The 2026 survey of 1,192 respondents shows the discipline expanding from cloud cost to technology value: 98% manage AI spend (from 31% two years earlier), 90% SaaS, 64% licensing, 57% private cloud, 48% data centre; 28% manage or plan to manage labour cost. Teams stay lean (8-10 practitioners and 3-10 contractors for organisations spending over USD 100 million), and 60% operate with central enablement plus embedded champions.[^finops-2026]

## Where AI changes it

Two-way: AI as a cost category to manage, and AI as an assistant in managing cost. For the assistant role, the inputs (billing exports, usage metrics, deployment diffs) are structured enough for an agent to produce an explanation a finance partner can follow. The caveat is that cost anomalies with reliability causes are the common case, so cost agents need the incident timeline.

## Research in progress

No formal programme; the annual survey is the evidence base. The interesting open question is unit economics for AI: cost per token, per conversation, per resolved ticket. Inference prices fell steeply through 2025-2026 (one compilation puts it at USD 0.10 to USD 2.50 per million tokens by February 2026, down from roughly USD 30 in early 2023), so unit forecasts decay quickly.[^ai-sre-market-map]

## Companies piloting

Every cloud provider sells cost assistants. Named enterprises running agent-driven cost remediation were not found; recommendation-with-approval is the observed pattern.

## Funding and market

Cost tooling consolidates into cloud and platform vendors. The platform engineering estimate of USD 7.30 billion in 2026 includes cost visibility; the FinOps Foundation itself is a Linux Foundation programme.[^emergen-platform-market]

## Expected in the next 3-4 months (to April 2027)

*Inference, not vendor commitments.*

- Token and accelerator-hour allocation becomes a standard report line in commercial cost tools.
- Expect agent-explained anomaly reports that cite deployment and incident context.
- Licensing and SaaS cost management keep growing as a share of the practice.

## Open questions

- Is AI spend a FinOps responsibility or an ML platform one? Practice is split.
- How is shared platform overhead allocated when agents reduce headcount but raise token spend?

## Sources

[^finops-framework]: FinOps Foundation, "FinOps Framework", https://www.finops.org/framework/. Retrieved 2026-12-16 (primary).
[^finops-2026]: FinOps Foundation / Linux Foundation, "State of FinOps Survey: AI Value and Skills Top Priorities as FinOps Matures Across Technology Value", https://www.linuxfoundation.org/press/state-of-finops-survey-ai-value-and-skills-top-priorities-as-finops-matures-across-technology-value-98-manage-ai-90-saas-64-licensing-48-data-center-1. Published 2026-02-19. Retrieved 2026-12-16 (research).
[^ai-sre-market-map]: Mezmo, "The 2026 AI SRE Market Map: Agents, Harnesses, and the Data Layer", https://www.mezmo.com/learn/the-2026-ai-sre-market-map-agents-harnesses-and-the-data-layer. Published 2026. Retrieved 2026-12-16 (secondary).
[^emergen-platform-market]: Emergen Research, "Platform Engineering Market Size, Share & Trends (2025-2035)", https://www.emergenresearch.com/industry-report/platform-engineering-market. Retrieved 2026-12-16 (secondary).

## Related pages

- `uses` → [cost-management](../workflows/cost-management.md)
- `uses` → [capacity-planning](../workflows/capacity-planning.md)
