---
title: "Incident response"
type: Workflow
slug: incident-response
summary: "Detect, page, triage, mitigate, communicate, review: the on-call loop and where agents are being placed in it."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [workflow, incident, sre, aiops]
sources: [datadog-bits-sre, datadog-sre-page, resolve-sre1, traversal-series-b, aws-devops-agent-ga, gcp-cloud-assist, azure-sre-agent, kubesense-ai-sre, ai-sre-market-map, splunk-downtime, sre-book, dynatrace-davis, pagerduty-aiops]
relations:
  - type: depends-on
    target: /pages/capabilities/site-reliability-engineering.md
  - type: uses
    target: /pages/tools/datadog.md
  - type: uses
    target: /pages/capabilities/aiops.md
  - type: uses
    target: /pages/workflows/observability-onboarding.md
  - type: follows
    target: /pages/workflows/change-management.md
---


> Detect, page, triage, mitigate, communicate, review: the on-call loop and where agents are being placed in it.

## What exists today

The loop is: alert fires, on-call acknowledges, triages across dashboards, logs and traces, mitigates (rollback, feature flag, failover, scale), communicates status, then writes a review. The disciplines come from the Site Reliability Engineering book (service level objectives, error budgets, blameless review).[^sre-book] Tooling is split across alerting and paging (PagerDuty), telemetry (Datadog, Dynatrace, Grafana), and runbooks stored separately, which is why mean time to resolution is dominated by context gathering rather than by the fix.

The cost is large and vendor-estimated: unplanned outages were put at USD 600 billion across Global 2000 companies in 2026, up 50% in two years, a figure cited by Traversal from a Splunk report whose full text is gated.[^splunk-downtime][^traversal-series-b]

## Where AI changes the workflow

The agent is placed at triage and context assembly. Datadog's Bits AI SRE, generally available since 2 December 2025, investigates alerts using telemetry, architecture and organisational context and surfaces a root cause for review.[^datadog-bits-sre][^datadog-sre-page] Resolve AI's SRE-1 is a 27 billion-parameter open-weights model trained with reinforcement learning on incident investigations: the company reports the single-investigation pass rate rising from 6.9% to 38.8% on its own evaluation, and up to 80% of paged alerts handled by its Primary On-call service without escalation. Salesforce is named as a dark-launch tester that saw over 70% of one team's paging alerts closed without waking an engineer; these are company-reported numbers on company-chosen incidents.[^resolve-sre1]

Cloud providers ship equivalents: AWS DevOps Agent (GA March 2026), Gemini Cloud Assist investigations on Google Kubernetes Engine, and Azure SRE Agent, compared in vendor-adjacent write-ups.[^aws-devops-agent-ga][^gcp-cloud-assist][^azure-sre-agent][^kubesense-ai-sre]

The honest limits: these systems are evaluated on the vendor's own incident set, with no shared benchmark; and the metric that matters is not "diagnosis accuracy" but whether the mitigation was safe. Keep a human on the mitigation approval until an operator publishes a controlled trial.

## Research in progress

