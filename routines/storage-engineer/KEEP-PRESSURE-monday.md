# Monday KEEP-PRESSURE (Disk Saver owns execute)
# Source: /workspace/state/handoffs/research-disk-keep-pressure-2026-09-28.md
# Server routine: weekly-disk-hygiene — Mon 7:59 PT (America/Los_Angeles)
# CoS weekly-box-disk-health = audit/status only; quiet if same-day proof exists.

## Checklist
1. df -h / — note use%; ≥80% warn + skip heavy pulls; ≥90% Shared stop
2. Auto-clean regenerable caches:
   - cursor-agent versions NOT linked from ~/.local/bin/cursor-agent
   - ~/.config/google-chrome-headless/scoped_dir*
   - bun install cache only
   - ~/.npm/_npx and ~/.npm/_cacache (Akash standing OK 2026-10-19)
   - ~/mcp/*.bak-* when live sibling exists
   Report-only (no delete unless Akash approves; Auto-review blocks it, 2026-10-19):
   - ~/.cursor/projects/workspace/agent-tools/ — log size and oldest/newest mtime in proof
3. TTL purge:
   Age rule (CEO encoded 2026-11-20, replaces the 2026-11-09 hold): ages count
   from the date written inside the file, or a write after the latest restore
   (2026-11-19 03:28 PST). Restores 11-06 and 11-19 reset mtimes. No in-file
   date and no post-restore write = keep and list in proof; never purge on
   mtime alone. New mtime cluster = another restore: same rule, tell CTO.
   - /workspace/*-tmp and /workspace/tmp (models unused >14d; else >7d)
   - cloud-agent-artifacts/<id> >7d with no open PR/handoff cite
   Scan-dir keep-2 uses the date in the directory name, not mtime, and may still run:
4. NEVER: agent-data/workflows, managed-skills, sand-data/transcripts, secrets,
   chrome-profile forks, live MCP, spend-snapshots, trust/kalshi/handoffs<30d,
   finance keepers, .bambu.env, ~/.hf-cli unless Akash signed
5. Flag ≥200MB regenerable outside auto lists before delete
6. Proof: write /workspace/state/scripts/proof/box-disk-health-YYYY-MM-DD.txt
7. Delivery: tell Akash if cleaned or use%≥80%; else silent if free≥5G and use%≤70%

## Added 2026-10-14 (incident: /workspace/state/incidents/2026-10-13-box-disk-full-soffice.md)
- Compare df used vs du/find apparent total. If df is more than 5 GB higher, list deleted-but-open files from /proc/*/fd and the processes holding them.
- Flag converter processes (soffice, pandoc, ffmpeg, convert) that have run over 30 min at high CPU. Kill one that holds a deleted temp file over 5 GB, then report it.

## Age rule 2026-11-20 (CEO Friday optimize; replaces Hold 2026-11-09)
Age rules (7-day keep, 14-day unused models, 60-day archive, cloud-agent-artifacts >7d) count from the date written inside the file, or from a real write after the latest restore (2026-11-19 03:28 PST). Box restores on 2026-11-06 and 2026-11-19 reset nearly all /workspace mtimes. A file with no in-file date and no write after the latest restore is kept and listed in the proof, never purged on mtime alone. A new big mtime cluster means another restore: treat it the same and tell the CTO. The /tmp clean in box-disk-health.sh stays report-only (files there carry no in-file dates). Regenerable caches that are not age-based (npm standing OK, etc.) still run.
