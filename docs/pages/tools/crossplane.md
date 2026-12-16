---
title: "Crossplane"
type: Tool
slug: crossplane
summary: "Cloud infrastructure expressed as Kubernetes custom resources and reconciled by a controller."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [tool, infrastructure-as-code, kubernetes, open-source]
sources: [crossplane-docs, terraform-docs, cncf-heterogeneous]
relations:
  - type: used-by
    target: /pages/capabilities/infrastructure-as-code.md
  - type: used-by
    target: /pages/workflows/cluster-provisioning.md
  - type: competes-with
    target: /pages/tools/terraform.md
---

# Crossplane

> Cloud infrastructure expressed as Kubernetes custom resources and reconciled by a controller.

## What it is

A Kubernetes add-on that turns cloud resources into custom resources: providers install APIs, compositions define blueprints, and the cluster reconciles everything without a separate state file.[^crossplane-docs]

## How AI changes it

One interface for an agent: the Kubernetes API covers both workloads and infrastructure. That simplifies tool exposure and permission scoping, at the price of a smaller provider ecosystem than Terraform's.[^crossplane-docs][^terraform-docs]

## Research in progress

Composition design patterns; supply-chain provenance for provider packages. No AI-specific programme found.

## Companies piloting

Platform teams adopting control-plane provisioning; named enterprise cases were not found in sources read.

## Funding and market

Open source under CNCF; commercial offerings bundled by platform vendors.

## Next 3-4 months (to April 2027)

*Inference.*

- More platform reference architectures showing "Kubernetes-only" provisioning.
- Agent tooling that speaks the Kubernetes API treats Crossplane resources like any other.
- Expect comparisons with Terraform framed around agent access.

## Open questions

- Does a single API outweigh module and provider maturity?
- How are infrastructure changes audited when they are Kubernetes resources?

## Sources

[^crossplane-docs]: Crossplane (CNCF), "Crossplane documentation", https://docs.crossplane.io/. Retrieved 2026-12-16 (primary).
[^terraform-docs]: HashiCorp, "Terraform documentation", https://developer.hashicorp.com/terraform/docs. Retrieved 2026-12-16 (primary).
[^cncf-heterogeneous]: CNCF (Vultr), "CPU + GPU: Why AI platform engineering is a heterogeneous infrastructure problem", https://www.cncf.io/blog/2026/09/04/cpu-gpu-why-ai-platform-engineering-is-a-heterogeneous-infrastructure-problem/. Published 2026-09-04. Retrieved 2026-12-16 (secondary).

## Related pages

- `used-by` → [infrastructure-as-code](../capabilities/infrastructure-as-code.md)
- `used-by` → [cluster-provisioning](../workflows/cluster-provisioning.md)
- `competes-with` → [terraform](terraform.md)
