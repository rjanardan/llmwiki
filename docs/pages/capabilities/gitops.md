---
title: "GitOps"
type: Capability
slug: gitops
summary: "Git as the source of truth for desired state, with a controller reconciling the cluster towards it."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [capability, gitops, lifecycle, kubernetes]
sources: [argocd-docs, kargo-docs, cncf-meta-kargo, platformeng-maturity-2026, kyverno-docs]
relations:
  - type: uses
    target: /pages/tools/argocd.md
  - type: uses
    target: /pages/workflows/change-management.md
  - type: uses
    target: /pages/workflows/application-lifecycle.md
  - type: uses
    target: /pages/capabilities/kubernetes-platform.md
---


> Git as the source of truth for desired state, with a controller reconciling the cluster towards it.

## What exists today

A GitOps controller (Argo CD, Flux) watches a repository and reconciles cluster state to it, reporting drift and health. Promotion between environments is expressed as repository structure or as a tool-level concept: Kargo models promotion and freight explicitly.[^argocd-docs][^kargo-docs] The operational gain is auditability and recoverability; the operational cost is that repository structure becomes a platform design decision that is hard to change later.

Fleet scale is the current frontier: Meta's Cloud Foundation team runs Argo CD and Kargo across about 100 Kubernetes clusters and reports routine deployment going from over four hours to minutes by separating application delivery from Terraform-managed infrastructure.[^cncf-meta-kargo]

## Where AI changes it

GitOps is the best-governed place for agents to act, because the pull request is a natural approval boundary. An agent can read the repository, propose a diff, write its rationale, and wait. The missing piece is authorship provenance: Git records personality only at the merge. Platform teams adopting agents will need a convention (commit trailer, annotation, or signed attestation) before they can answer "who made this change" in a review.[^platformeng-maturity-2026]

## Research in progress

Promotion as a first-class, repeatable object (Kargo) is the open-source work that matters for agents, because it gives a machine a defined release step to reason about.[^kargo-docs] Policy-as-code for what may be committed (Kyverno) is the enforcement layer.[^kyverno-docs]

## Companies piloting

Meta is the named enterprise case.[^cncf-meta-kargo] No public case of an agent autonomously promoting to production was found.

## Funding and market

GitOps tooling is largely open source and bundled by platform vendors and cloud providers. Commercial value sits in the portal, policy and fleet layers above it.

## Expected in the next 3-4 months (to April 2027)

*Inference, not vendor commitments.*

- Agent-author metadata conventions appear in platform team docs.
- Fleet-scale promotion (hundreds of clusters) becomes the demo that vendors compete on.
- Expect GitOps controllers to expose read-only state summarisation designed for agent consumption.

## Open questions

- Should agent-proposed diffs carry a separate approval requirement? Teams disagree.
- How are secrets and generated manifests kept out of an agent's readable repository? Policy-only today.

## Sources

[^argocd-docs]: Argo Project (CNCF), "Argo CD documentation", <https://argo-cd.readthedocs.io/en/stable/>. Retrieved 2026-12-16 (primary).
[^kargo-docs]: Argo Project (CNCF), "Kargo documentation", <https://docs.kargo.io/>. Retrieved 2026-12-16 (primary).
[^cncf-meta-kargo]: CNCF, "Meta Wins CNCF End User Case Study Contest for Accelerating AI Infrastructure Deployments From Hours to Minutes", <https://www.cncf.io/announcements/2026/11/11/meta-wins-cncf-end-user-case-study-contest-for-accelerating-ai-infrastructure-deployments-from-hours-to-minutes/>. Published 2026-11-11. Retrieved 2026-12-16 (primary).
[^platformeng-maturity-2026]: platformengineering.org (State of Platform Engineering Vol. 4), "Platform engineering maturity in 2026: What the data tells us", <https://platformengineering.org/blog/platform-engineering-maturity-in-2026>. Published 2026-01-13. Retrieved 2026-12-16 (research).
[^kyverno-docs]: Kyverno (CNCF), "Kyverno documentation", <https://kyverno.io/docs/introduction/>. Retrieved 2026-12-16 (primary).

## Related pages

- `uses` → [argocd](../tools/argocd.md)
- `uses` → [change-management](../workflows/change-management.md)
- `uses` → [application-lifecycle](../workflows/application-lifecycle.md)
- `uses` → [kubernetes-platform](kubernetes-platform.md)
