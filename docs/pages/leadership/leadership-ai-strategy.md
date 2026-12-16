---
title: "AI strategy for the platform function"
type: Leadership
slug: leadership-ai-strategy
summary: "Where agents belong in a platform organisation, what to fund first, and the governance that has to exist before scale."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [leadership, strategy, ai, governance, budget]
sources: [dora-2025, platformeng-maturity-2026, ai-sre-market-map, nist-genai-profile, aws-devops-agent-ga, gcp-cloud-assist, azure-sre-agent, datadog-bits-sre, resolve-sre1, traversal-series-b, otel-genai, finops-2026, cncf-survey-2025, backstage-mcp-actions]
relations:
  - type: depends-on
    target: /pages/capabilities/aiops.md
  - type: uses
    target: /pages/workflows/ai-workload-onboarding.md
  - type: uses
    target: /pages/leadership/leadership-governance-and-risk.md
  - type: uses
    target: /pages/leadership/leadership-org-design-and-skills.md
---

# AI strategy for the platform function

> Where agents belong in a platform organisation, what to fund first, and the governance that has to exist before scale.

## What exists today

Most platform organisations are in the "assisted" stage: individual engineers use AI assistants, a few teams trial an operations agent, and there is no written policy about either. The evidence base is now substantial enough to plan against. DORA's 2025 report (about 5,000 respondents) finds 90% of practitioners using AI at work, more than 80% reporting productivity gains, 30% reporting little or no trust in AI-generated code, and a direct correlation between a high-quality internal platform and an organisation's ability to realise AI value.[^dora-2025] Platform maturity data shows 94% of platform practitioners rate AI integration as critical or important, while the largest cohort of teams remains reactive.[^platformeng-maturity-2026]

On the supply side, capability is generally available rather than experimental: Datadog Bits AI SRE (GA December 2025), AWS DevOps Agent (GA March 2026), Azure SRE Agent and Gemini Cloud Assist investigations, plus specialists.[^datadog-bits-sre][^aws-devops-agent-ga][^azure-sre-agent][^gcp-cloud-assist]

## Where AI changes it

A defensible sequence, in the order the evidence supports:

1. **Read-only investigation before write actions.** Every shipped product starts here; no public announcement grants autonomous remediation without approval.
2. **Platform-side enabling work first.** Agent access to platform actions (portal tools), service metadata quality, and telemetry with standard GenAI attributes — because an agent is only as useful as the context the platform gives it.[^backstage-mcp-actions][^otel-genai]
3. **Cost and governance wired in from the start.** Model and tool-call telemetry gives per-team attribution; the NIST generative-AI profile gives the risk structure (govern, map, measure, manage).[^otel-genai][^nist-genai-profile]
4. **Adoption measured, not asserted.** A survey cited by one vendor claims more than half of reliability teams plan agentic AI in production within 12 months, and the same source puts median toil at 34% of engineering time; those are the numbers to test against locally rather than believe.[^ai-sre-market-map]

## Research and frameworks

OpenTelemetry's GenAI semantic conventions (spans for model calls, agents, tool invocations) are the standardisation work that makes agents auditable; evaluation of agent accuracy on shared incident sets is the missing research piece, since accuracy claims today are vendor-reported on vendor-chosen data.[^otel-genai][^resolve-sre1]

## Companies piloting

Salesforce is the only named enterprise pilot found (dark-launch results with Resolve AI, company-reported).[^resolve-sre1] Hyperscaler products are generally available, which implies production customers but not named ones.[^aws-devops-agent-ga]

## Funding and market

The segment is well capitalised: Traversal raised USD 120 million at a USD 1 billion valuation in December 2026; Resolve AI has raised more than USD 190 million.[^traversal-series-b][^resolve-sre1] Expect incumbent bundling to compress specialist pricing.

## Expected in the next 3-4 months (to April 2027)

*Inference, not vendor commitments.*

- Read-only agents become standard in observability contracts; write actions arrive behind approval gates.
- Agent identity and audit policy becomes a required platform deliverable.
- Token spend becomes a visible line in platform budgets: 98% of FinOps practitioners already manage AI spend, up from 31% two years earlier.[^finops-2026]

## Open questions

- Which platform actions should never be exposed to an agent, regardless of approval? No published list.
- How does a platform team evidence that an agent improved reliability rather than hiding instability?

