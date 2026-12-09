# M8 rules consistency   | owner: CTO | status: active (added 2026-10-17 per Akash) | LAST-VERIFIED: 2026-12-07 baseline = /workspace/state/cto/rules-prune-review-2026-10-17.md

## Triggers
healthcheck module M8; Monday 08:49 PT routine-healthcheck (full M1–M8 run; Friday is tech status only, Akash 2026-10-19), or on event (any Shared/House/harness edit).

## Rule sets in scope
Shared harness, House rules, every `/home/box/agent-data/workflows/*-harness`, `responsibility-tree.md`, `routing-graph.json`/`.md`, `usage-balance.md`, `pstack-wiring.md`, and Akash's standing decisions in shared memory (RecallMemory).

## Checks
1. Contradictions: any rule that conflicts with a newer Akash decision in shared memory. Name both lines and both dates; the newer decision wins.
2. Duplicates: the same rule stated in 2+ places, or copies that disagree (load order, owner per leaf, twin bots, model routing).
4. Dead rules: rules never exercised in 30+ days (check transcripts via ReadTranscript); flag them, never remove them.
5. Lock integrity: hash every LOCK rule (money, send, account, merge/delete, Andon, STOP ALL) and compare with `python3 /workspace/state/backups/locks-tools-2026-10-19/locks2.py` (reads LIVE files) against `M8-lock-hashes.json` (baseline 2026-10-19: 33 rules / 47 lines, incl. OpenPi O1; line pointers rebased 2026-10-26, text unchanged). Any drift is an Andon to the CEO and Akash. Staged copy: `python3 /workspace/state/backups/locks-tools-2026-10-19/locks2.py check-staged M8-lock-hashes.json <out.txt> <map.json>` (map live path → staged path; unmapped stay live).
6. Known contradictions from 2026-10-17 must stay fixed: out-of-lane work goes to Triage; new files go on the `--bot-account` connectors; no AgentMail; no 'inbound watch'; only one MiniShop entry.
7. Plugin references: every plugin skill named in a harness, `pstack-wiring.md`, `merge-gate.md` or `cloud-launch.md` resolves in the Skill loader / agent skill catalog (the skills list the seat sees at runtime). Plugin skills are not visible to Shell, so never use `find` for this; a name missing from the catalog is listed UNRESOLVED. Gate lines in cto-harness and merge-gate.md are byte-identical. No harness copies plugin content or pins a version. `interrogate` is the only gate. No stray `/workspace/AGENTS.md` or `.cursor/hooks/state/` on the box.
8. Build/deploy signal: no harness, skill, routine prompt or facts file treats email as a build or deploy signal; build/deploy claims cite a run URL or SHA (Akash 2026-10-21).

## Output
Findings in the healthcheck note under M8. Edits go to CoS (the CEO seat), which encodes them. Removals or merges go to Akash for approval first. The CTO never edits another seat's harness and never touches lock text.
