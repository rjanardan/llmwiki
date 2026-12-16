---
title: "Google Cloud"
type: Company
slug: google-cloud
summary: "Hyperscaler whose Gemini Cloud Assist brings an AI operations agent to Google Kubernetes Engine; also the origin of SRE practice."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [company, cloud, ai-sre]
sources: [gcp-cloud-assist, sre-book, kubesense-ai-sre, otel-genai]
relations:
  - type: uses
    target: /pages/capabilities/kubernetes-platform.md
  - type: competes-with
    target: /pages/companies/aws.md
  - type: competes-with
    target: /pages/companies/microsoft-azure.md
  - type: uses
    target: /pages/capabilities/aiops.md
---

# Google Cloud

> Hyperscaler whose Gemini Cloud Assist brings an AI operations agent to Google Kubernetes Engine; also the origin of SRE practice.

## What it is

A hyperscaler with managed Kubernetes (Google Kubernetes Engine), managed AI platform services and an operations suite; Google's Site Reliability Engineering book is the origin text for error budgets and blameless review, which gives it unusual credibility in reliability tooling.[^sre-book]

## Where AI sits in the product

Gemini Cloud Assist is the operations agent layer: it manages applications across their lifecycle and investigates issues on GKE, positioned by comparison write-ups alongside AWS DevOps Agent and Azure SRE Agent as a provider-native AI SRE.[^gcp-cloud-assist][^kubesense-ai-sre]

## Pilots and named customers

No named enterprise pilot was found in the sources read. General availability of an operations agent implies production users; the company does not publish them.

## Funding and market

Hyperscaler; competes by bundling the agent with the platform rather than selling it separately. The relevant external signal is agent telemetry: OpenTelemetry GenAI conventions emerging from Google-adjacent work give an idea of the instrumentation direction.[^otel-genai]

## Next 3-4 months (to April 2027)

*Inference, not announcements.*

- Deeper GKE and Cloud Assist coupling (investigations triggered from cluster events).
- Read-only tool interfaces exposed before write actions.
- Expect pricing and packaging details for agent usage to firm up.

## Open questions

- Does the agent work across non-GKE estates? Comparison pieces flag this as the differentiator against multicloud tools.[^kubesense-ai-sre]
- How is agent access to logs and secrets scoped? Documentation scope was not read in full.

## Sources

[^gcp-cloud-assist]: Google Cloud, "Gemini Cloud Assist product page", https://cloud.google.com/products/gemini/cloud-assist. Retrieved 2026-12-16 (primary).
[^sre-book]: Google, "Site Reliability Engineering (book, table of contents)", https://sre.google/sre-book/table-of-contents/. Published 2016. Retrieved 2026-12-16 (primary).
[^kubesense-ai-sre]: Kubesense, "Best AI SRE Tool for Kubernetes: EKS, GKE and AKS Compared", https://www.kubesense.ai/blog/best-ai-sre-tool-for-kubernetes/. Published 2026-11-30. Retrieved 2026-12-16 (secondary).
[^otel-genai]: OpenTelemetry, "Inside the LLM Call: GenAI Observability with OpenTelemetry", https://opentelemetry.io/blog/2026/genai-observability/. Published 2026-05-14. Retrieved 2026-12-16 (primary).

## Related pages

- `uses` → [kubernetes-platform](../capabilities/kubernetes-platform.md)
- `competes-with` → [aws](aws.md)
- `competes-with` → [microsoft-azure](microsoft-azure.md)
- `uses` → [aiops](../capabilities/aiops.md)
