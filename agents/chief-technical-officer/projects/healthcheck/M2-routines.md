# M2 routines   | owner: CTO | status: active (since 2026-10-19 per Akash: Monday 08:49 PT routine-healthcheck = full M1–M8 run; Fri 09:13 PT = tech status only) | LAST-VERIFIED: 2026-12-07 by CTO executor

## Triggers
healthcheck module M2 (routines); Mon 08:49 PT routine-healthcheck run or on event.

## Checks
proof per routine (artifact), owner == tree leaf owner, relays, folds; STALE guard for the agent-data mirror

## Facts
| Item | Value |
|---|---|
| Absorbs | `routine-healthcheck`, tree leaf routine-efficacy |
| Findings go to | owning seat; removals → CEO then Akash |
| ttl facts to stamp | agent-data mirror staleness 7d |
| Output | `/workspace/state/handoffs/cto-healthcheck-YYYY-MM-DD.md` (one note; capsule <=8 lines to Akash only when something needs him; else a dated quiet line) |
| Rule | findings card to the owner (<=1 SendToAgent per owner); CTO never edits another seat's routines/files/harness |

## Retired text from `routine-healthcheck` (moved verbatim for the lock audit; HISTORY ONLY: superseded by the findings-card rule in plan v2 10.1, no AUTO autonomy)
Scan routines for waste/SRP/efficacy. Feed FSD train (`feedback-pipeline.md`). **High AUTO:** quiet-rule, coarsen, kill/rewrite ineffective on **this** seat; SendToAgent concrete updates for other seats when Akash/workforce already approved pattern. **ASK:** new bot, Delete-agent. CoS harness encodes. Own with CoS on Fri train night.
| Chat growth | Quiet-rule → coarsen → offload state → keep. **No** fresh bot unless Akash opts in. Never Delete-agent cleanup |
| Plugin / namespace | When | Key tools | Locks | Proof |
| Local agent-data FS | Audit routines | read `profile.json`, `automation.json` | Never invent metrics; never Delete-agent cleanup | Flag cites real path |
| `transcript-size-census.sh` | Optional sizes | script | Real sizes only | Census line |
Tiers per `feedback-pipeline.md`. AUTO quiet/coarsen/rewrite. ASK new seat / Delete. Prefer Grok pin; Hard redesign → Shared Difficulty then snap pin.

## Re-verify (run before each run)
Re-read the module inputs named in Checks; stamp LAST-VERIFIED; state window and corpus age before mining.

## Unknowns
None recorded yet.

## Changelog
- 2026-10-11 created.
