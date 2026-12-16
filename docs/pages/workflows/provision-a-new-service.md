---
title: "Provision a new service"
type: Workflow
slug: provision-a-new-service
summary: "A developer declares a new service and gets repo, pipeline, runtime, namespace, catalog entry, dashboards and on-call in one step."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [workflow, lifecycle, portal, gitops, developer-experience]
sources: [platformeng-maturity-2026, backstage-docs, backstage-mcp-actions, argocd-docs, kyverno-docs, cncf-platform-maturity, otel-genai, aws-devops-agent-ga, gcp-cloud-assist, azure-sre-agent, emergen-platform-market]
relations:
  - type: depends-on
    target: /pages/capabilities/golden-path.md
  - type: depends-on
    target: /pages/capabilities/internal-developer-platform.md
  - type: uses
    target: /pages/tools/backstage.md
  - type: uses
    target: /pages/tools/argocd.md
  - type: follows
    target: /pages/workflows/application-lifecycle.md
---

# Provision a new service

> A developer declares a new service and gets repo, pipeline, runtime, namespace, catalog entry, dashboards and on-call in one step.

## What exists today

A platform team codifies a **golden path**: a template that creates the repository, CI pipeline, infrastructure module, Kubernetes namespace with quotas and network policy, Argo CD application, catalog entry and default SLO dashboard in one action. The portal is the entry point: [backstage](../tools/backstage.md) is the reference implementation, with a Software Catalog and a scaffolder; [port](../companies/port.md) and vendor internal developer platforms offer a software-as-a-service alternative.[^backstage-docs]

Adoption is still uneven. In the 2025 survey behind the 2026 maturity report, 36.6% of adopters relied on mandates and extrinsic push while 28.2% reported intrinsic pull, and the largest cohort (45.5%) ran dedicated but mainly reactive platform teams.[^platformeng-maturity-2026] The controls that make provisioning safe are policy-as-code (Kyverno admission rules on namespaces, labels, resource limits and image provenance), Git as the only write path, and a catalog that records ownership.[^kyverno-docs]

## Where AI changes the workflow

The request becomes conversational: "I need a queue consumer with a Postgres database in Mumbai" is resolved against the catalog of approved templates, and the agent opens the same pull requests a human would. What makes this more than a chat wrapper is machine-callable platform actions: Backstage's MCP Actions Backend exposes registered Actions as Model Context Protocol tools, so an agent scaffolds through the platform's own interface instead of generating files from scratch.[^backstage-mcp-actions]

Two risks dominate early deployments. An agent that generates infrastructure outside the golden path quietly rebuilds shadow information technology. And the reviewer can no longer tell by eye whether a template was used correctly, so admission policy and diff review stay mandatory.

## Research in progress

Portal-side agent interfaces (the MCP actions work in Backstage) and GenAI semantic conventions in OpenTelemetry, which give tool calls and agent spans standard attributes so a scaffold request can be traced end to end.[^otel-genai] On the measurement side, the maturity model's "participatory adoption" stage is the ceiling most organisations have not reached, and it is the natural place for agent-authored contributions to be scored.[^cncf-platform-maturity]

## Companies piloting

Cloud providers ship operational agents adjacent to this step: Google Cloud's Gemini Cloud Assist, Microsoft's Azure SRE Agent, and AWS DevOps Agent, generally available since 31 March 2026, which reports investigation across AWS, multicloud and on-prem estates.[^aws-devops-agent-ga][^gcp-cloud-assist][^azure-sre-agent] None of these is a service-scaffolding product; they matter here because the same agent identity, audit trail and permission model will be reused.

Named enterprises running agent-driven service provisioning in production were not found in public sources as of December 2026. Vendor claims of autonomous provisioning should be treated as unverified until an operator publishes a case study.

## Funding and market

Analyst estimates put the platform engineering market at USD 7.30 billion in 2026 rising to USD 36.28 billion by 2035 at a 19.5% compound annual growth rate, a vendor-adjacent projection rather than audited data.[^emergen-platform-market] Portal vendors are the segment most exposed to agents changing the interface layer.

## Expected in the next 3-4 months (to April 2027)

*Inference from the sources above, not vendor commitments.*

- MCP-exposed portal actions move from add-on to expected integration surface for internal developer platform vendors.
- Golden path templates start being scored by agent success rate (share of agent-initiated scaffolds that pass policy and deploy cleanly) alongside human time-to-first-deploy.
- Policy engines get agent-aware rules: which identity opened the pull request, which tool produced it, what it read.
- Expect at least one major portal vendor to bundle an agent at the catalog rather than at the cluster.

## Open questions

- Does agent-authored scaffolding raise or lower the share of services on the golden path? No published data either way.
- What identity does an agent use to call platform actions, and how is it audited? Documented per product, not standardised.

## Sources

[^platformeng-maturity-2026]: platformengineering.org (State of Platform Engineering Vol. 4), "Platform engineering maturity in 2026: What the data tells us", https://platformengineering.org/blog/platform-engineering-maturity-in-2026. Published 2026-01-13. Retrieved 2026-12-16 (research).
[^backstage-docs]: Backstage (CNCF), "What is Backstage?", https://backstage.io/docs/overview/what-is-backstage/. Retrieved 2026-12-16 (primary).
[^backstage-mcp-actions]: Backstage (CNCF), "MCP Actions Backend", https://backstage.io/docs/ai/mcp-actions/. Retrieved 2026-12-16 (primary).
[^argocd-docs]: Argo Project (CNCF), "Argo CD documentation", https://argo-cd.readthedocs.io/en/stable/. Retrieved 2026-12-16 (primary).
[^kyverno-docs]: Kyverno (CNCF), "Kyverno documentation", https://kyverno.io/docs/introduction/. Retrieved 2026-12-16 (primary).
[^cncf-platform-maturity]: CNCF TAG App Delivery, "Platform Engineering Maturity Model", https://tag-app-delivery.cncf.io/whitepapers/platform-eng-maturity-model/. Retrieved 2026-12-16 (primary).
[^otel-genai]: OpenTelemetry, "Inside the LLM Call: GenAI Observability with OpenTelemetry", https://opentelemetry.io/blog/2026/genai-observability/. Published 2026-05-14. Retrieved 2026-12-16 (primary).
[^aws-devops-agent-ga]: AWS, "AWS DevOps Agent is now generally available", https://aws.amazon.com/about-aws/whats-new/2026/03/aws-devops-agent-generally-available/. Published 2026-03-31. Retrieved 2026-12-16 (primary).
[^gcp-cloud-assist]: Google Cloud, "Gemini Cloud Assist product page", https://cloud.google.com/products/gemini/cloud-assist. Retrieved 2026-12-16 (primary).
[^azure-sre-agent]: Microsoft, "Azure SRE Agent documentation", https://learn.microsoft.com/en-us/azure/sre-agent/. Retrieved 2026-12-16 (primary).
[^emergen-platform-market]: Emergen Research, "Platform Engineering Market Size, Share & Trends (2025-2035)", https://www.emergenresearch.com/industry-report/platform-engineering-market. Retrieved 2026-12-16 (secondary).

## Related pages

- `depends-on` → [golden-path](../capabilities/golden-path.md)
- `depends-on` → [internal-developer-platform](../capabilities/internal-developer-platform.md)
- `uses` → [backstage](../tools/backstage.md)
- `uses` → [argocd](../tools/argocd.md)
- `follows` → [application-lifecycle](application-lifecycle.md)
