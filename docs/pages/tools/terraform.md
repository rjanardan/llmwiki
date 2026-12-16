---
title: "Terraform"
type: Tool
slug: terraform
summary: "Declarative infrastructure as code with plan and apply, and its community fork OpenTofu."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [tool, infrastructure-as-code]
sources: [terraform-docs, aws-devops-agent-ga, cncf-meta-kargo]
relations:
  - type: used-by
    target: /pages/capabilities/infrastructure-as-code.md
  - type: used-by
    target: /pages/workflows/cluster-provisioning.md
  - type: competes-with
    target: /pages/tools/crossplane.md
---

# Terraform

> Declarative infrastructure as code with plan and apply, and its community fork OpenTofu.

## What it is

HashiCorp's infrastructure-as-code tool: providers translate declarations into cloud API calls, a plan previews changes, apply executes them, state maps declared resources to real ones. OpenTofu is the open-source fork created after the licence change. CNCF's Meta case keeps Terraform for infrastructure provisioning while GitOps handles application delivery.[^terraform-docs][^cncf-meta-kargo]

## How AI changes it

The plan diff is the review bottleneck and the natural agent target: summarise replacements versus in-place updates, dependency impact and cost delta. Module generation from provider documentation is the second use, with version drift as the main risk.

## Research in progress

No formal programme. Provider documentation as retrieval context is the practical research question.

## Companies piloting

Cloud operational agents read infrastructure state during investigation; agent-applied Terraform at a named enterprise was not found.[^aws-devops-agent-ga]

## Funding and market

HashiCorp (IBM) and the OpenTofu community. Value is moving to the platform layer.

## Next 3-4 months (to April 2027)

*Inference.*

- Plan-summary tooling with explicit destroy-and-recreate callouts.
- Policy rulesets for agent-authored changes.
- More platform teams standardise "agents propose, humans apply".

## Open questions

- Can a plan summary replace reading the plan for destructive changes?
- How does an agent know who owns a module?

## Sources

[^terraform-docs]: HashiCorp, "Terraform documentation", https://developer.hashicorp.com/terraform/docs. Retrieved 2026-12-16 (primary).
[^aws-devops-agent-ga]: AWS, "AWS DevOps Agent is now generally available", https://aws.amazon.com/about-aws/whats-new/2026/03/aws-devops-agent-generally-available/. Published 2026-03-31. Retrieved 2026-12-16 (primary).
[^cncf-meta-kargo]: CNCF, "Meta Wins CNCF End User Case Study Contest for Accelerating AI Infrastructure Deployments From Hours to Minutes", https://www.cncf.io/announcements/2026/11/11/meta-wins-cncf-end-user-case-study-contest-for-accelerating-ai-infrastructure-deployments-from-hours-to-minutes/. Published 2026-11-11. Retrieved 2026-12-16 (primary).

## Related pages

- `used-by` → [infrastructure-as-code](../capabilities/infrastructure-as-code.md)
- `used-by` → [cluster-provisioning](../workflows/cluster-provisioning.md)
- `competes-with` → [crossplane](crossplane.md)
