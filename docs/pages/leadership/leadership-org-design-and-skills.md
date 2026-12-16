---
title: "Organisation design, roles and skills"
type: Leadership
slug: leadership-org-design-and-skills
summary: "Platform team shape, the roles a director must staff, and what AI changes about skills and headcount."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [leadership, org-design, strategy, governance]
sources: [team-topologies, platformeng-maturity-2026, dora-2025, ai-sre-market-map, aws-devops-agent-ga, cncf-platforms-whitepaper, cncf-k8s-ready-for-ai, cncf-platform-maturity, datadog-bits-sre, cncf-survey-2025]
relations:
  - type: depends-on
    target: /pages/capabilities/platform-engineering.md
  - type: uses
    target: /pages/leadership/leadership-operating-model.md
  - type: uses
    target: /pages/leadership/leadership-ai-strategy.md
---

# Organisation design, roles and skills

> Platform team shape, the roles a director must staff, and what AI changes about skills and headcount.

## What exists today

Team Topologies is the shared vocabulary: stream-aligned, enabling, complicated-subsystem and platform teams, with three interaction modes (collaboration, X-as-a-Service, facilitating). A platform team offers capabilities as a service and uses facilitating mode to raise the capability of product teams, rather than doing their work for them.[^team-topologies] The CNCF Platforms White Paper adds the staffing implication: platform teams need product management, not only engineering, because the platform serves internal customers.[^cncf-platforms-whitepaper]

The realistic staffing picture is thinner than the model. 13.1% of surveyed organisations still run platform work as voluntary, unfunded assignment; the largest group (45.5%) has dedicated but reactive teams.[^platformeng-maturity-2026] Typical platform roles: platform product owner, platform engineers (build, release, infrastructure), SRE or reliability engineers, security engineers embedded or as a service, developer-experience and documentation, FinOps analyst, and increasingly an AI-platform engineer for accelerators and model serving.

## Where AI changes it

DORA's 2025 data (about 5,000 respondents) shows 90% of practitioners already use AI at work and more than 80% believe it improved their productivity, while 30% report little or no trust in AI-generated code; the same research links platform quality to realising AI value.[^dora-2025] The organisational consequence is not fewer platform engineers but a different mix: review capacity becomes the constraint, so judgement and review skill matter more than typing speed.

Two roles are emerging in the market data. Agent supervision: reliability teams adopting investigation agents report moving from triage to supervising recommendations (vendor-reported figures, and a survey claiming more than half of SRE teams plan agentic deployment within 12 months).[^ai-sre-market-map] AI-platform engineering: accelerator scheduling, model serving and evaluation gates, which platform teams in 35% of surveyed organisations did not yet orchestrate in one 2025 survey.[^cncf-k8s-ready-for-ai]

## Research and frameworks

Team Topologies' interaction modes and the CNCF maturity model's "investment" and "interfaces" dimensions are the two instruments for diagnosing structure before hiring.[^team-topologies][^cncf-platform-maturity]

## Companies piloting

Cloud providers publish agent products that change on-call work, with general availability at AWS and Datadog and vendor documentation at others.[^aws-devops-agent-ga][^datadog-bits-sre] Named organisational redesigns around agents were not found in public sources.

## Funding and market

Compensation and headcount benchmarks for platform roles are not collected in this wiki's sources; treat claims of "AI replaces the platform team" as unverified. The measurable demand signal is that platform capability gaps, not salaries, block AI adoption: 44% of organisations in the 2025 CNCF survey ran no AI/ML workloads on Kubernetes.[^cncf-survey-2025]

## Expected in the next 3-4 months (to April 2027)

*Inference, not vendor commitments.*

- Job descriptions for SRE and platform roles start naming agent supervision and evaluation.
- Expect the first credible public studies on review capacity as the bottleneck when code volume rises.
- Platform product management gains visibility as the role that makes adoption work.

## Open questions

- Which platform capabilities should be centralised when agents can act across them?
- How do you assess an engineer's skill with agent tooling in hiring? No accepted method.

## Sources

[^team-topologies]: Team Topologies (Skelton and Pais), "Team Topologies: key concepts", https://teamtopologies.com/key-concepts. Retrieved 2026-12-16 (primary).
[^platformeng-maturity-2026]: platformengineering.org (State of Platform Engineering Vol. 4), "Platform engineering maturity in 2026: What the data tells us", https://platformengineering.org/blog/platform-engineering-maturity-in-2026. Published 2026-01-13. Retrieved 2026-12-16 (research).
[^dora-2025]: Google Cloud (DORA), "Announcing the 2025 DORA Report: State of AI-Assisted Software Development", https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report. Published 2025-09-23. Retrieved 2026-12-16 (research).
[^ai-sre-market-map]: Mezmo, "The 2026 AI SRE Market Map: Agents, Harnesses, and the Data Layer", https://www.mezmo.com/learn/the-2026-ai-sre-market-map-agents-harnesses-and-the-data-layer. Published 2026. Retrieved 2026-12-16 (secondary).
[^aws-devops-agent-ga]: AWS, "AWS DevOps Agent is now generally available", https://aws.amazon.com/about-aws/whats-new/2026/03/aws-devops-agent-generally-available/. Published 2026-03-31. Retrieved 2026-12-16 (primary).
[^cncf-platforms-whitepaper]: CNCF TAG App Delivery, "CNCF Platforms White Paper", https://tag-app-delivery.cncf.io/whitepapers/platforms/. Retrieved 2026-12-16 (primary).
[^cncf-k8s-ready-for-ai]: CNCF (Vultr), "Your Kubernetes platform is ready for containers. Is it ready for AI?", https://www.cncf.io/blog/2026/08/28/your-kubernetes-platform-is-ready-for-containers-is-it-ready-for-ai/. Published 2026-08-28. Retrieved 2026-12-16 (secondary).
[^cncf-platform-maturity]: CNCF TAG App Delivery, "Platform Engineering Maturity Model", https://tag-app-delivery.cncf.io/whitepapers/platform-eng-maturity-model/. Retrieved 2026-12-16 (primary).
[^datadog-bits-sre]: Datadog, "Datadog Launches Bits AI SRE Agent to Resolve Incidents Faster", https://www.datadoghq.com/newsroom/press-releases/datadog-launches-bits-ai-sre-agent-to-resolve-incidents-faster/. Published 2025-12-02. Retrieved 2026-12-16 (primary).
[^cncf-survey-2025]: CNCF, "Kubernetes Established as the De Facto 'Operating System' for AI as Production Use Hits 82% in 2025 (CNCF Annual Cloud Native Survey)", https://www.cncf.io/announcements/2026/01/20/kubernetes-established-as-the-de-facto-operating-system-for-ai-as-production-use-hits-82-in-2025-cncf-annual-cloud-native-survey/. Published 2026-01-20. Retrieved 2026-12-16 (research).

## Related pages

- `depends-on` → [platform-engineering](../capabilities/platform-engineering.md)
- `uses` → [leadership-operating-model](leadership-operating-model.md)
- `uses` → [leadership-ai-strategy](leadership-ai-strategy.md)
