---
title: "Sourcing, outsourcing and managed services"
type: Leadership
slug: leadership-sourcing-and-managed-services
summary: "When to use managed services, staff augmentation or an outsourced operations partner, and the control points that make it safe."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [leadership, sourcing, strategy, vendor, risk]
sources: [cncf-platforms-whitepaper, platformeng-maturity-2026, finops-2026, aws-devops-agent-ga, azure-sre-agent, gcp-cloud-assist, cncf-platform-maturity]
relations:
  - type: depends-on
    target: /pages/capabilities/platform-engineering.md
  - type: uses
    target: /pages/leadership/leadership-vendor-and-build-vs-buy.md
  - type: uses
    target: /pages/leadership/leadership-org-design-and-skills.md
  - type: uses
    target: /pages/workflows/incident-response.md
---

# Sourcing, outsourcing and managed services

> When to use managed services, staff augmentation or an outsourced operations partner, and the control points that make it safe.

## What exists today

Three sourcing patterns are common and often confused:

- **Managed service** — a provider runs the control plane or the product (managed Kubernetes, managed observability, managed database). The organisation keeps the interface, policy and cost accountability.
- **Staff augmentation** — contractors fill capacity gaps in a platform team. The risk is that knowledge, not headcount, is the scarce resource.
- **Outsourced operations** — a partner runs a defined service (for example 24x7 level-one and level-two support or a migration factory) against agreed service levels.

The CNCF Platforms White Paper's emphasis on internal customers and product ownership is the argument for keeping the interface and the roadmap inside the organisation even when delivery is outsourced.[^cncf-platforms-whitepaper] Maturity data supports the caution: platform teams are often understaffed and reactive (45.5% dedicated but reactive; 13.1% voluntary and unfunded), so outsourcing decisions get made under pressure rather than by design.[^platformeng-maturity-2026]

## Where AI changes it

The boundary of what can be outsourced is moving. Investigation work — the part that traditionally needed a partner's 24x7 staff — is exactly where provider-native agents now sit (AWS DevOps Agent, Azure SRE Agent, Gemini Cloud Assist).[^aws-devops-agent-ga][^azure-sre-agent][^gcp-cloud-assist] That creates two options for a director: use an agent-augmented managed service to shrink the level-one and level-two footprint, or keep the contract and add the agent inside. What has not changed: accountability for production, data handling and regulatory obligations stays with the organisation.

## Research and frameworks

No public framework covers agent-era sourcing. The available instruments: the CNCF maturity model's investment and operations dimensions for assessing internal capability before outsourcing it, and FinOps data for keeping cost visibility when a partner runs the bill.[^cncf-platform-maturity][^finops-2026]

## Companies piloting

Managed Kubernetes and managed observability are mainstream; named agent-augmented managed-service contracts were not found in public sources.

## Funding and market

Providers are bundling agents into managed offerings rather than pricing them separately, which reduces the case for an external partner whose main value was investigation capacity. Cost scope keeps widening: 90% of FinOps practitioners manage SaaS and 64% licensing, which is where partner tooling and resold licences show up.[^finops-2026]

## Expected in the next 3-4 months (to April 2027)

*Inference, not vendor commitments.*

- Expect providers to market agent-inclusive managed services as a lower-tier support replacement.
- Contracts will add clauses on who owns agent-generated operational data and where it may be processed.
- Partner business cases built on headcount arbitrage weaken; those built on scarce skills (migrations, sovereignty, regulated environments) hold.

## Open questions

- What service-level commitments can an agent-augmented managed service honestly make? None found in public contracts.
- How does an organisation retain institutional knowledge when a partner runs the runbooks?

## Sources

[^cncf-platforms-whitepaper]: CNCF TAG App Delivery, "CNCF Platforms White Paper", https://tag-app-delivery.cncf.io/whitepapers/platforms/. Retrieved 2026-12-16 (primary).
[^platformeng-maturity-2026]: platformengineering.org (State of Platform Engineering Vol. 4), "Platform engineering maturity in 2026: What the data tells us", https://platformengineering.org/blog/platform-engineering-maturity-in-2026. Published 2026-01-13. Retrieved 2026-12-16 (research).
[^finops-2026]: FinOps Foundation / Linux Foundation, "State of FinOps Survey: AI Value and Skills Top Priorities as FinOps Matures Across Technology Value", https://www.linuxfoundation.org/press/state-of-finops-survey-ai-value-and-skills-top-priorities-as-finops-matures-across-technology-value-98-manage-ai-90-saas-64-licensing-48-data-center-1. Published 2026-02-19. Retrieved 2026-12-16 (research).
[^aws-devops-agent-ga]: AWS, "AWS DevOps Agent is now generally available", https://aws.amazon.com/about-aws/whats-new/2026/03/aws-devops-agent-generally-available/. Published 2026-03-31. Retrieved 2026-12-16 (primary).
[^azure-sre-agent]: Microsoft, "Azure SRE Agent documentation", https://learn.microsoft.com/en-us/azure/sre-agent/. Retrieved 2026-12-16 (primary).
[^gcp-cloud-assist]: Google Cloud, "Gemini Cloud Assist product page", https://cloud.google.com/products/gemini/cloud-assist. Retrieved 2026-12-16 (primary).
[^cncf-platform-maturity]: CNCF TAG App Delivery, "Platform Engineering Maturity Model", https://tag-app-delivery.cncf.io/whitepapers/platform-eng-maturity-model/. Retrieved 2026-12-16 (primary).

## Related pages

- `depends-on` → [platform-engineering](../capabilities/platform-engineering.md)
- `uses` → [leadership-vendor-and-build-vs-buy](leadership-vendor-and-build-vs-buy.md)
- `uses` → [leadership-org-design-and-skills](leadership-org-design-and-skills.md)
- `uses` → [incident-response](../workflows/incident-response.md)
