# bambu-mcp   | owner: Integration | status: active | LAST-VERIFIED: 2026-10-11 ~11:55 PT by executor against integration-engineer-harness, cloud-environments (doc read only; no live check)

## Triggers
Bambu MCP, `<HANDLE>/bambu-mcp`, P2S plugin wrap.

## Locks
| Lock | Value | Source |
|---|---|---|
| Repo / env | `<HANDLE>/bambu-mcp` / env `<ID>` | harness |
| Package | after soft prove | harness |
| start-print | stays parked for Akash; no outbound print action here | harness |
| Publish | Marketplace/cursor.directory only after Akash names the destination | harness |

## Facts
`bambu-mcp` on main (CONTINUITY 2026-09-21: "bambu-mcp on main; start-print / LAN secrets / Integration wrap wait on Akash"). Current head/PRs: UNKNOWN (not read).

## Prove
Descriptor + one live call, or recorded fixture; Andon after two same-path fails.

## Re-verify
cursor-github read-only: `list_commits` + open PRs on <HANDLE>/bambu-mcp; `user-bambu` `status` for live printer state.

## Unknowns
Whether the plugin wrap is done; printer LAN state; AMS state.

## Changelog
- 2026-10-11 created.
