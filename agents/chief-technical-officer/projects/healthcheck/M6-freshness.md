# M6: Freshness

Harness and Rule Document Freshness Check

## Triggers

Healthcheck module M6 (freshness). It runs in the Monday 8:49 am Pacific routine healthcheck, or on an event.

## Checks

Compare each sub-harness stamp with its time to live. Confirm that the pstack skill names in `pstack-wiring.md` are present (names only, no versions). Check the slugs in `pstack-models.mdc`. Apply the growth-rule checks below.

## Facts

| Item | Value |
|---|---|
| Absorbs | New. |
| Findings go to | The Software Engineer for stale stamps, and the CEO for wiring and core harnesses. |
| Facts to date-stamp | 7 days. |
| Output | A single note at `/workspace/state/handoffs/cto-healthcheck-YYYY-MM-DD.md`. A capsule of at most 8 lines goes to the owner only when something needs him. Otherwise the note carries a dated quiet line. |
| Rule | Send findings to the owning seat in a single card, with at most one message per owner. The CTO never edits another seat's routines, files or harness. |

## Growth-rule checks

Report any of the following:

- A core harness longer than 100 lines.
- A sub-harness longer than 60 lines that has not had a split review.
- A core section longer than 25 lines.
- A stamp older than its time to live.
- A workflow with no routine run, proof or handoff for 60 days. Propose archiving it, with the owner's acknowledgement.
- The same rule appearing in two files.
- A sub-harness missing from its workflows table.

## Re-verify

Before each run, re-read the module inputs named under Checks and stamp the last-verified date. State the window and the age of the corpus before mining it.

## Unknowns

None recorded yet.
