# kalshi-mcp (packaging)   | owner: Integration (packaging only) | status: active | LAST-VERIFIED: 2026-10-11 ~11:55 PT by executor against integration-engineer-harness, software/projects/kalshi-mcp.md (doc read only; no live check)
POINTER: repo facts, tool surface and merge rules live in `/workspace/state/software/projects/kalshi-mcp.md` (single copy). Integration section below only.

## Triggers
kalshi-mcp plugin package, plugin sync, `user-kalshi-readonly` packaging.

## Locks
| Lock | Value | Source |
|---|---|---|
| Repo / env | `<HANDLE>/kalshi-mcp` / env `<ID>` | harness |
| Roles | Software owns signed-API/stdio + PRs and merges; Integration packages after soft prove; CFO accepts | harness, tree |
| Never | place/cancel orders; Marketplace publish | harness |

## Re-verify
Open software `kalshi-mcp.md` Re-verify; compare plugin version vs README (plugin `kalshi-readonly` 0.3.0 per plan v2 3b; not re-checked).

## Unknowns
Whether the integration harness wording "Read-only v1 until Akash names trade tools" is stale: the repo README documents confirm-gated trade tools behind SAFE_MODE (plan v2 3b correction). Lock text left unchanged; CEO/CTO to decide.

## Changelog
- 2026-10-11 created (pointer file).
