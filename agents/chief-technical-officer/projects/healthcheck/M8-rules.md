# M8: Rules Consistency

Contradictions, Duplicates, Stale References and Lock Hashes in the Rules

## Triggers

Healthcheck module M8. It runs in the full Monday 8:49 am Pacific routine healthcheck (modules M1 to M8; the Friday run covers tech status only, as decided by the owner on 2026-10-19). It also runs on an event, such as any edit to the shared harness, the house rules or a role harness.

## Rule sets in scope

- The shared harness and the house rules.
- Every role harness under `/home/box/agent-data/workflows/`.
- The responsibility tree, and the routing graph in both its JSON and Markdown forms.
- The usage-balance and pstack-wiring documents.
- The owner's standing decisions in shared memory, read through `RecallMemory`.

## Checks

| No. | Check | What to do |
|---|---|---|
| 1 | Contradictions | Find any rule that conflicts with a newer decision of the owner in shared memory. Name both lines and both dates. The newer decision wins. |
| 2 | Duplicates | Find a rule stated in two or more places, or copies that disagree (load order, the owner of a leaf, twin bots, model routing). |
| 4 | Dead rules | Find rules that were never exercised in the last 30 days, using `ReadTranscript`. Flag them but never remove them. |
| 5 | Lock integrity | See below. |
| 6 | Known contradictions | Confirm that the contradictions found on 2026-10-17 stay fixed: out-of-lane work goes to Triage, new files go on the `--bot-account` connectors, there is no AgentMail, there is no inbound watch, and there is only one MiniShop entry. |
| 7 | Plugin references | See below. |
| 8 | Build and deploy signals | Confirm that no harness, skill, routine prompt or facts file treats email as a build or deploy signal. A claim about a build or deploy must cite a run URL or a commit hash (owner's decision, 2026-10-21). |

The numbering skips check 3, as it did in the original.

### Lock integrity

Hash every lock rule: money, sending, accounts, merging and deleting, Andon and the stop-all rule. Compare the hashes with the baseline in `M8-lock-hashes.json`, using `python3 /workspace/state/backups/locks-tools-2026-10-19/locks2.py`, which reads the live files.

- The baseline was taken on 2026-10-19 and covers 33 rules on 47 lines, including OpenPi rule O1. The line pointers were rebased on 2026-10-26 and the text did not change.
- Any drift is an Andon, raised to the CEO and the owner.
- To check staged copies, run `python3 /workspace/state/backups/locks-tools-2026-10-19/locks2.py check-staged M8-lock-hashes.json <out.txt> <map.json>`. The map links each live path to its staged path, and unmapped paths stay live.

### Plugin references

- Every plugin skill named in a harness, in `pstack-wiring.md`, in `merge-gate.md` or in `cloud-launch.md` must resolve in the skill catalog that the seat sees at runtime. Plugin skills are not visible to the shell, so never use `find` for this check. List any missing name as unresolved.
- The gate lines in the CTO harness and in `merge-gate.md` must be byte-identical.
- No harness copies plugin content or pins a plugin version.
- The `interrogate` skill is the only gate.
- There must be no stray `/workspace/AGENTS.md` and no `.cursor/hooks/state/` on the box.

## Output

Report findings in the healthcheck note under M8. Send edits to the CEO seat, which encodes them. Removals and merges need the owner's approval first. The CTO never edits another seat's harness and never touches lock text.
