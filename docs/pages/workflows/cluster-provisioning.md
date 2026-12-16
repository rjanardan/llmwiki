---
title: "Cluster provisioning (day 0)"
type: Workflow
slug: cluster-provisioning
summary: "Creating Kubernetes clusters and their baseline: identity, networking, nodes, policy, add-ons, and the record that proves it."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [workflow, infrastructure-as-code, kubernetes, platform]
sources: [k8s-docs, terraform-docs, crossplane-docs, cncf-survey-2025, cncf-heterogeneous, platformeng-maturity-2026, k8s-wg-device-management, emergen-platform-market]
relations:
  - type: depends-on
    target: /pages/capabilities/infrastructure-as-code.md
  - type: uses
    target: /pages/tools/terraform.md
  - type: uses
    target: /pages/tools/crossplane.md
  - type: uses
    target: /pages/tools/kubernetes.md
  - type: follows
    target: /pages/workflows/platform-upgrade.md
---

# Cluster provisioning (day 0)

> Creating Kubernetes clusters and their baseline: identity, networking, nodes, policy, add-ons, and the record that proves it.

## What exists today

Clusters are created from a small number of blessed configurations: managed control planes (Google Kubernetes Engine, Amazon Elastic Kubernetes Service, Azure Kubernetes Service) or self-managed (kubeadm, Cluster API), provisioned through Terraform or Crossplane, with node pools, container network interface, storage classes, ingress, policy engine, secret store integration, logging and the observability stack delivered as add-ons. The 2025 CNCF survey reports 82% of container users running Kubernetes in production, up from 66% in 2023, and 98% of organisations reporting some cloud native adoption.[^cncf-survey-2025]

The provisioning record is the part most often skipped: which account, which version, which add-on versions, which policy bundle, which person approved. Without that record the day-2 upgrade and the security audit both start from guesswork.[^k8s-docs][^terraform-docs][^crossplane-docs]

## Where AI changes the workflow

Conception and review: translating a workload requirement into node pool shapes, quota, networking and identity policy, then producing the Terraform plan diff and explaining it. The risky step is the apply. Agent-driven applies need a plan-review gate and a short-lived credential, and no public source shows that gate standardised.

Cluster sizing is the most promising near-term use because the inputs are numeric and the cost of being wrong is visible: a sizing agent that reads utilisation history, queue depth and accelerator fragmentation can propose differently shaped nodes. CNCF's platform posts make the heterogeneity point directly: production AI workloads mix CPU stages with GPU inference and distinct memory and network needs, so sizing is a multi-resource problem rather than an accelerator count.[^cncf-heterogeneous]

## Research in progress

Dynamic Resource Allocation graduated to general availability, and the Kubernetes Device Management working group is the active venue for how GPUs, TPUs, network interfaces and time-shared hardware get requested and allocated.[^k8s-wg-device-management] This matters for provisioning because DRA makes accelerator shape and sharing a declarative field, which is the input an agent would reason over.

## Companies piloting

Managed Kubernetes vendors publish sizing and cost assistants; no named enterprise case study of an agent applying cluster provisioning autonomously was found. The verifiable fact is vendor-side agent availability, not customer adoption.

## Funding and market

Infrastructure-as-code vendors (HashiCorp under IBM, the OpenTofu fork) and cloud providers capture value here directly. The platform engineering market estimate of USD 7.30 billion in 2026 covers this segment.[^emergen-platform-market]

## Expected in the next 3-4 months (to April 2027)

*Inference, not vendor commitments.*

- DRA-aware node pool templates appear in platform reference architectures.
- Sizing assistants get a "show the arithmetic" mode; unreviewable recommendations will not clear change boards.
- Managed providers expose read-only agent interfaces before write interfaces, because write access to control planes is the hard security case.

## Open questions

- How do agents get scoped credentials for cluster creation without a standing administrator role? Short-lived client credentials are the pattern; not standardised across clouds.
- Does the platform team's approval burden rise when agents produce plans faster? Unmeasured in public data.

## Sources

[^k8s-docs]: Kubernetes, "Kubernetes documentation", https://kubernetes.io/docs/concepts/. Retrieved 2026-12-16 (primary).
[^terraform-docs]: HashiCorp, "Terraform documentation", https://developer.hashicorp.com/terraform/docs. Retrieved 2026-12-16 (primary).
[^crossplane-docs]: Crossplane (CNCF), "Crossplane documentation", https://docs.crossplane.io/. Retrieved 2026-12-16 (primary).
[^cncf-survey-2025]: CNCF, "Kubernetes Established as the De Facto 'Operating System' for AI as Production Use Hits 82% in 2025 (CNCF Annual Cloud Native Survey)", https://www.cncf.io/announcements/2026/01/20/kubernetes-established-as-the-de-facto-operating-system-for-ai-as-production-use-hits-82-in-2025-cncf-annual-cloud-native-survey/. Published 2026-01-20. Retrieved 2026-12-16 (research).
[^cncf-heterogeneous]: CNCF (Vultr), "CPU + GPU: Why AI platform engineering is a heterogeneous infrastructure problem", https://www.cncf.io/blog/2026/09/04/cpu-gpu-why-ai-platform-engineering-is-a-heterogeneous-infrastructure-problem/. Published 2026-09-04. Retrieved 2026-12-16 (secondary).
[^platformeng-maturity-2026]: platformengineering.org (State of Platform Engineering Vol. 4), "Platform engineering maturity in 2026: What the data tells us", https://platformengineering.org/blog/platform-engineering-maturity-in-2026. Published 2026-01-13. Retrieved 2026-12-16 (research).
[^k8s-wg-device-management]: Kubernetes, "Spotlight on WG Device Management", https://kubernetes.io/blog/2026/06/24/wg-device-management-spotlight-2026/. Published 2026-06-24. Retrieved 2026-12-16 (primary).
[^emergen-platform-market]: Emergen Research, "Platform Engineering Market Size, Share & Trends (2025-2035)", https://www.emergenresearch.com/industry-report/platform-engineering-market. Retrieved 2026-12-16 (secondary).

## Related pages

- `depends-on` → [infrastructure-as-code](../capabilities/infrastructure-as-code.md)
- `uses` → [terraform](../tools/terraform.md)
- `uses` → [crossplane](../tools/crossplane.md)
- `uses` → [kubernetes](../tools/kubernetes.md)
- `follows` → [platform-upgrade](platform-upgrade.md)
