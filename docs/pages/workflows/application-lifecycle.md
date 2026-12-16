---
title: "Application lifecycle: build, release, operate, retire"
type: Workflow
slug: application-lifecycle
summary: "The states a service passes through, who owns it at each, and the evidence required to move between them."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [workflow, lifecycle, catalog]
sources: [platformeng-maturity-2026, backstage-docs, argocd-docs, kargo-docs, cncf-meta-kargo, finops-2026, cncf-platform-maturity, emergen-platform-market, aws-devops-agent-ga, gcp-cloud-assist, azure-sre-agent]
relations:
  - type: depends-on
    target: /pages/capabilities/internal-developer-platform.md
  - type: uses
    target: /pages/tools/backstage.md
  - type: uses
    target: /pages/tools/argocd.md
  - type: follows
    target: /pages/workflows/provision-a-new-service.md
  - type: follows
    target: /pages/workflows/deprecation-and-decommission.md
---

# Application lifecycle: build, release, operate, retire

> The states a service passes through, who owns it at each, and the evidence required to move between them.

## What exists today

Most organisations model lifecycle implicitly: a service exists while someone remembers it. Mature platforms make states explicit in the catalog (idea, experimental, production, deprecated, decommissioned), each with an owner, support tier, service level objective and data-retention class. The catalog entry is the record; the delivery pipeline argues that deployed state matches it.[^backstage-docs]

Four moves dominate lifecycle cost: promotion of a build from staging to production, dependency and base-image currency, ownership transfer when a team reorganises, and retirement. Argo CD reconciles desired state per environment; Kargo adds environment promotion and freight as first-class objects.[^argocd-docs][^kargo-docs] Meta's Cloud Foundation team runs a GitOps platform across about 100 Kubernetes clusters using Argo CD and Kargo, cutting routine application deployment from more than four hours to minutes by separating application delivery from Terraform-managed infrastructure provisioning.[^cncf-meta-kargo]

## Where AI changes the workflow

Three parts are already shaped by agents: change description (release notes and promotion risk drafted from the diff), drift triage (explaining why a service is out of sync and whether it matters), and retirement (finding services with no traffic, no owner or no recent deploy and proposing a decommission plan). The evidence is agent-assisted pull requests rather than autonomous lifecycle decisions.

Where it breaks: an agent cannot own a service. Accountability is a named human or team in the catalog, and no current vendor product changes that.

## Research in progress

Meta's result shows the plumbing agents will operate on: a simplified application definition, automated deployment configuration, independent release promotion and health verification.[^cncf-meta-kargo] The platform engineering maturity model gives researchers a way to place agents against stages instead of treating "AI in platform engineering" as one bucket.[^cncf-platform-maturity] Measurement is the weak point: 29.6% of surveyed teams still do not measure any type of success at all.[^platformeng-maturity-2026]

## Companies piloting

Application delivery automation at Meta (Argo CD plus Kargo across about 100 clusters) is the clearest named case.[^cncf-meta-kargo] Cloud-provider operational agents are in adjacent territory and publicly available, with limited public deployment detail.[^aws-devops-agent-ga][^gcp-cloud-assist][^azure-sre-agent]

## Funding and market

Lifecycle tooling sits inside the platform engineering market estimated at USD 7.30 billion for 2026 with a 19.5% projected compound annual growth rate to 2035.[^emergen-platform-market] The closer cash signal is FinOps: 98% of 1,192 respondents now manage AI spend, up from 31% two years earlier, which pushes lifecycle decisions toward cost ownership.[^finops-2026]

## Expected in the next 3-4 months (to April 2027)

*Inference, not vendor commitments.*

- Catalog plugins that surface lifecycle state to agents become a more common integration than agent-specific dashboards.
- "Stale service" detection ships as a default portal feature; the inputs (no traffic, no deploy, no owner) already sit in the catalog.
- Promotion gates gain a "who approved" field distinguishing human and agent review.

## Open questions

- Who is accountable when an agent promotes a change that breaks production? No standard answer found in public sources.
- How should lifecycle state be represented in OKF-style concept metadata so a downstream graph can query it? Open design question for the next format revision.

## Sources

[^platformeng-maturity-2026]: platformengineering.org (State of Platform Engineering Vol. 4), "Platform engineering maturity in 2026: What the data tells us", https://platformengineering.org/blog/platform-engineering-maturity-in-2026. Published 2026-01-13. Retrieved 2026-12-16 (research).
[^backstage-docs]: Backstage (CNCF), "What is Backstage?", https://backstage.io/docs/overview/what-is-backstage/. Retrieved 2026-12-16 (primary).
[^argocd-docs]: Argo Project (CNCF), "Argo CD documentation", https://argo-cd.readthedocs.io/en/stable/. Retrieved 2026-12-16 (primary).
[^kargo-docs]: Argo Project (CNCF), "Kargo documentation", https://docs.kargo.io/. Retrieved 2026-12-16 (primary).
[^cncf-meta-kargo]: CNCF, "Meta Wins CNCF End User Case Study Contest for Accelerating AI Infrastructure Deployments From Hours to Minutes", https://www.cncf.io/announcements/2026/11/11/meta-wins-cncf-end-user-case-study-contest-for-accelerating-ai-infrastructure-deployments-from-hours-to-minutes/. Published 2026-11-11. Retrieved 2026-12-16 (primary).
[^finops-2026]: FinOps Foundation / Linux Foundation, "State of FinOps Survey: AI Value and Skills Top Priorities as FinOps Matures Across Technology Value", https://www.linuxfoundation.org/press/state-of-finops-survey-ai-value-and-skills-top-priorities-as-finops-matures-across-technology-value-98-manage-ai-90-saas-64-licensing-48-data-center-1. Published 2026-02-19. Retrieved 2026-12-16 (research).
[^cncf-platform-maturity]: CNCF TAG App Delivery, "Platform Engineering Maturity Model", https://tag-app-delivery.cncf.io/whitepapers/platform-eng-maturity-model/. Retrieved 2026-12-16 (primary).
[^emergen-platform-market]: Emergen Research, "Platform Engineering Market Size, Share & Trends (2025-2035)", https://www.emergenresearch.com/industry-report/platform-engineering-market. Retrieved 2026-12-16 (secondary).
[^aws-devops-agent-ga]: AWS, "AWS DevOps Agent is now generally available", https://aws.amazon.com/about-aws/whats-new/2026/03/aws-devops-agent-generally-available/. Published 2026-03-31. Retrieved 2026-12-16 (primary).
[^gcp-cloud-assist]: Google Cloud, "Gemini Cloud Assist product page", https://cloud.google.com/products/gemini/cloud-assist. Retrieved 2026-12-16 (primary).
[^azure-sre-agent]: Microsoft, "Azure SRE Agent documentation", https://learn.microsoft.com/en-us/azure/sre-agent/. Retrieved 2026-12-16 (primary).

## Related pages

- `depends-on` → [internal-developer-platform](../capabilities/internal-developer-platform.md)
- `uses` → [backstage](../tools/backstage.md)
- `uses` → [argocd](../tools/argocd.md)
- `follows` → [provision-a-new-service](provision-a-new-service.md)
- `follows` → [deprecation-and-decommission](deprecation-and-decommission.md)
