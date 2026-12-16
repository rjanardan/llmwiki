---
title: "HashiCorp"
type: Company
slug: hashicorp
summary: "Infrastructure-as-code and secrets vendor (Terraform, Vault), now part of IBM."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [company, infrastructure-as-code, security, vendor]
sources: [terraform-docs, vault-docs, finops-2026]
relations:
  - type: competes-with
    target: /pages/tools/crossplane.md
  - type: uses
    target: /pages/capabilities/infrastructure-as-code.md
  - type: uses
    target: /pages/workflows/secrets-and-workload-identity.md
---

# HashiCorp

> Infrastructure-as-code and secrets vendor (Terraform, Vault), now part of IBM.

## What it is

The vendor behind Terraform (infrastructure as code) and Vault (secrets and identity-based credential brokering), acquired by IBM; the OpenTofu fork was created after Terraform's licence change.[^terraform-docs][^vault-docs]

## Where AI sits in the product

The products are the substrate agents act on rather than agent products themselves: an agent proposing a Terraform plan or requesting a scoped Vault credential. The company's own AI positioning was not read in a primary source here, so the honest statement is that the products are the current interface, and the vendor's agent feature set is not documented in this wiki yet.

## Pilots and named customers

Not found in the sources read.

## Funding and market

Owned by IBM. Infrastructure-as-code and identity spend sits inside initial platform budgets; the FinOps survey shows cost and identity scope expanding together, which favours vendors selling both sides.[^finops-2026]

## Next 3-4 months (to April 2027)

*Inference, not announcements.*

- Plan-summary and policy-aware change tooling, whether in-house or via partners.
- Agent credential issuance documented in the secrets product.
- Licensing and go-to-market changes as the IBM integration proceeds.

## Open questions

- Does the OpenTofu fork capture the agent-tooling ecosystem or stay a drop-in alternative?
- How does the vendor price agent-driven API usage?

## Sources

[^terraform-docs]: HashiCorp, "Terraform documentation", https://developer.hashicorp.com/terraform/docs. Retrieved 2026-12-16 (primary).
[^vault-docs]: HashiCorp, "Vault documentation", https://developer.hashicorp.com/vault/docs. Retrieved 2026-12-16 (primary).
[^finops-2026]: FinOps Foundation / Linux Foundation, "State of FinOps Survey: AI Value and Skills Top Priorities as FinOps Matures Across Technology Value", https://www.linuxfoundation.org/press/state-of-finops-survey-ai-value-and-skills-top-priorities-as-finops-matures-across-technology-value-98-manage-ai-90-saas-64-licensing-48-data-center-1. Published 2026-02-19. Retrieved 2026-12-16 (research).

## Related pages

- `competes-with` → [crossplane](../tools/crossplane.md)
- `uses` → [infrastructure-as-code](../capabilities/infrastructure-as-code.md)
- `uses` → [secrets-and-workload-identity](../workflows/secrets-and-workload-identity.md)
