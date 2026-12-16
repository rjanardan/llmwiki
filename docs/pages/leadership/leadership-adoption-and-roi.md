---
title: "Adoption and return on investment"
type: Leadership
slug: leadership-adoption-and-roi
summary: "Getting product teams to use the platform, measuring the return honestly, and knowing when the platform is the wrong answer."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [leadership, strategy, roi, budget, observability]
sources: [platformeng-maturity-2026, cncf-platforms-whitepaper, dora-2025, finops-2026, cncf-survey-2025, cncf-platform-maturity, flexera-blog-2026, backstage-mcp-actions, resolve-sre1, cncf-meta-kargo, gartner-it-spending-2027]
relations:
  - type: depends-on
    target: /pages/capabilities/golden-path.md
  - type: uses
    target: /pages/leadership/leadership-executive-reporting.md
  - type: uses
    target: /pages/workflows/provision-a-new-service.md
  - type: uses
    target: /pages/leadership/leadership-roadmap-and-prioritisation.md
---

# Adoption and return on investment

> Getting product teams to use the platform, measuring the return honestly, and knowing when the platform is the wrong answer.

## What exists today

Adoption is the platform's only real product metric, and the survey data says adoption is mostly coerced: 36.6% of organisations rely on mandates and extrinsic push, 28.2% report intrinsic pull, and 18.3% reach participatory adoption where users contribute back.[^platformeng-maturity-2026] The CNCF Platforms White Paper treats the platform as an internal product whose value appears indirectly in internal customers' outcomes, which makes those two numbers the honest starting point for a return-on-investment conversation.[^cncf-platforms-whitepaper]

A workable ROI argument has three legs: time returned to product teams (onboarding time, lead time for a new service), risk avoided (policy coverage, audit findings closed by design), and cost avoided (waste, duplication, licence consolidation — estimated cloud waste sits at 29%).[^flexera-blog-2026] The trap is claiming all three without baselines; a director should demand a baseline before funding a golden path programme.

## Where AI changes it

Adoption gets a second audience: agents. If the platform's actions are exposed as tools (Backstage's MCP actions), correctness of the platform's metadata (owners, templates, runbook presence) becomes a live dependency rather than documentation hygiene.[^backstage-mcp-actions] DORA's finding that platform quality correlates with realising AI value gives the strongest available argument for funding adoption work in 2026-2027, while also warning that 30% of practitioners do not trust AI-generated code.[^dora-2025]

Return is also reported differently: specialist AI operations tools claim tenfold mean-time-to-resolution improvements on their own incident sets, and those claims must be treated as vendor-reported until an operator publishes measured results.[^resolve-sre1]

## Research and frameworks

The maturity model's adoption and measurement dimensions plus CNCF's platform value sections are the available frameworks; nothing public benchmarks platform ROI across organisations.[^cncf-platform-maturity][^cncf-platforms-whitepaper]

## Companies piloting

Named enterprises measuring platform adoption publicly are rare. The clearest public deployment-time datapoint is Meta's platform: routine application deployment from more than four hours to minutes across about 100 clusters.[^cncf-meta-kargo]

## Funding and market

Platform spend sits inside IT budgets facing a 15% growth environment in 2027, with AI absorbing much of the increment; platform teams that can show unit-cost and adoption numbers are better placed than those reporting activity.[^gartner-it-spending-2027][^finops-2026]

## Expected in the next 3-4 months (to April 2027)

*Inference, not vendor commitments.*

- Expect "agent readiness" of services (owner, runbook, observability) to be scored and reported as an adoption sub-metric.
- Adoption reporting splits human and agent consumers.
- More organisations publish a baseline-then-target adoption commitment, because unfunded mandates are being questioned.[^platformeng-maturity-2026]

## Open questions

- Does agent-mediated use count as adoption or as automation? The answer changes the metric's meaning.
- What is a realistic payback period for a platform team? No public evidence base.

## Sources

