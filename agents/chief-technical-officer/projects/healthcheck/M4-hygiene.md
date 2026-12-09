# M4: Hygiene

File Clutter and Stale Entries Check

## Triggers

Healthcheck module M4 (hygiene). It runs in the Monday 8:49 am Pacific routine healthcheck, or on an event.

## Checks

Check the table in section 9 of plan v2, orphaned files and conflicting facts. Take a full inventory once a month.

## Facts

| Item | Value |
|---|---|
| Absorbs | New. |
| Findings go to | The owners named in section 9 of plan v2. |
| Facts to date-stamp | The inventory manifest (30 days). |
| Output | A single note at `/workspace/state/handoffs/cto-healthcheck-YYYY-MM-DD.md`. A capsule of at most 8 lines goes to the owner only when something needs him. Otherwise the note carries a dated quiet line. |
| Rule | Send findings to the owning seat in a single card, with at most one message per owner. The CTO never edits another seat's routines, files or harness. |

## Re-verify

Before each run, re-read the module inputs named under Checks and stamp the last-verified date. State the window and the age of the corpus before mining it.

## Unknowns

None recorded yet.