## Sources

[^dora-2025]: Google Cloud (DORA), "Announcing the 2025 DORA Report: State of AI-Assisted Software Development", https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report. Published 2025-09-23. Retrieved 2026-12-16 (research).
[^platformeng-maturity-2026]: platformengineering.org (State of Platform Engineering Vol. 4), "Platform engineering maturity in 2026: What the data tells us", https://platformengineering.org/blog/platform-engineering-maturity-in-2026. Published 2026-01-13. Retrieved 2026-12-16 (research).
[^ai-sre-market-map]: Mezmo, "The 2026 AI SRE Market Map: Agents, Harnesses, and the Data Layer", https://www.mezmo.com/learn/the-2026-ai-sre-market-map-agents-harnesses-and-the-data-layer. Published 2026. Retrieved 2026-12-16 (secondary).
[^nist-genai-profile]: NIST, "Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile (NIST AI 600-1)", https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence. Published 2024-07-26. Retrieved 2026-12-16 (primary).
[^aws-devops-agent-ga]: AWS, "AWS DevOps Agent is now generally available", https://aws.amazon.com/about-aws/whats-new/2026/03/aws-devops-agent-generally-available/. Published 2026-03-31. Retrieved 2026-12-16 (primary).
[^gcp-cloud-assist]: Google Cloud, "Gemini Cloud Assist product page", https://cloud.google.com/products/gemini/cloud-assist. Retrieved 2026-12-16 (primary).
[^azure-sre-agent]: Microsoft, "Azure SRE Agent documentation", https://learn.microsoft.com/en-us/azure/sre-agent/. Retrieved 2026-12-16 (primary).
[^datadog-bits-sre]: Datadog, "Datadog Launches Bits AI SRE Agent to Resolve Incidents Faster", https://www.datadoghq.com/newsroom/press-releases/datadog-launches-bits-ai-sre-agent-to-resolve-incidents-faster/. Published 2025-12-02. Retrieved 2026-12-16 (primary).
[^resolve-sre1]: SiliconANGLE, "Resolve AI's SRE-1 model finds root causes of production alerts as AI agents go on call", https://siliconangle.com/2026/11/19/resolve-ais-sre-1-model-finds-root-causes-of-production-alerts-as-ai-agents-go-on-call/. Published 2026-11-19. Retrieved 2026-12-16 (secondary).
[^traversal-series-b]: Traversal, "We've Raised $120M to Close the Outer Loop of the SDLC with a Superintelligent AI SRE", https://www.traversal.com/blog/traversal-series-b-120-million-ai-sre. Published 2026-12-06. Retrieved 2026-12-16 (primary).
[^otel-genai]: OpenTelemetry, "Inside the LLM Call: GenAI Observability with OpenTelemetry", https://opentelemetry.io/blog/2026/genai-observability/. Published 2026-05-14. Retrieved 2026-12-16 (primary).
[^finops-2026]: FinOps Foundation / Linux Foundation, "State of FinOps Survey: AI Value and Skills Top Priorities as FinOps Matures Across Technology Value", https://www.linuxfoundation.org/press/state-of-finops-survey-ai-value-and-skills-top-priorities-as-finops-matures-across-technology-value-98-manage-ai-90-saas-64-licensing-48-data-center-1. Published 2026-02-19. Retrieved 2026-12-16 (research).
[^cncf-survey-2025]: CNCF, "Kubernetes Established as the De Facto 'Operating System' for AI as Production Use Hits 82% in 2025 (CNCF Annual Cloud Native Survey)", https://www.cncf.io/announcements/2026/01/20/kubernetes-established-as-the-de-facto-operating-system-for-ai-as-production-use-hits-82-in-2025-cncf-annual-cloud-native-survey/. Published 2026-01-20. Retrieved 2026-12-16 (research).
[^backstage-mcp-actions]: Backstage (CNCF), "MCP Actions Backend", https://backstage.io/docs/ai/mcp-actions/. Retrieved 2026-12-16 (primary).

## Related pages

- `depends-on` → [aiops](../capabilities/aiops.md)
- `uses` → [ai-workload-onboarding](../workflows/ai-workload-onboarding.md)
- `uses` → [leadership-governance-and-risk](leadership-governance-and-risk.md)
- `uses` → [leadership-org-design-and-skills](leadership-org-design-and-skills.md)
