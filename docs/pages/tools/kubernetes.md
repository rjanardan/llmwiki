---
title: "Kubernetes"
type: Tool
slug: kubernetes
summary: "The container orchestration platform and its API surface, including Dynamic Resource Allocation for accelerators."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [tool, kubernetes, open-source]
sources: [k8s-docs, cncf-survey-2025, k8s-wg-device-management, cncf-k8s-ready-for-ai, argocd-docs]
relations:
  - type: used-by
    target: /pages/capabilities/kubernetes-platform.md
  - type: used-by
    target: /pages/workflows/cluster-provisioning.md
  - type: competes-with
    target: /pages/tools/crossplane.md
---

# Kubernetes

> The container orchestration platform and its API surface, including Dynamic Resource Allocation for accelerators.

## What it is

An open-source orchestration system with a declarative API, reconciliation controllers, scheduling and an extension model (custom resources, admission webhooks, operators). It is the substrate the rest of this wiki assumes.[^k8s-docs]

## How AI changes it

Nothing in the core project is an AI feature; the change is that agent tooling treats the Kubernetes API as its action surface. Read-heavy operations (describe, logs, events, why-pending) are already usable by agents; writes depend on product-level permission models. Dynamic Resource Allocation reached general availability and is the working group's mechanism for accelerator requests, sharing and attributes.[^k8s-wg-device-management]

## Research in progress

Device management and DRA; scheduling for heterogeneous AI pipelines where CPU, accelerator, memory and network stages differ; inference-specific queueing and fairness work happening outside the core project.[^k8s-wg-device-management]

## Companies piloting

Adoption is the story, not a pilot: 82% of container users run it in production, and 66% of organisations hosting generative AI models use it for some or all inference.[^cncf-survey-2025][^cncf-k8s-ready-for-ai]

## Funding and market

Open source under the CNCF; commercial value is in managed offerings and the tooling layer above.

## Next 3-4 months (to April 2027)

*Inference.*

- DRA examples move into mainstream tutorials and distribution defaults.
- More read-only vendor tool interfaces against the API.
- Expect discussion of a standard annotation for agent-authored resources.

## Open questions

- Does accelerator scheduling belong in core, in a gateway, or in a separate scheduler?
- What is the permission model for an agent with cluster read access?

## Sources

[^k8s-docs]: Kubernetes, "Kubernetes documentation", https://kubernetes.io/docs/concepts/. Retrieved 2026-12-16 (primary).
[^cncf-survey-2025]: CNCF, "Kubernetes Established as the De Facto 'Operating System' for AI as Production Use Hits 82% in 2025 (CNCF Annual Cloud Native Survey)", https://www.cncf.io/announcements/2026/01/20/kubernetes-established-as-the-de-facto-operating-system-for-ai-as-production-use-hits-82-in-2025-cncf-annual-cloud-native-survey/. Published 2026-01-20. Retrieved 2026-12-16 (research).
[^k8s-wg-device-management]: Kubernetes, "Spotlight on WG Device Management", https://kubernetes.io/blog/2026/06/24/wg-device-management-spotlight-2026/. Published 2026-06-24. Retrieved 2026-12-16 (primary).
[^cncf-k8s-ready-for-ai]: CNCF (Vultr), "Your Kubernetes platform is ready for containers. Is it ready for AI?", https://www.cncf.io/blog/2026/08/28/your-kubernetes-platform-is-ready-for-containers-is-it-ready-for-ai/. Published 2026-08-28. Retrieved 2026-12-16 (secondary).
[^argocd-docs]: Argo Project (CNCF), "Argo CD documentation", https://argo-cd.readthedocs.io/en/stable/. Retrieved 2026-12-16 (primary).

## Related pages

- `used-by` → [kubernetes-platform](../capabilities/kubernetes-platform.md)
- `used-by` → [cluster-provisioning](../workflows/cluster-provisioning.md)
- `competes-with` → [crossplane](crossplane.md)
