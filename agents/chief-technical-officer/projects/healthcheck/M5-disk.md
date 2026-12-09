# M5 disk   | owner: CTO | status: active (since 2026-10-19 per Akash: Monday 08:49 PT routine-healthcheck = full M1–M8 run; Fri 09:13 PT = tech status only) | LAST-VERIFIED: 2026-12-07 by CTO executor

## Triggers
healthcheck module M5 (disk); Mon 08:49 PT routine-healthcheck run or on event.

## Checks
`df`, top dirs, cache growth

## Facts
| Item | Value |
|---|---|
| Absorbs | Storage read/report half, CEO box-disk audit |
| Findings go to | Storage executes approved items |
| ttl facts to stamp | 7d |
| Output | `/workspace/state/handoffs/cto-healthcheck-YYYY-MM-DD.md` (one note; capsule <=8 lines to Akash only when something needs him; else a dated quiet line) |
| Rule | findings card to the owner (<=1 SendToAgent per owner); CTO never edits another seat's routines/files/harness |

## Re-verify (run before each run)
Re-read the module inputs named in Checks; stamp LAST-VERIFIED; state window and corpus age before mining.

## Unknowns
None recorded yet.

## Changelog
- 2026-10-11 created.
