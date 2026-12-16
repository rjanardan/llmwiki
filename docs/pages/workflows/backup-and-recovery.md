---
title: "Backup, restore and disaster recovery"
type: Workflow
slug: backup-and-recovery
summary: "Defining recovery time and recovery point objectives, proving restores work, and rehearsing the plan."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [workflow, reliability]
sources: [velero-docs, sre-book, k8s-docs, cncf-heterogeneous, finops-2026]
relations:
  - type: depends-on
    target: /pages/capabilities/kubernetes-platform.md
  - type: uses
    target: /pages/workflows/incident-response.md
  - type: follows
    target: /pages/workflows/application-lifecycle.md
---

# Backup, restore and disaster recovery

> Defining recovery time and recovery point objectives, proving restores work, and rehearsing the plan.

## What exists today

For Kubernetes workloads, backup means both cluster objects and persistent volume data: Velero backs up resources and volumes, restores into the same or another cluster, and schedules periodic snapshots.[^velero-docs] For data stores the tool is the engine's own (managed snapshots, point-in-time recovery, logical dumps). The engineering discipline is the objective pair: recovery time objective and recovery point objective per service tier, recorded in the catalog, and **proven by a restore test**, because an untested backup is a belief.[^sre-book]

Most organisations can pass a restore; far fewer can state their recovery time objective with evidence from a rehearsal. That gap is the workflow's real problem.[^k8s-docs]

## Where AI changes the workflow

Documentation and rehearsal, not execution. The agent value is in three places: turning the messy recovery runbook into an executable checklist with dependencies ordered correctly; reading restore logs and explaining why a restore failed; and generating the recovery report (what was restored, to where, how long it took, what was lost) from the rehearsal evidence.

Autonomous restore in production should not be trusted yet: a restore is a destructive write, and the incorrect-restore case is worse than the outage it answers. Agent-assisted rehearsal in an isolated environment is the low-risk place to start.

## Research in progress

No specific research programme on agent-driven recovery was found. The adjacent technical work is on faster state recovery for stateful AI workloads, where model weights, checkpoint directories and vector stores add megabytes to terabytes of restore time. CNCF's heterogeneous-workload framing applies: the recovery unit is not just a pod, it is the dataset, the weights and the serving state.[^cncf-heterogeneous]

## Companies piloting

Cloud providers and backup vendors ship anomaly detection and policy recommendations (immutable storage, ransomware detection). Named enterprises running agent-driven restore rehearsal were not found in public sources. Treat this workflow as evidence-poor.

## Funding and market

Data protection is an incumbent market; the cost pressure is visible in FinOps data, where 48% of surveyed practitioners manage data-centre costs including storage spend.[^finops-2026] The funding thesis for startups is compliance reporting and rehearsal automation, not backup storage.

## Expected in the next 3-4 months (to April 2027)

*Inference, not vendor commitments.*

- Rehearsal-as-code: scheduled restore tests into ephemeral namespaces, with results recorded as evidence in the catalog.
- Expect backup vendors to add natural-language recovery reports, since the manual write-up is what nobody does.
- Recovery objectives become a field on the service catalog entry rather than a spreadsheet.

## Open questions

- What does "restore success" mean for a service with eventual consistency? Needs a per-service definition.
- How should recovery tests be scheduled so they do not contend with production capacity? No standard pattern found.

## Sources

[^velero-docs]: Velero (CNCF), "Velero documentation", https://velero.io/docs/v1.19/. Retrieved 2026-12-16 (primary).
[^sre-book]: Google, "Site Reliability Engineering (book, table of contents)", https://sre.google/sre-book/table-of-contents/. Published 2016. Retrieved 2026-12-16 (primary).
[^k8s-docs]: Kubernetes, "Kubernetes documentation", https://kubernetes.io/docs/concepts/. Retrieved 2026-12-16 (primary).
[^cncf-heterogeneous]: CNCF (Vultr), "CPU + GPU: Why AI platform engineering is a heterogeneous infrastructure problem", https://www.cncf.io/blog/2026/09/04/cpu-gpu-why-ai-platform-engineering-is-a-heterogeneous-infrastructure-problem/. Published 2026-09-04. Retrieved 2026-12-16 (secondary).
[^finops-2026]: FinOps Foundation / Linux Foundation, "State of FinOps Survey: AI Value and Skills Top Priorities as FinOps Matures Across Technology Value", https://www.linuxfoundation.org/press/state-of-finops-survey-ai-value-and-skills-top-priorities-as-finops-matures-across-technology-value-98-manage-ai-90-saas-64-licensing-48-data-center-1. Published 2026-02-19. Retrieved 2026-12-16 (research).

## Related pages

- `depends-on` → [kubernetes-platform](../capabilities/kubernetes-platform.md)
- `uses` → [incident-response](incident-response.md)
- `follows` → [application-lifecycle](application-lifecycle.md)
