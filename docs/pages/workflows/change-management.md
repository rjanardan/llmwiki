---
title: "Change management through GitOps"
type: Workflow
slug: change-management
summary: "Every production change proposed as a reviewable diff, promoted across environments, with evidence of who approved what."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [workflow, lifecycle, gitops]
sources: [argocd-docs, kargo-docs, cncf-meta-kargo, kyverno-docs, backstage-docs, aws-devops-agent-ga, platformeng-maturity-2026]
relations:
  - type: depends-on
    target: /pages/capabilities/gitops.md
  - type: uses
    target: /pages/tools/argocd.md
  - type: uses
    target: /pages/tools/kyverno.md
  - type: follows
    target: /pages/workflows/application-lifecycle.md
---

# Change management through GitOps

> Every production change proposed as a reviewable diff, promoted across environments, with evidence of who approved what.

## What exists today

The Git repository is the change record. Desired state for each environment is a directory; Argo CD reconciles it into the cluster and reports drift; promotion between environments is a pull request, or with Kargo a promotion step on freight (a tested, versioned build artefact).[^argocd-docs][^kargo-docs] Policy engines (Kyverno) gate what may land, and the portal provides the ownership and approval record.[^kyverno-docs][^backstage-docs]

Meta's platform, running Argo CD and Kargo across about 100 clusters, is a published reference implementation: a simplified application definition, automated deployment configuration, independent release promotion and health verification, with deployment time cut from more than four hours to minutes.[^cncf-meta-kargo]

## Where AI changes the workflow

Change management is the workflow where agent involvement is easiest to govern, because the diff is the interface. An agent can propose changes, write a rationale, flag risk, and open the pull request; the review and merge remain human acts. The pattern is stable across vendors: the operational agents from AWS, Google and Microsoft investigate and recommend rather than silently change production.[^aws-devops-agent-ga]

The novel problem is provenance. Once agents open most pull requests, "who changed this" has two answers: the person who clicked merge and the tool that authored the diff. Reviewers need the second answer recorded, and Git gives no field for it.

## Research in progress

Kargo's environment promotion model is the most active open-source work here: it makes the promotion decision auditable and independently repeatable, which is what an agent would need to reason about a release.[^kargo-docs][^cncf-meta-kargo] Policy-as-code for agent-authored changes (labels, namespaces, provenance annotations) is a design discussion, not a shipped standard.

## Companies piloting

Meta is the named enterprise case.[^cncf-meta-kargo] Cloud-provider agents that read code repositories and delivery pipelines during investigation are available generally on AWS and in preview-adjacent form elsewhere.[^aws-devops-agent-ga]

## Funding and market

Change-management tooling is bundled inside the platform-engineering and GitOps markets. The measurement gap is worth noting: 29.6% of teams do not measure platform success at all, so the value of faster, agent-assisted change is usually asserted rather than measured.[^platformeng-maturity-2026]

## Expected in the next 3-4 months (to April 2027)

*Inference, not vendor commitments.*

- Commit trailers or pull-request metadata recording the authoring agent become a convention in platform teams that adopt agents.
- Expect at least one GitOps tool to add an explicit "agent-authored" filter in its user interface.
- Change-freeze and risk-window checks move into policy units agents can query.

## Open questions

- Should an agent-authored change count differently in a change-failure review? Undecided.
- How is an agent's read access to repositories bounded and logged? Product-specific today.

## Sources

[^argocd-docs]: Argo Project (CNCF), "Argo CD documentation", https://argo-cd.readthedocs.io/en/stable/. Retrieved 2026-12-16 (primary).
[^kargo-docs]: Argo Project (CNCF), "Kargo documentation", https://docs.kargo.io/. Retrieved 2026-12-16 (primary).
[^cncf-meta-kargo]: CNCF, "Meta Wins CNCF End User Case Study Contest for Accelerating AI Infrastructure Deployments From Hours to Minutes", https://www.cncf.io/announcements/2026/11/11/meta-wins-cncf-end-user-case-study-contest-for-accelerating-ai-infrastructure-deployments-from-hours-to-minutes/. Published 2026-11-11. Retrieved 2026-12-16 (primary).
[^kyverno-docs]: Kyverno (CNCF), "Kyverno documentation", https://kyverno.io/docs/introduction/. Retrieved 2026-12-16 (primary).
[^backstage-docs]: Backstage (CNCF), "What is Backstage?", https://backstage.io/docs/overview/what-is-backstage/. Retrieved 2026-12-16 (primary).
[^aws-devops-agent-ga]: AWS, "AWS DevOps Agent is now generally available", https://aws.amazon.com/about-aws/whats-new/2026/03/aws-devops-agent-generally-available/. Published 2026-03-31. Retrieved 2026-12-16 (primary).
[^platformeng-maturity-2026]: platformengineering.org (State of Platform Engineering Vol. 4), "Platform engineering maturity in 2026: What the data tells us", https://platformengineering.org/blog/platform-engineering-maturity-in-2026. Published 2026-01-13. Retrieved 2026-12-16 (research).

## Related pages

- `depends-on` → [gitops](../capabilities/gitops.md)
- `uses` → [argocd](../tools/argocd.md)
- `uses` → [kyverno](../tools/kyverno.md)
- `follows` → [application-lifecycle](application-lifecycle.md)
