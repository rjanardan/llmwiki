---
title: "Platform operating model"
type: Leadership
slug: leadership-operating-model
summary: "How the platform function is organised to serve its customers: funding, intake, service tiers, ownership and decision rights."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [leadership, strategy, governance, platform]
sources: [cncf-platforms-whitepaper, platformeng-maturity-2026, cncf-platform-maturity, team-topologies, finops-2026, dora-2025, backstage-mcp-actions, cncf-meta-kargo]
relations:
  - type: depends-on
    target: /pages/capabilities/platform-engineering.md
  - type: uses
    target: /pages/capabilities/internal-developer-platform.md
  - type: uses
    target: /pages/workflows/provision-a-new-service.md
  - type: uses
    target: /pages/leadership/leadership-budgeting-and-unit-economics.md
---

# Platform operating model

> How the platform function is organised to serve its customers: funding, intake, service tiers, ownership and decision rights.

## What exists today

An operating model answers four questions before any tool is chosen: who the platform's customers are, how their needs enter the backlog, who owns which capability, and who decides when a team disagrees with the platform. The CNCF Platforms White Paper frames platforms as an internal product whose value reaches the business indirectly, which is why it argues leadership consensus and explicit measurement are prerequisites rather than nice-to-haves.[^cncf-platforms-whitepaper]

The empirical picture is that few organisations have finished this. Of 518 practitioners, 45.5% run dedicated, budgeted platform teams that are still primarily reactive, and 13.1% are voluntary and unfunded; adoption is mandate-driven for 36.6% and intrinsic pull for 28.2%; only 18.3% reach participatory adoption where users contribute back.[^platformeng-maturity-2026] Funding is typically centralised (FinOps practice: 60% central enablement with embedded champions, 21% hub and spoke, under 10% fully decentralised), which is the pattern platform teams inherit.[^finops-2026]

Mature designs use a team-of-teams vocabulary: platform teams act as stream-aligned or enabling teams with "as-a-service" and "facilitating" interaction modes, so the boundary between platform and product team obligations is a named choice rather than an argument.[^team-topologies]

## Where AI changes the operating model

Three shifts are visible in the evidence:

1. **The platform becomes the precondition for AI returns, not a side project.** The 2025 DORA research (about 5,000 respondents) reports 90% of organisations adopted at least one platform and a direct correlation between a high-quality internal platform and the ability to unlock AI value; 90% of respondents use AI at work, while 30% report little or no trust in AI-generated code.[^dora-2025] That combination — high use, partial trust — makes the platform's guardrails the control point leadership actually owns.
2. **Agent-facing interfaces become part of the product.** A portal that exposes actions as machine-callable tools (Backstage's MCP actions) turns the operating model question "who may call this?" into day-to-day work.[^backstage-mcp-actions]
3. **Service tiers sharpen.** Not every workload deserves a platform team's attention; explicit tiers (self-service, supported, bespoke) and the profiling that goes with them are the leadership instrument.

## Research and frameworks

The CNCF platform engineering maturity model (five dimensions) and the CNCF Platforms White Paper's section on measuring platform value are the two reference documents to bring to an investment conversation; the annual survey is the benchmark data behind them.[^cncf-platform-maturity][^cncf-platforms-whitepaper]

## Companies piloting

Named organisations publishing their operating model are rare. Meta's published GitOps platform across about 100 clusters separates application delivery from infrastructure provisioning, which implies a clean ownership split between a delivery platform team and an infrastructure team — the clearest public example of the boundary in practice.[^cncf-meta-kargo]

## Funding and market

Platform budgets are policy-driven rather than market-priced: the point of an operating model is that its costs land where demand comes from. FinOps data shows why this is contested — 98% of surveyed practitioners now manage AI spend, which sits alongside platform cost in the same leadership conversation.[^finops-2026]

## Expected in the next 3-4 months (to April 2027)

*Inference from the sources above, not vendor commitments.*

- Agent-access policy (who can call platform actions, with what identity) appears as a written operating-model decision in large organisations.
- Expect maturity assessments to add an adoption-quality question about agent consumers of the platform.
- Service tiers get a fourth variant: "AI workload tier" for GPU-backed services with its own cost and approval path.

## Open questions

- What decision rights should product teams hold, and what must the platform arbitrate? No published model.
- Is an agent a customer of the platform, a channel, or both — and which service tier does it sit in?

## Sources

[^cncf-platforms-whitepaper]: CNCF TAG App Delivery, "CNCF Platforms White Paper", https://tag-app-delivery.cncf.io/whitepapers/platforms/. Retrieved 2026-12-16 (primary).
[^platformeng-maturity-2026]: platformengineering.org (State of Platform Engineering Vol. 4), "Platform engineering maturity in 2026: What the data tells us", https://platformengineering.org/blog/platform-engineering-maturity-in-2026. Published 2026-01-13. Retrieved 2026-12-16 (research).
[^cncf-platform-maturity]: CNCF TAG App Delivery, "Platform Engineering Maturity Model", https://tag-app-delivery.cncf.io/whitepapers/platform-eng-maturity-model/. Retrieved 2026-12-16 (primary).
[^team-topologies]: Team Topologies (Skelton and Pais), "Team Topologies: key concepts", https://teamtopologies.com/key-concepts. Retrieved 2026-12-16 (primary).
[^finops-2026]: FinOps Foundation / Linux Foundation, "State of FinOps Survey: AI Value and Skills Top Priorities as FinOps Matures Across Technology Value", https://www.linuxfoundation.org/press/state-of-finops-survey-ai-value-and-skills-top-priorities-as-finops-matures-across-technology-value-98-manage-ai-90-saas-64-licensing-48-data-center-1. Published 2026-02-19. Retrieved 2026-12-16 (research).
[^dora-2025]: Google Cloud (DORA), "Announcing the 2025 DORA Report: State of AI-Assisted Software Development", https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report. Published 2025-09-23. Retrieved 2026-12-16 (research).
[^backstage-mcp-actions]: Backstage (CNCF), "MCP Actions Backend", https://backstage.io/docs/ai/mcp-actions/. Retrieved 2026-12-16 (primary).
[^cncf-meta-kargo]: CNCF, "Meta Wins CNCF End User Case Study Contest for Accelerating AI Infrastructure Deployments From Hours to Minutes", https://www.cncf.io/announcements/2026/11/11/meta-wins-cncf-end-user-case-study-contest-for-accelerating-ai-infrastructure-deployments-from-hours-to-minutes/. Published 2026-11-11. Retrieved 2026-12-16 (primary).

## Related pages

- `depends-on` → [platform-engineering](../capabilities/platform-engineering.md)
- `uses` → [internal-developer-platform](../capabilities/internal-developer-platform.md)
- `uses` → [provision-a-new-service](../workflows/provision-a-new-service.md)
- `uses` → [leadership-budgeting-and-unit-economics](leadership-budgeting-and-unit-economics.md)
