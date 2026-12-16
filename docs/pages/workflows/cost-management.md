---
title: "Cost management (FinOps) for cloud and AI"
type: Workflow
slug: cost-management
summary: "Allocating, forecasting and reducing spend across cloud, SaaS, licensing, data centre and AI tokens."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [workflow, finops, cost, lifecycle]
sources: [finops-2026, finops-framework, emergen-platform-market, ai-sre-market-map, traversal-series-b, cncf-survey-2025]
relations:
  - type: depends-on
    target: /pages/capabilities/finops.md
  - type: uses
    target: /pages/workflows/capacity-planning.md
  - type: follows
    target: /pages/workflows/provision-a-new-service.md
---

# Cost management (FinOps) for cloud and AI

> Allocating, forecasting and reducing spend across cloud, SaaS, licensing, data centre and AI tokens.

## What exists today

FinOps practice (the FinOps Foundation framework: inform, optimise, operate) covers cost allocation by tag and account, budgets and anomaly alerts, commitment purchasing, and unit economics such as cost per request or per tenant.[^finops-framework] The 2026 State of FinOps survey of 1,192 respondents shows the scope has widened well past cloud: 98% now manage AI spend (up from 31% two years earlier), 90% manage SaaS, 64% licensing, 57% private cloud, 48% data centres.[^finops-2026]

Showback and chargeback remain the hardest organisational step, because tags are incomplete and shared platform costs are contested. AI adds a new unit problem: token spend is metered per call, not per machine, so it does not fit cost-per-node models.

## Where AI changes the workflow

Two directions, often confused:

1. **AI to reduce cost.** Anomaly explanation ("this namespace's spend tripled on Tuesday, here is the deployment diff"), rightsizing proposals, and idle-resource cleanup drafted as pull requests. The inputs are numeric and the output is reviewable, which suits agents.
2. **Cost of AI.** Token and GPU-hour allocation per team, per feature, per customer. AI inference costs have fallen sharply (one compilation puts the range at USD 0.10 to USD 2.50 per million tokens by February 2026, from roughly USD 30 in early 2023), which changes forecasts but not the need to attribute spend.[^ai-sre-market-map]

Risk: an agent recommending savings without understanding reliability constraints. Right-sizing proposals must be paired with the service level objective they would threaten.

## Research in progress

FinOps is actively repositioning from cloud cost management to "technology value", including labour cost for 28% of respondents who manage or plan to manage it.[^finops-2026] Vendor research on AI-spend management is early; the survey is the best available dataset.

## Companies piloting

Every major cloud provider sells cost-optimisation assistants; those are rule-based with natural-language front ends. Named enterprises running autonomous cost-remediation agents were not found; the common pattern is agent-drafted recommendations with human approval.

## Funding and market

Cost tooling is bundled, not a standalone funding story. The platform engineering market projection (USD 7.30 billion in 2026 to USD 36.28 billion by 2035) includes the cost-visibility segment.[^emergen-platform-market]

## Expected in the next 3-4 months (to April 2027)

*Inference, not vendor commitments.*

- Token and GPU-hour showback becomes a standard FinOps report line.
- Expect at least one cloud provider to expose cost data to agents through a tool interface rather than a console.
- Anomaly explanations get committed to a log so finance and engineering share one narrative.

## Open questions

- How should platform overhead be allocated when agents make the platform cheaper to run? No agreed method.
- Does AI spend need a separate budget owner from cloud spend? Practice is split.

## Sources

[^finops-2026]: FinOps Foundation / Linux Foundation, "State of FinOps Survey: AI Value and Skills Top Priorities as FinOps Matures Across Technology Value", https://www.linuxfoundation.org/press/state-of-finops-survey-ai-value-and-skills-top-priorities-as-finops-matures-across-technology-value-98-manage-ai-90-saas-64-licensing-48-data-center-1. Published 2026-02-19. Retrieved 2026-12-16 (research).
[^finops-framework]: FinOps Foundation, "FinOps Framework", https://www.finops.org/framework/. Retrieved 2026-12-16 (primary).
[^emergen-platform-market]: Emergen Research, "Platform Engineering Market Size, Share & Trends (2025-2035)", https://www.emergenresearch.com/industry-report/platform-engineering-market. Retrieved 2026-12-16 (secondary).
[^ai-sre-market-map]: Mezmo, "The 2026 AI SRE Market Map: Agents, Harnesses, and the Data Layer", https://www.mezmo.com/learn/the-2026-ai-sre-market-map-agents-harnesses-and-the-data-layer. Published 2026. Retrieved 2026-12-16 (secondary).
[^traversal-series-b]: Traversal, "We've Raised $120M to Close the Outer Loop of the SDLC with a Superintelligent AI SRE", https://www.traversal.com/blog/traversal-series-b-120-million-ai-sre. Published 2026-12-06. Retrieved 2026-12-16 (primary).
[^cncf-survey-2025]: CNCF, "Kubernetes Established as the De Facto 'Operating System' for AI as Production Use Hits 82% in 2025 (CNCF Annual Cloud Native Survey)", https://www.cncf.io/announcements/2026/01/20/kubernetes-established-as-the-de-facto-operating-system-for-ai-as-production-use-hits-82-in-2025-cncf-annual-cloud-native-survey/. Published 2026-01-20. Retrieved 2026-12-16 (research).

## Related pages

- `depends-on` → [finops](../capabilities/finops.md)
- `uses` → [capacity-planning](capacity-planning.md)
- `follows` → [provision-a-new-service](provision-a-new-service.md)
