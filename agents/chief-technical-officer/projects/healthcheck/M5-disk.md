# M5: Disk

Shared Computer Disk Use Check

## Triggers

Healthcheck module M5 (disk). It runs in the Monday 8:49 am Pacific routine healthcheck, or on an event.

## Checks

Run `df`, list the largest directories and look for cache growth.

## Facts

| Item | Value |
|---|---|
| Absorbs | The read and report half of the Storage Engineer's work, and the CEO's disk audit. |
| Findings go to | The Storage Engineer, who executes the items the owner approves. |
| Facts to date-stamp | 7 days. |
| Output | A single note at `/workspace/state/handoffs/cto-healthcheck-YYYY-MM-DD.md`. A capsule of at most 8 lines goes to the owner only when something needs him. Otherwise the note carries a dated quiet line. |
| Rule | Send findings to the owning seat in a single card, with at most one message per owner. The CTO never edits another seat's routines, files or harness. |

## Re-verify

Before each run, re-read the module inputs named under Checks and stamp the last-verified date. State the window and the age of the corpus before mining it.

## Unknowns

None recorded yet.
