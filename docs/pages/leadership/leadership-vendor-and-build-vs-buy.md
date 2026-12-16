---
title: "Vendor strategy and build versus buy"
type: Leadership
slug: leadership-vendor-and-build-vs-buy
summary: "Deciding what the platform owns, what it buys, and what it rents — with lock-in, exit cost and contract terms as first-class criteria."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [leadership, strategy, sourcing, vendor, risk]
sources: [cncf-platforms-whitepaper, platformeng-maturity-2026, flexera-blog-2026, gartner-it-spending-2027, datadog-bits-sre, resolve-sre1, traversal-series-b, aws-devops-agent-ga, azure-sre-agent, gcp-cloud-assist, ai-sre-market-map, kubesense-ai-sre, finops-2026]
relations:
  - type: depends-on
    target: /pages/capabilities/platform-engineering.md
  - type: uses
    target: /pages/capabilities/finops.md
  - type: uses
    target: /pages/leadership/leadership-budgeting-and-unit-economics.md
  - type: uses
    target: /pages/leadership/leadership-multi-cloud.md
---

# Vendor strategy and build versus buy

> Deciding what the platform owns, what it buys, and what it rents — with lock-in, exit cost and contract terms as first-class criteria.

## What exists today

Build-versus-buy for a platform is rarely one decision; it is a portfolio. The usual split: buy the undifferentiated data plane and control plane (managed Kubernetes, managed databases, observability software as a service), build the differentiated developer experience and guardrails, and rent specialist capability where the market is moving too fast to own (AI investigation agents, model serving).

The CNCF Platforms White Paper treats a platform as a product with explicit capabilities and users, which makes make-or-buy a capability-level decision with a named owner, not a single procurement.[^cncf-platforms-whitepaper] The practical criteria directors add: total cost including people, exit cost (data and IaC portability), identity integration, audit and residency, and roadmap dependence on one supplier.

## Where AI changes it

The agent market illustrates the vendor risk plainly. In one year, the three hyperscalers moved from previews to shipping provider-native operations agents — AWS DevOps Agent generally available on 31 March 2026, Microsoft's Azure SRE Agent documented as the AKS-native option, Google's Gemini Cloud Assist investigating GKE issues — while specialists raised heavily: Traversal USD 120 million at a USD 1 billion valuation, Resolve AI over USD 190 million including a USD 1.5 billion valuation in April 2026.[^aws-devops-agent-ga][^azure-sre-agent][^gcp-cloud-assist][^traversal-series-b][^resolve-sre1] A director buying an independent agent is betting it survives incumbent bundling; a director buying only the incumbent's agent is accepting narrower scope and lock-in. Datadog's approach — bundling Bits AI SRE into an observability contract — is the middle path.[^datadog-bits-sre]

## Research and frameworks

Vendor-neutral evaluation criteria for agents are not published. What exists: a market survey distinguishing closed agents, incumbents, telemetry substrates and open harnesses; and contract questions (data access, retention, model training on customer data, exit) that belong in the procurement checklist.[^ai-sre-market-map]

## Companies piloting

Vendor products are generally available; named enterprise purchases are not public. Treat "we are deploying an AI SRE" claims from vendors as unverified unless the customer is named.

## Funding and market

The pricing models in play are seats (incumbent observability), per-investigation and per-agent-second (specialists, and AWS DevOps Agent per secondary comparison).[^kubesense-ai-sre] Usage-based pricing makes cost forecasting harder and should be modelled before signature. Broader cost pressure continues: 76% of large enterprises spend more than USD 5 million per month on cloud.[^flexera-blog-2026]

## Expected in the next 3-4 months (to April 2027)

*Inference, not vendor commitments.*

- Expect consolidation: smaller AI operations tools get acquired or bundled.
- Procurement reviews add agent-specific clauses (data access, model training, audit logs, termination).
- Licence and SaaS cost lines keep growing in FinOps scope (90% and 64% of practitioners already manage them).[^finops-2026]

## Open questions

- What exit plan is realistic if an observability vendor's agent holds the operational context? Portability of runbooks and telemetry is untested.
- Who is liable when a bought agent's recommendation causes an outage? Public contracts do not say.

## Sources

