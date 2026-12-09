# Harness growth rule

Limits how large a harness may grow and keeps the protected lock text unchanged.

Owner: CoS (Chief Executive Officer seat). LAST-VERIFIED: 2026-10-23. Re-verify: compare against the Shared core pointer and the lock check before editing.
Moved out of `shared-agent-harness` on 2026-10-23 because the Shared core was 117 lines (over its own 100-line cap). Item 4 (locks) stays byte-identical in the core.

1. Shape. A harness is a short core (<=100 lines: Own/Do not, Workflow index, Shared park/locks, routing line, handoff/proof pointers) plus one sub-harness file per workflow, connector, repo, account or routine under /workspace/state/<bot>/projects/. Every sub-harness has owner, LAST-VERIFIED date and a Re-verify step. The core lists each sub-harness in a Workflows table (id | trigger words | open this file only | owner). A bot with one workflow still has the table and one sub-harness.
2. Split trigger (owner splits the same week). Move a section into its own sub-harness when ANY holds: (a) it gets its own connector/MCP, repo, account, env id or routine; (b) it exceeds 25 lines or the core exceeds 100; (c) two seats or two workflows use different parts of it; (d) it carries facts with a ttl (ids, hosts, caps tied to dates). Add the Workflows row and a state INDEX line in the same edit.
3. Merge/retire trigger. Fold a sub-harness back into the core when it falls under 15 lines. Propose ARCHIVE when its workflow has no routine run, proof file or handoff for 60 days; retire a stub skill that only points elsewhere. Archive needs the owner's ack, delete needs Akash. Never auto-delete.
4. Locks are frozen by moves. Money, send, spend, publish, merge, deploy and delete locks move byte-identical and stay summarized in the core's park list. Any change to lock wording, any cap or SAFE_MODE change = Hard, needs Akash, and is never done by the growth rule.
5. One owner, no duplicates. Each rule lives once; other files point. A fact that is stated in two files is cut from the weaker one.
6. Freshness. Run Re-verify before a task that names the workflow; stale beyond ttl = UNKNOWN, verify first.
7. Ownership. The bot patches its own sub-harnesses and state INDEX; CoS (the Chief Executive Officer seat, `chief-of-staff-harness`) encodes the core in workflows/ and the tree/routing leaf; CTO weekly healthcheck module M6 checks size, stamps, unused workflows, duplicate rules and Workflows-table drift, and sends findings to the owner only.
