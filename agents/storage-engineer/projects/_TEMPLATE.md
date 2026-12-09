# Project document template

Template for a seat's project document, listing the sections each one should contain.

## Triggers

Words or repositories that select this file.

## Locks

Repository, environment id, parked actions, who merges and who deploys.

## Facts

Table of facts, with value, source, verified-on date, method and time to live.

## Architecture

Components, hosts, ports and data flow, with one owner per component.

## Deploy path

For each target: source directory, install command, restart rule, order and rollback.

## Access

Aliases and secret locations, by name only and never by value.

## Prove

Commands that fail if the work is faked, with the expected output.

## Known bugs / hazards

Id, symptom, root cause, workaround and proof link.

## Difficulty overrides

Signals that force a Medium or Hard rating.

## Re-verify (run before every task)

Exact read-only commands and the fields they refresh.

## Handoff

Who is told after a merge or deploy, and where the card is kept.

## Unknowns

What a live check must confirm. Never invent these.

## Changelog

One line per edit, newest first.


## Freshness rules (summary; full text in plan v2 section 2)
1. Every sub-harness has LAST-VERIFIED in the header and per-row verified-on + ttl. Defaults: repo facts 7 days or next merge to default branch; live facts (deployed commit, IPs, tunnel URL, peers) 24 h or per task; doc facts 30 days.
2. Re-verify before each task that names the workflow (step 0). Stale beyond ttl = UNKNOWN; verify first, fail closed.
3. Tables over prose; every fact cites a source path/URL or says UNKNOWN; no secrets (names only); edited by the owner, read by CTO (healthcheck M6).
4. Growth rule: Shared § Harness growth rule. Split at 25 lines or a new connector/repo/env/ttl fact; fold under 15; archive after 60 idle days (owner ack; delete needs Akash).
