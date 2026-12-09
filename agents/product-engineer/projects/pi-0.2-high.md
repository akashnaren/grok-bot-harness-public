# pi-0.2-high   | owner: Product (spec) | status: active (mesh-models-only) | LAST-VERIFIED: 2026-10-11 ~11:55 PT by executor against responsibility-tree.md, usage-balance.md, plan v2 section 12 (doc read only; no live check)
POINTER ONLY: all Pi repo/deploy/merge facts live in `/workspace/state/software/projects/openpi-pi.md` (single copy, no twin). Open that file for any Pi fact; do not copy facts here.

## Triggers
Pi 0.2 High, Pi board, pi-pair specs, Mon/Wed Application Team Pi board.

## Locks
| Lock | Value | Source |
|---|---|---|
| Repo / subtree / env | `<HANDLE>/raspberry-pi-fun` / `pi-pair/` / env `<ID>` | product-engineer-harness; cloud-environments |
| Room | Application Team `<ID>`, Pi board Mon/Wed | tree |
| Product does | write constraints + `implement` labels on issues; ship/no-ship from red→green proof | harness |
| Product does not | merge or deploy; relabel `implement` without constraints + proof; absorb Software day-to-day | harness Do not |
| Merge | Pi PR squash-merge belongs to Software under the 2026-10-11 gate sentence (see openpi-pi.md); Product never merges | CONTINUITY 2026-10-11 |

## Facts
| Fact | Value | Source | verified-on | method | ttl |
|---|---|---|---|---|---|
| <PROJECT> | retired; no Cloudflare/:8787 front door until Akash names one | tree, usage-balance | 2026-10-11 | doc | 30d |
| Spec of a novel multi-step feature | Medium = Opus plans (Shared routing) | plan v2 section 12 | 2026-10-11 | doc | 30d |

## Re-verify (run before every task)
Open `openpi-pi.md` Re-verify (repo heads, open PRs, README URL). Confirm issue has constraints + proof before `implement`.

## Handoff
Application Team `<ID>`; card to `/workspace/state/handoffs/`; Software implements; CTO on blocker or Hard.

## Unknowns
Live deploy state of the fleet: UNKNOWN (see openpi-pi.md).

## Changelog
- 2026-10-11 created (pointer file).
