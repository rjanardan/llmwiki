---
title: "Site reliability engineering (SRE)"
type: Capability
slug: site-reliability-engineering
summary: "Applying software engineering to operations: service level objectives, error budgets, toil reduction and blameless review."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [capability, sre, reliability]
sources: [sre-book, ai-sre-market-map, datadog-bits-sre, resolve-sre1, platformeng-maturity-2026, traversal-series-b]
relations:
  - type: uses
    target: /pages/workflows/incident-response.md
  - type: uses
    target: /pages/workflows/observability-onboarding.md
  - type: uses
    target: /pages/capabilities/aiops.md
---

# Site reliability engineering (SRE)

> Applying software engineering to operations: service level objectives, error budgets, toil reduction and blameless review.

## What exists today

SRE practice, as codified in Google's book: define service level indicators and objectives, budget the allowed unreliability as an error budget, use the budget to decide when to ship and when to freeze, automate toil, and run blameless postmortem reviews.[^sre-book] The practice is unevenly adopted: many organisations run on-call rotas and dashboards without objectives.

Toil is the measured pressure point: a cited SRE Report 2026 figure puts median toil at 34% of engineers' time, with 49% of respondents saying AI has already reduced it.[^ai-sre-market-map]

## Where AI changes it

On-call triage is the first job to move, with vendors placing agents at investigation rather than mitigation: Datadog Bits AI SRE and Resolve AI's Primary On-call service both present evidence and a root cause for a human to act on.[^datadog-bits-sre][^resolve-sre1] The plausible organisational change is smaller paging rotations plus new roles: agent supervision, evaluation of agent recommendations, and ownership of the data the agent reads.

If agents take first-pass triage, SRE's error-budget discipline becomes more important, not less: an agent that "fixes" instability by restarting things hides the budget burn.

## Research in progress

Two lines: training models on incident data (Resolve's reinforcement-learning result: single-investigation pass rate from 6.9% to 38.8% on its own incidents)[^resolve-sre1] and measuring adoption intent (more than half of SRE teams planning agentic production deployment within 12 months, from SRE Report 2026 via Mezmo).[^ai-sre-market-map] Independent evaluation is missing.

## Companies piloting

Salesforce, as a dark-launch tester of Resolve AI, reported over 70% of one team's paging alerts closed without waking an engineer (company-reported).[^resolve-sre1] Datadog's product is generally available, implying production usage.[^datadog-bits-sre]

## Funding and market

The AI SRE segment has attracted the largest single rounds in this wiki's scope: Traversal USD 120 million Series B at USD 1 billion and Resolve AI more than USD 190 million raised.[^traversal-series-b][^resolve-sre1]

## Expected in the next 3-4 months (to April 2027)

*Inference, not vendor commitments.*

- SRE job descriptions begin naming agent supervision.
- Error-budget policies gain explicit treatment of agent-triggered mitigations.
- Expect at least one public, methodology-transparent incident benchmark attempt.

## Open questions

- Can an agent be held to the same error-budget discipline as a human team?
- What is the review standard for an incident an agent triaged but a human mitigated?

## Sources

[^sre-book]: Google, "Site Reliability Engineering (book, table of contents)", https://sre.google/sre-book/table-of-contents/. Published 2016. Retrieved 2026-12-16 (primary).
[^ai-sre-market-map]: Mezmo, "The 2026 AI SRE Market Map: Agents, Harnesses, and the Data Layer", https://www.mezmo.com/learn/the-2026-ai-sre-market-map-agents-harnesses-and-the-data-layer. Published 2026. Retrieved 2026-12-16 (secondary).
[^datadog-bits-sre]: Datadog, "Datadog Launches Bits AI SRE Agent to Resolve Incidents Faster", https://www.datadoghq.com/newsroom/press-releases/datadog-launches-bits-ai-sre-agent-to-resolve-incidents-faster/. Published 2025-12-02. Retrieved 2026-12-16 (primary).
[^resolve-sre1]: SiliconANGLE, "Resolve AI's SRE-1 model finds root causes of production alerts as AI agents go on call", https://siliconangle.com/2026/11/19/resolve-ais-sre-1-model-finds-root-causes-of-production-alerts-as-ai-agents-go-on-call/. Published 2026-11-19. Retrieved 2026-12-16 (secondary).
[^platformeng-maturity-2026]: platformengineering.org (State of Platform Engineering Vol. 4), "Platform engineering maturity in 2026: What the data tells us", https://platformengineering.org/blog/platform-engineering-maturity-in-2026. Published 2026-01-13. Retrieved 2026-12-16 (research).
[^traversal-series-b]: Traversal, "We've Raised $120M to Close the Outer Loop of the SDLC with a Superintelligent AI SRE", https://www.traversal.com/blog/traversal-series-b-120-million-ai-sre. Published 2026-12-06. Retrieved 2026-12-16 (primary).

## Related pages

- `uses` → [incident-response](../workflows/incident-response.md)
- `uses` → [observability-onboarding](../workflows/observability-onboarding.md)
- `uses` → [aiops](aiops.md)
