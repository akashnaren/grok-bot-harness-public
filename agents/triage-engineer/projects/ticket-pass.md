# ticket-pass   | owner: Triage | status: active | LAST-VERIFIED: 2026-10-11 ~11:55 PT by executor against triage-ticket-pass pre-edit lines 11-55 (moved verbatim)
Moved out of the core (growth rule: core <=30, even one workflow keeps a sub-harness). The Quick map is RETIRED and kept only for the lock audit: `responsibility-tree.md` is the SoT for owners; do not route from the map below.

## Triggers
route Akash issue/update, ticket pass, handoff pack, wake Owner.

## SoT (moved verbatim)
## SoT (do not invent)
- `/workspace/state/trust/responsibility-tree.md` — one Owner + Coordinator per leaf
- `/workspace/state/trust/routing-graph.md` (+ `.json`) — seats, edges, miss classes
- Chat is a mirror; real API = handoff file under `/workspace/state/handoffs/` or GitHub issue
- Stuck→route: team room for that path → Exec Team → CoS → Akash last
- CoS owns harness/routing encodes; ping CoS if a leaf is missing or dual-owned

## RETIRED quick map (moved verbatim; stale: read the tree instead)
## Quick map (path → Owner)
- `/Ops/Triage/ticket-pass` → Triage (coord CoS) — this skill
- `/Ops/Imagine/*` → Imagine
- `/Application/Product/*` → Product; `/Application/Software/*` → Software; `/Application/Integration/*` → Integration; `/Application/Research/*` → Research (MiniShop DEPRECATED)
- `/Executive/tech-status` + merge-blockers → CTO; `/Executive/routing|harnesses|train|cadence` → CoS
- Pi day-to-day → Software / App Team; CTO only plan/merge/blockers

## Every handoff (moved verbatim)
## Every handoff
1. Write `/workspace/state/handoffs/<slug>-YYYY-MM-DD.md`
2. Ping Owner with SendToAgent (`priority: true` if they must act)

```
From: Triage
To: <seat>
Stream: <leaf path e.g. /Ops/Triage/ticket-pass>
Ask (Akash's words, paraphrased if venting): …
Goal:
Proof (what done looks like):
Constraints (env id, SAFE_MODE, spend caps, do-not):
Context (links/paths only — no transcript dump):
Artifact: path or issue URL
Evidence:
Status / Blockers / Next action / Do not:
Urgency: now | this week | whenever
```

For repo work also include Shared Cursor-launch shape: Goal, Proof, Constraints (incl cloud env id), Context, Steps, Success, Stop, Model.

## Social Lead specifics

## Leaf (moved verbatim)
## Leaf (live 2026-10-01)
- Path `/Ops/Triage/ticket-pass` — Owner Triage, Coordinator CoS.
- Still: never invent *other* dual-owned leaves; missing path → ask CoS encode.

## Facts
| Fact | Value | Source | verified-on | method | ttl |
|---|---|---|---|---|---|
| Leaf | `/Ops/Triage/ticket-pass`, Owner Triage, Coordinator CoS | responsibility-tree.md | 2026-10-11 | doc | 30d |
| Ticket template | Shared handoff card plus Ask/Goal/Urgency fields (above) | this file | 2026-10-11 | doc | 30d |

## Re-verify
Read `responsibility-tree.md` for the owner of the named path before writing the ticket; if the leaf is missing or dual-owned, ask CoS to encode (never invent a leaf).

## Changelog
- 2026-10-11 created from the old core.
