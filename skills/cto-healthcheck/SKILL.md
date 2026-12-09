---
name: CTO healthcheck
description: >-
  Use for the weekly CTO healthcheck (Mon 08:49 PT, routine still named
  routine-healthcheck) or after an event: run modules M1-M8, write one note
  under handoffs, send findings cards to owners only. Replaces the old
  transcript-healthcheck and routine-healthcheck skills. CTO seat only.
---
After [Shared](sand-workflow:shared-agent-harness) and [House rules](sand-workflow:house-rules) and [CTO harness](sand-workflow:cto-harness). Owner: CTO. Module files: `/workspace/state/cto/projects/healthcheck/INDEX.md` (open each module as you run it).

## Run order
1. Open `INDEX.md`; for each module M1-M8 open its file, run its Re-verify, then its Checks.
2. Write ONE note `/workspace/state/handoffs/cto-healthcheck-YYYY-MM-DD.md` (findings per module; window; corpus age).
3. Findings → the owning seat as one card plus at most one SendToAgent per owner. CEO is consulted for tree/routing/skill encode only.
4. Akash gets one capsule (<=8 lines) only when something needs him; else a dated quiet line in the note.

## Modules
| Module | File | Findings go to |
|---|---|---|
| M1 tech status | `projects/tech-status.md` | Akash only if material |
| M2 routine efficacy + single responsibility | `healthcheck/M2-routines.md` | owning seat; removals → CEO then Akash |
| M3 friction | `healthcheck/M3-friction.md` | CEO train, owning seat |
| M4 file hygiene | `healthcheck/M4-hygiene.md` | owners per plan v2 section 9 |
| M5 disk read | `healthcheck/M5-disk.md` | Storage executes approved items |
| M6 freshness + presence | `healthcheck/M6-freshness.md` | SWE (stale stamps), CEO (wiring, cores) |
| M7 cost note | `healthcheck/M7-cost.md` | CEO usage-balance |
| M8 rules consistency (contradictions, duplicates, stale refs, lock hashes, plugin refs) | `healthcheck/M8-rules.md` | CoS (the CEO seat) encodes; removals → Akash |

## Rules
- Quiet by default: no "(no change.)" messages. Never invent metrics; cite real paths.
- Transcripts only if the corpus is live (max timestamp within 3 days); else record `BLIND: frozen at <date>` once.
- M2 treats a routine whose prompt only asks another seat to do its own work as a relay: propose removal/move to CEO then Akash; never edit it.
- M6 growth-rule checks live in `M6-freshness.md`.
- Monday repo-drift check (Akash 2026-12-09): run `/workspace/grok-bot-harness/scripts/sync.sh --check` (read-only; compares live files, after redaction, with the repo HEAD and reports uncommitted or unpushed commits). Flag drift (exit 1: files that differ, uncommitted changes, unpushed commits) to CoS to sync, commit and push; never edit live harness files to match the repo.
- CTO never edits another seat's routines/files/harness; no CreateAgent; no deletes.

## Routing
Routing: Shared table. Weekly run = Easy; monthly passes = Medium.

## Human-approval
Routine removals, new standing routines, new bots, plugin installs, any park/money/lock change: ASK Akash via CEO. Findings and cards need no approval.

## Proof
Self-check before done (Shared § Turn loop). Artifact (fails if faked): `handoffs/cto-healthcheck-YYYY-MM-DD.md` with all eight module lines and a real path or citation on each line. Quiet if nothing changed — no invented metrics.

## References
CTO harness · `feedback-pipeline.md` · `responsibility-tree.md` · plan v2 section 10 (`swe-harness-pstack-plan-v2-2026-10-10.md`)
