---
title: "Kyverno"
type: Tool
slug: kyverno
summary: "Policy engine for Kubernetes: admission validation, mutation and generation policies written as YAML."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [tool, policy, security, kubernetes, open-source]
sources: [kyverno-docs, k8s-docs, argocd-docs]
relations:
  - type: used-by
    target: /pages/workflows/provision-a-new-service.md
  - type: used-by
    target: /pages/workflows/secrets-and-workload-identity.md
  - type: used-by
    target: /pages/capabilities/golden-path.md
---

# Kyverno

> Policy engine for Kubernetes: admission validation, mutation and generation policies written as YAML.

## What it is

A Kubernetes-native policy engine: validation, mutation, generation and image verification policies as custom resources, enforced at admission and in the command-line interface.[^kyverno-docs]

## How AI changes it

Policy is the counterweight to agent autonomy: an agent may propose anything, but admission policy decides what lands. The agent-relevant evolution is policy that inspects provenance fields (labels, annotations, identity) rather than only resource shape.[^kyverno-docs][^k8s-docs]

## Research in progress

Not a research area; policy-as-code practice. Provenance-aware rules are a design discussion.

## Companies piloting

Adoption as a standard policy engine; not an AI pilot category.

## Funding and market

Open source under CNCF, with commercial policy platforms competing.

## Next 3-4 months (to April 2027)

*Inference.*

- Policy examples keyed on workload identity and agent author labels.
- Expect a shared community ruleset for agent-created resources.

## Open questions

- Should policy distinguish agent-authored from human-authored resources?
- How do you enforce policy on resources agents create outside the cluster?

## Sources

[^kyverno-docs]: Kyverno (CNCF), "Kyverno documentation", https://kyverno.io/docs/introduction/. Retrieved 2026-12-16 (primary).
[^k8s-docs]: Kubernetes, "Kubernetes documentation", https://kubernetes.io/docs/concepts/. Retrieved 2026-12-16 (primary).
[^argocd-docs]: Argo Project (CNCF), "Argo CD documentation", https://argo-cd.readthedocs.io/en/stable/. Retrieved 2026-12-16 (primary).

## Related pages

- `used-by` → [provision-a-new-service](../workflows/provision-a-new-service.md)
- `used-by` → [secrets-and-workload-identity](../workflows/secrets-and-workload-identity.md)
- `used-by` → [golden-path](../capabilities/golden-path.md)
