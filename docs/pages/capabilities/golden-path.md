---
title: "Golden path (paved road)"
type: Capability
slug: golden-path
summary: "The supported way to build and run a service: templates, defaults and guardrails that make the compliant option the easy one."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [capability, developer-experience, telemetry]
sources: [backstage-docs, cncf-platform-maturity, platformeng-maturity-2026, kyverno-docs, argocd-docs, backstage-mcp-actions]
relations:
  - type: uses
    target: /pages/capabilities/internal-developer-platform.md
  - type: uses
    target: /pages/workflows/provision-a-new-service.md
  - type: uses
    target: /pages/tools/kyverno.md
  - type: uses
    target: /pages/tools/argocd.md
---

# Golden path (paved road)

> The supported way to build and run a service: templates, defaults and guardrails that make the compliant option the easy one.

## What exists today

A golden path (also "paved road") packages a supported stack: repository layout, build pipeline, deployment manifests, observability defaults, security baseline, and the operational runbook, all delivered through a template. Backstage's scaffolder is the common implementation mechanism; policy engines enforce the boundaries the path assumes.[^backstage-docs][^kyverno-docs]

The measure of a golden path is not the number of templates but the share of services that use them. Adoption data shows the pressure: 36.6% of platform adopters rely on mandates and extrinsic push.[^platformeng-maturity-2026]

## Where AI changes it

A golden path written for humans is prose; a golden path written for agents is structured context. Templates that carry machine-readable metadata (when to use, what it provisions, what is optional, what policy applies) are far more likely to be used correctly by an agent than a document describing them.[^cncf-platform-maturity] This is the single most leverage-heavy change in the wiki: the same template serves two clients.

Risk: an agent that finds the golden path too restrictive will generate something outside it. The answer is policy (admission rules that reject non-conforming resources) rather than better prompting.

## Research in progress

No formal research programme found. Adjacent work is on scoring templates and on agent-facing API design.

## Companies piloting

Templates in portals are widespread; agent-consumed templates are early (Backstage MCP actions are the shipped primitive).[^backstage-mcp-actions]

## Funding and market

Templates are a feature, not a market. Their funding relevance is indirect: a good golden path is what makes a paid portal defensible.

## Expected in the next 3-4 months (to April 2027)

*Inference, not vendor commitments.*

- Golden path templates get explicit "for agents" metadata and an example prompt.
- Expect at least one public template registry with agent-usage telemetry.
- Policy coverage becomes part of what a golden path claims to guarantee.

## Open questions

- Should an agent be able to propose a new golden path variant? Who signs the template?
- How do you measure correctness of agent-filled templates apart from "it deployed"?

## Sources

[^backstage-docs]: Backstage (CNCF), "What is Backstage?", https://backstage.io/docs/overview/what-is-backstage/. Retrieved 2026-12-16 (primary).
[^cncf-platform-maturity]: CNCF TAG App Delivery, "Platform Engineering Maturity Model", https://tag-app-delivery.cncf.io/whitepapers/platform-eng-maturity-model/. Retrieved 2026-12-16 (primary).
[^platformeng-maturity-2026]: platformengineering.org (State of Platform Engineering Vol. 4), "Platform engineering maturity in 2026: What the data tells us", https://platformengineering.org/blog/platform-engineering-maturity-in-2026. Published 2026-01-13. Retrieved 2026-12-16 (research).
[^kyverno-docs]: Kyverno (CNCF), "Kyverno documentation", https://kyverno.io/docs/introduction/. Retrieved 2026-12-16 (primary).
[^argocd-docs]: Argo Project (CNCF), "Argo CD documentation", https://argo-cd.readthedocs.io/en/stable/. Retrieved 2026-12-16 (primary).
[^backstage-mcp-actions]: Backstage (CNCF), "MCP Actions Backend", https://backstage.io/docs/ai/mcp-actions/. Retrieved 2026-12-16 (primary).

## Related pages

- `uses` → [internal-developer-platform](internal-developer-platform.md)
- `uses` → [provision-a-new-service](../workflows/provision-a-new-service.md)
- `uses` → [kyverno](../tools/kyverno.md)
- `uses` → [argocd](../tools/argocd.md)
