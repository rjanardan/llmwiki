---
title: "Kubernetes platform"
type: Capability
slug: kubernetes-platform
summary: "Kubernetes as the substrate for application and AI platforms: control plane, scheduling, policy, identity and device management."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [capability, kubernetes, platform]
sources: [k8s-docs, cncf-survey-2025, k8s-wg-device-management, cncf-heterogeneous, cncf-k8s-ready-for-ai, azure-sre-agent, emergen-platform-market]
relations:
  - type: uses
    target: /pages/tools/kubernetes.md
  - type: uses
    target: /pages/workflows/cluster-provisioning.md
  - type: uses
    target: /pages/workflows/platform-upgrade.md
  - type: uses
    target: /pages/workflows/ai-workload-onboarding.md
---

# Kubernetes platform

> Kubernetes as the substrate for application and AI platforms: control plane, scheduling, policy, identity and device management.

## What exists today

Kubernetes is the default container orchestration substrate: declarative APIs, a reconciliation loop, scheduling with requests and limits, namespaces and policy, identity through service accounts, and an extension model (custom resources, operators, admission webhooks). The 2025 CNCF survey finds 82% of container users running it in production (66% in 2023) and 98% of organisations with some cloud native adoption.[^cncf-survey-2025]

It is also becoming the substrate for AI: 66% of organisations hosting generative AI models use Kubernetes for some or all inference, while only 7% deploy models daily — capability present, operating maturity absent.[^cncf-k8s-ready-for-ai] Dynamic Resource Allocation reached general availability and handles accelerator requests with attributes and sharing, the working group's answer to device heterogeneity.[^k8s-wg-device-management][^k8s-docs]

## Where AI changes it

Agents consume Kubernetes through its API, so read-heavy tasks come first: explaining why a pod is pending, mapping a namespace's dependencies, diagnosing an upgrade blocker. Writes need policy and identity controls that are still product-specific. The most consequential change is not an agent feature in Kubernetes; it is that Kubernetes becomes the control plane for agent-run workloads, which need identity, quotas and observability like any other service.

## Research in progress

Device management and DRA (accelerators, network, time-sharing); scheduler work for heterogeneous workloads (CPU preprocessing, GPU inference, memory and storage, per CNCF's platform analysis).[^cncf-heterogeneous] Inference-specific scheduling (queues, fairness, KV-cache-aware routing) is largely vendor and startup territory outside the upstream project.

## Companies piloting

Managed Kubernetes providers ship operational agents against their services (Azure SRE Agent for AKS, Gemini Cloud Assist for GKE, AWS DevOps Agent for EKS).[^azure-sre-agent] These are vendor products rather than customer case studies.

## Funding and market

Managed Kubernetes is a hyperscaler market; the platform engineering estimate of USD 7.30 billion in 2026 frames the tooling layer above it.[^emergen-platform-market]

## Expected in the next 3-4 months (to April 2027)

*Inference, not vendor commitments.*

- DRA-based accelerator templates in distributions and reference architectures.
- More Kubernetes API surfaces exposed as tools (MCP or equivalent) by vendors, starting read-only.
- Expect "agent" to appear as a first-class workload category in platform hardening guides.

## Open questions

- Should agent-authored resources carry a standard annotation? No convention exists.
- What is the right abstraction for inference scheduling: deployment, a queue custom resource, or a gateway? Contested.

## Sources

[^k8s-docs]: Kubernetes, "Kubernetes documentation", https://kubernetes.io/docs/concepts/. Retrieved 2026-12-16 (primary).
[^cncf-survey-2025]: CNCF, "Kubernetes Established as the De Facto 'Operating System' for AI as Production Use Hits 82% in 2025 (CNCF Annual Cloud Native Survey)", https://www.cncf.io/announcements/2026/01/20/kubernetes-established-as-the-de-facto-operating-system-for-ai-as-production-use-hits-82-in-2025-cncf-annual-cloud-native-survey/. Published 2026-01-20. Retrieved 2026-12-16 (research).
[^k8s-wg-device-management]: Kubernetes, "Spotlight on WG Device Management", https://kubernetes.io/blog/2026/06/24/wg-device-management-spotlight-2026/. Published 2026-06-24. Retrieved 2026-12-16 (primary).
[^cncf-heterogeneous]: CNCF (Vultr), "CPU + GPU: Why AI platform engineering is a heterogeneous infrastructure problem", https://www.cncf.io/blog/2026/09/04/cpu-gpu-why-ai-platform-engineering-is-a-heterogeneous-infrastructure-problem/. Published 2026-09-04. Retrieved 2026-12-16 (secondary).
[^cncf-k8s-ready-for-ai]: CNCF (Vultr), "Your Kubernetes platform is ready for containers. Is it ready for AI?", https://www.cncf.io/blog/2026/08/28/your-kubernetes-platform-is-ready-for-containers-is-it-ready-for-ai/. Published 2026-08-28. Retrieved 2026-12-16 (secondary).
[^azure-sre-agent]: Microsoft, "Azure SRE Agent documentation", https://learn.microsoft.com/en-us/azure/sre-agent/. Retrieved 2026-12-16 (primary).
[^emergen-platform-market]: Emergen Research, "Platform Engineering Market Size, Share & Trends (2025-2035)", https://www.emergenresearch.com/industry-report/platform-engineering-market. Retrieved 2026-12-16 (secondary).

## Related pages

- `uses` → [kubernetes](../tools/kubernetes.md)
- `uses` → [cluster-provisioning](../workflows/cluster-provisioning.md)
- `uses` → [platform-upgrade](../workflows/platform-upgrade.md)
- `uses` → [ai-workload-onboarding](../workflows/ai-workload-onboarding.md)
