---
title: "Internal developer platform"
type: Capability
slug: internal-developer-platform
summary: "The product surface developers use to discover, create and operate services: catalog, templates, portals, scorecards."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [capability, portal, catalog, developer-experience]
sources: [backstage-docs, backstage-mcp-actions, port-docs, platformeng-maturity-2026, cncf-platform-maturity, otel-genai, emergen-platform-market]
relations:
  - type: uses
    target: /pages/capabilities/golden-path.md
  - type: uses
    target: /pages/tools/backstage.md
  - type: uses
    target: /pages/companies/port.md
  - type: uses
    target: /pages/workflows/provision-a-new-service.md
---

# Internal developer platform

> The product surface developers use to discover, create and operate services: catalog, templates, portals, scorecards.

## What exists today

An internal developer platform (IDP) combines a software catalog (what exists, who owns it), self-service templates (how to create things), and increasingly scorecards and cost views. Backstage is the reference open-source implementation: a Software Catalog, a scaffolder, a plugin ecosystem, exposed as a portal.[^backstage-docs] Commercial options ([port](../companies/port.md), vendor portals) compete on hosting, integrations and governance.[^port-docs]

Platform teams are still mostly mandate-driven, which is a catalog advertised as a portal but experienced as a form to fill in.[^platformeng-maturity-2026]

## Where AI changes it

The portal becomes the agent's context source. An agent that knows the catalog knows ownership, dependencies and existing templates before it proposes anything. Backstage's MCP Actions Backend is the clearest shipped example: Actions registered with the Actions Registry are exposed as MCP tools, configured per plugin source, so a portal can offer "create a component" or "open a pull request" to any MCP-capable client.[^backstage-mcp-actions]

The open design question is trust: does the catalog become the authoritative context for agents (so agents propose only catalog-known things), or do agents read it opportunistically and work around it?

## Research in progress

Context engineering for agents is the active work: catalog data as structured context, permission-scoped tool interfaces, and audit of tool calls. OpenTelemetry's GenAI conventions provide the observability side.[^otel-genai]

## Companies piloting

Backstage's MCP actions are shipped; commercial portals advertise agent integrations (see [port](../companies/port.md) for documentation scope). No named enterprise deployment of an agent-first portal was found.

## Funding and market

Portals are the contested layer of the platform market; the IDP segment accounts for a visible share of the USD 7.30 billion 2026 projection.[^emergen-platform-market] The strategic risk for portals is disintermediation: agents could call the underlying APIs directly.

## Expected in the next 3-4 months (to April 2027)

*Inference, not vendor commitments.*

- MCP-exposed portal actions become table stakes for portals.
- Expect scorecard plugins that score services on agent-readiness (owner set, runbook present, observability wired), because agents fail on services with missing context.
- Portal vendors publish agent permission models.

## Open questions

- Does a portal add value for an agent that can call cluster APIs directly? Yes if it carries ownership and policy; unproven.
- How much of the catalog should be readable by an agent without a per-field permission check?

## Sources

[^backstage-docs]: Backstage (CNCF), "What is Backstage?", https://backstage.io/docs/overview/what-is-backstage/. Retrieved 2026-12-16 (primary).
[^backstage-mcp-actions]: Backstage (CNCF), "MCP Actions Backend", https://backstage.io/docs/ai/mcp-actions/. Retrieved 2026-12-16 (primary).
[^port-docs]: Port, "Port documentation", https://docs.port.io/. Retrieved 2026-12-16 (primary).
[^platformeng-maturity-2026]: platformengineering.org (State of Platform Engineering Vol. 4), "Platform engineering maturity in 2026: What the data tells us", https://platformengineering.org/blog/platform-engineering-maturity-in-2026. Published 2026-01-13. Retrieved 2026-12-16 (research).
[^cncf-platform-maturity]: CNCF TAG App Delivery, "Platform Engineering Maturity Model", https://tag-app-delivery.cncf.io/whitepapers/platform-eng-maturity-model/. Retrieved 2026-12-16 (primary).
[^otel-genai]: OpenTelemetry, "Inside the LLM Call: GenAI Observability with OpenTelemetry", https://opentelemetry.io/blog/2026/genai-observability/. Published 2026-05-14. Retrieved 2026-12-16 (primary).
[^emergen-platform-market]: Emergen Research, "Platform Engineering Market Size, Share & Trends (2025-2035)", https://www.emergenresearch.com/industry-report/platform-engineering-market. Retrieved 2026-12-16 (secondary).

## Related pages

- `uses` → [golden-path](golden-path.md)
- `uses` → [backstage](../tools/backstage.md)
- `uses` → [port](../companies/port.md)
- `uses` → [provision-a-new-service](../workflows/provision-a-new-service.md)
