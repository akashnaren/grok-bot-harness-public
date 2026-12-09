# M3 friction   | owner: CTO | status: active (Monday 08:49 PT full M1–M8 run since 2026-10-19 per Akash; M3 there is the only friction check; weekday transcript-healthcheck deleted 2026-10-17 per Akash) | LAST-VERIFIED: 2026-12-07 by CTO; corpus = live ReadTranscript (verified 2026-10-17)

## Triggers
healthcheck module M3 (friction); Mon 08:49 PT routine-healthcheck run or on event.

## Checks
transcripts via cursor ReadTranscript(agent_id) for each owned seat in <teammates>: sample the last 7 days of turns (limit<=200, page with `before`; write_to_file; skip routine-only noise); if a seat read fails, mark that seat `BLIND: <error>` and continue. Disk `agent-transcripts/` is frozen 2026-09-29, so don't use it; Andon, decisions.tsv, feedback/log.tsv, reverted PRs, failed proofs; monthly `correct` pass

## Facts
| Item | Value |
|---|---|
| Absorbs | `transcript-healthcheck` (routine deleted 2026-10-17) |
| Findings go to | CEO train, owning seat |
| ttl facts to stamp | corpus max timestamp 24h |
| Output | `/workspace/state/handoffs/cto-healthcheck-YYYY-MM-DD.md` (one note; capsule <=8 lines to Akash only when something needs him; else a dated quiet line) |
| Rule | findings card to the owner (<=1 SendToAgent per owner); CTO never edits another seat's routines/files/harness |

## Retired text from `transcript-healthcheck` (moved verbatim for the lock audit; HISTORY ONLY: CTO produces findings, CEO encodes)
9. Quiet on standing wake when nothing — do not send "(no change.)".
| Plugin / namespace | When | Key tools | Locks | Proof |
| Live transcripts (ReadTranscript) | Friction audit | cursor ReadTranscript/SearchTranscripts per seat, last 7 days; NEVER the disk `agent-transcripts/` mirror (frozen; 2nd freeze 2026-11-19) | Skip subagent and routine-only noise | Evidence quote + proposal tag |
| Subagents | Fan-out slices | parallel | Main keeps findings only | Capsule ≤5 bullets |
Follow `feedback-pipeline.md` tiers. AUTO High/Med thin patches without waiting. ASK: CreateAgent, new standing routine, plugin install, safety/park/money. First import: ask cadence once (default weekday morning). Prefer Grok pin; Hard cross-fleet → Shared Difficulty then snap pin.

## Re-verify (run before each run)
Re-read the module inputs named in Checks; stamp LAST-VERIFIED; state window and corpus age before mining.

## Unknowns
None recorded yet.

## Changelog
- 2026-10-11 created.
