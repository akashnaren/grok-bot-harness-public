# Monday Disk Hygiene Checklist

Cache Cleanup, Age-Based Purge, Protected Paths and Proof Steps

## Checklist

1. Run `df -h /` and note the percentage used. At 80% or more, warn and skip heavy downloads. At 90% or more, the shared stop rule applies.
2. Automatically clean regenerable caches:
   - Cursor agent versions that are not linked from `~/.local/bin/cursor-agent`.
   - `~/.config/google-chrome-headless/scoped_dir*`.
   - The bun install cache only.
   - `~/.npm/_npx` and `~/.npm/_cacache`, under the owner's standing approval of 2026-10-19.
   - `~/mcp/*.bak-*` when the live sibling exists.

   Report only, and delete nothing unless the owner approves. Auto-review blocks this deletion, as noted on 2026-10-19:
   - `~/.cursor/projects/workspace/agent-tools/`. Log its size and its oldest and newest modification times in the proof.
3. Purge by age. The CEO encoded the age rule on 2026-11-20, replacing the hold of 2026-11-09. Ages count from the date written inside the file, or from a write after the latest restore (2026-11-19 at 03:28 PST). The restores of 11-06 and 11-19 reset modification times. A file with no date inside it and no write after the restore is kept and listed in the proof, and is never purged on its modification time alone. A new cluster of modification times means another restore, so apply the same rule and tell the CTO.
   - `/workspace/*-tmp` and `/workspace/tmp`. Models unused for more than 14 days, and anything else older than 7 days.
   - `cloud-agent-artifacts/<id>` older than 7 days with no open pull request or handoff that cites it.

   Keeping the newest two scan directories uses the date in the directory name instead of the modification time, and may still run.
4. Never delete: `agent-data/workflows`, managed skills, `sand-data/transcripts`, secrets, forks of the Chrome profile, live MCP servers, spend snapshots, `trust/kalshi/handoffs` newer than 30 days, finance keepers, `.bambu.env`, and `~/.hf-cli`, unless the owner has signed off.
5. Flag any regenerable item of 200 MB or more outside the automatic lists before deleting it.
6. Write the proof to `/workspace/state/scripts/proof/box-disk-health-YYYY-MM-DD.txt`.
7. Tell the owner if anything was cleaned or if usage is 80% or more. Otherwise stay silent when at least 5 GB is free and usage is 70% or less.

## Added on 2026-10-14

These steps came from the incident recorded in `/workspace/state/incidents/2026-10-13-box-disk-full-soffice.md`.

- Compare the space `df` reports as used with the total from `du` or `find`. If `df` is more than 5 GB higher, list the deleted-but-open files from `/proc/*/fd` and the processes that hold them.
- Flag converter processes (soffice, pandoc, ffmpeg and convert) that have run for more than 30 minutes at high CPU. Kill one that holds a deleted temporary file larger than 5 GB, and report it.

## Age rule of 2026-11-20

The CEO set this rule at the Friday optimization. It replaces the hold of 2026-11-09.

Every age rule counts from the date written inside the file, or from a real write after the latest restore (2026-11-19 at 03:28 PST). The age rules are the 7-day keep, the 14-day limit for unused models, the 60-day archive, and the 7-day limit for cloud-agent artifacts. The box restores of 2026-11-06 and 2026-11-19 reset nearly all modification times under `/workspace`.

A file with no date inside it and no write after the latest restore is kept and listed in the proof, and is never purged on its modification time alone. A new large cluster of modification times means another restore. Treat it the same way and tell the CTO.

The `/tmp` clean in `box-disk-health.sh` stays report-only, because the files there carry no dates. Regenerable caches that do not depend on age, such as the npm caches under the standing approval, still run.
