# Harness Growth Rule

Harness Size Limits and Protected Lock Text

The Chief of Staff (the Chief Executive Officer seat) owns it. It was last verified on 2026-10-23. Before editing, compare it against the pointer in the shared core and run the lock check. It was moved out of the shared agent harness on 2026-10-23, because the shared core had grown to 117 lines, over its own cap of 100. Item 4 stays byte-identical in the core.

## Rules

| No. | Rule | Description |
|---|---|---|
| 1 | Shape | A harness is a short core plus one sub-harness file for each workflow, connector, repository, account or routine, kept under `/workspace/state/<bot>/projects/`. The core has at most 100 lines: what the seat owns and does not do, a workflow index, the shared parked actions and locks, a routing line, and pointers to handoff and proof. Every sub-harness has an owner, a last-verified date and a re-verify step. The core lists each sub-harness in a workflows table with its id, trigger words, the file to open, and its owner. A bot with a single workflow still has the table and one sub-harness. |
| 2 | Split trigger | The owner splits within the same week. Move a section into its own sub-harness when any of these holds: it gets its own connector or MCP server, repository, account, environment id or routine; it exceeds 25 lines, or the core exceeds 100; two seats or two workflows use different parts of it; or it carries facts with a time to live, such as ids, hosts and caps tied to dates. Add the row to the workflows table and a line to the state index in the same edit. |
| 3 | Merge or retire trigger | Fold a sub-harness back into the core when it falls under 15 lines. Propose archiving it when its workflow has had no routine run, proof file or handoff for 60 days, and retire a stub skill that only points elsewhere. Archiving needs the owner's acknowledgement, and deleting needs the owner's approval. Never delete automatically. |
| 4 | Locks are frozen by moves | The locks for money, sending, spending, publishing, merging, deploying and deleting move byte-identical, and stay summarized in the core's list of parked actions. Any change to lock wording, to a cap, or to SAFE_MODE is Hard and needs the owner. The growth rule never makes such a change. |
| 5 | One owner, no duplicates | Each rule lives in one place and other files point to it. A fact stated in two files is cut from the weaker one. |
| 6 | Freshness | Run the re-verify step before a task that names the workflow. A fact past its time to live is unknown, so verify it first. |
| 7 | Ownership | A bot patches its own sub-harnesses and state index. The Chief of Staff (the `chief-of-staff-harness`) encodes the core in `workflows/` and the leaf in the responsibility tree and routing graph. The CTO's weekly healthcheck module M6 checks size, stamps, unused workflows, duplicate rules and drift in the workflows table, and sends findings to the owner only. |
