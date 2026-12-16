---
title: "Amazon Web Services (AWS)"
type: Company
slug: aws
summary: "Hyperscaler that shipped AWS DevOps Agent to general availability in March 2026 for incident investigation across AWS, multicloud and on-prem."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [company, cloud, ai-sre]
sources: [aws-devops-agent-ga, kubesense-ai-sre, cncf-survey-2025, ai-sre-market-map]
relations:
  - type: uses
    target: /pages/capabilities/kubernetes-platform.md
  - type: competes-with
    target: /pages/companies/google-cloud.md
  - type: competes-with
    target: /pages/companies/microsoft-azure.md
  - type: uses
    target: /pages/capabilities/aiops.md
---

# Amazon Web Services (AWS)

> Hyperscaler that shipped AWS DevOps Agent to general availability in March 2026 for incident investigation across AWS, multicloud and on-prem.

## What it is

The largest public cloud by revenue, with managed Kubernetes (Amazon Elastic Kubernetes Service), infrastructure-as-code services and an operations suite.

## Where AI sits in the product

AWS DevOps Agent reached general availability on 31 March 2026: positioned as an always-available operations teammate that investigates and prevents incidents, optimises reliability, and handles on-demand SRE tasks across AWS, multicloud and on-premises, with custom agent skills and investigation of Azure and on-premises applications added at general availability.[^aws-devops-agent-ga] It is a direct competitor to provider-native and standalone AI SRE products.[^kubesense-ai-sre]

## Pilots and named customers

No named customer was included in the general availability announcement read. Usage-based pricing (per agent-second) is reported by a secondary comparison, which is a useful hint about how buyers are metered.[^kubesense-ai-sre]

## Funding and market

Hyperscaler bundling is the main competitive threat to independent AI SRE vendors; the market survey describes incumbents shipping agents across the board.[^ai-sre-market-map]

## Next 3-4 months (to April 2027)

*Inference, not announcements.*

- Agent skills as a distribution channel (custom skills authored by customers and partners).
- Cost per investigation becomes a procurement comparison line.
- More coupling with the container service; CNCF's 2025 data puts Kubernetes production use at 82% overall, and AWS users are a large share of that.[^cncf-survey-2025]

## Open questions

- What write actions is the agent permitted? Not stated in the announcement read.
- How does the agent's custom-skills model affect audit?

## Sources

[^aws-devops-agent-ga]: AWS, "AWS DevOps Agent is now generally available", https://aws.amazon.com/about-aws/whats-new/2026/03/aws-devops-agent-generally-available/. Published 2026-03-31. Retrieved 2026-12-16 (primary).
[^kubesense-ai-sre]: Kubesense, "Best AI SRE Tool for Kubernetes: EKS, GKE and AKS Compared", https://www.kubesense.ai/blog/best-ai-sre-tool-for-kubernetes/. Published 2026-11-30. Retrieved 2026-12-16 (secondary).
[^cncf-survey-2025]: CNCF, "Kubernetes Established as the De Facto 'Operating System' for AI as Production Use Hits 82% in 2025 (CNCF Annual Cloud Native Survey)", https://www.cncf.io/announcements/2026/01/20/kubernetes-established-as-the-de-facto-operating-system-for-ai-as-production-use-hits-82-in-2025-cncf-annual-cloud-native-survey/. Published 2026-01-20. Retrieved 2026-12-16 (research).
[^ai-sre-market-map]: Mezmo, "The 2026 AI SRE Market Map: Agents, Harnesses, and the Data Layer", https://www.mezmo.com/learn/the-2026-ai-sre-market-map-agents-harnesses-and-the-data-layer. Published 2026. Retrieved 2026-12-16 (secondary).

## Related pages

- `uses` → [kubernetes-platform](../capabilities/kubernetes-platform.md)
- `competes-with` → [google-cloud](google-cloud.md)
- `competes-with` → [microsoft-azure](microsoft-azure.md)
- `uses` → [aiops](../capabilities/aiops.md)
