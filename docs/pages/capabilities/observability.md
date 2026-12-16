---
title: "Observability"
type: Capability
slug: observability
summary: "Metrics, logs, traces and profiles wired so that questions about production can be answered with evidence."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [capability, observability, telemetry]
sources: [otel-docs, prometheus-docs, sre-book, otel-genai, cncf-survey-2025, datadog-bits-sre, dynatrace-davis, ai-sre-market-map]
relations:
  - type: uses
    target: /pages/tools/opentelemetry.md
  - type: uses
    target: /pages/tools/prometheus-and-grafana.md
  - type: uses
    target: /pages/workflows/observability-onboarding.md
  - type: uses
    target: /pages/tools/datadog.md
---


> Metrics, logs, traces and profiles wired so that questions about production can be answered with evidence.

## What exists today

Three signals and a standard: metrics (Prometheus as the default open-source store and query language), logs (anywhere from files to a managed lake), and traces (OpenTelemetry as the vendor-neutral software development kit and collector), plus profiles in mature shops.[^prometheus-docs][^otel-docs] Service level objectives are the organising concept: the Site Reliability Engineering book defines reliability in terms of the objectives a service promises.[^sre-book]

The persistent problems are cost (cardinality and retention) and context (the telemetry does not know which service and owner it belongs to). Both get worse with AI workloads, where a single request fans out into many model calls and tool invocations.

## Where AI changes it

Observability is both a tool for AI and a subject of it:

- **AI as consumer.** Operational agents read telemetry to investigate; Datadog's Bits AI SRE is the reference product.[^datadog-bits-sre]
- **AI as telemetry subject.** OpenTelemetry's GenAI semantic conventions give standard spans and metrics for model calls, token counts, tool calls and agent steps, with prompt and completion content opt-in as events.[^otel-genai]

The result is a convergence: the same pipeline serves human dashboards, agent investigation and AI cost attribution.

## Research in progress

Semantic conventions for GenAI are the main standards work; status is development for much of the domain as of late 2026.[^otel-genai] The secondary research question is evaluation: what "correct" means for an agent's diagnosis, and whether traces can be replayed as regression tests.

## Companies piloting

Observability vendors have shipped agents on general availability (Datadog) or as long-standing AI features (Dynatrace Davis).[^datadog-bits-sre][^dynatrace-davis] Enterprises consuming them are the paying customers behind those launches; named deployments are rare in public sources.

## Funding and market

The data layer is the moat: agents are cheap to build, telemetry storage and correlation are not. This is why the AI SRE market survey expects incumbents to defend by bundling.[^ai-sre-market-map]

## Expected in the next 3-4 months (to April 2027)

*Inference, not vendor commitments.*

- GenAI span conventions move toward stable for core attributes; instrumentation libraries churn in the meantime.[^otel-genai]
- Cost-per-signal reporting becomes a platform deliverable, not a vendor extra.
- Expect "telemetry readable by agents" to become a procurement requirement.

## Open questions

- How much prompt and completion content can be stored before privacy rules forbid it? Per-company; the conventions make it opt-in for this reason.
- Do agent investigations need their own telemetry retention policy?

## Sources

[^otel-docs]: OpenTelemetry, "OpenTelemetry documentation", <https://opentelemetry.io/docs/>. Retrieved 2026-12-16 (primary).
[^prometheus-docs]: Prometheus (CNCF), "Prometheus overview", <https://prometheus.io/docs/introduction/overview/>. Retrieved 2026-12-16 (primary).
[^sre-book]: Google, "Site Reliability Engineering (book, table of contents)", <https://sre.google/sre-book/table-of-contents/>. Published 2016. Retrieved 2026-12-16 (primary).
[^otel-genai]: OpenTelemetry, "Inside the LLM Call: GenAI Observability with OpenTelemetry", <https://opentelemetry.io/blog/2026/genai-observability/>. Published 2026-05-14. Retrieved 2026-12-16 (primary).
[^cncf-survey-2025]: CNCF, "Kubernetes Established as the De Facto 'Operating System' for AI as Production Use Hits 82% in 2025 (CNCF Annual Cloud Native Survey)", <https://www.cncf.io/announcements/2026/01/20/kubernetes-established-as-the-de-facto-operating-system-for-ai-as-production-use-hits-82-in-2025-cncf-annual-cloud-native-survey/>. Published 2026-01-20. Retrieved 2026-12-16 (research).
[^datadog-bits-sre]: Datadog, "Datadog Launches Bits AI SRE Agent to Resolve Incidents Faster", <https://www.datadoghq.com/newsroom/press-releases/datadog-launches-bits-ai-sre-agent-to-resolve-incidents-faster/>. Published 2025-12-02. Retrieved 2026-12-16 (primary).
[^dynatrace-davis]: Dynatrace, "Dynatrace Davis AI product page", <https://www.dynatrace.com/platform/artificial-intelligence/>. Retrieved 2026-12-16 (primary).
[^ai-sre-market-map]: Mezmo, "The 2026 AI SRE Market Map: Agents, Harnesses, and the Data Layer", <https://www.mezmo.com/learn/the-2026-ai-sre-market-map-agents-harnesses-and-the-data-layer>. Published 2026. Retrieved 2026-12-16 (secondary).

## Related pages

- `uses` → [opentelemetry](../tools/opentelemetry.md)
- `uses` → [prometheus-and-grafana](../tools/prometheus-and-grafana.md)
- `uses` → [observability-onboarding](../workflows/observability-onboarding.md)
- `uses` → [datadog](../tools/datadog.md)
