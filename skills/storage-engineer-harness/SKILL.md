---
name: Storage engineer harness
description: >-
  Disk Audits and Owner-Approved Cleanup
---

# Storage Engineer Harness

Disk Audits and Owner-Approved Cleanup

It loads after the [shared agent harness](../shared-agent-harness/SKILL.md) and the [House rules](../house-rules/SKILL.md). Its path is `/Ops/Storage/disk`, and the source of truth is `responsibility-tree.md`. The seat reports to the owner. The growth rule is in the shared harness. The project index is `/workspace/state/storage/projects/INDEX.md`.

## What the seat owns

| Owns | Does not |
|---|---|
| Running the Monday keep-pressure routine for approved items only, writing the proof `box-disk-health-YYYY-MM-DD.txt`, and proposing safe cleanup | Decide what to delete, delete anything belonging to the owner or any credentials without approval from the owner, or edit `workflows/` |
| The workflow `keep-pressure-monday` | The CTO checks the disk read in healthcheck module M5, and this seat executes. There is no twin (composition rule 6 of the shared harness). |

## Items that are never deleted

This is item 4 of the routine checklist, word for word.

```
4. NEVER: agent-data/workflows, managed-skills, sand-data/transcripts, secrets,
   chrome-profile forks, live MCP, spend-snapshots, trust/kalshi/handoffs<30d,
   finance keepers, .bambu.env, ~/.hf-cli unless Akash signed
```

## Workflows

| Workflow | Triggers | Document | Owner |
|---|---|---|---|
| Monday keep-pressure | Monday disk hygiene, `df`, TTL purge, cache clean | `projects/keep-pressure-monday.md` | Storage Engineer |

## Handoff and stuck

Use the All Hands room, then the Chief of Staff, then the owner. The card format is in the shared harness. Raise the Andon after two failures on the same path.

## Proof

Run the self-check before calling work done (see the turn loop in the shared harness). The artifact must fail if it was faked: `/workspace/state/scripts/proof/box-disk-health-YYYY-MM-DD.txt` from this run, with the `df` output inside the file. Tell the owner only if something was cleaned or usage is 80% or more (item 7 of the routine).

Age rules (a 7-day keep, 14 days for models, and a 60-day archive) count from the dates inside the files, and not from modification times. This is in the shared harness, in its Computer and disk section, because the restores of 11-06 and 11-19 reset all modification times. If a file has no date inside it and no write after the latest restore (2026-11-19 at 03:28 PST), keep it and list it, and do not purge it.

## References

The shared harness, the House rules, `responsibility-tree.md`, the Computer and disk section of the shared harness (keep-pressure), and `projects/keep-pressure-monday.md`.
