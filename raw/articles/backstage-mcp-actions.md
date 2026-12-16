---
source_id: backstage-mcp-actions
source_url: https://backstage.io/docs/ai/mcp-actions/
title: "MCP Actions Backend"
org: "Backstage (CNCF)"
ingested: 2026-12-16
sha256: f1bc83c9788f3d1298789b3c8090f77866c2892621a3a7a19d2274dd2de87677
---
# MCP Actions Backend

The MCP Actions Backend exposes [Actions](https://backstage.io/docs/backend-system/core-services/actions) registered with the [Actions Registry](https://backstage.io/docs/backend-system/core-services/actions-registry) as MCP tools.

## Installation

This plugin is installed via the `@backstage/plugin-mcp-actions-backend` package. To add it to your backend package, run the following command:

From your root directory

```bash
yarn --cwd packages/backend add @backstage/plugin-mcp-actions-backend
```

Then, add the plugin to your backend:

packages/backend/src/index.ts

```ts
const backend = createBackend();

// ...

backend.add(import('@backstage/plugin-mcp-actions-backend'));

// ...

backend.start();
```

## Actions Configuration

Populate the `pluginSources` configuration with the list of plugins you want exposed as MCP tools like so:

```yaml
backend:

  actions:

    pluginSources:

      - 'catalog'

      - 'my-custom-plugin'
```

For details on filtering actions, see the [filtering actions documentation](https://backstage.io/docs/backend-system/core-services/actions#filtering-actions).

## Action Attributes

When registering an action, set the `attributes` field to describe the action's behavior. This allows clients to make informed decisions, for example: warning users before invoking a destructive action, or allowing a read-only action to run without confirmation.

The defaults are conservative. When unset, an action is assumed to be non-idempotent and not read-only. `destructive` defaults to `true` unless `readOnly` is `true`, in which case it defaults to `false`. **Set these explicitly when the defaults do not represent the action's capabilities.**
See the [Action Attributes Reference](https://backstage.io/docs/backend-system/core-services/actions-registry#action-attributes-reference) for the full attribute definitions and defaults.

## Single MCP Server Name & Description

You can configure the name and description of your Backstage MCP server with the following config:

app-config.yaml

```yaml
mcpActions:

  name: 'My Company Backstage' # defaults to "backstage"

  description: 'Tools for managing your software catalog, creating new services from templates, and exploring your developer portal' # optional
```

tip

Keep the following in mind when picking the name and description. The description should answer "what can I do with these tools?" from the perspective of an AI agent deciding whether to use this server — not "what is this server?". That means describing Backstage capabilities (catalog, scaffolder, etc.), not the MCP protocol or server identity.

## Server Instructions

You can provide instructions that describe how MCP clients should use the server and its tools. The server returns these instructions to clients during initialization.

app-config.yaml

```yaml
mcpActions:

  instructions: 'Inspect existing catalog entities before creating new components.'
```

For named servers, configure instructions separately for each server.

## Namespaced Tool Names

By default, MCP tool names include the plugin ID prefix to avoid collisions across plugins. For example, an action registered as `greet-user` by `my-custom-plugin` is exposed as `my-custom-plugin.greet-user`.

You can disable this if you need the short names for backward compatibility:

app-config.yaml

```yaml
mcpActions:

  namespacedToolNames: false
```

## Multiple MCP Servers

By default, the plugin serves a single MCP server at `/api/mcp-actions/v1` that exposes all available actions. You can split actions into multiple focused servers by configuring `mcpActions.servers`, where each key becomes a separate MCP server endpoint.

app-config.yaml

```yaml
mcpActions:

  servers:

    catalog:

      name: 'Backstage Catalog'

      description: 'Tools for interacting with the software catalog'

      instructions: 'Inspect catalog entities before making changes.'

      filter:

        include:

          - id: 'catalog:*'

    scaffolder:

      name: 'Backstage Scaffolder'

      description: 'Tools for creating new software from templates'

      instructions: 'Use this server after checking the catalog.'

      filter:

        include:

          - id: 'scaffolder:*'
```

This creates two MCP server endpoints:

- `http://localhost:7007/api/mcp-actions/v1/catalog`
- `http://localhost:7007/api/mcp-actions/v1/scaffolder`


[... middle omitted — see footer ...]

# Correct

auth:

     clientIdMetadataDocuments:

       enabled: true



# Incorrect — this will not work

backend:

     auth:

       clientIdMetadataDocuments:

         enabled: true
```

2. **Cached credentials in VS Code**: VS Code can cache stale OAuth client IDs from previous attempts. Open the VS Code command palette and run `Authentication: Remove Dynamic Authentication Providers`, then select the Backstage entry (for example, `localhost:7007`) to clear it. Restart the MCP server and try again.

3. **Redirect URI patterns**: If you are on a recent Backstage version, you may need to configure `allowedRedirectUriPatterns` explicitly. For VS Code, include patterns for `vscode.dev` and loopback addresses:



app-config.yaml





```yaml
auth:

     clientIdMetadataDocuments:

       enabled: true

       allowedRedirectUriPatterns:

      - 'https://vscode.dev/*'

      - 'https://insiders.vscode.dev/*'

      - 'http://localhost:*/*'

      - 'http://127.0.0.1:*/*'

      - 'http://[::1]:*/*'
```

4. **New Frontend System requirement**: OAuth authentication requires the [new frontend system](https://backstage.io/docs/frontend-system/architecture/index). If you are using the old frontend system, [migrate to the new frontend system](https://backstage.io/docs/frontend-system/architecture/index) to use OAuth authentication. If migration is not possible, use [static tokens](https://backstage.io/docs/ai/mcp-actions/#external-access-with-static-tokens) as a fallback.

──────── [TRUNCATED] ────────
Showing 4,403 chars (head) + 1,493 chars (tail) of 20,401 total clean characters.
Full text saved to: /home/jana/.hermes/cache/web/backstage.io-2844b091af.md
To read the omitted middle: read_file path="/home/jana/.hermes/cache/web/backstage.io-2844b091af.md" offset=147 limit=200  (the file is the complete page; raise/lower offset to page through it).
─────────────────────────────
