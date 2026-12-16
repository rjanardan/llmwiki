---
title: "Service mesh"
type: Capability
slug: service-mesh
summary: "A data plane and control plane that provide mutual TLS, traffic policy, retries and telemetry between services."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [capability, networking, security, observability]
sources: [istio-docs, linkerd-docs, k8s-docs, sre-book]
relations:
  - type: uses
    target: /pages/workflows/observability-onboarding.md
  - type: uses
    target: /pages/capabilities/kubernetes-platform.md
---

# Service mesh

> A data plane and control plane that provide mutual TLS, traffic policy, retries and telemetry between services.

## What exists today

A service mesh moves cross-cutting network concerns out of application code: mutual Transport Layer Security between services, retries and timeouts, traffic splitting for canaries, and uniform telemetry. Istio (with sidecar or ambient mode) and Linkerd are the two open-source references.[^istio-docs][^linkerd-docs] Adoption has been uneven because sidecar proxies add latency and operational complexity; ambient and sidecar-less designs respond to that complaint.

The strategic question is whether the mesh survives the gateway: much of what a mesh did for east-west traffic is being absorbed by gateways, eBPF-based networking and Kubernetes-native policy.[^k8s-docs]

## Where AI changes it

Indirectly. Meshes generate the request-level telemetry that operational agents reason over, and mTLS identity is the natural carrier for workload (and potentially agent) identity. The agent-specific work is policy authoring: mesh traffic rules are verbose and error-prone, so generating and reviewing them is a reasonable agent task with a clear verification step (does the canary split hold?).

## Research in progress

Not a research-heavy area. eBPF data planes and ambient mode are engineering work rather than research. Agent identity over mesh mTLS is a plausible design direction with no published standard found.

## Companies piloting

No named enterprise agent pilot found. Mesh vendors advertise AI assistants for configuration; treat as product pages, not evidence.

## Funding and market

The mesh market consolidated around platform vendors and cloud providers; standalone mesh startups are scarce. Mesh capability is increasingly bundled into Kubernetes distributions and API gateways.

## Expected in the next 3-4 months (to April 2027)

*Inference, not vendor commitments.*

- Gateway-plus-policy absorbers keep taking mesh use cases; expect more "do we still need a mesh" comparisons.
- Traffic-policy drafting assistants.
- Agent workload identity surfaces (mTLS or SPIFFE-style) as a design discussion in mesh projects.

## Open questions

- Will agent identity use mesh mTLS, Kubernetes service accounts, or OAuth-style delegation? Undecided.
- Does a mesh help or hinder an agent that needs to trace a failing request end to end?

## Sources

[^istio-docs]: Istio, "Istio documentation", https://istio.io/latest/docs/. Retrieved 2026-12-16 (primary).
[^linkerd-docs]: Linkerd, "Linkerd documentation", https://linkerd.io/2.17/overview/. Retrieved 2026-12-16 (primary).
[^k8s-docs]: Kubernetes, "Kubernetes documentation", https://kubernetes.io/docs/concepts/. Retrieved 2026-12-16 (primary).
[^sre-book]: Google, "Site Reliability Engineering (book, table of contents)", https://sre.google/sre-book/table-of-contents/. Published 2016. Retrieved 2026-12-16 (primary).

## Related pages

- `uses` → [observability-onboarding](../workflows/observability-onboarding.md)
- `uses` → [kubernetes-platform](kubernetes-platform.md)
