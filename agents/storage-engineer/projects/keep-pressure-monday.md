# keep-pressure-monday   | owner: Storage Engineer | status: active (routine file; server routine weekly-disk-hygiene Mon 7:59 PT) | LAST-VERIFIED: 2026-10-11 ~11:55 PT by executor against agents/<ID>/automations/KEEP-PRESSURE-monday.md (copied verbatim below)
Copied verbatim from the routine file (the routine file itself is NOT edited). NEVER list = checklist item 4.

## Age rule 2026-11-20 (replaces HOLD 2026-11-09)
Age rules (7-day keep, 14-day unused models, 60-day archive, cloud-agent-artifacts >7d) count from the date written inside the file, or from a real write after the latest restore (2026-11-19 03:28 PST). Box restores on 2026-11-06 and 2026-11-19 reset nearly all /workspace mtimes. A file with no in-file date and no write after the latest restore is kept and listed in the proof, never purged on mtime alone. A new big mtime cluster means another restore: treat it the same and tell the CTO. Execute SoT: routine checklist agents/<ID>/automations/KEEP-PRESSURE-monday.md. `/workspace/state/scripts/box-disk-health.sh` /tmp clean stays report-only. Scorecard: /workspace/state/handoffs/harness-skill-optimize-2026-11-20.md.

## Triggers
Monday disk hygiene, KEEP-PRESSURE, df, cache purge, TTL purge, box-disk-health.

## Routine file (verbatim)
# Monday KEEP-PRESSURE (Disk Saver owns execute)
# Source: /workspace/state/handoffs/research-disk-keep-pressure-2026-09-28.md
# Server routine: weekly-disk-hygiene — Mon 7:59 PT (America/Los_Angeles)
# CoS weekly-box-disk-health = audit/status only; quiet if same-day proof exists.

## Checklist
1. df -h / — note use%; ≥80% warn + skip heavy pulls; ≥90% Shared stop
2. Auto-clean regenerable caches:
   - cursor-agent versions NOT linked from ~/.local/bin/cursor-agent
   - ~/.cursor/projects/workspace/agent-tools/ contents
   - ~/.config/google-chrome-headless/scoped_dir*
   - bun install cache only
   - ~/mcp/*.bak-* when live sibling exists
3. TTL purge:
   - /workspace/*-tmp and /workspace/tmp (models unused >14d; else >7d)
   - cloud-agent-artifacts/<id> mtime >7d with no open PR/handoff cite
4. NEVER: agent-data/workflows, managed-skills, sand-data/transcripts, secrets,
   chrome-profile forks, live MCP, spend-snapshots, trust/kalshi/handoffs<30d,
   finance keepers, .bambu.env, ~/.hf-cli unless Akash signed
5. Flag ≥200MB regenerable outside auto lists before delete
6. Proof: write /workspace/state/scripts/proof/box-disk-health-YYYY-MM-DD.txt
7. Delivery: tell Akash if cleaned or use%≥80%; else silent if free≥5G and use%≤70%

## Changes pending Akash OK (NOT applied)
FOLD the read half of `weekly-disk-hygiene` into CTO healthcheck M5; Storage keeps executing approved items (Storage + CEO ack).

## Shared keep-pressure rules 2, 3, 5, 7 (moved verbatim from Shared § Computer + disk; Shared keeps rules 1, 4, 6)
2. **7d TTL:** `*-tmp/`, uncited `cloud-agent-artifacts/`, OCR/build trees — Monday may delete.
5. **One-copy caches** — no dupe under `/home/box/.cache` and `/workspace`; Monday drops the duplicate.
7. **End-of-task:** clear agent-tools dumps, headless `scoped_dir*`, bun install cache, and MCP `.bak` you created; Monday hygiene sweeps leftovers.

## Re-verify
`df -h /` (read-only); newest `/workspace/state/scripts/proof/box-disk-health-*.txt`; script `/workspace/state/scripts/box-disk-health.sh`.

## Unknowns
Server routine prompt text is not on disk: UNKNOWN beyond this file.

## Changelog
- 2026-10-11 created.
- 2026-11-09 HOLD: paused all mtime-based age cleanup until CEO encodes dates-inside-file-win-over-mtime at Friday optimize.
- 2026-11-21 Hold replaced by CEO-encoded age rule (in-file date or write after latest restore 2026-11-19 03:28 PST; else keep and list).
- 2026-12-01: added event-driven watchdog between Monday passes.
