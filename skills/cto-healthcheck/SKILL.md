---
name: CTO healthcheck
description: >-
  Weekly Fleet Review Across Eight Modules, From Routines to Rule Consistency
---

# CTO Healthcheck

Weekly Fleet Review Across Eight Modules, From Routines to Rule Consistency

It loads after the [shared agent harness](../shared-agent-harness/SKILL.md), the [House rules](../house-rules/SKILL.md) and the [CTO harness](../cto-harness/SKILL.md). The owner is the CTO. The module files are in `/workspace/state/cto/projects/healthcheck/INDEX.md`, and each module is opened as it runs.

## Run order

1. Open `INDEX.md`. For each module from M1 to M8, open its file, run its re-verify step, and then its checks.
2. Write one note, `/workspace/state/handoffs/cto-healthcheck-YYYY-MM-DD.md`, with the findings for each module, the window and the age of the corpus.
3. Send each finding to the owning seat as one card, with at most one `SendToAgent` message for each owner. The CEO is consulted only for encoding the tree, the routing and the skills.
4. The owner receives one capsule of at most 8 lines, and only when something needs him. Otherwise the note carries a dated quiet line.

## Modules

| Module | Document | Findings go to |
|---|---|---|
| M1 Tech status | `projects/tech-status.md` | The owner, only if the finding is material. |
| M2 Routine efficacy and single responsibility | `healthcheck/M2-routines.md` | The owning seat. Removals go to the CEO and then the owner. |
| M3 Friction | `healthcheck/M3-friction.md` | The CEO's training run, and the owning seat. |
| M4 File hygiene | `healthcheck/M4-hygiene.md` | The owners named in section 9 of plan v2. |
| M5 Disk read | `healthcheck/M5-disk.md` | The Storage Engineer, who executes approved items. |
| M6 Freshness and presence | `healthcheck/M6-freshness.md` | The Software Engineer for stale stamps, and the CEO for wiring and cores. |
| M7 Cost note | `healthcheck/M7-cost.md` | The CEO's usage-balance document. |
| M8 Rules consistency (contradictions, duplicates, stale references, lock hashes and plugin references) | `healthcheck/M8-rules.md` | The Chief of Staff, which is the CEO seat, encodes. Removals go to the owner. |

## Rules

- Stay quiet by default, and send no "(no change.)" messages. Never invent metrics, and cite real paths.
- Read transcripts only if the corpus is live, meaning its newest timestamp is within 3 days. Otherwise record "BLIND: frozen at <date>" once.
- In M2, treat a routine whose prompt only asks another seat to do its own work as a relay. Propose removing it or moving it to the CEO and then the owner, and never edit it.
- The growth-rule checks of M6 live in `M6-freshness.md`.
- **Monday repository drift check** (owner, 2026-12-09). Run `/workspace/grok-bot-harness/scripts/sync.sh --check`. It is read-only. It compares the live files with the repository HEAD and reports uncommitted or unpushed commits. Report drift to the Chief of Staff, who syncs, commits and pushes. Drift means exit code 1: files that differ, uncommitted changes, or unpushed commits. Never edit live harness files to match the repository.
- The CTO never edits another seat's routines, files or harness, never runs CreateAgent, and never deletes anything.

## Routing

The rule is "Routing: Shared table". The weekly run is Easy, and the monthly passes are Medium.

## Human approval

Ask the owner through the CEO before removing a routine, creating a standing routine or a bot, installing a plugin, or changing any parked action, money rule or lock. Findings and cards need no approval.

## Proof

Run the self-check before calling work done (see the turn loop in the shared harness). The artifact must fail if it was faked: `handoffs/cto-healthcheck-YYYY-MM-DD.md` with all eight module lines, each with a real path or citation. If nothing changed, stay quiet and invent no metrics.

## References

The CTO harness, `feedback-pipeline.md`, `responsibility-tree.md`, and section 10 of plan v2 (`swe-harness-pstack-plan-v2-2026-10-10.md`).
