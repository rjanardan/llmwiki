---
title: "Backstage"
type: Tool
slug: backstage
summary: "Open-source developer portal from CNCF with a software catalog, scaffolder, plugins and an MCP actions backend."
created: 2026-12-16
updated: 2026-12-16
status: stable
tags: [tool, portal, catalog, open-source]
sources: [backstage-docs, backstage-mcp-actions, platformeng-maturity-2026, otel-genai]
relations:
  - type: used-by
    target: /pages/capabilities/internal-developer-platform.md
  - type: used-by
    target: /pages/workflows/provision-a-new-service.md
  - type: used-by
    target: /pages/capabilities/golden-path.md
---

# Backstage

> Open-source developer portal from CNCF with a software catalog, scaffolder, plugins and an MCP actions backend.

## What it is

A framework for an internal developer portal: software catalog, software templates (scaffolder), plugin ecosystem and a backend plugin system. It is the common self-hosted choice.[^backstage-docs]

## How AI changes it

Backstage is the first portal with a shipped agent interface: the MCP Actions Backend exposes Actions registered with the Actions Registry as Model Context Protocol tools, configured per plugin source. An agent can therefore create components, read the catalog and call platform actions as a first-class client.[^backstage-mcp-actions] That makes the catalog the agent's source of ownership and dependency context.

## Research in progress

Context for agents: how much catalog data an agent may read, and how tool calls are audited. OpenTelemetry's GenAI conventions cover the trace side.[^otel-genai]

## Companies piloting

Shipped in the open-source project; named enterprise deployments of agent-first portals were not found.

## Funding and market

Open source under CNCF, with commercial portal vendors competing on hosting and governance.[^platformeng-maturity-2026]

## Next 3-4 months (to April 2027)

*Inference.*

- MCP actions become a prerequisite in portal comparisons.
- Permission-scoped tool exposure (read catalog, not secrets).
- Agents start showing up in adoption metrics as a consumer type.

## Open questions

- Does the portal remain central when agents can call cluster APIs directly?
- What is the default permission set for an MCP-exposed action?

## Sources

[^backstage-docs]: Backstage (CNCF), "What is Backstage?", https://backstage.io/docs/overview/what-is-backstage/. Retrieved 2026-12-16 (primary).
[^backstage-mcp-actions]: Backstage (CNCF), "MCP Actions Backend", https://backstage.io/docs/ai/mcp-actions/. Retrieved 2026-12-16 (primary).
[^platformeng-maturity-2026]: platformengineering.org (State of Platform Engineering Vol. 4), "Platform engineering maturity in 2026: What the data tells us", https://platformengineering.org/blog/platform-engineering-maturity-in-2026. Published 2026-01-13. Retrieved 2026-12-16 (research).
[^otel-genai]: OpenTelemetry, "Inside the LLM Call: GenAI Observability with OpenTelemetry", https://opentelemetry.io/blog/2026/genai-observability/. Published 2026-05-14. Retrieved 2026-12-16 (primary).

## Related pages

- `used-by` → [internal-developer-platform](../capabilities/internal-developer-platform.md)
- `used-by` → [provision-a-new-service](../workflows/provision-a-new-service.md)
- `used-by` → [golden-path](../capabilities/golden-path.md)
