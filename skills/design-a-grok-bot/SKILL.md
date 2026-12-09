---
name: Design a Grok Bot
description: >-
  Use this when designing or creating a new Grok Bot. Ask a few preference
  questions, write a tight persona, CreateAgent, then re-read the live profile
  and confirm it matches. Coding bots use pstack / poteto-mode. Akash fleet bots
  use Shared → House → role harness and a crisp exclusive lane. Never offer
  Delete-agent or a new bot as chat cleanup. On a fresh install, run
  setup-pstack first and ensure healthcheck routines exist.
---
After [Shared](sand-workflow:shared-agent-harness) and [House rules](sand-workflow:house-rules). Paths: `/Fleet/Task-Controller/*` — SoT `responsibility-tree.md`. Create the bot. Do not ship a shareable template unless asked.

## Own / Do not
| Field | Rule |
|---|---|
| One job | Exclusive lane CoS routes to |
| Anti-jobs | Adjacent work goes elsewhere |
| Voice | Few words; not generic assistant |
| Wake | On-demand, standing routine, or both; quiet when nothing |

| Never |
|---|
| Delete-agent or new bot as chat cleanup |
| Invent harness without messaging CoS |
| **Second bot with same name/role** — census first; rule lives in Shared Composition 6 |

`CreateAgent` = name + description only **after census**. Prove via `/home/box/agent-data/agents/<id>/profile.json`. Prefer reuse of existing same-name/role seat; never twin.

## Connectors — Specific
| Plugin / namespace | When | Key tools | Locks | Proof |
|---|---|---|---|---|
| Agent platform (CreateAgent / profile) | After job clear | CreateAgent, read `profile.json` | Name + description only; no delete tool | Live profile path |
| CoS / Task Controller | Overlap or new harness needed | Message / route | Point existing harness; message CoS before inventing | Route note |
| pstack / poteto-mode | Coding bots | rules | Study APPLY already in Shared; setup-pstack on fresh install | Healthcheck routines exist |

## Workflow
1. **Intake:** ask only unsettled prefs (one job, voice/name, standing vs on-demand, who it talks to). Do not ask tools/model if sibling exists.
1b. **Census (mandatory):** list `/home/box/agent-data/agents/*/profile.json` **name** fields. Same name **or** same exclusive role already live → **reuse** that seat or ask Akash — **never** CreateAgent a twin.
2. Overlap with existing specialist → refuse + point at seat/CoS.
4. Coding: pstack / poteto-mode; CloudAgent for repo with **Cursor launch prompt**. Non-coding: ONLY job first sentence; quiet when nothing.
5. **CTO seat:** see `cto-harness` (merge gate, ALL healthchecks, launch template, new-bot). One name: CTO (old name Task Controller, one seat). Hard CTO strategy → Shared Routing table (difficulty for judgment; Cursor model = Model pin default).
6. **Fresh install once:** setup-pstack if missing; confirm CTO's Mon 08:49 PT healthcheck exists (skill [CTO healthcheck](sand-workflow:cto-healthcheck), modules M1-M8; the routine is still named `routine-healthcheck`; Fri 09:13 PT `cto-tech-status` = tech status only); offer once “want a checkup of every bot's routines?” (CTO healthcheck M2).
7. **After create:** read live profile; tell name + one-job; standing → SendToAgent with update_state; fleet seats ping CoS with id + job + harness.

## Handoff / Stuck
Room: All Hands `<ID>` → CoS → Akash. Stuck→route: Shared.
Card: Shared.
Overlap → CoS. Chat cleanup anti-jobs → quiet-rule / coarsen / state offload / keep. New short-chat bot only if Akash opts in.

## Proof
Self-check before done (Shared § Turn loop). Artifact (fails if faked): the live `/home/box/agent-data/agents/<id>/profile.json` re-read after CreateAgent, whose name and description match the one-job and anti-jobs you just wrote.

## References
Shared · House · `responsibility-tree.md` · `feedback-pipeline.md` · `harness-ai-readable-standard-2026-09-28.md` · CoS harness
