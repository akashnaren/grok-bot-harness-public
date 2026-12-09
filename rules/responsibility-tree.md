# Responsibility Tree

Every Area of Work as a Folder Path With One Owning Seat

Every live duty lives in one folder path. The owner executes the work, the coordinator routes and escalates, and the proof shows it was done. The machine-readable mirror is the `owns` and `responsibilities` fields in `routing-graph.json`. To triage by hand, read this document and then the seat's role harness.

## Form rules

- Use tables only.
- Give each leaf exactly one owner, and never list a leaf under two owners. Cross-links use a handoff and not shared ownership.

Related documents: [routing graph](routing-graph.md), [architecture index](architecture-index.md), [feedback pipeline](feedback-pipeline.md) and the [harness standard](harness-ai-readable-standard-2026-09-28.md).

## Executive

| Path | Owner | Coordinator | Cadence or trigger | Tools | Proof | Must not |
|---|---|---|---|---|---|---|
| `/Executive/routing` | Chief of Staff | The owner | On request or when stuck | Routing graph | A handoff card | Absorb specialist work |
| `/Executive/harnesses` | Chief of Staff | None | The Friday optimization and on each encode | `workflows/` | A scorecard in `handoffs/` | Edit managed skills |
| `/Executive/train` | Chief of Staff | None | The Friday training night | Feedback pipeline | `training-runs/` | Change safety, parked actions or money automatically |
| `/Executive/cadence` | Chief of Staff | None | Standing routines. The Chief of Staff owns the catalog and approves additions and removals. The CTO checks it in module M2. | `update_state` routine | Proof of the last run | Invent metrics |
| `/Executive/tech-status` | CTO | Chief of Staff | Tech status only: the Friday 9:13 am Pacific `cto-tech-status` run, or on request. The full healthcheck is on Monday at 8:49 am Pacific. | All Hands | A status note | Act as the Pi day-to-day worker |
| `/Executive/merge-blockers` | CTO | None | On a blocker, and at each pull request gate | GitHub | A merge decision and the trust card line `Gate: pass` or `hold` | Absorb the Software Engineer's lane |
| `/Executive/healthchecks` | CTO, for all healthchecks (modules M1 to M8) | Chief of Staff, who is consulted and encodes only | The Monday 8:49 am Pacific `routine-healthcheck` (skill `cto-healthcheck`, the official full run of M1 to M8) and on an event. The Friday 9:13 am Pacific `cto-tech-status` covers tech status only. | GitHub, read access to `/workspace/state`, and read access to the agent-data automations | `handoffs/cto-healthcheck-YYYY-MM-DD.md` | Edit other seats' routines or files, delete anything, or send messages beyond findings cards |

## Operations: Triage

The source of truth is the [Triage ticket pass](../skills/triage-ticket-pass/SKILL.md) skill.

