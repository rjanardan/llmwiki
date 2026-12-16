---
title: "PagerDuty"
type: Company
slug: pagerduty
summary: "Incident response and on-call platform that has extended AIOps features into agent-assisted triage."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [company, incident, aiops, vendor]
sources: [pagerduty-aiops, datadog-bits-sre, resolve-sre1]
relations:
  - type: competes-with
    target: /pages/companies/resolve-ai.md
  - type: uses
    target: /pages/capabilities/aiops.md
  - type: uses
    target: /pages/workflows/incident-response.md
---

# PagerDuty

> Incident response and on-call platform that has extended AIOps features into agent-assisted triage.

## What it is

The incumbent on-call and incident response platform: alert routing, escalation policies, incident coordination and postmortem workflows.[^pagerduty-aiops]

## Where AI sits in the product

PagerDuty's AIOps features focus on noise reduction, event correlation and triage assistance on top of the alert stream.[^pagerduty-aiops] The agentic wave puts investigation products (Datadog Bits AI SRE, Resolve AI) next to it rather than inside it, which puts PagerDuty in the position of being the paging layer that agents page into or act through.[^datadog-bits-sre][^resolve-sre1]

## Pilots and named customers

No named agent pilot found in sources read.

## Funding and market

Public company; the risk is disintermediation if an investigation agent also handles notification and escalation.

## Next 3-4 months (to April 2027)

*Inference, not announcements.*

- Agent-to-incident integration: an agent opens, updates and closes incidents through public interfaces.
- Triage summaries attached to incidents as structured context.
- Expect partnerships with AI SRE vendors rather than pure competition.

## Open questions

- Does the incident record become the audit trail for agent actions?
- Who owns the postmortem narrative when an agent drafted it?

## Sources

[^pagerduty-aiops]: PagerDuty, "PagerDuty AIOps / Signal Intelligence product page", https://www.pagerduty.com/platform/signal-intelligence/. Retrieved 2026-12-16 (primary).
[^datadog-bits-sre]: Datadog, "Datadog Launches Bits AI SRE Agent to Resolve Incidents Faster", https://www.datadoghq.com/newsroom/press-releases/datadog-launches-bits-ai-sre-agent-to-resolve-incidents-faster/. Published 2025-12-02. Retrieved 2026-12-16 (primary).
[^resolve-sre1]: SiliconANGLE, "Resolve AI's SRE-1 model finds root causes of production alerts as AI agents go on call", https://siliconangle.com/2026/11/19/resolve-ais-sre-1-model-finds-root-causes-of-production-alerts-as-ai-agents-go-on-call/. Published 2026-11-19. Retrieved 2026-12-16 (secondary).

## Related pages

- `competes-with` → [resolve-ai](resolve-ai.md)
- `uses` → [aiops](../capabilities/aiops.md)
- `uses` → [incident-response](../workflows/incident-response.md)
