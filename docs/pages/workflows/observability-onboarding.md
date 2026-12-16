---
title: "Observability onboarding for a service"
type: Workflow
slug: observability-onboarding
summary: "Getting a new service to emit the right metrics, logs, traces and SLOs, with ownership and cost agreed up front."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [workflow, observability, sre, telemetry]
sources: [otel-docs, otel-genai, prometheus-docs, sre-book, datadog-bits-sre, cncf-survey-2025, platformeng-maturity-2026, dynatrace-davis, aws-devops-agent-ga, ai-sre-market-map]
relations:
  - type: depends-on
    target: /pages/capabilities/observability.md
  - type: uses
    target: /pages/tools/opentelemetry.md
  - type: uses
    target: /pages/tools/prometheus-and-grafana.md
  - type: follows
    target: /pages/workflows/provision-a-new-service.md
---

# Observability onboarding for a service

> Getting a new service to emit the right metrics, logs, traces and SLOs, with ownership and cost agreed up front.

## What exists today

Onboarding means four artefacts: instrumented telemetry (OpenTelemetry software development kits for traces, metrics and logs, or a vendor agent), dashboards bound to an ownership record, alert rules bound to service level objectives, and a retention and cost policy. Prometheus and Grafana are the default open-source pair for metrics and visualisation; OpenTelemetry is the vendor-neutral collection standard.[^otel-docs][^prometheus-docs]

Two persistent gaps. Teams instrument what is easy rather than what the service level objective needs, and telemetry cost is discovered after the bill arrives. Both are organisational: the platform team owns the pipeline, the service team owns the objective.[^sre-book]

## Where AI changes the workflow

Three uses with real traction:

1. **Instrumentation assistance.** Generating OpenTelemetry setup from code context and flagging missing spans. This is code generation with a verifiable test (does a trace appear?), so it is among the safer agent tasks.
2. **Alert and SLO drafting.** Proposing objectives and thresholds from historical behaviour, with the platform engineer approving. The failure mode is plausible-looking thresholds with no error-budget reasoning.
3. **Telemetry for AI workloads themselves.** OpenTelemetry's GenAI semantic conventions standardise model name, token counts and (opted in) prompt, completion and tool-call content, which lets a platform team see where latency and spend go inside a model call.[^otel-genai]

The uncomfortable part: agent-generated dashboards and alerts add to telemetry cost. Onboarding is where that cost has to be budgeted.

## Research in progress

GenAI semantic conventions are the main standards work in this area (span and metric naming for model calls, agents, tool invocations), with vendors beginning to emit and read them.[^otel-genai] Wider adoption data: 44% of organisations in the CNCF 2025 survey still do not run AI/ML workloads on Kubernetes, and only 7% deploy models daily, so AI-workload observability is early.[^cncf-survey-2025]

## Companies piloting

Observability vendors bundle agents that consume this telemetry: Datadog's Bits AI SRE, Dynatrace Davis, and cloud-provider agents.[^datadog-bits-sre][^dynatrace-davis][^aws-devops-agent-ga] The pilot question for a platform team is which agent gets read access to which telemetry, and that is a data-governance decision before it is a tooling decision.

## Funding and market

Observability incumbents are the likely winners of AI observability spend because they hold the data layer; the strategic risk they face is agents moving value to the layer that reasons over telemetry. The AI SRE market survey frames this as a contest between closed agents, incumbents, telemetry substrates and open harnesses.[^ai-sre-market-map]

## Expected in the next 3-4 months (to April 2027)

*Inference, not vendor commitments.*

- OpenTelemetry GenAI conventions move from development status toward stable for core spans; expect breaking-changes fatigue in instrumentation libraries.[^otel-genai]
- Platform teams add an "observability cost per service" line to onboarding templates.
- Alert-drafting assistants ship with an error-budget check rather than raw thresholds.

## Open questions

- Who owns an alert an agent created and nobody reviewed? Ownership must be assigned at creation, not after the page.
- How does a platform team measure the quality of agent-proposed SLOs? No accepted method found.

## Sources

[^otel-docs]: OpenTelemetry, "OpenTelemetry documentation", https://opentelemetry.io/docs/. Retrieved 2026-12-16 (primary).
[^otel-genai]: OpenTelemetry, "Inside the LLM Call: GenAI Observability with OpenTelemetry", https://opentelemetry.io/blog/2026/genai-observability/. Published 2026-05-14. Retrieved 2026-12-16 (primary).
[^prometheus-docs]: Prometheus (CNCF), "Prometheus overview", https://prometheus.io/docs/introduction/overview/. Retrieved 2026-12-16 (primary).
[^sre-book]: Google, "Site Reliability Engineering (book, table of contents)", https://sre.google/sre-book/table-of-contents/. Published 2016. Retrieved 2026-12-16 (primary).
[^datadog-bits-sre]: Datadog, "Datadog Launches Bits AI SRE Agent to Resolve Incidents Faster", https://www.datadoghq.com/newsroom/press-releases/datadog-launches-bits-ai-sre-agent-to-resolve-incidents-faster/. Published 2025-12-02. Retrieved 2026-12-16 (primary).
[^cncf-survey-2025]: CNCF, "Kubernetes Established as the De Facto 'Operating System' for AI as Production Use Hits 82% in 2025 (CNCF Annual Cloud Native Survey)", https://www.cncf.io/announcements/2026/01/20/kubernetes-established-as-the-de-facto-operating-system-for-ai-as-production-use-hits-82-in-2025-cncf-annual-cloud-native-survey/. Published 2026-01-20. Retrieved 2026-12-16 (research).
[^platformeng-maturity-2026]: platformengineering.org (State of Platform Engineering Vol. 4), "Platform engineering maturity in 2026: What the data tells us", https://platformengineering.org/blog/platform-engineering-maturity-in-2026. Published 2026-01-13. Retrieved 2026-12-16 (research).
[^dynatrace-davis]: Dynatrace, "Dynatrace Davis AI product page", https://www.dynatrace.com/platform/artificial-intelligence/. Retrieved 2026-12-16 (primary).
[^aws-devops-agent-ga]: AWS, "AWS DevOps Agent is now generally available", https://aws.amazon.com/about-aws/whats-new/2026/03/aws-devops-agent-generally-available/. Published 2026-03-31. Retrieved 2026-12-16 (primary).
[^ai-sre-market-map]: Mezmo, "The 2026 AI SRE Market Map: Agents, Harnesses, and the Data Layer", https://www.mezmo.com/learn/the-2026-ai-sre-market-map-agents-harnesses-and-the-data-layer. Published 2026. Retrieved 2026-12-16 (secondary).

## Related pages

- `depends-on` → [observability](../capabilities/observability.md)
- `uses` → [opentelemetry](../tools/opentelemetry.md)
- `uses` → [prometheus-and-grafana](../tools/prometheus-and-grafana.md)
- `follows` → [provision-a-new-service](provision-a-new-service.md)
