---
title: "Red Hat"
type: Company
slug: red-hat
summary: "Enterprise Kubernetes and platform vendor (OpenShift) that bundles AI platform capabilities with the distribution."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [company, kubernetes, vendor, platform]
sources: [redhat-openshift, cncf-survey-2025, k8s-wg-device-management]
relations:
  - type: uses
    target: /pages/capabilities/kubernetes-platform.md
  - type: uses
    target: /pages/tools/kubernetes.md
---

# Red Hat

> Enterprise Kubernetes and platform vendor (OpenShift) that bundles AI platform capabilities with the distribution.

## What it is

A commercial Linux and Kubernetes vendor; OpenShift is its enterprise Kubernetes distribution with a platform add-on layer, sold with support and lifecycle guarantees.[^redhat-openshift]

## Where AI sits in the product

Red Hat ships AI platform components alongside OpenShift (model serving, accelerator support, governance). This page records what could be verified: product positioning and distribution-level packaging. No named agentic-operations product disclosed in the sources read; treat vendor material about "AI for operations" as product claims until an independent case study appears.

## Pilots and named customers

Not found in the sources read.

## Funding and market

A subsidiary of IBM. Distribution vendors are the counterweight to hyperscaler bundling: customers who need a self-managed or hybrid platform buy the compliance and lifecycle guarantee rather than the model.

## Next 3-4 months (to April 2027)

*Inference, not announcements.*

- Accelerator support packaged with distribution-level validation, given Dynamic Resource Allocation's general availability.[^k8s-wg-device-management]
- Expect hybrid and sovereign-cloud framing to dominate the message.
- Agent integrations arrive through partners rather than in-house.

## Open questions

- Does a distribution vendor build its own operations agent or partner with an observability vendor?
- How does distribution validation handle accelerator driver churn?

## Sources

[^redhat-openshift]: Red Hat, "Red Hat OpenShift", https://www.redhat.com/en/technologies/cloud-computing/openshift. Retrieved 2026-12-16 (primary).
[^cncf-survey-2025]: CNCF, "Kubernetes Established as the De Facto 'Operating System' for AI as Production Use Hits 82% in 2025 (CNCF Annual Cloud Native Survey)", https://www.cncf.io/announcements/2026/01/20/kubernetes-established-as-the-de-facto-operating-system-for-ai-as-production-use-hits-82-in-2025-cncf-annual-cloud-native-survey/. Published 2026-01-20. Retrieved 2026-12-16 (research).
[^k8s-wg-device-management]: Kubernetes, "Spotlight on WG Device Management", https://kubernetes.io/blog/2026/06/24/wg-device-management-spotlight-2026/. Published 2026-06-24. Retrieved 2026-12-16 (primary).

## Related pages

- `uses` → [kubernetes-platform](../capabilities/kubernetes-platform.md)
- `uses` → [kubernetes](../tools/kubernetes.md)
