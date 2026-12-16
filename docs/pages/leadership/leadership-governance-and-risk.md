---
title: "Governance, risk and audit"
type: Leadership
slug: leadership-governance-and-risk
summary: "The control set a director owns: change governance, policy-as-code, access, data protection, third-party and AI risk."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [leadership, governance, risk, security, policy]
sources: [nist-genai-profile, kyverno-docs, vault-docs, cncf-survey-2025, dora-2025, platformeng-maturity-2026, aws-devops-agent-ga, argocd-docs, gcp-cloud-assist, azure-sre-agent, azure-sre-agent]
relations:
  - type: depends-on
    target: /pages/capabilities/kubernetes-platform.md
  - type: uses
    target: /pages/workflows/secrets-and-workload-identity.md
  - type: uses
    target: /pages/workflows/change-management.md
  - type: uses
    target: /pages/leadership/leadership-ai-strategy.md
---

# Governance, risk and audit

> The control set a director owns: change governance, policy-as-code, access, data protection, third-party and AI risk.

## What exists today

Platform governance is a small set of enforceable controls rather than a document: policy-as-code at admission (Kyverno policies for required labels, resource limits, image provenance), workload identity with short-lived credentials (Vault or cloud-native identity federation), change records through Git (Argo CD), an inventory of what exists and who owns it (the catalog), and an audit trail that joins identity to action.[^kyverno-docs][^vault-docs][^argocd-docs]

The test of a control is whether it is automatic and whether an auditor can read it without asking an engineer. Most organisations are part-way: policy exists in clusters but not in the build pipeline, or change records exist in the ticketing system but not in the deployment repository.

## Where AI changes it

Three risks are new or sharpened:

1. **Agent identity and permissions.** Operational agents need read access to telemetry, code and runbooks; each vendor product defines its own scoped identity (AWS DevOps Agent, Gemini Cloud Assist, Azure SRE Agent).[^aws-devops-agent-ga][^gcp-cloud-assist][^azure-sre-agent] A director should require a written policy: which identity, what scope, what audit record, what human approval for write actions.
2. **AI-generated change volume.** With 90% of practitioners using AI at work and 30% reporting little or no trust in AI-generated code, review and provenance matter more than raw throughput.[^dora-2025] Provenance fields for agent-authored changes are a governance gap in tooling today.
3. **Generative AI risk.** The NIST AI Risk Management Framework's generative profile (NIST AI 600-1, July 2024) supplies a structured approach (govern, map, measure, manage) that maps cleanly onto platform controls: inventory of models in use, data handling rules, evaluation gates, incident reporting.[^nist-genai-profile]

## Research and frameworks

NIST AI 600-1 for AI risk; the CNCF maturity model for platform controls; the 2025 CNCF survey for the exposure baseline — 82% of container users run Kubernetes in production while 66% of organisations hosting generative AI models run inference on it.[^nist-genai-profile][^cncf-survey-2025]

## Companies piloting

Cloud providers document agent permission models product by product; no public cross-vendor standard for agent authorisation was found.[^aws-devops-agent-ga][^azure-sre-agent]

## Funding and market

Governance spend is bundled into existing security and compliance budgets; the AI-governance category is growing but has no reliable public funding data in this wiki's sources.

## Expected in the next 3-4 months (to April 2027)

*Inference, not vendor commitments.*

- Expect audit findings about agent access to production data before vendor standards exist.
- Provenance rules for agent-authored changes get written into change-management policy.
- Model inventory and evaluation-gate evidence become part of platform compliance reporting.

## Open questions

- Who signs off an agent's access to customer data when the agent is embedded in a vendor's observability platform?
- How is an agent's action attributed in an audit trail — to the agent, the team that configured it, or the human who approved it?

## Sources

[^nist-genai-profile]: NIST, "Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile (NIST AI 600-1)", https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence. Published 2024-07-26. Retrieved 2026-12-16 (primary).
[^kyverno-docs]: Kyverno (CNCF), "Kyverno documentation", https://kyverno.io/docs/introduction/. Retrieved 2026-12-16 (primary).
[^vault-docs]: HashiCorp, "Vault documentation", https://developer.hashicorp.com/vault/docs. Retrieved 2026-12-16 (primary).
[^cncf-survey-2025]: CNCF, "Kubernetes Established as the De Facto 'Operating System' for AI as Production Use Hits 82% in 2025 (CNCF Annual Cloud Native Survey)", https://www.cncf.io/announcements/2026/01/20/kubernetes-established-as-the-de-facto-operating-system-for-ai-as-production-use-hits-82-in-2025-cncf-annual-cloud-native-survey/. Published 2026-01-20. Retrieved 2026-12-16 (research).
[^dora-2025]: Google Cloud (DORA), "Announcing the 2025 DORA Report: State of AI-Assisted Software Development", https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report. Published 2025-09-23. Retrieved 2026-12-16 (research).
[^platformeng-maturity-2026]: platformengineering.org (State of Platform Engineering Vol. 4), "Platform engineering maturity in 2026: What the data tells us", https://platformengineering.org/blog/platform-engineering-maturity-in-2026. Published 2026-01-13. Retrieved 2026-12-16 (research).
[^aws-devops-agent-ga]: AWS, "AWS DevOps Agent is now generally available", https://aws.amazon.com/about-aws/whats-new/2026/03/aws-devops-agent-generally-available/. Published 2026-03-31. Retrieved 2026-12-16 (primary).
[^argocd-docs]: Argo Project (CNCF), "Argo CD documentation", https://argo-cd.readthedocs.io/en/stable/. Retrieved 2026-12-16 (primary).
[^gcp-cloud-assist]: Google Cloud, "Gemini Cloud Assist product page", https://cloud.google.com/products/gemini/cloud-assist. Retrieved 2026-12-16 (primary).
[^azure-sre-agent]: Microsoft, "Azure SRE Agent documentation", https://learn.microsoft.com/en-us/azure/sre-agent/. Retrieved 2026-12-16 (primary).
[^azure-sre-agent]: Microsoft, "Azure SRE Agent documentation", https://learn.microsoft.com/en-us/azure/sre-agent/. Retrieved 2026-12-16 (primary).

## Related pages

- `depends-on` → [kubernetes-platform](../capabilities/kubernetes-platform.md)
- `uses` → [secrets-and-workload-identity](../workflows/secrets-and-workload-identity.md)
- `uses` → [change-management](../workflows/change-management.md)
- `uses` → [leadership-ai-strategy](leadership-ai-strategy.md)
