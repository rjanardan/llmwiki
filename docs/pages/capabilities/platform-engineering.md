---
title: "Platform engineering"
type: Capability
slug: platform-engineering
summary: "The discipline of building and running an internal product that development teams use to deliver software."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [capability, platform, developer-experience]
sources: [cncf-platform-maturity, platformeng-maturity-2026, emergen-platform-market, finops-2026, backstage-docs, backstage-mcp-actions, cncf-meta-kargo]
relations:
  - type: uses
    target: /pages/capabilities/internal-developer-platform.md
  - type: uses
    target: /pages/capabilities/golden-path.md
  - type: uses
    target: /pages/workflows/provision-a-new-service.md
  - type: uses
    target: /pages/companies/port.md
---

# Platform engineering

> The discipline of building and running an internal product that development teams use to deliver software.

## What exists today

Platform engineering treats the internal platform as a product with users (development teams), a roadmap and adoption metrics. The CNCF Platform Engineering Maturity Model is the reference framework: five dimensions (investment, adoption, interfaces, operations, measurement) each progressing from provisional to optimized.[^cncf-platform-maturity]

The 2025-2026 data is sobering and useful. Of 518 practitioners, the largest cohort (45.5%) runs dedicated, budgeted teams that remain primarily reactive; only 13.1% describe optimized cross-functional ecosystems, and another 13.1% are still voluntary and unfunded. Adoption is mandate-driven for 36.6%, while 28.2% report intrinsic pull. Measurement remains the bottleneck: 29.6% measure no type of success at all, and 24.2% cannot tell whether their metrics improved. AI integration is near-universal as an expectation: 94% rate it critical or important.[^platformeng-maturity-2026]

## Where AI changes it

Platform engineering becomes, in part, the discipline of deciding which platform capabilities agents may call and what evidence a call leaves behind. That is the same work as building self-service interfaces, with a new consumer. Interfaces change first: Backstage exposes registered actions as Model Context Protocol tools, so an agent is a first-class client of the portal.[^backstage-mcp-actions]

## Research in progress

Adoption and measurement research dominates: the maturity model and its annual survey. A newer question is whether agents help a platform team reach participatory adoption (users contributing back, 18.3%) or push them into a mandate model with a smarter front end. No study yet answers it.

## Companies piloting

Platform groups at large enterprises are the natural pilots; named cases are scarce, with Meta's Argo CD and Kargo work the best-documented public example of platform automation that an agent could drive.[^cncf-meta-kargo] Vendors building portals include [port](../companies/port.md) and commercial backers of Backstage.

## Funding and market

Analyst estimates put the market at USD 7.30 billion in 2026, projected to USD 36.28 billion by 2035 at 19.5% compound annual growth rate, a vendor-adjacent projection.[^emergen-platform-market] Adjacent FinOps spending is consolidating under the same leadership: 78% of FinOps teams now report to the chief technology or information officer.[^finops-2026]

## Expected in the next 3-4 months (to April 2027)

*Inference, not vendor commitments.*

- Maturity assessments add an "agent-ready interfaces" dimension or an informal equivalent.
- Measurement stays the weak point; expect vendor-sponsored studies rather than audited data.
- Platform product managers get a new job item: agent onboarding onto the platform.

## Open questions

- Is an agent a user of the platform (counted in adoption metrics) or a channel? Unsettled.
- How does participatory adoption change when contributions are agent-authored?

## Sources

[^cncf-platform-maturity]: CNCF TAG App Delivery, "Platform Engineering Maturity Model", https://tag-app-delivery.cncf.io/whitepapers/platform-eng-maturity-model/. Retrieved 2026-12-16 (primary).
[^platformeng-maturity-2026]: platformengineering.org (State of Platform Engineering Vol. 4), "Platform engineering maturity in 2026: What the data tells us", https://platformengineering.org/blog/platform-engineering-maturity-in-2026. Published 2026-01-13. Retrieved 2026-12-16 (research).
[^emergen-platform-market]: Emergen Research, "Platform Engineering Market Size, Share & Trends (2025-2035)", https://www.emergenresearch.com/industry-report/platform-engineering-market. Retrieved 2026-12-16 (secondary).
[^finops-2026]: FinOps Foundation / Linux Foundation, "State of FinOps Survey: AI Value and Skills Top Priorities as FinOps Matures Across Technology Value", https://www.linuxfoundation.org/press/state-of-finops-survey-ai-value-and-skills-top-priorities-as-finops-matures-across-technology-value-98-manage-ai-90-saas-64-licensing-48-data-center-1. Published 2026-02-19. Retrieved 2026-12-16 (research).
[^backstage-docs]: Backstage (CNCF), "What is Backstage?", https://backstage.io/docs/overview/what-is-backstage/. Retrieved 2026-12-16 (primary).
[^backstage-mcp-actions]: Backstage (CNCF), "MCP Actions Backend", https://backstage.io/docs/ai/mcp-actions/. Retrieved 2026-12-16 (primary).
[^cncf-meta-kargo]: CNCF, "Meta Wins CNCF End User Case Study Contest for Accelerating AI Infrastructure Deployments From Hours to Minutes", https://www.cncf.io/announcements/2026/11/11/meta-wins-cncf-end-user-case-study-contest-for-accelerating-ai-infrastructure-deployments-from-hours-to-minutes/. Published 2026-11-11. Retrieved 2026-12-16 (primary).

## Related pages

- `uses` → [internal-developer-platform](internal-developer-platform.md)
- `uses` → [golden-path](golden-path.md)
- `uses` → [provision-a-new-service](../workflows/provision-a-new-service.md)
- `uses` → [port](../companies/port.md)
