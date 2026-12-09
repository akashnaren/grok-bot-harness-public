# M4 hygiene   | owner: CTO | status: active (since 2026-10-19 per Akash: Monday 08:49 PT routine-healthcheck = full M1–M8 run; Fri 09:13 PT = tech status only) | LAST-VERIFIED: 2026-12-07 by CTO executor

## Triggers
healthcheck module M4 (hygiene); Mon 08:49 PT routine-healthcheck run or on event.

## Checks
plan v2 section 9 table, orphans, conflicting facts; monthly full inventory

## Facts
| Item | Value |
|---|---|
| Absorbs | new |
| Findings go to | owners per plan v2 section 9 |
| ttl facts to stamp | inventory manifest 30d |
| Output | `/workspace/state/handoffs/cto-healthcheck-YYYY-MM-DD.md` (one note; capsule <=8 lines to Akash only when something needs him; else a dated quiet line) |
| Rule | findings card to the owner (<=1 SendToAgent per owner); CTO never edits another seat's routines/files/harness |

## Re-verify (run before each run)
Re-read the module inputs named in Checks; stamp LAST-VERIFIED; state window and corpus age before mining.

## Unknowns
None recorded yet.

## Changelog
- 2026-10-11 created.
