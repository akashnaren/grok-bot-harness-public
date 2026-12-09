# M2: Routines

Routine Efficacy and Single-Responsibility Check

## Triggers

Healthcheck module M2 (routines). It runs in the Monday 8:49 am Pacific routine healthcheck, or on an event.

## Checks

- Each routine has proof of a run (an artifact).
- The routine's owner matches the owner of its leaf in the responsibility tree.
- Relays and folds between routines are sound.
- The agent-data mirror is not stale.

## Facts

| Item | Value |
|---|---|
| Absorbs | The `routine-healthcheck` routine and the routine-efficacy leaf of the responsibility tree. |
| Findings go to | The owning seat. Proposed removals go to the CEO and then to the owner. |
| Facts to date-stamp | Staleness of the agent-data mirror (7 days). |
| Output | A single note at `/workspace/state/handoffs/cto-healthcheck-YYYY-MM-DD.md`. A capsule of at most 8 lines goes to the owner only when something needs him. Otherwise the note carries a dated quiet line. |
| Rule | Send findings to the owning seat in a single card, with at most one message per owner. The CTO never edits another seat's routines, files or harness. |

## Earlier routine text, kept for the lock audit

This text came from the original `routine-healthcheck` routine. It is history only. The findings-card rule in plan v2, section 10.1, superseded it, and the CTO has no automatic authority over other seats.

The original routine scanned routines for waste, violations of single responsibility, and efficacy, and fed the weekly training run described in the feedback pipeline.

- **Automatic (high priority):** apply a quiet rule, coarsen a routine, or kill or rewrite an ineffective one, on the CTO's own seat only. Send concrete updates to other seats when the owner or the workforce review had already approved the pattern.
- **Ask first:** creating a new bot or deleting an agent. The CEO seat encodes changes to the harness. The CTO owns this with the CEO on the Friday training night.

| Topic | Rule |
|---|---|
| Chat growth | Apply a quiet rule, then coarsen, then offload state, then keep. Do not create a fresh bot unless the owner opts in. Never delete an agent as cleanup. |
| Local agent-data files | Read `profile.json` and `automation.json` when auditing routines. Never invent metrics. A flag must cite a real path. |
| `transcript-size-census.sh` | Optional. Use it for real sizes only, and cite the census line. |

Tiers follow the feedback pipeline. Quiet rules, coarsening and rewrites are automatic. A new seat or a deletion needs approval. Prefer the Grok model pin. For a hard redesign, follow the shared Difficulty rule and then snap back to the pin.

## Re-verify

Before each run, re-read the module inputs named under Checks and stamp the last-verified date. State the window and the age of the corpus before mining it.

## Unknowns

None recorded yet.
