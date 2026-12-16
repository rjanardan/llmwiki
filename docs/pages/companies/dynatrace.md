---
title: "Dynatrace"
type: Company
slug: dynatrace
summary: "Observability vendor with a long-running causal AI engine (Davis) and a newer agent layer on top of it."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [company, observability, ai-sre, vendor]
sources: [dynatrace-davis, ai-sre-market-map, datadog-bits-sre]
relations:
  - type: competes-with
    target: /pages/tools/datadog.md
  - type: uses
    target: /pages/capabilities/aiops.md
  - type: uses
    target: /pages/capabilities/observability.md
---

# Dynatrace

> Observability vendor with a long-running causal AI engine (Davis) and a newer agent layer on top of it.

## What it is

An observability platform whose differentiator is a causal AI engine, Davis, that correlates topology and telemetry to identify root causes.[^dynatrace-davis]

## Where AI sits in the product

Davis is pre-generative AIOps: correlation over a known topology. The 2025-2026 generation adds LLM agents on top, a combination the AI SRE market survey describes as incumbents shipping agents across their installed base.[^ai-sre-market-map][^datadog-bits-sre]

## Pilots and named customers

No named enterprise agent pilot found in the sources read.

## Funding and market

Public company; defends the telemetry data layer against agent-first entrants. The strategic question the market survey poses is whether the data layer or the harness captures the value.[^ai-sre-market-map]

## Next 3-4 months (to April 2027)

*Inference, not announcements.*

- Agent features priced inside existing observability contracts rather than as add-ons.
- Causal-graph grounding used as the accuracy claim against pure-LLM competitors.
- OpenTelemetry GenAI spans ingested as first-class telemetry.

## Open questions

- Does causal grounding measurably beat LLM-only diagnosis? No independent comparison found.
- How does an enterprise compare two agents on the same incidents?

## Sources

[^dynatrace-davis]: Dynatrace, "Dynatrace Davis AI product page", https://www.dynatrace.com/platform/artificial-intelligence/. Retrieved 2026-12-16 (primary).
[^ai-sre-market-map]: Mezmo, "The 2026 AI SRE Market Map: Agents, Harnesses, and the Data Layer", https://www.mezmo.com/learn/the-2026-ai-sre-market-map-agents-harnesses-and-the-data-layer. Published 2026. Retrieved 2026-12-16 (secondary).
[^datadog-bits-sre]: Datadog, "Datadog Launches Bits AI SRE Agent to Resolve Incidents Faster", https://www.datadoghq.com/newsroom/press-releases/datadog-launches-bits-ai-sre-agent-to-resolve-incidents-faster/. Published 2025-12-02. Retrieved 2026-12-16 (primary).

## Related pages

- `competes-with` → [datadog](../tools/datadog.md)
- `uses` → [aiops](../capabilities/aiops.md)
- `uses` → [observability](../capabilities/observability.md)
