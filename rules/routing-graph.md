# Routing graph

The seats and data sources in the fleet, and what happens when one seat hands work to another.

**Responsibility folders SoT:** [`responsibility-tree.md`](responsibility-tree.md) — ownership form rules live there (Owner executes, Coordinator routes). Example: `/Application/Software/kalshi-mcp` → Software (CFO accepts; not dual-own).

Who owns what, and what a handoff looks like. Companion machine-readable file: `routing-graph.json`.

Roster source: `chief-of-staff-harness` Route before act + Roster. Mail/Drive/Calendar locks: House + wiki patterns (`route-before-act`, `gmail-never-agent-send`, `gmail-calendar-secretary`, Grok Bot inbox draft-first (old wiki pattern name retired with AgentMail 2026-10-13), `drive-final-only`).

Chat is a mirror. Structured handoff (`/workspace/state/handoffs/`) or GitHub issue is the API between seats.

---

## Nodes

### Seats (`kind: seat`)

| id | Owns |
|---|---|
| cos | Routing, harnesses, parked verbs, wiki, trust ladder, blinded evals, cadence; escalate to Akash |
| software | Implement via Cursor cloud agent on named repo; red→green proof on PR; squash-merges kalshi-mcp (after CFO PASS); OpenPi FINISHED 2026-11-28 (reference only; repo, Pis, data stay); pi4 iCloud tunnel infra still Software; Temporal + every other repo merge-parked |
| cto | Plan, status to Akash, merge gate (`Gate: pass/hold`) + blockers; ALL healthchecks (full M1-M8 Mon 08:49 PT `routine-healthcheck`, skill `cto-healthcheck`; Fri 09:13 PT `cto-tech-status` = tech status only); new-bot design / CreateAgent census (ex Task Controller / `agent_master`, one seat); not Raspberry Pi Engineering day-to-day worker |
| storage | Storage Engineer — `/Ops/Storage/disk`: executes approved archive/delete only; CTO checks disk read (M5); never edits `workflows/`; no twin (Shared § Composition 6) |
| integration | API→Cursor/Agent plugin wrap (MCP + skills); local prove; publish only after Akash names Marketplace vs cursor.directory |
| research | Research Engineer — open AI problems (short memos, no papers), harness-iface critique, ideas-radar (on ask); `<HANDLE>/research` when named; never Temporal |
| all_hands | Channel `<ID>` (All Hands; old `<ID>`) — only group chat (Akash 2026-12-01); OpenPi FINISHED 2026-11-28 (reference only); Software owns remaining Pi infra (pi4 iCloud tunnel) |

Not live seats (do not route): Professor, Systems Engineer, Software QA (harness files may exist as study only).

Retired seats are not recreated; their asks route to the owning seat.

### Data sources (`kind: source`)

| id | Role |
|---|---|
| github | Product issues + cloud PRs. Labels `spec` / `implement` / `blocked`. Merge parked except `<HANDLE>/kalshi-mcp` (Software) and gated Pi PRs (Akash 2026-10-11, see CONTINUITY). Research never on Temporal. |

---

## Edges (signal → action)

| from | to | signal | action |
|---|---|---|---|
| cos | product | product_spec_or_ship | Delegate Temporal issue/spec/constraints |
| cos | software | implement_pr | Product (or CoS) hands issue with constraints; SWE launches cloud agent |
| * | all_hands | berrymind_chat_or_pi_day_to_day | OpenPi FINISHED 2026-11-28 (reference only); status in All Hands; Software owns remaining Pi infra (pi4 iCloud tunnel) |
| * | cto | berrymind_merge_call_or_blocker | OpenPi FINISHED 2026-11-28 (reference only); CTO plan/merge/blockers were the OpenPi path; pi4 iCloud tunnel infra still Software |
| cos | triage | akash_issue_or_update | Delegate ticket-pass; Triage writes handoffs/ + Owner ping |
| * | triage | ops_issue_needs_route | Triage matches path from responsibility-tree; package → wake Owner |
| * | triage | out_of_lane_task | Seat hands a non-leaf task with a context pack (ask, source, evidence, deadline); Triage routes, never absorbs (Akash 2026-10-17) |
| triage | cos | missing_or_dual_owned_leaf | Ask CoS encode; do not invent dual-owned leaves |
| product | github | open_or_label_issue | Write constraints before implement; labels as board |
| product | software | implement_ready | Handoff issue URL + constraints + named proof |
| software | github | cloud_pr | Open PR with proof; Andon after 2 failed retries; merge only per locks (kalshi-mcp after CFO PASS; Pi only under gate) |
| cos | cto | create_agent_or_persona | Delegate persona/CreateAgent census; CoS keeps harness ownership (was agent_master) |
| cos | integration | api_to_cursor_plugin | Delegate wrap MCP/skills + local prove |
| cos | research | research_topic_memo | Delegate Research Engineer (not Temporal) |
| cos | research | harness_iface_review | Research critiques SoTs/harnesses; returns keep|change|drop; CoS encodes |
| research | cos | harness_iface_proposals_ready | CoS applies High/Med AUTO patches; ASK Low/Safety |
| research | github | research_repo_pr | Cloud agent on `<HANDLE>/research` only |
| cto | cos | harness_needed | Persona ready → CoS patches harness / CreateAgent gate |
| cto | cos | healthcheck_finding_needs_encode | CoS encodes workflows/tree/graph; CTO never edits them |
| cto | storage | disk_finding_approved_item | Storage executes approved archive/delete only |
| storage | cos | andon_or_parked | Two fails or parked verb → escalate |
| * | cos | andon_or_parked | Two failed retries, parked verb, or no seat fit → escalate |
| * | cos | handoff_complete | Status via handoff file/issue; CoS reports to Akash; no duplicate watch |
| triage | cto | tailscale_device_offline_over_a_day | Ticket-pass to CTO |
| triage | ceo | x_mentions_or_fleet_intake | Ticket-pass to CEO |

