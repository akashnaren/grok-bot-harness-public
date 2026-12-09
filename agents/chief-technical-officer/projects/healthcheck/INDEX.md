# Healthcheck Modules

Eight Weekly Healthcheck Modules

## Schedule

- **Full run:** the `routine-healthcheck` routine, on Mondays at 8:49 am Pacific. The owner made this the official schedule on 2026-10-19.
- **Friday run:** the `cto-tech-status` routine at 9:13 am Pacific. It covers module M1 (tech status) only, through the `cto-healthcheck` skill.

## Modules

| Module | Document | Absorbs |
|---|---|---|
| M1 Tech status | `projects/tech-status.md` | `cto-tech-status` |
| M2 Routines | `projects/healthcheck/M2-routines.md` | `routine-healthcheck` and the routine-efficacy leaf of the responsibility tree |
| M3 Friction | `projects/healthcheck/M3-friction.md` | `transcript-healthcheck` |
| M4 Hygiene | `projects/healthcheck/M4-hygiene.md` | New |
| M5 Disk | `projects/healthcheck/M5-disk.md` | The read and report half of the Storage Engineer's work, and the CEO's disk audit |
| M6 Freshness | `projects/healthcheck/M6-freshness.md` | New |
| M7 Cost | `projects/healthcheck/M7-cost.md` | New |
| M8 Rules | `projects/healthcheck/M8-rules.md` | New (added on 2026-10-17 at the owner's request) |

## Output

Every run writes to `/workspace/state/handoffs/cto-healthcheck-YYYY-MM-DD.md`.

Module M8 checks the rules for contradictions, duplicates, stale references and lock hashes. Its findings go to the CEO seat, which encodes the fixes. The owner approves any removal.
