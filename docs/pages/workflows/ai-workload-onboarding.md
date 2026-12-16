---
title: "AI workload onboarding (models and GPUs on the platform)"
type: Workflow
slug: ai-workload-onboarding
summary: "Putting inference services, training jobs and GPU-backed workloads through the same platform path as any other service."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [workflow, ai, gpu, kubernetes, platform]
sources: [cncf-survey-2025, cncf-heterogeneous, cncf-k8s-ready-for-ai, k8s-wg-device-management, otel-genai, finops-2026, ai-sre-market-map, cncf-meta-kargo, cncf-platform-maturity]
relations:
  - type: depends-on
    target: /pages/capabilities/kubernetes-platform.md
  - type: uses
    target: /pages/tools/kubernetes.md
  - type: follows
    target: /pages/workflows/application-lifecycle.md
  - type: uses
    target: /pages/workflows/observability-onboarding.md
  - type: uses
    target: /pages/workflows/capacity-planning.md
---

# AI workload onboarding (models and GPUs on the platform)

> Putting inference services, training jobs and GPU-backed workloads through the same platform path as any other service.

## What exists today

The platform path for an AI service: request the workload type (inference endpoint, batch job, training run, notebook), get the right node pool or device allocation, routing and autoscaling, a model registry entry, an evaluation gate, telemetry, and a cost allocation. On Kubernetes the primitives are jobs and custom resources for training, deployments or serving runtimes for inference, and increasingly Dynamic Resource Allocation for accelerators — DRA graduated to general availability and is the working group's answer to requesting GPUs, TPUs and network interfaces with attributes rather than integer counts.[^k8s-wg-device-management]

The adoption gap is the headline: 66% of organisations hosting generative AI models use Kubernetes for some or all inference, but only 7% deploy models daily and 44% run no AI/ML workloads on Kubernetes at all.[^cncf-survey-2025] A 2025 survey cited by CNCF found 35% of platform teams still do not orchestrate AI workloads.[^cncf-k8s-ready-for-ai]

## Where AI changes the workflow

AI workloads are the ones being onboarded, and agents help at three steps:

- **Right-sizing and placement.** Reading the model's memory footprint, concurrency targets and token throughput to propose node shape, replica count and autoscaling policy, then reconciling with the accelerator inventory. CNCF's heterogeneous-pipeline argument is the basis: CPU preprocessing and postprocessing sit either side of the GPU, so bottlenecks move.[^cncf-heterogeneous]
- **Evaluation gating.** Requiring a scored evaluation before promotion; the gate is a script, so an agent can run it and summarise the delta.
- **Telemetry and cost.** GenAI semantic conventions give standard span attributes for model calls and tool invocations, which makes per-model and per-team cost attribution possible without bespoke instrumentation.[^otel-genai]

An honest caution: platform teams should not onboard a model just because a vendor's agent can. Model lifecycle has its own risk profile (evaluation, drift, prompt injection) that the container platform's controls do not cover.

## Research in progress

Three active lines: DRA and device sharing (Kubernetes working group); GenAI observability semantic conventions (OpenTelemetry); and agent-run evaluation harnesses. Cost research is thinner: inference prices fell sharply through 2025-2026 (USD 0.10 to USD 2.50 per million tokens by February 2026 in one compilation), so capacity plans built on older unit prices are wrong.[^ai-sre-market-map]

## Companies piloting

Cloud providers bundle managed inference on their Kubernetes services and AI platform offerings; those are productised paths rather than enterprise case studies. The verifiable enterprise signal is the Meta GitOps work across about 100 clusters described as supporting AI research and inference, though it is about application delivery rather than model onboarding.[^cncf-meta-kargo]

## Funding and market

AI platform spend dominates the FinOps agenda: 98% of surveyed practitioners manage AI spend, up from 31% two years earlier.[^finops-2026] The platform-engineering market projection of USD 7.30 billion for 2026 is the conservative frame for this segment; AI infrastructure spend sits outside it.

## Expected in the next 3-4 months (to April 2027)

*Inference, not vendor commitments.*

