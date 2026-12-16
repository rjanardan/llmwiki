---
title: "HashiCorp Vault"
type: Tool
slug: hashicorp-vault
summary: "Secrets management and identity-based credential brokering, including dynamic database credentials and key management."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [tool, secrets, identity, security]
sources: [vault-docs, aws-devops-agent-ga]
relations:
  - type: used-by
    target: /pages/workflows/secrets-and-workload-identity.md
  - type: competes-with
    target: /pages/tools/kyverno.md
---

# HashiCorp Vault

> Secrets management and identity-based credential brokering, including dynamic database credentials and key management.

## What it is

A secrets manager that issues short-lived credentials on demand against workload identity, stores and rotates secrets, and manages encryption keys.[^vault-docs]

## How AI changes it

The pattern agents need already exists: a workload identity asks Vault for a scoped, short-lived credential. An agent with its own identity and tool-scoped secrets is the same design. What is missing is a cross-vendor convention for the agent's identity and delegation chain.[^vault-docs]

## Research in progress

Machine identity for autonomous software; agent delegation models. No standard found in the sources read.

## Companies piloting

Hyperscaler agent products ship their own identity models rather than Vault integration.[^aws-devops-agent-ga]

## Funding and market

HashiCorp is part of IBM; workload identity providers compete on breadth.

## Next 3-4 months (to April 2027)

*Inference.*

- Secret managers document agent credential issuance explicitly.
- Engineering write-ups on scoping an on-call agent's access.

## Open questions

- What is the minimum permission set for an investigative agent?
- How is a long-running agent's credential rotated?

## Sources

[^vault-docs]: HashiCorp, "Vault documentation", https://developer.hashicorp.com/vault/docs. Retrieved 2026-12-16 (primary).
[^aws-devops-agent-ga]: AWS, "AWS DevOps Agent is now generally available", https://aws.amazon.com/about-aws/whats-new/2026/03/aws-devops-agent-generally-available/. Published 2026-03-31. Retrieved 2026-12-16 (primary).

## Related pages

- `used-by` → [secrets-and-workload-identity](../workflows/secrets-and-workload-identity.md)
- `competes-with` → [kyverno](kyverno.md)
