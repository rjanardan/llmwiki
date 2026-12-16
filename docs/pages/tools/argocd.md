---
title: "Argo CD"
type: Tool
slug: argocd
summary: "GitOps continuous delivery controller for Kubernetes, with Kargo adding environment promotion and freight."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [tool, gitops, kubernetes, open-source]
sources: [argocd-docs, kargo-docs, cncf-meta-kargo, kyverno-docs]
relations:
  - type: used-by
    target: /pages/capabilities/gitops.md
  - type: used-by
    target: /pages/workflows/change-management.md
  - type: used-by
    target: /pages/workflows/application-lifecycle.md
---

# Argo CD

> GitOps continuous delivery controller for Kubernetes, with Kargo adding environment promotion and freight.

## What it is

A controller that reconciles Kubernetes resources from Git and reports drift and health, with a user interface and application sets for fleets. Kargo extends the model with promotion between environments and freight (tested build artefacts).[^argocd-docs][^kargo-docs]

## How AI changes it

The pull request is an approval boundary an agent can use safely. The gap is provenance: Git records authorship only at merge, so a convention for marking agent-authored changes is needed. Meta's fleet of about 100 clusters with Argo CD and Kargo shows the scale an agent would be operating at.[^cncf-meta-kargo]

## Research in progress

Promotion as a repeatable object (Kargo) is the relevant open-source design work; policy for what may be committed sits in Kyverno.[^kargo-docs][^kyverno-docs]

## Companies piloting

Meta (named). No public case of autonomous promotion found.

## Funding and market

Open source, bundled into platform vendors and managed offerings.

## Next 3-4 months (to April 2027)

*Inference.*

- Agent-author metadata conventions.
- Fleet-scale promotion as a vendor demo theme.
- Read-only state summaries shaped for agent consumption.

## Open questions

- Should agent-proposed diffs need a second approver?
- How do you keep secrets out of what an agent can read?

## Sources

[^argocd-docs]: Argo Project (CNCF), "Argo CD documentation", https://argo-cd.readthedocs.io/en/stable/. Retrieved 2026-12-16 (primary).
[^kargo-docs]: Argo Project (CNCF), "Kargo documentation", https://docs.kargo.io/. Retrieved 2026-12-16 (primary).
[^cncf-meta-kargo]: CNCF, "Meta Wins CNCF End User Case Study Contest for Accelerating AI Infrastructure Deployments From Hours to Minutes", https://www.cncf.io/announcements/2026/11/11/meta-wins-cncf-end-user-case-study-contest-for-accelerating-ai-infrastructure-deployments-from-hours-to-minutes/. Published 2026-11-11. Retrieved 2026-12-16 (primary).
[^kyverno-docs]: Kyverno (CNCF), "Kyverno documentation", https://kyverno.io/docs/introduction/. Retrieved 2026-12-16 (primary).

## Related pages

- `used-by` → [gitops](../capabilities/gitops.md)
- `used-by` → [change-management](../workflows/change-management.md)
- `used-by` → [application-lifecycle](../workflows/application-lifecycle.md)