- DRA-based GPU request templates appear in at least one major Kubernetes distribution's default add-ons.[^k8s-wg-device-management]
- Inference request-level metrics (tokens per second, queue wait, time to first token) become standard on platform dashboards via GenAI conventions.[^otel-genai]
- An evaluation-gate template for model promotion ships in a platform reference architecture.
- Expect "AI workload onboarding" to appear as a named workflow in platform maturity assessments; it is not in the current model.[^cncf-platform-maturity]

## Open questions

- What is the platform team's responsibility boundary for model quality versus the ML team's? Undefined.
- Should training jobs and inference services share a namespace and quota model? Practice varies; no guidance found.

## Sources

[^cncf-survey-2025]: CNCF, "Kubernetes Established as the De Facto 'Operating System' for AI as Production Use Hits 82% in 2025 (CNCF Annual Cloud Native Survey)", https://www.cncf.io/announcements/2026/01/20/kubernetes-established-as-the-de-facto-operating-system-for-ai-as-production-use-hits-82-in-2025-cncf-annual-cloud-native-survey/. Published 2026-01-20. Retrieved 2026-12-16 (research).
[^cncf-heterogeneous]: CNCF (Vultr), "CPU + GPU: Why AI platform engineering is a heterogeneous infrastructure problem", https://www.cncf.io/blog/2026/09/04/cpu-gpu-why-ai-platform-engineering-is-a-heterogeneous-infrastructure-problem/. Published 2026-09-04. Retrieved 2026-12-16 (secondary).
[^cncf-k8s-ready-for-ai]: CNCF (Vultr), "Your Kubernetes platform is ready for containers. Is it ready for AI?", https://www.cncf.io/blog/2026/08/28/your-kubernetes-platform-is-ready-for-containers-is-it-ready-for-ai/. Published 2026-08-28. Retrieved 2026-12-16 (secondary).
[^k8s-wg-device-management]: Kubernetes, "Spotlight on WG Device Management", https://kubernetes.io/blog/2026/06/24/wg-device-management-spotlight-2026/. Published 2026-06-24. Retrieved 2026-12-16 (primary).
[^otel-genai]: OpenTelemetry, "Inside the LLM Call: GenAI Observability with OpenTelemetry", https://opentelemetry.io/blog/2026/genai-observability/. Published 2026-05-14. Retrieved 2026-12-16 (primary).
[^finops-2026]: FinOps Foundation / Linux Foundation, "State of FinOps Survey: AI Value and Skills Top Priorities as FinOps Matures Across Technology Value", https://www.linuxfoundation.org/press/state-of-finops-survey-ai-value-and-skills-top-priorities-as-finops-matures-across-technology-value-98-manage-ai-90-saas-64-licensing-48-data-center-1. Published 2026-02-19. Retrieved 2026-12-16 (research).
[^ai-sre-market-map]: Mezmo, "The 2026 AI SRE Market Map: Agents, Harnesses, and the Data Layer", https://www.mezmo.com/learn/the-2026-ai-sre-market-map-agents-harnesses-and-the-data-layer. Published 2026. Retrieved 2026-12-16 (secondary).
[^cncf-meta-kargo]: CNCF, "Meta Wins CNCF End User Case Study Contest for Accelerating AI Infrastructure Deployments From Hours to Minutes", https://www.cncf.io/announcements/2026/11/11/meta-wins-cncf-end-user-case-study-contest-for-accelerating-ai-infrastructure-deployments-from-hours-to-minutes/. Published 2026-11-11. Retrieved 2026-12-16 (primary).
[^cncf-platform-maturity]: CNCF TAG App Delivery, "Platform Engineering Maturity Model", https://tag-app-delivery.cncf.io/whitepapers/platform-eng-maturity-model/. Retrieved 2026-12-16 (primary).

## Related pages

- `depends-on` → [kubernetes-platform](../capabilities/kubernetes-platform.md)
- `uses` → [kubernetes](../tools/kubernetes.md)
- `follows` → [application-lifecycle](application-lifecycle.md)
- `uses` → [observability-onboarding](observability-onboarding.md)
- `uses` → [capacity-planning](capacity-planning.md)
