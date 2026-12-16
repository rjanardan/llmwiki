---
title: "Port"
type: Company
slug: port
summary: "Commercial internal developer portal: catalog, self-service actions, scorecards and agent integrations."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [company, portal, vendor]
sources: [port-docs, backstage-docs, platformeng-maturity-2026]
relations:
  - type: competes-with
    target: /pages/tools/backstage.md
  - type: uses
    target: /pages/capabilities/internal-developer-platform.md
  - type: uses
    target: /pages/capabilities/golden-path.md
---

# Port

> Commercial internal developer portal: catalog, self-service actions, scorecards and agent integrations.

## What it is

A software-as-a-service internal developer portal: catalog, self-service actions, scorecards and permission model.[^port-docs]

## Where AI sits in the product

Port documents an agent-facing surface alongside its developer portal capabilities; commercial portals compete with open-source Backstage on hosted operations and governance.[^port-docs][^backstage-docs] The agent question for portals is whether they become the context layer (ownership, dependencies, templates) or get bypassed by agents calling cluster and cloud APIs directly.

## Pilots and named customers

No named enterprise agent deployment found in the sources read.

## Funding and market

Private vendor in the internal developer platform segment; platform budgets are growing but adoption remains mandate-driven in most organisations, which constrains portal pricing.[^platformeng-maturity-2026]

## Next 3-4 months (to April 2027)

*Inference, not announcements.*

- Published permission model for agent access to catalog data.
- Scorecards extended to agent-readiness of services.
- More head-to-head comparisons where agent interface quality is a criterion.

## Open questions

- Does a portal stay central if agents call platform APIs directly?
- How much catalog data may an external agent read by default?

## Sources

[^port-docs]: Port, "Port documentation", https://docs.port.io/. Retrieved 2026-12-16 (primary).
[^backstage-docs]: Backstage (CNCF), "What is Backstage?", https://backstage.io/docs/overview/what-is-backstage/. Retrieved 2026-12-16 (primary).
[^platformeng-maturity-2026]: platformengineering.org (State of Platform Engineering Vol. 4), "Platform engineering maturity in 2026: What the data tells us", https://platformengineering.org/blog/platform-engineering-maturity-in-2026. Published 2026-01-13. Retrieved 2026-12-16 (research).

## Related pages

- `competes-with` → [backstage](../tools/backstage.md)
- `uses` → [internal-developer-platform](../capabilities/internal-developer-platform.md)
- `uses` → [golden-path](../capabilities/golden-path.md)