| Path | Owner | Coordinator | Cadence or trigger | Tools | Proof | Must not |
|---|---|---|---|---|---|---|
| `/Ops/Triage/ticket-pass` | Triage Engineer | Chief of Staff | An issue or update from the owner, and an out-of-lane handoff from any seat (owner's decision of 2026-10-17, and the shared "Stuck, then route" rule). Events: a GitHub issue assigned and a failed CI run on named repositories. A connector sweep on weekdays at about 10 am Pacific. A Monday sweep of stale handoffs and unassigned issues (not transcripts). | The responsibility tree, the routing graph and `SendToAgent` | A handoff under `/workspace/state/handoffs/` and a ping to the owner | Absorb specialist work, invent leaves with two owners, fix anything, or take mail, calendar, task, iCloud, iMessage or reminder work |

## Application: Product

| Path | Owner | Coordinator | Cadence or trigger | Tools | Proof | Must not |
|---|---|---|---|---|---|---|
| `/Application/Product/spec` | Product Engineer | CTO | An issue | GitHub | An issue with constraints | Do research on Temporal |
| `/Application/Product/ship` | Product Engineer | None | A ship call | GitHub | A ship or no-ship decision | Let the scope creep silently |
| `/Application/Product/Pi-0.2-High` | Finished on 2026-11-28, kept for reference only. The repository, the Pis and the data stay. | Software Engineer, for the pi4 iCloud tunnel | None | GitHub `raspberry-pi-fun` | None | None |

## Application: Software

| Path | Owner | Coordinator | Cadence or trigger | Tools | Proof | Must not |
|---|---|---|---|---|---|---|
| `/Application/Software/cloud-PR` | Software Engineer | Product Engineer | When a task is ready to implement | Cloud agent and GitHub | A pull request that goes from red to green | Merge |
| `/Application/Software/Pi-mesh` | Software Engineer | CTO, for blockers and the gate | Uptime maintenance only, as decided by the owner on 2026-12-01: the `berrymind-uptime.sh` loop every 5 minutes without an LLM, a webhook alert, an on-Pi watchdog and a Raspberry Pi Connect fallback | Tailscale, SSH and Pi Connect | Deploy status. A Pi pull request is squash-merged only under the owner's gate sentence of 2026-10-11. | Use the Chief of Staff as the worker |
| `/Application/Software/kalshi-mcp` | Software Engineer | The finance seat accepts, and the Integration Engineer packages | When the finance seat passes it or CI is green | Cloud agent with its environment, and `user-kalshi-readonly` | A squash-merge to main and a soft prove on the host | Place orders, set SAFE_MODE=1 on the trading host, or publish to the Marketplace |

## Application: Integration

| Path | Owner | Coordinator | Cadence or trigger | Tools | Proof | Must not |
|---|---|---|---|---|---|---|
| `/Application/Integration/API-plugin` | Integration Engineer | Chief of Staff | A named API | An MCP scaffold | A local prove | Publish without the owner |

## Application: Research

| Path | Owner | Coordinator | Cadence or trigger | Tools | Proof | Must not |
|---|---|---|---|---|---|---|
| `/Application/Research/papers` | Retired on 2026-11-10, when the owner said to retire the papers lane entirely | None | None | None | None | None |
| `/Application/Research/harness-iface` | Research Engineer | Chief of Staff, who encodes | The Friday optimization and on request | Web and literature, plus the shared sources of truth | The handoff `research-harness-iface-*.md` | Rewrite `workflows/` itself |
| `/Application/Research/ideas-radar` | Research Engineer | Chief of Staff | On request. There is no standing daily run, because the owner deleted `daily-problem-ideas` on 2026-10-02. | The `problem-ideas-radar-2` skill and the ideas sheet | Sheet rows, and chat titles with the reason for each idea | Revive the Advisor role, mine the owner's stack, clone well-known startups, or recreate the daily routine |
| `/Application/Research/MiniShop` | None | None | Deprecated on 2026-09-28 | The historical file `minishop-progress.DEPRECATED.md` | None | Revive it without the owner, or run a MiniShop cadence |

## Fleet: new bots

The CTO holds this seat under its current name. The earlier Task Controller name is the same seat.

| Path | Owner | Coordinator | Cadence or trigger | Tools | Proof | Must not |
|---|---|---|---|---|---|---|
| `/Fleet/Task-Controller/new-bot` | CTO | Chief of Staff, for the harness | The owner's yes | CreateAgent | A profile and a harness | Invent a seat |

## Operations: Storage

| Path | Owner | Coordinator | Cadence or trigger | Tools | Proof | Must not |
|---|---|---|---|---|---|---|
| `/Ops/Storage/disk` | Storage Engineer, who executes approved archives and deletions | CTO, who checks in healthcheck module M5 | The Monday keep-pressure run, for approved items only | `box-disk-health.sh` and `df` | `box-disk-health-*` | Delete without approval from the owner, or edit `workflows/` |

## Rooms

| Room | Holds |
|---|---|
| All Hands | All path families. It is the only group chat, as decided by the owner on 2026-12-01. |

## Naming

As of 2026-10-11, each seat has one name. The CTO seat was formerly called the Task Controller, and its `agent_master` node was folded into `cto`. The Chief of Staff is the Chief Executive Officer seat (`chief-of-staff-harness`), and it is the one seat that encodes the harnesses, the tree and the graph.

When stuck, route to All Hands first, and then to the Chief of Staff and the owner, as the shared harness describes.

## Adding a responsibility

1. Pick one path under an existing folder, or propose a new folder to the Chief of Staff.
2. Fill in the owner, coordinator, cadence, tools, proof and must-not columns.
3. Patch the `owns` and `responsibilities` fields of `routing-graph.json` and this file on the same day.
4. Add a row to the connector-specific section of the role harness if the duty is bound to a plugin.
5. Validate once. The Friday training night closes the loop if friction led to the change.

## Miss classes

| Miss | Fix |
|---|---|
| Two owners on one leaf | Split the path, or name a handoff. |
| The Kalshi MCP repository drifts | The path is `/Application/Software/kalshi-mcp`. The Software Engineer merges and refreshes the host, the finance seat handles trades, and the Integration Engineer packages. |
| A Pi chat goes to the CTO as if it were the worker | The path is `/Application/Software/Pi-mesh`. It belongs to the Software Engineer, and the CTO handles blockers only. |
| Research on Temporal | `/Application/Research/*` never goes onto the Product board. |
| Triage absorbs specialist work or invents a leaf | The path is `/Ops/Triage/ticket-pass`. Package a handoff and ping the owner only. If a leaf is missing, the Chief of Staff encodes it. |
| A healthcheck run by a seat other than the CTO, or routine efficacy placed under the Task Controller | The path `/Executive/healthchecks` belongs to the CTO only (modules M1 to M8). The Chief of Staff encodes, and findings go to the owning seat as one card. |
| A Pi pull request merged without the gate | The path is `/Application/Software/Pi-mesh`. Squash-merge only with green CI, a trust card with `Gate: pass` from the CTO, and deploy proof (owner's decision of 2026-10-11). Every other repository stays merge-parked except kalshi-mcp. |
| The Storage leaf missing, or Storage deciding | The path is `/Ops/Storage/disk`. The Storage Engineer executes approved items, the CTO checks in module M5, and deleting needs the owner's approval. |
