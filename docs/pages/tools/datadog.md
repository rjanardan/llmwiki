---
title: "Datadog"
type: Tool
slug: datadog
summary: "Observability platform whose Bits AI SRE agent investigates alerts using telemetry, architecture and organisational context."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [tool, observability, ai-sre, vendor]
sources: [datadog-bits-sre, datadog-sre-page, ai-sre-market-map, otel-genai]
relations:
  - type: used-by
    target: /pages/capabilities/observability.md
  - type: used-by
    target: /pages/workflows/incident-response.md
  - type: used-by
    target: /pages/capabilities/aiops.md
---

# Datadog

> Observability platform whose Bits AI SRE agent investigates alerts using telemetry, architecture and organisational context.

## What it is

A software-as-a-service observability platform covering metrics, logs, traces, security and incident tooling.[^datadog-sre-page]

## How AI changes it

Bits AI SRE reached general availability on 2 December 2025: an agent aware of telemetry, architecture and organisational context that investigates alerts and surfaces a root cause for engineers.[^datadog-bits-sre] This is the incumbent-bundling pattern: the agent is included in the observability platform rather than sold as a separate product, which pressures standalone AI SRE startups on price.[^ai-sre-market-map]

## Research in progress

The data layer is the differentiator; Datadog's advantage is telemetry it already stores. GenAI semantic conventions will determine how much agent-loop telemetry flows in this way.[^otel-genai]

## Companies piloting

General availability implies paying production users; named customers were not in the announcement read.

## Funding and market

A public company defending its data layer against agents built elsewhere; the market survey frames the contest as agents versus telemetry substrates.[^ai-sre-market-map]

## Next 3-4 months (to April 2027)

*Inference.*

- Usage-based pricing experiments for agent investigations.
- Finer permission scoping for what an agent can read.
- Cross-vendor agent-trace ingestion via OpenTelemetry.

## Open questions

- Does bundling win against specialist accuracy? Unresolved.
- How does an enterprise compare accuracy across vendors without a shared benchmark?

## Sources

[^datadog-bits-sre]: Datadog, "Datadog Launches Bits AI SRE Agent to Resolve Incidents Faster", https://www.datadoghq.com/newsroom/press-releases/datadog-launches-bits-ai-sre-agent-to-resolve-incidents-faster/. Published 2025-12-02. Retrieved 2026-12-16 (primary).
[^datadog-sre-page]: Datadog, "Bits AI SRE product page", https://www.datadoghq.com/product/ai/bits-investigation/. Retrieved 2026-12-16 (primary).
[^ai-sre-market-map]: Mezmo, "The 2026 AI SRE Market Map: Agents, Harnesses, and the Data Layer", https://www.mezmo.com/learn/the-2026-ai-sre-market-map-agents-harnesses-and-the-data-layer. Published 2026. Retrieved 2026-12-16 (secondary).
[^otel-genai]: OpenTelemetry, "Inside the LLM Call: GenAI Observability with OpenTelemetry", https://opentelemetry.io/blog/2026/genai-observability/. Published 2026-05-14. Retrieved 2026-12-16 (primary).

## Related pages

- `used-by` → [observability](../capabilities/observability.md)
- `used-by` → [incident-response](../workflows/incident-response.md)
- `used-by` → [aiops](../capabilities/aiops.md)
