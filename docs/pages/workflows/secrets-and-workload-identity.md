---
title: "Secrets and workload identity"
type: Workflow
slug: secrets-and-workload-identity
summary: "How workloads get credentials, how long those credentials live, and how agent identities fit the same model."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [workflow, security, secrets, identity, policy]
sources: [vault-docs, kyverno-docs, k8s-docs, aws-devops-agent-ga, gcp-cloud-assist, azure-sre-agent, k8s-wg-device-management]
relations:
  - type: depends-on
    target: /pages/capabilities/kubernetes-platform.md
  - type: uses
    target: /pages/tools/hashicorp-vault.md
  - type: uses
    target: /pages/tools/kyverno.md
  - type: follows
    target: /pages/workflows/provision-a-new-service.md
---

# Secrets and workload identity

> How workloads get credentials, how long those credentials live, and how agent identities fit the same model.

## What exists today

Established pattern: no static secrets in Git; workloads authenticate with their platform identity (Kubernetes service accounts federated to a cloud identity provider) and receive short-lived tokens; a secret manager (HashiCorp Vault, or a cloud-native secret store) brokers database credentials, certificates and encryption keys; policy enforces that pods cannot mount secrets they should not.[^vault-docs][^k8s-docs][^kyverno-docs]

Rotation, audit and least privilege are the operational workload. Most breaches in this area come from long-lived credentials in the wrong place, not from weak cryptography.

## Where AI changes the workflow

Agents make this harder before they make it easier. An operational agent needs read access to telemetry, code, runbooks and sometimes cluster state to investigate an incident; giving it a human's broad credentials collapses least privilege. The products answer with scoped agent identities and per-tool permissions (AWS DevOps Agent, Gemini Cloud Assist, Azure SRE Agent each define their own).[^aws-devops-agent-ga][^gcp-cloud-assist][^azure-sre-agent]

The useful direction is an agent as a workload: its own identity, short-lived credentials, policy-bounded actions, full audit. That is the same pattern as any service account, which is encouraging because the platform already knows how to do it. The discouraging part is that no cross-vendor standard for agent authorisation was found.

## Research in progress

Agent identity and delegation are the open problems: which human an agent acts for, how that is expressed in a token, and how it is revoked. Standards bodies are working on delegation in adjacent contexts, but nothing in the sources read fixes the model for platform agents. Secrets engines themselves are mature; the research is at the authorisation layer.

## Companies piloting

All three hyperscalers ship agent products with their own identity models; none publishes the full permission scope in the announcements read.[^aws-devops-agent-ga][^gcp-cloud-assist][^azure-sre-agent] Platform teams running Vault or cloud-native secret stores are the likely first adopters of an agent-identity pattern, since the store already issues scoped credentials.

## Funding and market

Identity and secrets management is consolidated (HashiCorp under IBM). The growth area is machine identity and workload attestation, which agent adoption increases.

## Expected in the next 3-4 months (to April 2027)

*Inference, not vendor commitments.*

- Expect secret managers to document agent-specific credential issuance (short-lived, tool-scoped) as a named feature.
- Policy engines add rules for agent-created resources, including resource names and labels.
- First public write-ups of agent credential compromise; plan for that review now.

## Open questions

- What is the minimum permission set for an agent that investigates incidents? Undefined publicly.
- How is an agent's session revoked mid-investigation? Product-specific.

## Sources

[^vault-docs]: HashiCorp, "Vault documentation", https://developer.hashicorp.com/vault/docs. Retrieved 2026-12-16 (primary).
[^kyverno-docs]: Kyverno (CNCF), "Kyverno documentation", https://kyverno.io/docs/introduction/. Retrieved 2026-12-16 (primary).
[^k8s-docs]: Kubernetes, "Kubernetes documentation", https://kubernetes.io/docs/concepts/. Retrieved 2026-12-16 (primary).
[^aws-devops-agent-ga]: AWS, "AWS DevOps Agent is now generally available", https://aws.amazon.com/about-aws/whats-new/2026/03/aws-devops-agent-generally-available/. Published 2026-03-31. Retrieved 2026-12-16 (primary).
[^gcp-cloud-assist]: Google Cloud, "Gemini Cloud Assist product page", https://cloud.google.com/products/gemini/cloud-assist. Retrieved 2026-12-16 (primary).
[^azure-sre-agent]: Microsoft, "Azure SRE Agent documentation", https://learn.microsoft.com/en-us/azure/sre-agent/. Retrieved 2026-12-16 (primary).
[^k8s-wg-device-management]: Kubernetes, "Spotlight on WG Device Management", https://kubernetes.io/blog/2026/06/24/wg-device-management-spotlight-2026/. Published 2026-06-24. Retrieved 2026-12-16 (primary).

## Related pages

- `depends-on` → [kubernetes-platform](../capabilities/kubernetes-platform.md)
- `uses` → [hashicorp-vault](../tools/hashicorp-vault.md)
- `uses` → [kyverno](../tools/kyverno.md)
- `follows` → [provision-a-new-service](provision-a-new-service.md)
