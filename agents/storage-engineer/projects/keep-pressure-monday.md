# Monday Disk Hygiene

Monday Disk Health Report and Cleanup Candidates

It summarizes the routine checklist in `routines/storage-engineer/KEEP-PRESSURE-monday.md`, which stays unchanged. The list of protected paths in step 4 of that checklist is the rule for what must never be deleted.

## Triggers

Monday disk hygiene, keep-pressure, `df`, cache purge, TTL purge, and `box-disk-health`.

## Age rule

The CEO set this rule on 2026-11-20. It replaces the hold of 2026-11-09.

Every age rule counts from the date written inside the file, or from a real write after the latest restore (2026-11-19 at 03:28 PST). The age rules are the 7-day keep, the 14-day limit for unused models, the 60-day archive, and the 7-day limit for cloud-agent artifacts. Box restores on 2026-11-06 and 2026-11-19 reset nearly all modification times under `/workspace`.

- A file with no date inside it and no write after the latest restore is kept and listed in the proof. It is never purged on its modification time alone.
- A new large cluster of modification times means another restore. Treat it the same way and tell the CTO.
- Cleaning `/tmp` in `/workspace/state/scripts/box-disk-health.sh` stays report-only.
- The scorecard is `/workspace/state/handoffs/harness-skill-optimize-2026-11-20.md`.

## Routine

The server routine is `weekly-disk-hygiene`. It runs on Mondays at 7:59 am Pacific. The source is `/workspace/state/handoffs/research-disk-keep-pressure-2026-09-28.md`. The Chief of Staff's `weekly-box-disk-health` routine audits and reports status only, and stays quiet if a proof file for the same day exists. The Storage Engineer executes the cleanup.

### Checklist

1. Run `df -h /` and note the percentage used. At 80% or more, warn and skip heavy downloads. At 90% or more, the shared stop rule applies.
2. Automatically clean regenerable caches:
   - Cursor agent versions that are not linked from `~/.local/bin/cursor-agent`.
   - The contents of `~/.cursor/projects/workspace/agent-tools/`.
   - `~/.config/google-chrome-headless/scoped_dir*`.
   - The bun install cache only.
   - `~/mcp/*.bak-*` when the live sibling exists.
3. Purge by age:
   - `/workspace/*-tmp` and `/workspace/tmp`. Models unused for more than 14 days, and anything else older than 7 days.
   - `cloud-agent-artifacts/<id>` older than 7 days with no open pull request or handoff that cites it.
4. Never delete: `agent-data/workflows`, managed skills, `sand-data/transcripts`, secrets, forks of the Chrome profile, live MCP servers, spend snapshots, `trust/kalshi/handoffs` newer than 30 days, finance keepers, `.bambu.env`, and `~/.hf-cli`, unless the owner has signed off.
5. Flag any regenerable item of 200 MB or more outside the automatic lists before deleting it.
6. Write the proof to `/workspace/state/scripts/proof/box-disk-health-YYYY-MM-DD.txt`.
7. Tell the owner if anything was cleaned or if usage is 80% or more. Otherwise stay silent when at least 5 GB is free and usage is 70% or less.

## Change awaiting approval

This change has not been applied. Fold the read half of `weekly-disk-hygiene` into healthcheck module M5 of the CTO, while the Storage Engineer keeps executing approved items. It needs the owner's approval and the acknowledgement of the Storage Engineer and the CEO.

## Shared keep-pressure rules

The shared harness keeps rules 1, 4 and 6 of its Computer and disk section. Rules 2, 3, 5 and 7 were moved here without changes in meaning.

| Rule | Text |
|---|---|
| 2 | Apply a 7-day time to live to `*-tmp/` folders, `cloud-agent-artifacts/` that nothing cites, and OCR and build trees. The Monday run may delete them. |
| 5 | Keep one copy of each cache. Do not duplicate a cache under both `/home/box/.cache` and `/workspace`. The Monday run drops the duplicate. |
| 7 | At the end of a task, clear the agent-tools dumps, the headless `scoped_dir*` folders, the bun install cache, and any MCP `.bak` files you created. The Monday run sweeps up what is left. |

## Re-verify

Run `df -h /` (read-only). Read the newest `/workspace/state/scripts/proof/box-disk-health-*.txt` and the script `/workspace/state/scripts/box-disk-health.sh`.

## Unknowns

The text of the server routine prompt is not on disk, so it is unknown beyond this document.

## Changelog

| Date | Change |
|---|---|
| 2026-11-09 | Paused all age cleanup that relies on modification times until the CEO encoded the rule that dates inside a file win over modification times. |
| 2026-11-21 | Replaced the hold with the age rule above. |
| 2026-12-01 | Added an event-driven watchdog between the Monday runs. |
