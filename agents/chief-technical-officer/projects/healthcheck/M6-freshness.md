# M6 freshness   | owner: CTO | status: active (since 2026-10-19 per Akash: Monday 08:49 PT routine-healthcheck = full M1–M8 run; Fri 09:13 PT = tech status only) | LAST-VERIFIED: 2026-12-07 by CTO executor

## Triggers
healthcheck module M6 (freshness); Mon 08:49 PT routine-healthcheck run or on event.

## Checks
sub-harness stamps vs ttl; pstack skill NAMES in pstack-wiring.md present (no versions); `pstack-models.mdc` slugs; growth-rule checks

## Facts
| Item | Value |
|---|---|
| Absorbs | new |
| Findings go to | SWE (stale stamps), CEO (wiring, cores) |
| ttl facts to stamp | 7d |
| Output | `/workspace/state/handoffs/cto-healthcheck-YYYY-MM-DD.md` (one note; capsule <=8 lines to Akash only when something needs him; else a dated quiet line) |
| Rule | findings card to the owner (<=1 SendToAgent per owner); CTO never edits another seat's routines/files/harness |

Growth-rule checks (M6): any core >100 lines; any sub-harness >60 lines without split review; any core section >25 lines; stamp older than ttl; workflow with no routine run/proof/handoff for 60 days (propose ARCHIVE, owner ack); the same rule in two files; sub-harness missing from its Workflows table.

## Re-verify (run before each run)
Re-read the module inputs named in Checks; stamp LAST-VERIFIED; state window and corpus age before mining.

## Unknowns
None recorded yet.

## Changelog
- 2026-10-11 created.
