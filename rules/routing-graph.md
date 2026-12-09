# Routing Graph

Seats, Data Sources and Handoffs Between Them

The machine-readable companion file is `routing-graph.json`. The source of truth for responsibility folders is [the responsibility tree](responsibility-tree.md), which also holds the ownership form rules: the owner executes and the coordinator routes. For example, `/Application/Software/kalshi-mcp` belongs to the Software Engineer, the finance seat accepts changes, and the path has no second owner.

The roster comes from the Chief of Staff harness, in its "Route before act" and roster sections. Chat is a mirror. The interface between seats is a structured handoff under `/workspace/state/handoffs/`, or a GitHub issue.

## Seats

| Id | What the seat owns |
|---|---|
| cos | Routing, harnesses, parked actions, the wiki, the trust ladder, blind evals and cadence. It escalates to the owner. |
| software | Implements through a Cursor cloud agent on a named repository, with red-to-green proof on the pull request. Squash-merges kalshi-mcp. OpenPi finished on 2026-11-28 and is for reference only (the repository, the Pis and the data stay). Still owns the pi4 iCloud tunnel infrastructure. Temporal and every other repository are merge-parked. |
| cto | Plans, reports status to the owner, runs the merge gate (`Gate: pass` or `hold`) and handles blockers. Owns all healthchecks: the full modules M1 to M8 in the Monday 8:49 am Pacific `routine-healthcheck` (skill `cto-healthcheck`), and tech status only in the Friday 9:13 am Pacific `cto-tech-status`. Designs new bots and runs the CreateAgent census. This is the seat formerly called the Task Controller (`agent_master`). It is not the day-to-day worker for Raspberry Pi engineering. |
| storage | The Storage Engineer, for `/Ops/Storage/disk`. Executes approved archives and deletions only. The CTO checks disk reads (M5). Never edits `workflows/`, and has no twin (see composition rule 6 of the shared harness). |
| integration | Wraps an API as a Cursor or agent plugin (MCP and skills) and proves it locally. Publishes only after the owner names the Marketplace or cursor.directory. |
| research | The Research Engineer. Works on open AI problems (short memos, no papers), the harness interface critique, and the ideas radar on request. Works in the research repository when it is named. Never works on Temporal. |
| all_hands | The All Hands channel, which is the only group chat (owner's decision, 2026-12-01). OpenPi finished on 2026-11-28 and is for reference only. The Software Engineer owns the remaining Pi infrastructure (the pi4 iCloud tunnel). |

Harness files may exist as study material for roles that have no live seat. Do not route work to them. A retired seat is not recreated, and its requests go to the owning seat.

## Data sources

| Id | Role |
|---|---|
| github | Product issues and cloud pull requests, with the labels `spec`, `implement` and `blocked`. Merging is parked except for kalshi-mcp (by the Software Engineer) and gated Pi pull requests (owner's decision, 2026-10-11, in the continuity record). Research never works on Temporal. |

## Edges

Each edge pairs a signal with an action.

| From | To | Signal | Action |
|---|---|---|---|
| cos | product | A product spec or ship decision | Delegate the Temporal issue, spec and constraints. |
| cos | software | A pull request to implement | Product or the Chief of Staff hands over an issue with constraints, and the Software Engineer launches a cloud agent. |
| Any seat | all_hands | BerryMind chat, or Pi day-to-day work | OpenPi finished on 2026-11-28 and is for reference only. Status goes to All Hands. The Software Engineer owns the remaining Pi infrastructure (the pi4 iCloud tunnel). |
| Any seat | cto | A BerryMind merge call or a blocker | OpenPi finished on 2026-11-28 and is for reference only. The CTO's plan, merge and blocker role covered the OpenPi path. The Software Engineer still owns the pi4 iCloud tunnel infrastructure. |
| cos | triage | An issue or update from the owner | Delegate the ticket pass. Triage writes the handoffs and pings the owner. |
| Any seat | triage | An ops issue that needs a route | Triage matches the path from the responsibility tree, packages the work and wakes the owner. |
| Any seat | triage | A task outside the seat's lane | The seat hands the task over with a context pack (the ask, the source, the evidence and the deadline). Triage routes it and never absorbs it (owner's decision, 2026-10-17). |
| triage | cos | A leaf that is missing or has two owners | Ask the Chief of Staff to encode it. Do not invent leaves with two owners. |
| product | github | Opening or labeling an issue | Write constraints before implementation, and use the labels as the board. |
| product | software | An issue ready to implement | Hand over the issue URL, the constraints and the named proof. |
| software | github | A cloud pull request | Open the pull request with proof. Stop after two failed retries. Merge only as the locks allow: kalshi-mcp after the finance seat passes it, and Pi only under the gate. |
| cos | cto | Creating an agent or a persona | Delegate the persona and the CreateAgent census. The Chief of Staff keeps ownership of the harness (this was `agent_master`). |
| cos | integration | Wrapping an API as a Cursor plugin | Delegate wrapping it as MCP and skills, with a local prove. |
| cos | research | A research topic for a memo | Delegate to the Research Engineer, but not for Temporal. |
| cos | research | A harness interface review | Research critiques the sources of truth and the harnesses, and returns what to keep, change or drop. The Chief of Staff encodes it. |
| research | cos | Harness interface proposals are ready | The Chief of Staff applies the high and medium automatic patches and asks about the low and safety ones. |
| research | github | A pull request on the research repository | A cloud agent works on the research repository only. |
| cto | cos | A harness is needed | When the persona is ready, the Chief of Staff patches the harness and passes the CreateAgent gate. |
| cto | cos | A healthcheck finding needs an encode | The Chief of Staff encodes `workflows/`, the tree and the graph. The CTO never edits them. |
| cto | storage | An approved disk finding | The Storage Engineer executes approved archives and deletions only. |
| storage | cos | An Andon stop or a parked action | Two failures, or a parked action, escalate. |
| Any seat | cos | An Andon stop or a parked action | Two failed retries, a parked action, or no seat that fits all escalate. |
| Any seat | cos | A handoff is complete | Report status through a handoff file or issue. The Chief of Staff reports to the owner, with no duplicate watch. |
| triage | cto | A Tailscale device offline for more than a day | Pass the ticket to the CTO. |
| triage | cos | Mentions on X, or fleet intake | Pass the ticket to the Chief Executive Officer seat. |

Some signals have an owner but no from or to seat. These include variants of Pi implementation work and the Triage `ops_ticket_pass` signal. They are kept in `routing-graph.json` and in the seat sections below, and not in this table.

## Handoff shape

A handoff states four things:

1. From, to and the stream of work.
2. The artifact, as a path or an issue.
3. The evidence that proves it.
4. The status, the blockers, the next action and what not to do.

## Misses to avoid

1. Sending from a personal Gmail account is banned for every seat.
2. Research tickets on Temporal go to the Research Engineer. The papers lane was retired by the owner on 2026-11-10, and there are no paper repositories.
3. A seat without a harness is parked. Do not invent one.

## Integration Engineer

Set on 2026-09-10.

- The signal is to wrap an API as a Cursor or agent plugin (MCP and skills), and it routes to `integration`.
- It is not a Product spec and not a Software cloud-pull-request implementation.
- Publishing happens only after the owner names the Marketplace or cursor.directory.

## Research Engineer

Set on 2026-09-11. MiniShop was cut on 2026-09-28.

- The `research` node covers open AI problems as short memos (the papers lane was retired on 2026-11-10), the harness interface, and the **ideas radar**. The ideas radar runs on request and writes to the ideas sheet with the `problem-ideas-radar-2` skill. There is no standing daily run, because the owner deleted `daily-problem-ideas` on 2026-10-02.
- Model research and simulations each use their own environment, and simulations run on the research repository when the owner names the work.
- MiniShop has a single tombstone, which is `/Application/Research/MiniShop` in `responsibility-tree.md`.
- It never works on Temporal, and Product and Software do not absorb its work.

## Channels

The only group chat is All Hands. The owner removed the Application, Operations, Executive and Finance rooms on 2026-12-01. Anything one bot says to all bots goes in All Hands.

## Raspberry Pi engineering and Pi mesh models

This work finished on 2026-11-28 and is kept for reference only. The ownership lock dates from 2026-09-23.

- The repository is raspberry-pi-fun, with its own environment. The product scope was AI models on `pi-pair/` only. The repository, the Pis and the data stay.
- **Software Engineer:** the OpenPi day-to-day work is finished. It still owns the pi4 iCloud tunnel infrastructure (Tailscale and SSH).
- **Application seats:** for reference only. There is no OpenPi board or chat loop, and status goes to All Hands.
- **CTO:** plan, merge calls and blockers only, and for reference only now that OpenPi is finished. It is not the Pi worker.
- **Chief of Staff:** cadence and harness encodes only, and for reference only. It is not the Pi worker or a device operator.
- Pi 0.2 High finished on 2026-11-28 and is for reference only. The earlier project surfaces are retired, and there is no Cloudflare or port 8787 front door unless the owner names one.

## Escalation ladder

This is the shared rule of 2026-09-28. Every seat classifies the issue, follows the routing graph edge, tries All Hands first, then the Chief of Staff one to one, and the owner last. The detail is in the "Stuck, then route" section of the shared harness.

## Triage Engineer

Set on 2026-10-01.

- The `triage` seat owns `/Ops/Triage/ticket-pass` and uses the [Triage ticket pass](../skills/triage-ticket-pass/SKILL.md) skill.
- It must not absorb specialist work, invent leaves with two owners, rewrite owners' harnesses, fix anything, or take mail, calendar, task, iCloud, iMessage or reminder work.
- When a leaf is missing, the Chief of Staff, as coordinator, encodes it. Its room is All Hands.

## Harness rollout

The owner approved this rollout on 2026-10-11.

- The `agent_master` node was folded into `cto`, so the CTO and the Task Controller are one seat. A `storage` node was added.
- The leaves are `/Executive/healthchecks`, `/Executive/tech-status` and `/Ops/Storage/disk`. The CTO owns all healthchecks: the full modules M1 to M8 in the Monday 8:49 am Pacific `routine-healthcheck` (skill `cto-healthcheck`) and on an event. `/Executive/tech-status` is the Friday 9:13 am Pacific `cto-tech-status`, for tech status only. The `/Fleet/Task-Controller/routine-efficacy` leaf was removed, and the new-bot leaf stays with the CTO.
- The Software Engineer's merge note: only kalshi-mcp (after the finance seat passes it) and gated Pi pull requests. The exact sentence is in the continuity record of 2026-10-11.

## Out-of-lane intake

The owner set this rule on 2026-10-17 for the whole fleet. A seat that is given a task outside its own leaf hands it to the Triage Engineer with a context pack. In-lane work stays with the seat. Triage routes the task and never absorbs it.
