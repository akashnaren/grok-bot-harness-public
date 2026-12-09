# Kalshi MCP Packaging

Kalshi Market API Packaged as an MCP Plugin

The repository facts, the tool list and the merge rules live in the Software Engineer's Kalshi MCP document (`/workspace/state/software/projects/kalshi-mcp.md`), which is the single copy. This document covers the integration side only.

## Triggers

Packaging the kalshi-mcp plugin, plugin sync, and packaging the `user-kalshi-readonly` server.

## Locks

| Lock | Value |
|---|---|
| Repository and environment | The kalshi-mcp repository, with its own cloud environment id. |
| Roles | The Software Engineer owns the signed API, the stdio server, and pull requests and merges. The Integration Engineer packages the plugin after a soft prove. The finance seat accepts the result. |
| Never | Place or cancel orders, or publish to the Marketplace. |

## Re-verify

Run the re-verify steps in the Software Engineer's Kalshi MCP document. Then compare the plugin version with its README. Plan v2, section 3b, records the `kalshi-readonly` plugin at version 0.3.0, which has not been re-checked.

## Unknowns

The integration harness says "Read-only v1 until the owner names trade tools". That wording may be stale, because the repository README documents trade tools that need confirmation and sit behind SAFE_MODE (a correction recorded in plan v2, section 3b). The lock text was left unchanged. The CEO and the CTO decide whether to update it.
