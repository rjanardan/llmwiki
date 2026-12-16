---
title: "OpenTelemetry"
type: Tool
slug: opentelemetry
summary: "Vendor-neutral instrumentation standard for traces, metrics, logs and now GenAI spans and metrics."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [tool, observability, telemetry, ai]
sources: [otel-docs, otel-genai, datadog-bits-sre]
relations:
  - type: used-by
    target: /pages/capabilities/observability.md
  - type: used-by
    target: /pages/workflows/observability-onboarding.md
  - type: used-by
    target: /pages/workflows/ai-workload-onboarding.md
---

# OpenTelemetry

> Vendor-neutral instrumentation standard for traces, metrics, logs and now GenAI spans and metrics.

## What it is

A set of software development kits, an collector and semantic conventions for producing telemetry that any backend can consume. GenAI semantic conventions standardise model name, token counts, agent and tool spans, with prompt and completion content opt-in.[^otel-docs][^otel-genai]

## How AI changes it

OpenTelemetry is where AI's own observability gets standardised: request and tool-call spans per model invocation, latency attribution inside an agent loop, token counters that support cost attribution.[^otel-genai] It also gives operational agents a standard trace format to read.

## Research in progress

GenAI semantic conventions are in active development as of late 2026, with content capture behind opt-in because of privacy.[^otel-genai]

## Companies piloting

Vendors emit and read these conventions (Datadog among them); the standards work is open and vendor-neutral.[^datadog-bits-sre]

## Funding and market

Open standard under CNCF; commercial value accrues to the backends.

## Next 3-4 months (to April 2027)

*Inference.*

- Core GenAI span attributes stabilise; instrumentation libraries churn.
- More agent frameworks emit conventions natively.
- Cost attribution per model and per tool call becomes a standard dashboard.

## Open questions

- What is the stable retention policy for prompt content?
- Will agent traces become evaluation datasets?

## Sources

[^otel-docs]: OpenTelemetry, "OpenTelemetry documentation", https://opentelemetry.io/docs/. Retrieved 2026-12-16 (primary).
[^otel-genai]: OpenTelemetry, "Inside the LLM Call: GenAI Observability with OpenTelemetry", https://opentelemetry.io/blog/2026/genai-observability/. Published 2026-05-14. Retrieved 2026-12-16 (primary).
[^datadog-bits-sre]: Datadog, "Datadog Launches Bits AI SRE Agent to Resolve Incidents Faster", https://www.datadoghq.com/newsroom/press-releases/datadog-launches-bits-ai-sre-agent-to-resolve-incidents-faster/. Published 2025-12-02. Retrieved 2026-12-16 (primary).

## Related pages

- `used-by` → [observability](../capabilities/observability.md)
- `used-by` → [observability-onboarding](../workflows/observability-onboarding.md)
- `used-by` → [ai-workload-onboarding](../workflows/ai-workload-onboarding.md)
