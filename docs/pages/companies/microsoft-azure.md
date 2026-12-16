---
title: "Microsoft Azure"
type: Company
slug: microsoft-azure
summary: "Hyperscaler shipping Azure SRE Agent for AKS and contributing OpenTelemetry GenAI observability work."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [company, cloud, ai-sre]
sources: [azure-sre-agent, kubesense-ai-sre, otel-genai]
relations:
  - type: uses
    target: /pages/capabilities/kubernetes-platform.md
  - type: competes-with
    target: /pages/companies/google-cloud.md
  - type: competes-with
    target: /pages/companies/aws.md
  - type: uses
    target: /pages/capabilities/aiops.md
---

# Microsoft Azure

> Hyperscaler shipping Azure SRE Agent for AKS and contributing OpenTelemetry GenAI observability work.

## What it is

A hyperscaler with managed Kubernetes (Azure Kubernetes Service), developer tooling and an observability suite.

## Where AI sits in the product

Azure SRE Agent is documented as the provider-native AI SRE for AKS in comparison coverage, alongside AWS DevOps Agent and Gemini Cloud Assist.[^azure-sre-agent][^kubesense-ai-sre] Microsoft engineers are also active in the OpenTelemetry GenAI semantic conventions, the standardisation path for agent and model-call telemetry.[^otel-genai]

## Pilots and named customers

No named enterprise pilot found in the sources read.

## Funding and market

Hyperscaler; the competitive axis against AWS and Google is agent scope across multicloud estates, which comparison write-ups treat as the open differentiator.[^kubesense-ai-sre]

## Next 3-4 months (to April 2027)

*Inference, not announcements.*

- Tighter coupling between agent investigations and AKS diagnostics.
- GenAI semantic conventions appear as first-class telemetry in the platform's own tooling.[^otel-genai]
- Permission scoping documentation for the agent.

## Open questions

- How does the agent access telemetry stored outside Azure?
- What is the approval flow for any write action?

## Sources

[^azure-sre-agent]: Microsoft, "Azure SRE Agent documentation", https://learn.microsoft.com/en-us/azure/sre-agent/. Retrieved 2026-12-16 (primary).
[^kubesense-ai-sre]: Kubesense, "Best AI SRE Tool for Kubernetes: EKS, GKE and AKS Compared", https://www.kubesense.ai/blog/best-ai-sre-tool-for-kubernetes/. Published 2026-11-30. Retrieved 2026-12-16 (secondary).
[^otel-genai]: OpenTelemetry, "Inside the LLM Call: GenAI Observability with OpenTelemetry", https://opentelemetry.io/blog/2026/genai-observability/. Published 2026-05-14. Retrieved 2026-12-16 (primary).

## Related pages

- `uses` → [kubernetes-platform](../capabilities/kubernetes-platform.md)
- `competes-with` → [google-cloud](google-cloud.md)
- `competes-with` → [aws](aws.md)
- `uses` → [aiops](../capabilities/aiops.md)
