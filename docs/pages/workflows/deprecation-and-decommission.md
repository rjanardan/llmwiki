---
title: "Deprecation and decommission"
type: Workflow
slug: deprecation-and-decommission
summary: "Retiring a service, a cluster or a platform capability: removing traffic, data, credentials, cost and the catalog record."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [workflow, lifecycle, cost]
sources: [backstage-docs, platformeng-maturity-2026, finops-2026, argocd-docs, k8s-docs]
relations:
  - type: depends-on
    target: /pages/capabilities/internal-developer-platform.md
  - type: uses
    target: /pages/tools/backstage.md
  - type: follows
    target: /pages/workflows/application-lifecycle.md
---

# Deprecation and decommission

> Retiring a service, a cluster or a platform capability: removing traffic, data, credentials, cost and the catalog record.

## What exists today

Retirement is the least automated workflow in most platforms. The manual sequence: announce deprecation, freeze new users, migrate remaining consumers, remove traffic, revoke credentials, delete infrastructure, archive data according to retention policy, close the catalog entry, remove dashboards and alerts, and confirm the cost line disappeared.[^backstage-docs]

The genuinely hard part is discovery: who still calls this service? Dependency inference from traces, ingress logs and network policy rarely gives a complete answer, so decommission stalls on the last unknown consumer. Guardrails are thin, which is why zombie services persist and why cost reviews keep finding them.[^finops-2026]

## Where AI changes the workflow

Deprecation is a reading and summarising task, which is where agents are strong. Useful steps an agent can own:

- **Evidence assembly.** From telemetry, API logs and repository references, produce the list of consumers with confidence levels and the exact query behind each claim.
- **Migration drafting.** For each consumer, a proposed migration change (dependency bump, endpoint swap) as a pull request.
- **Data handling checklist.** Which volumes, snapshots, keys and exports exist, and which retention rule applies. The agent proposes; a data owner signs.

The failure mode is a confidently incomplete consumer list. Retirement decisions need a telemetry-truth check, not only an agent summary, so the agent should be required to state what it could not see.

## Research in progress

No dedicated research line found. The closest is catalog-driven dependency mapping in Backstage and Kargo-style delivery records that show who deploys from which artefact.[^backstage-docs][^argocd-docs]

## Companies piloting

Not evidenced in public sources. Platform teams report zombie-service cleanups as an internal project, not a product. This is a gap worth watching.

## Funding and market

Cost recovery is the funding case: retiring services is the cheapest capacity. A large share of platform teams still do not measure success at all (29.6%), which makes the savings argument hard to close.[^platformeng-maturity-2026]

## Expected in the next 3-4 months (to April 2027)

*Inference, not vendor commitments.*

- "Unused service" detection becomes a catalog feature with an agent-written evidence file.
- Expect deprecation timelines enforced through policy (annotation on the resource, admission warning after a date).[^k8s-docs]
- Cost tools start reporting "retired, verify" lines so savings are auditable.

## Open questions

- How long should decommission evidence be kept, and in what form? Retention policy is per-company.
- Who signs the destruction of data when the service's last owner has left? No convention found.

## Sources

[^backstage-docs]: Backstage (CNCF), "What is Backstage?", https://backstage.io/docs/overview/what-is-backstage/. Retrieved 2026-12-16 (primary).
[^platformeng-maturity-2026]: platformengineering.org (State of Platform Engineering Vol. 4), "Platform engineering maturity in 2026: What the data tells us", https://platformengineering.org/blog/platform-engineering-maturity-in-2026. Published 2026-01-13. Retrieved 2026-12-16 (research).
[^finops-2026]: FinOps Foundation / Linux Foundation, "State of FinOps Survey: AI Value and Skills Top Priorities as FinOps Matures Across Technology Value", https://www.linuxfoundation.org/press/state-of-finops-survey-ai-value-and-skills-top-priorities-as-finops-matures-across-technology-value-98-manage-ai-90-saas-64-licensing-48-data-center-1. Published 2026-02-19. Retrieved 2026-12-16 (research).
[^argocd-docs]: Argo Project (CNCF), "Argo CD documentation", https://argo-cd.readthedocs.io/en/stable/. Retrieved 2026-12-16 (primary).
[^k8s-docs]: Kubernetes, "Kubernetes documentation", https://kubernetes.io/docs/concepts/. Retrieved 2026-12-16 (primary).

## Related pages

- `depends-on` → [internal-developer-platform](../capabilities/internal-developer-platform.md)
- `uses` → [backstage](../tools/backstage.md)
- `follows` → [application-lifecycle](application-lifecycle.md)