Training separate small models on incident traces (Resolve's RL result) is the active research direction, because incident data is private and general-purpose models lack it.[^resolve-sre1] The second direction is the data layer: an AI SRE is only as good as the telemetry graph it reasons over, and one market survey argues no vendor yet pairs an open agent harness with an optimised data layer.[^ai-sre-market-map] A third is standardisation of agent spans and tool calls through GenAI semantic conventions in OpenTelemetry, which would make agent behaviour auditable.

## Companies piloting

Named or company-reported pilots: Salesforce (CRM Analytics team, dark launch, Resolve AI).[^resolve-sre1] Datadog's Bits AI SRE is on general availability, which implies paying production users.[^datadog-bits-sre] A survey cited by Mezmo claims more than half of reliability teams plan to deploy agentic AI in production within 12 months, more than double the previous year, on SRE Report 2026 data.[^ai-sre-market-map]

## Funding and market

This is the most heavily funded workflow in the wiki. Traversal raised a USD 120 million Series B at a USD 1 billion valuation in December 2026, co-led by Kleiner Perkins, Redpoint Ventures and Khosla Ventures.[^traversal-series-b] Resolve AI has raised more than USD 190 million, including a USD 40 million extension in April 2026 at a USD 1.5 billion valuation.[^resolve-sre1] Incumbents are bundling rather than pricing separately: Bits AI SRE, Dynatrace Davis, PagerDuty AIOps.[^datadog-bits-sre][^dynatrace-davis][^pagerduty-aiops]

## Expected in the next 3-4 months (to April 2027)

*Inference, not vendor commitments.*

- Pricing normalises around usage (per investigation, per agent-second) rather than per seat; AWS DevOps Agent is already quoted per agent-second.[^kubesense-ai-sre]
- Expect a published benchmark attempt for AI incident triage using a shared set of incidents; without one, vendor percentages stay incomparable.
- Runbook-to-agent conversion becomes a migration product: teams will need their runbooks readable as tool calls.
- First enterprise procurement policies naming which actions an on-call agent may take unattended.

## Open questions

- What is the false-confidence rate when an agent gives a wrong root cause? Not reported in any source read.
- Should agent-investigated incidents be logged as assistance or as an actor in the review record? No convention found.

## Sources

[^datadog-bits-sre]: Datadog, "Datadog Launches Bits AI SRE Agent to Resolve Incidents Faster", <https://www.datadoghq.com/newsroom/press-releases/datadog-launches-bits-ai-sre-agent-to-resolve-incidents-faster/>. Published 2025-12-02. Retrieved 2026-12-16 (primary).
[^datadog-sre-page]: Datadog, "Bits AI SRE product page", <https://www.datadoghq.com/product/ai/bits-investigation/>. Retrieved 2026-12-16 (primary).
[^resolve-sre1]: SiliconANGLE, "Resolve AI's SRE-1 model finds root causes of production alerts as AI agents go on call", <https://siliconangle.com/2026/11/19/resolve-ais-sre-1-model-finds-root-causes-of-production-alerts-as-ai-agents-go-on-call/>. Published 2026-11-19. Retrieved 2026-12-16 (secondary).
[^traversal-series-b]: Traversal, "We've Raised $120M to Close the Outer Loop of the SDLC with a Superintelligent AI SRE", <https://www.traversal.com/blog/traversal-series-b-120-million-ai-sre>. Published 2026-12-06. Retrieved 2026-12-16 (primary).
[^aws-devops-agent-ga]: AWS, "AWS DevOps Agent is now generally available", <https://aws.amazon.com/about-aws/whats-new/2026/03/aws-devops-agent-generally-available/>. Published 2026-03-31. Retrieved 2026-12-16 (primary).
[^gcp-cloud-assist]: Google Cloud, "Gemini Cloud Assist product page", <https://cloud.google.com/products/gemini/cloud-assist>. Retrieved 2026-12-16 (primary).
[^azure-sre-agent]: Microsoft, "Azure SRE Agent documentation", <https://learn.microsoft.com/en-us/azure/sre-agent/>. Retrieved 2026-12-16 (primary).
[^kubesense-ai-sre]: Kubesense, "Best AI SRE Tool for Kubernetes: EKS, GKE and AKS Compared", <https://www.kubesense.ai/blog/best-ai-sre-tool-for-kubernetes/>. Published 2026-11-30. Retrieved 2026-12-16 (secondary).
[^ai-sre-market-map]: Mezmo, "The 2026 AI SRE Market Map: Agents, Harnesses, and the Data Layer", <https://www.mezmo.com/learn/the-2026-ai-sre-market-map-agents-harnesses-and-the-data-layer>. Published 2026. Retrieved 2026-12-16 (secondary).
[^splunk-downtime]: Splunk (via Traversal citation; gated PDF not read), "The Hidden Costs of Downtime (2026)", <https://www.splunk.com/en_us/pdfs/gated/ebooks/the-hidden-costs-of-downtime-2026.pdf>. Published 2026. Retrieved 2026-12-16 (secondary).
[^sre-book]: Google, "Site Reliability Engineering (book, table of contents)", <https://sre.google/sre-book/table-of-contents/>. Published 2016. Retrieved 2026-12-16 (primary).
[^dynatrace-davis]: Dynatrace, "Dynatrace Davis AI product page", <https://www.dynatrace.com/platform/artificial-intelligence/>. Retrieved 2026-12-16 (primary).
[^pagerduty-aiops]: PagerDuty, "PagerDuty AIOps / Signal Intelligence product page", <https://www.pagerduty.com/platform/signal-intelligence/>. Retrieved 2026-12-16 (primary).

## Related pages

- `depends-on` → [site-reliability-engineering](../capabilities/site-reliability-engineering.md)
- `uses` → [datadog](../tools/datadog.md)
- `uses` → [aiops](../capabilities/aiops.md)
- `uses` → [observability-onboarding](observability-onboarding.md)
- `follows` → [change-management](change-management.md)