[^platformeng-maturity-2026]: platformengineering.org (State of Platform Engineering Vol. 4), "Platform engineering maturity in 2026: What the data tells us", https://platformengineering.org/blog/platform-engineering-maturity-in-2026. Published 2026-01-13. Retrieved 2026-12-16 (research).
[^cncf-platforms-whitepaper]: CNCF TAG App Delivery, "CNCF Platforms White Paper", https://tag-app-delivery.cncf.io/whitepapers/platforms/. Retrieved 2026-12-16 (primary).
[^dora-2025]: Google Cloud (DORA), "Announcing the 2025 DORA Report: State of AI-Assisted Software Development", https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report. Published 2025-09-23. Retrieved 2026-12-16 (research).
[^finops-2026]: FinOps Foundation / Linux Foundation, "State of FinOps Survey: AI Value and Skills Top Priorities as FinOps Matures Across Technology Value", https://www.linuxfoundation.org/press/state-of-finops-survey-ai-value-and-skills-top-priorities-as-finops-matures-across-technology-value-98-manage-ai-90-saas-64-licensing-48-data-center-1. Published 2026-02-19. Retrieved 2026-12-16 (research).
[^cncf-survey-2025]: CNCF, "Kubernetes Established as the De Facto 'Operating System' for AI as Production Use Hits 82% in 2025 (CNCF Annual Cloud Native Survey)", https://www.cncf.io/announcements/2026/01/20/kubernetes-established-as-the-de-facto-operating-system-for-ai-as-production-use-hits-82-in-2025-cncf-annual-cloud-native-survey/. Published 2026-01-20. Retrieved 2026-12-16 (research).
[^cncf-platform-maturity]: CNCF TAG App Delivery, "Platform Engineering Maturity Model", https://tag-app-delivery.cncf.io/whitepapers/platform-eng-maturity-model/. Retrieved 2026-12-16 (primary).
[^flexera-blog-2026]: Flexera, "Cloud cost management isn't just about cutting waste: What 5 years of Flexera's State of the Cloud data reveals", https://www.flexera.com/blog/finops/cloud-cost-management-trends/. Retrieved 2026-12-16 (secondary).
[^backstage-mcp-actions]: Backstage (CNCF), "MCP Actions Backend", https://backstage.io/docs/ai/mcp-actions/. Retrieved 2026-12-16 (primary).
[^resolve-sre1]: SiliconANGLE, "Resolve AI's SRE-1 model finds root causes of production alerts as AI agents go on call", https://siliconangle.com/2026/11/19/resolve-ais-sre-1-model-finds-root-causes-of-production-alerts-as-ai-agents-go-on-call/. Published 2026-11-19. Retrieved 2026-12-16 (secondary).
[^cncf-meta-kargo]: CNCF, "Meta Wins CNCF End User Case Study Contest for Accelerating AI Infrastructure Deployments From Hours to Minutes", https://www.cncf.io/announcements/2026/11/11/meta-wins-cncf-end-user-case-study-contest-for-accelerating-ai-infrastructure-deployments-from-hours-to-minutes/. Published 2026-11-11. Retrieved 2026-12-16 (primary).
[^gartner-it-spending-2027]: Gartner, "Gartner Forecasts Worldwide IT Spending to Grow 15% in 2027, Totaling $7.35 Trillion", https://www.gartner.com/en/newsroom/press-releases/2026-10-21-gartner-forecasts-worldwide-it-spending-to-grow-15-percent-in-2027-totaling-7-point-35-trillion. Published 2026-10-21. Retrieved 2026-12-16 (secondary).

## Related pages

- `depends-on` → [golden-path](../capabilities/golden-path.md)
- `uses` → [leadership-executive-reporting](leadership-executive-reporting.md)
- `uses` → [provision-a-new-service](../workflows/provision-a-new-service.md)
- `uses` → [leadership-roadmap-and-prioritisation](leadership-roadmap-and-prioritisation.md)
