# Bambu MCP

3D Printer API Packaged as an MCP Plugin

## Triggers

Bambu MCP, the bambu-mcp repository, and wrapping the P2S printer as a plugin.

## Locks

| Lock | Value |
|---|---|
| Repository and environment | The bambu-mcp repository, with its own cloud environment id. |
| Packaging | Only after a soft prove. |
| Starting a print | Stays parked for the owner. No outbound print action happens here. |
| Publishing | To the Marketplace or cursor.directory only after the owner names the destination. |

## Facts

The bambu-mcp repository is on its main branch. As of 2026-09-21 the start-print action, the LAN secrets and the Integration wrap all wait on the owner. The current head and open pull requests are unknown because they were not read.

## Prove

Show the plugin descriptor and one live call, or a recorded fixture. Stop and hand off after two failures on the same path.

## Re-verify

Use the read-only GitHub tools to list commits and open pull requests on the bambu-mcp repository. Call the `status` tool of the `user-bambu` server to read the live printer state.

## Unknowns

Whether the plugin wrap is done, the state of the printer on the local network, and the state of the AMS.
