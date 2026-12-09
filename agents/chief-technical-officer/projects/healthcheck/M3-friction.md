# M3: Friction

Friction and Repeated Corrections in Run Transcripts

## Triggers

Healthcheck module M3 (friction). It runs in the Monday 8:49 am Pacific routine healthcheck, or on an event.

## Checks

- Read transcripts through the Cursor `ReadTranscript` tool, using the agent id of each seat the CTO oversees. Sample the last 7 days of turns, with a limit of at most 200 per call, paging with `before`, and writing results to a file. Skip noise from routine-only runs.
- If reading a seat fails, mark that seat as blind, with the error, and continue.
- Do not use the `agent-transcripts/` directory on disk. It has been frozen since 2026-09-29.
- Also review the Andon log, `decisions.tsv`, `feedback/log.tsv`, reverted pull requests and failed proofs.
- Run the `correct` pass once a month.

## Facts

| Item | Value |
|---|---|
| Absorbs | The `transcript-healthcheck` routine, which was deleted on 2026-10-17. |
| Findings go to | The CEO's training run and the owning seat. |
| Facts to date-stamp | The newest timestamp in the corpus (24 hours). |
| Output | A single note at `/workspace/state/handoffs/cto-healthcheck-YYYY-MM-DD.md`. A capsule of at most 8 lines goes to the owner only when something needs him. Otherwise the note carries a dated quiet line. |
| Rule | Send findings to the owning seat in a single card, with at most one message per owner. The CTO never edits another seat's routines, files or harness. |

## Earlier routine text, kept for the lock audit

This text came from the original `transcript-healthcheck` routine. It is history only. The CTO produces findings and the CEO encodes them.

- Stay quiet on a standing wake-up when there is nothing to report. Do not send "(no change.)".

| Topic | Rule |
|---|---|
| Live transcripts | Use `ReadTranscript` and `SearchTranscripts` for each seat over the last 7 days. Never use the frozen `agent-transcripts/` mirror on disk (it froze a second time on 2026-11-19). Skip subagent and routine-only noise. Back each finding with a quoted line and a proposal tag. |
| Subagents | Use them to fan out slices of the work in parallel. The main agent keeps only the findings, as a capsule of at most 5 bullets. |

Follow the tiers in the feedback pipeline. Apply high and medium thin patches automatically without waiting. Ask first for CreateAgent, a new standing routine, a plugin install, and anything about safety, parking or money. On the first import, ask once about the cadence (the default is weekday mornings). Prefer the Grok model pin. For a hard fleet-wide task, follow the shared Difficulty rule and then snap back to the pin.

## Re-verify

Before each run, re-read the module inputs named under Checks and stamp the last-verified date. State the window and the age of the corpus before mining it.

## Unknowns

None recorded yet.
