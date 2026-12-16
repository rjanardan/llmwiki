---
title: "AIOps and agentic operations"
type: Capability
slug: aiops
summary: "Using machine learning and LLM agents to detect, correlate, diagnose and (cautiously) remediate operational problems."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [capability, aiops, ai, sre, observability]
sources: [datadog-bits-sre, resolve-sre1, aws-devops-agent-ga, gcp-cloud-assist, azure-sre-agent, ai-sre-market-map, dynatrace-davis, pagerduty-aiops, kubesense-ai-sre, traversal-series-b]
relations:
  - type: uses
    target: /pages/workflows/incident-response.md
  - type: uses
    target: /pages/tools/datadog.md
  - type: uses
    target: /pages/capabilities/observability.md
  - type: uses
    target: /pages/capabilities/site-reliability-engineering.md
---

# AIOps and agentic operations

> Using machine learning and LLM agents to detect, correlate, diagnose and (cautiously) remediate operational problems.

## What exists today

The older AIOps category meant anomaly detection, event correlation and noise reduction on alert streams; PagerDuty's AIOps features and Dynatrace's Davis engine are the long-running examples.[^pagerduty-aiops][^dynatrace-davis] The 2025-2026 shift is from statistical correlation to LLM agents that investigate with tools (query logs, read deployments, inspect cluster state) and produce a narrative root cause.

Shipped products as of December 2026: Datadog Bits AI SRE (general availability, 2 December 2025), AWS DevOps Agent (general availability, 31 March 2026), Gemini Cloud Assist investigations for GKE, Azure SRE Agent for AKS, plus focused startups.[^datadog-bits-sre][^aws-devops-agent-ga][^gcp-cloud-assist][^azure-sre-agent][^kubesense-ai-sre]

## Where AI changes it

The shared architecture is a reasoning loop over a tool interface (often MCP) plus the customer's telemetry. Differentiation is in the data layer and the harness, not in the model: a market survey argues no closed agent or incumbent yet combines an open harness with an optimised data layer.[^ai-sre-market-map]

What agents do well: collect context fast, correlate across signals, draft a timeline. What is unproven: safe remediation, and evaluation on incidents the vendor has not curated.

## Research in progress

Training on private incident data (Resolve's 27-billion-parameter SRE-1 model, reinforcement learning only, pass rate 6.9% to 38.8% on vendor incidents) is the strongest published technical result; it also shows how far from solved single-investigation is even on favourable evaluation.[^resolve-sre1] Standardised GenAI telemetry for agents (OpenTelemetry) is the other thread.

## Companies piloting

Salesforce dark-launch results with Resolve AI are the named enterprise data point.[^resolve-sre1] Vendor general availability implies broader production users, without public names.

## Funding and market

Traversal USD 120 million Series B at USD 1 billion (December 2026); Resolve AI more than USD 190 million raised including a USD 40 million extension at USD 1.5 billion in April 2026.[^traversal-series-b][^resolve-sre1]

## Expected in the next 3-4 months (to April 2027)

*Inference, not vendor commitments.*

- Pricing moves to usage-based per investigation or per agent-second.[^kubesense-ai-sre]
- First serious attempt at an independent incident benchmark; expect vendor friction over data access.
- Runbook-to-tool conversion becomes a migration service.
- Expect at least one hyperscaler agent to add write actions (restart, scale, rollback) behind explicit approval.

## Open questions

- How is agent accuracy measured on incidents outside the vendor's dataset?
- What is the liability position when an agent's recommendation causes harm? Contract language is not public.

## Sources

[^datadog-bits-sre]: Datadog, "Datadog Launches Bits AI SRE Agent to Resolve Incidents Faster", https://www.datadoghq.com/newsroom/press-releases/datadog-launches-bits-ai-sre-agent-to-resolve-incidents-faster/. Published 2025-12-02. Retrieved 2026-12-16 (primary).
[^resolve-sre1]: SiliconANGLE, "Resolve AI's SRE-1 model finds root causes of production alerts as AI agents go on call", https://siliconangle.com/2026/11/19/resolve-ais-sre-1-model-finds-root-causes-of-production-alerts-as-ai-agents-go-on-call/. Published 2026-11-19. Retrieved 2026-12-16 (secondary).
[^aws-devops-agent-ga]: AWS, "AWS DevOps Agent is now generally available", https://aws.amazon.com/about-aws/whats-new/2026/03/aws-devops-agent-generally-available/. Published 2026-03-31. Retrieved 2026-12-16 (primary).
[^gcp-cloud-assist]: Google Cloud, "Gemini Cloud Assist product page", https://cloud.google.com/products/gemini/cloud-assist. Retrieved 2026-12-16 (primary).
[^azure-sre-agent]: Microsoft, "Azure SRE Agent documentation", https://learn.microsoft.com/en-us/azure/sre-agent/. Retrieved 2026-12-16 (primary).
[^ai-sre-market-map]: Mezmo, "The 2026 AI SRE Market Map: Agents, Harnesses, and the Data Layer", https://www.mezmo.com/learn/the-2026-ai-sre-market-map-agents-harnesses-and-the-data-layer. Published 2026. Retrieved 2026-12-16 (secondary).
[^dynatrace-davis]: Dynatrace, "Dynatrace Davis AI product page", https://www.dynatrace.com/platform/artificial-intelligence/. Retrieved 2026-12-16 (primary).
[^pagerduty-aiops]: PagerDuty, "PagerDuty AIOps / Signal Intelligence product page", https://www.pagerduty.com/platform/signal-intelligence/. Retrieved 2026-12-16 (primary).
[^kubesense-ai-sre]: Kubesense, "Best AI SRE Tool for Kubernetes: EKS, GKE and AKS Compared", https://www.kubesense.ai/blog/best-ai-sre-tool-for-kubernetes/. Published 2026-11-30. Retrieved 2026-12-16 (secondary).
[^traversal-series-b]: Traversal, "We've Raised $120M to Close the Outer Loop of the SDLC with a Superintelligent AI SRE", https://www.traversal.com/blog/traversal-series-b-120-million-ai-sre. Published 2026-12-06. Retrieved 2026-12-16 (primary).

## Related pages

- `uses` → [incident-response](../workflows/incident-response.md)
- `uses` → [datadog](../tools/datadog.md)
- `uses` → [observability](observability.md)
- `uses` → [site-reliability-engineering](site-reliability-engineering.md)
