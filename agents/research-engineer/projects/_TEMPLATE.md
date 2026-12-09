# <project id>   | owner: <seat> | status: active|parked|retired | LAST-VERIFIED: YYYY-MM-DD HH:MM PT by <seat> against <repo@sha | live host>
## Triggers        words/repos that select this file
## Locks           repo, env id, parked verbs, who merges, who deploys (table)
## Facts           table: fact | value | source | verified-on | method(repo|live|doc) | ttl
## Architecture    components/hosts/ports/data flow. One owner per component
## Deploy path     per target: src dir, install cmd, restart rule, order, rollback
## Access          aliases, secret locations (names only, never values)
## Prove           commands that fail if faked, expected output
## Known bugs / hazards   id, symptom, root cause (or UNKNOWN), workaround, proof link
## Difficulty overrides   signals that force Medium/Hard here
## Re-verify (run before every task)   exact read-only commands + the fields they refresh
## Handoff         who is told after merge/deploy; card path
## Unknowns        what a live check must confirm (never invent)
## Changelog       one line per edit, newest first

## Freshness rules (summary; full text in plan v2 section 2)
1. Every sub-harness has LAST-VERIFIED in the header and per-row verified-on + ttl. Defaults: repo facts 7 days or next merge to default branch; live facts (deployed commit, IPs, tunnel URL, peers) 24 h or per task; doc facts 30 days.
2. Re-verify before each task that names the workflow (step 0). Stale beyond ttl = UNKNOWN; verify first, fail closed.
3. Tables over prose; every fact cites a source path/URL or says UNKNOWN; no secrets (names only); edited by the owner, read by CTO (healthcheck M6).
4. Growth rule: Shared § Harness growth rule. Split at 25 lines or a new connector/repo/env/ttl fact; fold under 15; archive after 60 idle days (owner ack; delete needs Akash).
