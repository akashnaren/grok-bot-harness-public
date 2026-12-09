# M7: Cost

Fleet Usage and Cost Review

## Triggers

Healthcheck module M7 (cost). It runs in the Monday 8:49 am Pacific routine healthcheck, or on an event.

## Checks

Report these weekly counts: Opus plans this week (with the number rated Medium and the number rated Hard), Easy tasks handled by Grok, tasks whose rating a reviewer raised, and Opus re-plans.

## Facts

| Item | Value |
|---|---|
| Absorbs | New. |
| Findings go to | The CEO's usage-balance document. |
| Facts to date-stamp | Weekly. |
| Output | A single note at `/workspace/state/handoffs/cto-healthcheck-YYYY-MM-DD.md`. A capsule of at most 8 lines goes to the owner only when something needs him. Otherwise the note carries a dated quiet line. |
| Rule | Send findings to the owning seat in a single card, with at most one message per owner. The CTO never edits another seat's routines, files or harness. |

## Re-verify

Before each run, re-read the module inputs named under Checks and stamp the last-verified date. State the window and the age of the corpus before mining it.

## Unknowns

None recorded yet.
