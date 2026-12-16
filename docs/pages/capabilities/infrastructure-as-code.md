---
title: "Infrastructure as code"
type: Capability
slug: infrastructure-as-code
summary: "Declarative definitions of cloud and on-premises infrastructure, applied through versioned plans."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [capability, infrastructure-as-code, lifecycle]
sources: [terraform-docs, crossplane-docs, cncf-heterogeneous, platformeng-maturity-2026, aws-devops-agent-ga, emergen-platform-market]
relations:
  - type: uses
    target: /pages/tools/terraform.md
  - type: uses
    target: /pages/tools/crossplane.md
  - type: uses
    target: /pages/workflows/cluster-provisioning.md
  - type: uses
    target: /pages/workflows/platform-upgrade.md
---

# Infrastructure as code

> Declarative definitions of cloud and on-premises infrastructure, applied through versioned plans.

## What exists today

HashiCorp Terraform (and the OpenTofu fork) define resources, compute a plan and apply it; state files are the mapping between declared and real resources. Kubernetes-native alternatives (Crossplane) express cloud resources as custom resources reconciled by a controller, which removes the separate state file and puts provisioning inside the cluster's control loop.[^terraform-docs][^crossplane-docs]

State management, drift and blast radius are the recurring problems. The plan output is the human review surface, and it is a poor one: large plans are summarised into counts and the meaningful lines get lost.

## Where AI changes it

The plan diff is the obvious agent target: summarise what changes, which resources are replaced (destroy and recreate) versus updated in place, what depends on the change, and what the cost delta is. That is a reading-and-explaining task on structured text, and it directly addresses the review bottleneck.

Module authoring is the second: generating a module from a requirement, with the provider docs as context. The risk is version drift and subtle misconfiguration that applies cleanly.

## Research in progress

No formal programme found. The adjacent technical development is Crossplane's move to put everything inside the Kubernetes API, which gives agents one interface (the Kubernetes API) instead of two (cloud API plus Terraform state).[^crossplane-docs]

## Companies piloting

Cloud providers ship infrastructure assistants and cloud operational agents that read infrastructure state during investigation.[^aws-devops-agent-ga] No named enterprise case of agent-applied Terraform was found.

## Funding and market

HashiCorp is part of IBM; OpenTofu is the community fork. Value is migrating to the platform layer above, where the platform engineering estimate (USD 7.30 billion for 2026) applies.[^emergen-platform-market]

## Expected in the next 3-4 months (to April 2027)

*Inference, not vendor commitments.*

- Plan-summary tooling with explicit replace-versus-update callouts becomes common in platform pipelines.
- Expect an open-source "policy for agent-authored infrastructure changes" ruleset.
- Crossplane-style control-plane provisioning gains attention as the single-API path for agents.[^crossplane-docs]

## Open questions

- Is a plan summary sufficient for approval, or must a human read the raw plan for destructive changes?
- How should module ownership be recorded so an agent knows who to ask?

## Sources

[^terraform-docs]: HashiCorp, "Terraform documentation", https://developer.hashicorp.com/terraform/docs. Retrieved 2026-12-16 (primary).
[^crossplane-docs]: Crossplane (CNCF), "Crossplane documentation", https://docs.crossplane.io/. Retrieved 2026-12-16 (primary).
[^cncf-heterogeneous]: CNCF (Vultr), "CPU + GPU: Why AI platform engineering is a heterogeneous infrastructure problem", https://www.cncf.io/blog/2026/09/04/cpu-gpu-why-ai-platform-engineering-is-a-heterogeneous-infrastructure-problem/. Published 2026-09-04. Retrieved 2026-12-16 (secondary).
[^platformeng-maturity-2026]: platformengineering.org (State of Platform Engineering Vol. 4), "Platform engineering maturity in 2026: What the data tells us", https://platformengineering.org/blog/platform-engineering-maturity-in-2026. Published 2026-01-13. Retrieved 2026-12-16 (research).
[^aws-devops-agent-ga]: AWS, "AWS DevOps Agent is now generally available", https://aws.amazon.com/about-aws/whats-new/2026/03/aws-devops-agent-generally-available/. Published 2026-03-31. Retrieved 2026-12-16 (primary).
[^emergen-platform-market]: Emergen Research, "Platform Engineering Market Size, Share & Trends (2025-2035)", https://www.emergenresearch.com/industry-report/platform-engineering-market. Retrieved 2026-12-16 (secondary).

## Related pages

- `uses` → [terraform](../tools/terraform.md)
- `uses` → [crossplane](../tools/crossplane.md)
- `uses` → [cluster-provisioning](../workflows/cluster-provisioning.md)
- `uses` → [platform-upgrade](../workflows/platform-upgrade.md)
