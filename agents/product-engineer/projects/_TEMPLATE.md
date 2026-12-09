# Project Document Template

Required Sections and Freshness Rules for Project Documents

## Sections

| Section | What it contains |
|---|---|
| Triggers | The words or repositories that select this file. |
| Locks | The repository, environment id, parked actions, who merges and who deploys. |
| Facts | A table of facts, each with its value, source, verified-on date, method and time to live. |
| Architecture | Components, hosts, ports and data flow, with one owner per component. |
| Deploy path | For each target: the source directory, install command, restart rule, order and rollback. |
| Access | Aliases and the location of each secret, by name only and never by value. |
| Prove | Commands that fail if the work was faked, with the expected output. |
| Known bugs and hazards | An id, the symptom, the root cause, a workaround and a link to the proof. |
| Difficulty overrides | Signals that force a Medium or Hard rating. |
| Re-verify | The exact read-only commands to run before every task, and the fields they refresh. |
| Handoff | Who is told after a merge or deploy, and where the card is kept. |
| Unknowns | What a live check must confirm. These are never guessed. |
| Changelog | One line per edit, newest first. |

## Freshness rules

1. Every sub-harness carries a last-verified date in its header, and every fact row carries a verified-on date and a time to live. By default, repository facts expire after 7 days or at the next merge to the default branch. Live facts (the deployed commit, addresses, tunnel URL and peers) expire after 24 hours or at the next task. Document facts expire after 30 days.
2. Before each task that names the workflow, re-verify the facts (step 0). A fact past its time to live counts as unknown: verify it first, and stop if it cannot be verified.
3. Prefer tables to prose. Every fact cites a source path or URL, or is marked unknown. Secrets appear by name only. The owning seat edits the file, and the Chief Technical Officer reads it in the freshness check (healthcheck module M6).
4. The growth rule is in the shared harness. Split a file at 25 lines or when a new connector, repository, environment or time-to-live fact appears. Fold it back in below 15 lines. Archive it after 60 idle days with the owner's acknowledgement. Deleting it needs the owner's approval.
