# Ticket Pass

Issue and Update Matching, Owner Handoff and Context Packs

The workflow was moved out of the core harness under the growth rule: a core harness stays at 30 lines or fewer, and even a single workflow keeps its own sub-harness. The earlier quick map of paths and owners is retired. The responsibility tree is the source of truth for owners, so do not route from any other list.

## Triggers

Routing an issue or update from the owner, a ticket pass, a handoff pack, and waking an owner.

## Sources of truth

Do not invent owners or routes. Use these sources:

- `/workspace/state/trust/responsibility-tree.md` names one owner and one coordinator for each leaf.
- `/workspace/state/trust/routing-graph.md`, with its JSON counterpart, lists the seats, the edges between them and the classes of miss.
- Chat is only a mirror. The real interface is a handoff file under `/workspace/state/handoffs/` or a GitHub issue.
- When stuck, route to the team room for that path, then the Executive room, then the Chief of Staff, and the owner last.
- The Chief of Staff owns harness and routing encodes. Ask the Chief of Staff if a leaf is missing or has two owners.

## Every handoff

1. Write the handoff file `/workspace/state/handoffs/<slug>-YYYY-MM-DD.md`.
2. Notify the owner with `SendToAgent`, using `priority: true` if the owner must act.

The handoff file uses this card:

```
From: Triage
To: <seat>
Stream: <leaf path, for example /Ops/Triage/ticket-pass>
Ask (the owner's words, paraphrased if venting): …
Goal:
Proof (what done looks like):
Constraints (environment id, SAFE_MODE, spend caps, do-not):
Context (links and paths only, no transcript dump):
Artifact: path or issue URL
Evidence:
Status / Blockers / Next action / Do not:
Urgency: now | this week | whenever
```

For repository work, also include the shared Cursor launch shape: goal, proof, constraints (including the cloud environment id), context, steps, success, stop and model.

## Leaf

As of 2026-10-01, the Triage Engineer's leaf is `/Ops/Triage/ticket-pass`. Its owner is the Triage Engineer and its coordinator is the Chief of Staff. Never invent other leaves that have two owners. If a path is missing, ask the Chief of Staff to encode it.

## Facts

| Fact | Value | Source | Verified | Method | Time to live |
|---|---|---|---|---|---|
| Leaf | `/Ops/Triage/ticket-pass`, owned by the Triage Engineer and coordinated by the Chief of Staff | `responsibility-tree.md` | 2026-10-11 | Document | 30 days |
| Ticket template | The shared handoff card plus the Ask, Goal and Urgency fields above | This document | 2026-10-11 | Document | 30 days |

## Re-verify

Read `responsibility-tree.md` for the owner of the named path before writing the ticket. If the leaf is missing or has two owners, ask the Chief of Staff to encode it, and never invent a leaf.
