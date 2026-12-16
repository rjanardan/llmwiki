---
title: "Platform upgrade: versions, nodes and hardware refresh"
type: Workflow
slug: platform-upgrade
summary: "Keeping Kubernetes versions, node images, add-ons and underlying hardware current without breaking tenants."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [workflow, upgrade, kubernetes, lifecycle, reliability]
sources: [k8s-docs, k8s-wg-device-management, cncf-heterogeneous, cncf-k8s-ready-for-ai, cncf-meta-kargo, platformeng-maturity-2026]
relations:
  - type: depends-on
    target: /pages/capabilities/kubernetes-platform.md
  - type: uses
    target: /pages/tools/kubernetes.md
  - type: uses
    target: /pages/tools/crossplane.md
  - type: follows
    target: /pages/workflows/cluster-provisioning.md
  - type: uses
    target: /pages/capabilities/observability.md
---

# Platform upgrade: versions, nodes and hardware refresh

> Keeping Kubernetes versions, node images, add-ons and underlying hardware current without breaking tenants.

## What exists today

A platform upgrade has four layers: control plane version, node image and kernel, add-on and operator versions, and accelerator driver and device-plugin stacks. Established practice is one minor version per hop, deprecated API inventory first, then surge upgrades by pool with drain and PodDisruptionBudgets. Add-ons and operators are the usual cause of a stalled upgrade, not the control plane itself.[^k8s-docs]

Hardware refresh is the same workflow at a slower tempo: capacity arrives, workloads drain and reschedule, old nodes retire. For AI platforms the hardware surface is broader (accelerator generations, device drivers, partition profiles, network fabric), which is why the Device Management working group tracks Dynamic Resource Allocation as the declarative interface.[^k8s-wg-device-management][^cncf-heterogeneous]

## Where AI changes the workflow

The high-value step is **blocking**, not doing. An agent that reads cluster inventory, admission-controller logs, deprecated API usage, operator compatibility matrices and the capacity plan can say "this cluster cannot take the next minor version because the storage driver and two Helm releases block it" before a human spends a maintenance window on it. Upgrade-readiness analysis is read-only, repetitive and text-heavy, which is the profile of work current language models handle well.

The second use is the long tail after the upgrade: correlating a spike in restarts, evictions or API latency with the change window, and drafting the rollback decision with evidence. That is the same pattern as incident triage in [incident-response](incident-response.md).

## Research in progress

DRA general availability and device-management work change upgrade planning for accelerator fleets, because driver and allocation policy become Kubernetes objects rather than an out-of-band install.[^k8s-wg-device-management] CNCF's platform readiness post notes that 35% of platform teams in one 2025 survey still did not orchestrate AI workloads, which suggests accelerator upgrade automation will lag container upgrades.[^cncf-k8s-ready-for-ai]

## Companies piloting

Meta's GitOps platform with Argo CD and Kargo targets hundreds of clusters and separates application delivery from infrastructure provisioning, the structure that makes fleet-wide upgrade promotion tractable.[^cncf-meta-kargo] Managed Kubernetes providers ship upgrade insights and maintenance-window automation; those are rule-based, and no verifiable public case of an agent executing production cluster upgrades end to end was found.

## Funding and market

Upgrade and lifecycle automation is incumbent territory: cloud providers, Red Hat for OpenShift fleets, and platform-orchestration vendors. In the maturity data the largest cohort of platform teams is dedicated but reactive, which is the customer profile for automation that prevents upgrade outages.[^platformeng-maturity-2026]

## Expected in the next 3-4 months (to April 2027)

*Inference, not vendor commitments.*

- Upgrade-readiness analysis as a read-only agent becomes a standard feature of managed Kubernetes consoles and fleet tools.
- Accelerator lifecycle becomes an explicit template in platform reference architectures, with DRA objects as the interface.[^k8s-wg-device-management]
- Expect the first published postmortems naming an agent in an upgrade rollback decision; until then, autonomous upgrade claims are unverified.

## Open questions

- How do you evaluate an upgrade-blocking agent? A labelled set of past failed upgrades per cluster would be needed; no public benchmark exists.
- Does DRA shrink the blast radius of a driver upgrade? Plausible, untested publicly.

## Sources

[^k8s-docs]: Kubernetes, "Kubernetes documentation", https://kubernetes.io/docs/concepts/. Retrieved 2026-12-16 (primary).
[^k8s-wg-device-management]: Kubernetes, "Spotlight on WG Device Management", https://kubernetes.io/blog/2026/06/24/wg-device-management-spotlight-2026/. Published 2026-06-24. Retrieved 2026-12-16 (primary).
[^cncf-heterogeneous]: CNCF (Vultr), "CPU + GPU: Why AI platform engineering is a heterogeneous infrastructure problem", https://www.cncf.io/blog/2026/09/04/cpu-gpu-why-ai-platform-engineering-is-a-heterogeneous-infrastructure-problem/. Published 2026-09-04. Retrieved 2026-12-16 (secondary).
[^cncf-k8s-ready-for-ai]: CNCF (Vultr), "Your Kubernetes platform is ready for containers. Is it ready for AI?", https://www.cncf.io/blog/2026/08/28/your-kubernetes-platform-is-ready-for-containers-is-it-ready-for-ai/. Published 2026-08-28. Retrieved 2026-12-16 (secondary).
[^cncf-meta-kargo]: CNCF, "Meta Wins CNCF End User Case Study Contest for Accelerating AI Infrastructure Deployments From Hours to Minutes", https://www.cncf.io/announcements/2026/11/11/meta-wins-cncf-end-user-case-study-contest-for-accelerating-ai-infrastructure-deployments-from-hours-to-minutes/. Published 2026-11-11. Retrieved 2026-12-16 (primary).
[^platformeng-maturity-2026]: platformengineering.org (State of Platform Engineering Vol. 4), "Platform engineering maturity in 2026: What the data tells us", https://platformengineering.org/blog/platform-engineering-maturity-in-2026. Published 2026-01-13. Retrieved 2026-12-16 (research).

## Related pages

- `depends-on` → [kubernetes-platform](../capabilities/kubernetes-platform.md)
- `uses` → [kubernetes](../tools/kubernetes.md)
- `uses` → [crossplane](../tools/crossplane.md)
- `follows` → [cluster-provisioning](cluster-provisioning.md)
- `uses` → [observability](../capabilities/observability.md)
