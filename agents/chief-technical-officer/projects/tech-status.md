# M1 tech-status   | owner: CTO | status: active (since 2026-10-19 per Akash: Monday 08:49 PT routine-healthcheck = full M1–M8 run; Fri 09:13 PT = tech status only) | LAST-VERIFIED: 2026-12-04 ~9:30 AM PT by CTO (Fri tech-status; QUIET)

## Triggers
healthcheck module M1 (tech-status); Fri 09:13 PT cto-tech-status run, also in Mon 08:49 PT full healthcheck, or on event.

## Checks
repos, open PRs, blockers; for each deployed project, prod matches main (cite its build checks and hosting service deploy, not email) and its open PR count. Do not check finished projects.

## Facts
| Item | Value |
|---|---|
| Absorbs | `cto-tech-status` |
| Findings go to | Akash only if material |
| ttl facts to stamp | repo heads 7d or next merge; iCloud IMAP tunnel / box-rejoin health 24h |
| Output | `/workspace/state/handoffs/cto-tech-status-YYYY-MM-DD.md` on the Friday run (full status, or a dated QUIET line with sources checked); Monday healthcheck uses `/workspace/state/handoffs/cto-healthcheck-YYYY-MM-DD.md`. Capsule <=8 lines to Akash only when something needs him. |
| Rule | findings card to the owner (<=1 SendToAgent per owner); CTO never edits another seat's routines/files/harness |

## Quiet to Akash
Message Akash only when something needs him. Decided/closed items not to resurface: safety_filter OFF (accepted 2026-10-08), <PROJECT> retired, OpenPi finished (2026-11-28).

## Re-verify (run before each run)
Re-read the module inputs named in Checks; stamp LAST-VERIFIED; state window and corpus age before mining.

## Unknowns
Server-side routine prompts are not on disk (cto-tech-status): UNKNOWN text.

## Changelog
- 2026-10-11 created.
- 2026-12-01 dropped OpenPi / raspberry-pi-fun checks (finished 2026-11-28). Friday output path set to `handoffs/cto-tech-status-YYYY-MM-DD.md` (a dated QUIET line is required even when Akash is not messaged).
