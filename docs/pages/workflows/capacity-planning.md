---
title: "Capacity planning and demand forecasting"
type: Workflow
slug: capacity-planning
summary: "Deciding how much compute to buy or reserve, where it sits, and how it is allocated across tenants and accelerators."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [workflow, cost, kubernetes]
sources: [cncf-heterogeneous, cncf-survey-2025, cncf-k8s-ready-for-ai, k8s-wg-device-management, finops-2026, k8s-docs]
relations:
  - type: depends-on
    target: /pages/capabilities/kubernetes-platform.md
  - type: uses
    target: /pages/workflows/cost-management.md
  - type: uses
    target: /pages/tools/kubernetes.md
---

# Capacity planning and demand forecasting

> Deciding how much compute to buy or reserve, where it sits, and how it is allocated across tenants and accelerators.

## What exists today

Capacity planning for containers is a mostly solved arithmetic problem: request and limit accounting per namespace, autoscaling (horizontal pod autoscaler, cluster autoscaler or Karpenter-style provisioners), quotas, and a monthly headroom review against demand forecasts. It is still done badly: requests are inflated "just in case", so utilisation stays low while procurement argues for more.

Accelerator capacity broke that model. CNCF's platform posts describe production AI as a heterogeneous pipeline where data preparation, model serving and application logic compete for CPU, memory, storage and network around the GPU, so the question is no longer how many GPUs but which resource is the bottleneck at each stage.[^cncf-heterogeneous] Kubernetes usage for generative AI inference reached 66% of organisations hosting such models in the 2025 survey, while only 7% deploy models daily, so demand is bursty and unevenly measured.[^cncf-survey-2025][^cncf-k8s-ready-for-ai]

## Where AI changes the workflow

Forecasting and explanation. An agent that reads historical utilisation, queue depth, tenant growth and procurement lead times can produce a capacity plan with stated assumptions, and more usefully, answer "what changes if the inference team doubles traffic in March". The second use is waste detection: finding requests with no usage history behind them and proposing right-sizing diffs.

The limit is lead time and contracts: no agent shortens a four-month hardware delivery. Value sits in earlier signal, not faster purchase.[^finops-2026]

## Research in progress

Dynamic Resource Allocation and the Device Management working group's work on time-sharing and post-start allocation of accelerators is the research front that matters, because shared, fractionable accelerators change the unit of capacity from "node" to "device slice".[^k8s-wg-device-management] FinOps is expanding its remit from cloud bill to technology value: 98% of 1,192 respondents manage AI spend and 48% manage data-centre costs, which is the data capacity planning needs.[^finops-2026]

## Companies piloting

Cloud providers offer committed-use and savings-plan advisors, and Kubernetes vendors offer cost and sizing views. Named enterprises using agents for capacity decisions were not found in public sources; this workflow is behind incident triage in adoption maturity.

## Funding and market

FinOps tooling is consolidating into platform and cloud providers. The relevant market signal is organisational rather than funding: FinOps teams report to the chief technology or information officer in 78% of cases, up 18 points, which means capacity decisions increasingly sit with the same leadership that owns platform engineering.[^finops-2026]

## Expected in the next 3-4 months (to April 2027)

*Inference, not vendor commitments.*

- Accelerator-aware capacity dashboards that show device-level allocation rather than node-level utilisation.
- Capacity plans as versioned documents in Git, diffs reviewed like code; agents make the diff, finance approves it.
- Expect procurement pressure to show up as "utilisation per reserved unit" in platform reporting.

## Open questions

- What utilisation target is defensible for accelerator fleets given scheduling constraints? No public benchmark found.
- Can a forecast be audited when an agent produced it? Model and prompt provenance would be needed; no standard.

## Sources

[^cncf-heterogeneous]: CNCF (Vultr), "CPU + GPU: Why AI platform engineering is a heterogeneous infrastructure problem", https://www.cncf.io/blog/2026/09/04/cpu-gpu-why-ai-platform-engineering-is-a-heterogeneous-infrastructure-problem/. Published 2026-09-04. Retrieved 2026-12-16 (secondary).
[^cncf-survey-2025]: CNCF, "Kubernetes Established as the De Facto 'Operating System' for AI as Production Use Hits 82% in 2025 (CNCF Annual Cloud Native Survey)", https://www.cncf.io/announcements/2026/01/20/kubernetes-established-as-the-de-facto-operating-system-for-ai-as-production-use-hits-82-in-2025-cncf-annual-cloud-native-survey/. Published 2026-01-20. Retrieved 2026-12-16 (research).
[^cncf-k8s-ready-for-ai]: CNCF (Vultr), "Your Kubernetes platform is ready for containers. Is it ready for AI?", https://www.cncf.io/blog/2026/08/28/your-kubernetes-platform-is-ready-for-containers-is-it-ready-for-ai/. Published 2026-08-28. Retrieved 2026-12-16 (secondary).
[^k8s-wg-device-management]: Kubernetes, "Spotlight on WG Device Management", https://kubernetes.io/blog/2026/06/24/wg-device-management-spotlight-2026/. Published 2026-06-24. Retrieved 2026-12-16 (primary).
[^finops-2026]: FinOps Foundation / Linux Foundation, "State of FinOps Survey: AI Value and Skills Top Priorities as FinOps Matures Across Technology Value", https://www.linuxfoundation.org/press/state-of-finops-survey-ai-value-and-skills-top-priorities-as-finops-matures-across-technology-value-98-manage-ai-90-saas-64-licensing-48-data-center-1. Published 2026-02-19. Retrieved 2026-12-16 (research).
[^k8s-docs]: Kubernetes, "Kubernetes documentation", https://kubernetes.io/docs/concepts/. Retrieved 2026-12-16 (primary).

## Related pages

- `depends-on` → [kubernetes-platform](../capabilities/kubernetes-platform.md)
- `uses` → [cost-management](cost-management.md)
- `uses` → [kubernetes](../tools/kubernetes.md)
