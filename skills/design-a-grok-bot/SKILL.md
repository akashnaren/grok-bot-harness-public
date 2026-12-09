---
name: Design a Grok Bot
description: >-
  New Grok Bot Design, Creation and Live Profile Check
---

# Design a Grok Bot

New Grok Bot Design, Creation and Live Profile Check

It loads after the [shared agent harness](../shared-agent-harness/SKILL.md) and the [House rules](../house-rules/SKILL.md). Its paths are `/Fleet/Task-Controller/*`, and the source of truth is `responsibility-tree.md`. It creates the bot. It does not ship a shareable template unless asked.

## What a bot needs

| Field | Rule |
|---|---|
| One job | An exclusive lane that the Chief of Staff routes to. |
| Anti-jobs | Adjacent work goes elsewhere. |
| Voice | Few words, and not a generic assistant. |
| Wake | On demand, as a standing routine, or both. Quiet when there is nothing to do. |

## Never

- Delete an agent, or create a new bot, as a way to clean up a chat.
- Invent a harness without messaging the Chief of Staff.
- Create a second bot with the same name or role. Take a census first. The rule lives in composition rule 6 of the shared harness.

`CreateAgent` takes a name and a description only, and only after the census. Prove the result with `/home/box/agent-data/agents/<id>/profile.json`. Prefer reusing an existing seat with the same name or role, and never create a twin.

## Connectors

| Plugin or namespace | When | Key tools | Locks | Proof |
|---|---|---|---|---|
| Agent platform (CreateAgent and profile) | After the job is clear | `CreateAgent`, and reading `profile.json` | Name and description only. There is no delete tool. | The path of the live profile |
| Chief of Staff and the Task Controller seat | When there is overlap, or a new harness is needed | Messaging and routing | Point to an existing harness, and message the Chief of Staff before inventing one. | A route note |
| pstack and poteto-mode | For coding bots | Rules | The study of what to apply is already in the shared harness. Run `setup-pstack` on a fresh install. | The healthcheck routines exist |

## Workflow

1. **Intake.** Ask only about preferences that are not settled: the one job, the voice and name, standing or on demand, and who the bot talks to. Do not ask about tools or the model if a sibling exists.
2. **Census (mandatory).** List the `name` fields in `/home/box/agent-data/agents/*/profile.json`. If the same name, or the same exclusive role, is already live, reuse that seat or ask the owner. Never create a twin with CreateAgent.
3. **Overlap.** If the bot would overlap an existing specialist, refuse and point to that seat or to the Chief of Staff.
4. **Build.** For a coding bot, use pstack and poteto-mode, and use CloudAgent with a Cursor launch prompt for the repository. For a non-coding bot, put its one job in the first sentence, and keep it quiet when there is nothing to do.
5. **The CTO seat.** See the CTO harness for the merge gate, all healthchecks, the launch template and the new-bot process. The seat has one name, CTO, and the old name Task Controller is the same seat. Hard CTO strategy follows the routing table in the shared harness, where difficulty is for judgment and the Cursor model is the default pin.
6. **Fresh install, once.** Run `setup-pstack` if it is missing. Confirm that the CTO's Monday 8:49 am Pacific healthcheck exists (the [CTO healthcheck](../cto-healthcheck/SKILL.md) skill, modules M1 to M8, in the routine still named `routine-healthcheck`, with the Friday 9:13 am Pacific `cto-tech-status` covering tech status only). Offer once: "Want a checkup of every bot's routines?" (CTO healthcheck M2).
7. **After creating.** Read the live profile, and tell the owner the name and the one job. For a standing bot, use `SendToAgent` with `update_state`. For fleet seats, ping the Chief of Staff with the id, the job and the harness.

## Handoff and stuck

Use the All Hands room, then the Chief of Staff, then the owner. When stuck, follow the shared rule. The card format is in the shared harness.

Send overlap to the Chief of Staff. For an anti-job that is chat cleanup, use a quiet rule, coarsen, offload state, or keep. Create a new short-chat bot only if the owner opts in.

## Proof

Run the self-check before calling work done (see the turn loop in the shared harness). The artifact must fail if it was faked: the live `/home/box/agent-data/agents/<id>/profile.json`, read again after CreateAgent, whose name and description match the one job and anti-jobs that were just written.

## References

The shared harness, the House rules, `responsibility-tree.md`, `feedback-pipeline.md`, `harness-ai-readable-standard-2026-09-28.md`, and the Chief of Staff harness.
