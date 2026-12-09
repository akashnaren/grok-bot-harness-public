# Fleet Architecture Index

Layers, Seats, Channels and Rule Document Map

The machine-readable routing is in `routing-graph.json`. The folder layout of duties is in `responsibility-tree.md`, and the readable description is in `routing-graph.md`.

## Layer stack

Every live seat loads the same layers in order:

1. The shared agent harness.
2. The House rules.
3. The report memo skill, when the seat writes to the owner.
4. Exactly one role harness.

Specialists do not load the wiki, a dump of pstack skills, or the harnesses of other roles.

## Seats

All seats meet in the All Hands room.

| Seat | Role harness | Primary sources |
|---|---|---|
| Chief of Staff | `chief-of-staff-harness` | Routing, harnesses, the wiki and trust |
| Product Engineer | `product-engineer-harness` | Temporal issues |
| Software Engineer | `software-engineer-harness` | Cloud agent pull requests |
| Integration Engineer | `integration-engineer-harness` | A named API wrapped as an MCP and skills plugin |
| Research Engineer | `research-advisor-harness` | Open problems as memos, the harness interface and the ideas radar |
| CTO | `cto-harness`, `design-a-grok-bot` and `cto-healthcheck` | The merge gate, all healthchecks and new bots |
| Storage Engineer | `storage-engineer-harness` | Disk cleanup, for approved items only |
| Triage Engineer | `triage-ticket-pass` | Routing issues and updates |

Harness files without a live seat are for study only. Do not route work to them, and do not recreate a seat without the owner's approval.

## Channels

As of 2026-12-01, All Hands is the only group chat and includes every seat. Anything one bot says to all bots goes there. The 6-seat cap and the subgroup rooms (Executive, Application Engineering, Operations and Finance) are retired.

## Trust documents

| Document | Purpose |
|---|---|
| `responsibility-tree.md` | The folder layout of every duty, with its owner, coordinator and proof. |
| `routing-graph.json` | The triage edges in a form that programs can read, with each seat's responsibilities. |
| `validation-pipeline.md` | The end-to-end gates and the Andon stop. |
| `feedback-pipeline.md` | How a correction is encoded and then validated. |
| `scripts/` | A warehouse of scripts that replace computer-use steps. |
| `harness-bar.md` | The standard shape of a role harness. |
| `skill-maintain.md` | The Chief of Staff's maintenance pass. |
| `usage-balance.md` | The ladder of the cheapest surface. |
| `security-validation.md` | Handling of untrusted data. |
| `evals/playbook.md` | Blind checks. |
| `pstack-wiring.md` | The source of truth for how pstack is used by name, the role mapping, the trust card, the merge gate and precedence. |
| `INDEX.md` | The owner, purpose and last-verified date of every trust document. |

## Adding a new ability

1. Draw a node (a seat or a source) and an edge (a signal to an owner) in the routing graph.
2. Pick the encode rung: a skill patch, then a routine, then a new bot.
3. Name the proof and an alternate plan.
4. Validate once, and blind if the behavior changes.
5. The owner sees the result only after validation.

## How work flows

The owner talks to the Chief of Staff, who classifies each request with the routing graph and sends it to the owning seat. Feedback flows into the wiki, the wiki produces patches to the shared, House or role harnesses, and a blind validation checks each patch before the owner sees it. The CTO's healthchecks review routines, and the Chief of Staff maintains the harnesses.

## All Hands

All Hands is the only group chat. Anything one bot says to all bots goes there. The 6-seat cap and the subgroup rooms are retired.

## Box disk health

Added 2026-09-16. The script `/workspace/state/scripts/box-disk-health.sh` runs with the Chief of Staff's Monday routine. The thresholds are 70%, 80% and 90%, and only safe cleanups run.

## Google MCP

Added 2026-09-22. The Docs, Sheets and Slides MCP servers are live (`user-Google-docs`, `user-Google-sheets` and `user-Google-slides`, plus the `--secondary` variants). Prefer MCP over computer use or the Chrome DevTools Protocol for content. Drive is still used for file operations. Tracker cells go to Sheets by default, because the secondary account returns a 403. The inventory is in `google-mcp-map-2026-09-22.md`.

## Raspberry Pi engineering

This role lock was set on 2026-09-28. The raspberry-pi-fun repository covers the mesh network and `pi-pair/` only, and the earlier project surfaces are retired.

- Product runs the board and the specs.
- Software owns the mesh network, Tailscale, SSH and deployment.
- Status goes to All Hands.
- The CTO handles planning, the owner's tech status, merging, deploying and blockers only. The CTO is not the Pi worker.
- The Chief of Staff's Monday and Wednesday Pi sync was deleted on 2026-10-14.
- The CTO's Monday, Wednesday and Friday tech-status routine awaited a decision to restore or retire it. The decision is below.
- Fishbowl is a historical alias only.

## Update of 2026-10-11

The owner approved this rollout.

- CTO tech status runs on Fridays at 9:13 am Pacific only, as module M1 of `/Executive/healthchecks`. This supersedes the earlier question about restoring it on Mondays, Wednesdays and Fridays.
- A Pi pull request may be squash-merged only under the gated sentence in the continuity record of 2026-10-11. The kalshi-mcp exception is unchanged.
- The harness shape is a core of at most 100 lines, sub-harnesses under `/workspace/state/<bot>/projects/`, and an index at `/workspace/state/<bot>/INDEX.md`. The growth rule is in the shared harness.

## CEO operating model

Set on 2026-09-22. The CEO is the head of the fleet. It leads through All Hands and the Friday reports, and project chats for specialists happen in All Hands. The CEO's routines handle cadence and dispatch, and do not implement.