[^cncf-platforms-whitepaper]: CNCF TAG App Delivery, "CNCF Platforms White Paper", https://tag-app-delivery.cncf.io/whitepapers/platforms/. Retrieved 2026-12-16 (primary).
[^platformeng-maturity-2026]: platformengineering.org (State of Platform Engineering Vol. 4), "Platform engineering maturity in 2026: What the data tells us", https://platformengineering.org/blog/platform-engineering-maturity-in-2026. Published 2026-01-13. Retrieved 2026-12-16 (research).
[^flexera-blog-2026]: Flexera, "Cloud cost management isn't just about cutting waste: What 5 years of Flexera's State of the Cloud data reveals", https://www.flexera.com/blog/finops/cloud-cost-management-trends/. Retrieved 2026-12-16 (secondary).
[^gartner-it-spending-2027]: Gartner, "Gartner Forecasts Worldwide IT Spending to Grow 15% in 2027, Totaling $7.35 Trillion", https://www.gartner.com/en/newsroom/press-releases/2026-10-21-gartner-forecasts-worldwide-it-spending-to-grow-15-percent-in-2027-totaling-7-point-35-trillion. Published 2026-10-21. Retrieved 2026-12-16 (secondary).
[^datadog-bits-sre]: Datadog, "Datadog Launches Bits AI SRE Agent to Resolve Incidents Faster", https://www.datadoghq.com/newsroom/press-releases/datadog-launches-bits-ai-sre-agent-to-resolve-incidents-faster/. Published 2025-12-02. Retrieved 2026-12-16 (primary).
[^resolve-sre1]: SiliconANGLE, "Resolve AI's SRE-1 model finds root causes of production alerts as AI agents go on call", https://siliconangle.com/2026/11/19/resolve-ais-sre-1-model-finds-root-causes-of-production-alerts-as-ai-agents-go-on-call/. Published 2026-11-19. Retrieved 2026-12-16 (secondary).
[^traversal-series-b]: Traversal, "We've Raised $120M to Close the Outer Loop of the SDLC with a Superintelligent AI SRE", https://www.traversal.com/blog/traversal-series-b-120-million-ai-sre. Published 2026-12-06. Retrieved 2026-12-16 (primary).
[^aws-devops-agent-ga]: AWS, "AWS DevOps Agent is now generally available", https://aws.amazon.com/about-aws/whats-new/2026/03/aws-devops-agent-generally-available/. Published 2026-03-31. Retrieved 2026-12-16 (primary).
[^azure-sre-agent]: Microsoft, "Azure SRE Agent documentation", https://learn.microsoft.com/en-us/azure/sre-agent/. Retrieved 2026-12-16 (primary).
[^gcp-cloud-assist]: Google Cloud, "Gemini Cloud Assist product page", https://cloud.google.com/products/gemini/cloud-assist. Retrieved 2026-12-16 (primary).
[^ai-sre-market-map]: Mezmo, "The 2026 AI SRE Market Map: Agents, Harnesses, and the Data Layer", https://www.mezmo.com/learn/the-2026-ai-sre-market-map-agents-harnesses-and-the-data-layer. Published 2026. Retrieved 2026-12-16 (secondary).
[^kubesense-ai-sre]: Kubesense, "Best AI SRE Tool for Kubernetes: EKS, GKE and AKS Compared", https://www.kubesense.ai/blog/best-ai-sre-tool-for-kubernetes/. Published 2026-11-30. Retrieved 2026-12-16 (secondary).
[^finops-2026]: FinOps Foundation / Linux Foundation, "State of FinOps Survey: AI Value and Skills Top Priorities as FinOps Matures Across Technology Value", https://www.linuxfoundation.org/press/state-of-finops-survey-ai-value-and-skills-top-priorities-as-finops-matures-across-technology-value-98-manage-ai-90-saas-64-licensing-48-data-center-1. Published 2026-02-19. Retrieved 2026-12-16 (research).

## Related pages

- `depends-on` → [platform-engineering](../capabilities/platform-engineering.md)
- `uses` → [finops](../capabilities/finops.md)
- `uses` → [leadership-budgeting-and-unit-economics](leadership-budgeting-and-unit-economics.md)
- `uses` → [leadership-multi-cloud](leadership-multi-cloud.md)
