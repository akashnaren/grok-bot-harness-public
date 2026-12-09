# Train and Optimize

Feedback and Corrections Turned Into Fleet Improvements

## Triggers

The Friday train night, the harness optimization, the workforce review, and the feedback log.

## Friday train

1. Ingest the feedback log (`feedback/log.tsv`), the interventions and the health packs.
2. Apply high and medium findings automatically. Ask the owner about low-priority and safety findings.
3. Write the 4:15 pm Pacific optimization scorecard to `handoffs/harness-skill-optimize-*.md`.
4. Run the 7:26 pm Pacific workforce review and write its output to `feedback/training-runs/`.

The feedback pipeline document is the source of truth for this flow.

## Division of work

The owner approved this split on 2026-10-10.

| Routine or part | Owner after rollout |
|---|---|
| Roster keep, park or merge decision in the weekly workforce review | CEO (unchanged) |
| Weekly harness and skill optimization | CEO (unchanged) |
| Friday train night | CEO (unchanged) |
| Retrospective and friction analysis, and the plugin scout | Healthcheck module M3 of the CTO. The CEO decides what to encode. |
| Routine efficacy | Healthcheck module M2 of the CTO |
| Disk audit and status | Healthcheck module M5 of the CTO. The Storage Engineer executes approved items. |

## Re-verify

Check the newest rows of `feedback/log.tsv`, the newest `handoffs/harness-skill-optimize-*.md`, and, after the first Friday, the newest `handoffs/cto-healthcheck-*.md`.