Owner-style signals (no `from`/`to`; `owner` field only) stay in `routing-graph.json` and the seat sections below — Pi implement variants, Social park RSVP, Triage `ops_ticket_pass`. Do not duplicate them in this table.

---

## Handoff shape

```
From / To / Stream
Artifact (path or issue)
Evidence (what proves it)
Status / Blockers / Next action / Do not
```

---

## Miss classes to avoid

1. CoS absorbs Grok Bot inbox → always Secretary.
2. Any seat sends from personal Gmail → banned.
3. Research tickets on Temporal → Research Advisor; papers lane retired 2026-11-10 (Akash), no paper repos.
4. Empty seat with no harness → park; no invent.

## Integration Engineer (2026-09-10)
- Signal: wrap API → Cursor/Agent Plugin (MCP + skills) → `integration`
- Not Product spec; not SWE cloud-PR implement
- Publish only after Akash names Marketplace vs cursor.directory

## Cut seats (2026-09-10)

## Research Engineer (2026-09-11; MiniShop cut 2026-09-28)
- Node `research` — open AI problems as short memos (papers lane retired 2026-11-10), harness-iface, **ideas-radar** (**on ask** → Ideas sheet + `problem-ideas-radar-2`; no standing daily — Akash deleted `daily-problem-ideas` 2026-10-02), model-research env `<ID>`, sims env `<ID>` on `<HANDLE>/research` when Akash names work.
- MiniShop: single tombstone = `responsibility-tree.md` `/Application/Research/MiniShop`.
- Never Temporal. Product/SWE do not absorb.

## Cut seats (confirm)

## Channels
Only group chat: **All Hands** `<ID>` (old numeric `<ID>`). Akash removed Application Team, Operations, Executive Team, and Finance Team on 2026-12-01. Anything one bot says to all bots goes in All Hands.


## Raspberry Pi Engineering / Pi mesh models (finished 2026-11-28, reference only; 2026-09-23 ownership lock)
- Repo `<HANDLE>/raspberry-pi-fun`; environment `<ID>`; product scope was AI models on `pi-pair/` only (repo, Pis, data stay).
- **Software Engineer:** OpenPi day-to-day finished; still owns pi4 iCloud tunnel infra (Tailscale/SSH).
- **Application seats:** reference only; no OpenPi board/chat loop; status in All Hands.
- **CTO only:** plan, merge calls, and blockers; reference only (OpenPi finished); not the Pi worker.
- **CoS:** cadence / harness encode only; reference only; not Pi worker or device operator.
- Pi 0.2 High FINISHED 2026-11-28, reference only. <PROJECT> Desk/Office/AI Office are retired; no CF/:8787 unless Akash names a front door.

## Escalate ladder (Shared 2026-09-28)
Every seat: classify → routing-graph edge → **All Hands** first → CoS 1:1 → Akash last. Detail: Shared § Stuck → route.

## Triage Engineer (2026-10-01)
- Seat `triage` owns `/Ops/Triage/ticket-pass`. Skill: [Triage ticket pass](sand-workflow:triage-ticket-pass).
- Do not: absorb specialist work; invent dual-owned leaves; rewrite Owner harnesses; fix anything; take mail/calendar/tasks/iCloud/iMessage/Reminders (Secretary).
- Missing leaf → CoS encode (Coordinator). Room: All Hands.

## Harness rollout (2026-10-11, Akash-approved)
- `agent_master` node folded into `cto` (one seat: CTO = Task Controller); `storage` node added.
- Leaves: `/Executive/healthchecks` (CTO owns ALL healthchecks: full M1-M8 Mon 08:49 PT `routine-healthcheck` (skill `cto-healthcheck`) + on event; `/Executive/tech-status` = Fri 09:13 PT `cto-tech-status`, tech status only); `/Ops/Storage/disk`; `/Fleet/Task-Controller/routine-efficacy` removed (new-bot stays, owner CTO).
- Software merge note: kalshi-mcp (after CFO PASS) and gated Pi PRs only; see CONTINUITY 2026-10-11 for the exact sentence.

- 2026-10-17 Out-of-lane intake (Akash, fleet-wide): any seat given a task outside its own leaf hands it to Triage Engineer (<ID>…) with a context pack. In-lane work stays with the seat. Triage routes and never absorbs.
