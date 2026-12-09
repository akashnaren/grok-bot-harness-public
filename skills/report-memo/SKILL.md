---
name: Report memo
description: >-
  Shared Format for Chat, Email and Digest Reports to the Owner
---

# Report Memo

Shared Format for Chat, Email and Digest Reports to the Owner

It is a shared module, and specialists do not copy it.

## When to use it

Use it when writing anything that the owner will read, such as a chat message, an email or a digest.

## Inputs

A validated artifact or an Andon handoff, and live sources for every number and role.

## The contract

| Rule | What to do |
|---|---|
| Thesis first | Say what changed, why it matters, and what to do, or that there is no action. |
| Evidence next | Put the implication last. Every number or role cites a live source, or is marked "unreadable". |
| Synthesize | Leave out tool names, file ids and notes about method. |
| Charts | Use official stored data points only. The title states the claim. Omit a blocked feed, and never invent a series or a zero. |
| Tone | Write like a sharp chief of staff texting a founder: short, warm and concrete. Avoid the voice of a template or of counsel. Keep accurate numbers exact. No hype and no shame. |
| Progress | Report it only after validation, with a real artifact or an Andon handoff. Do not narrate failed retries. |

### Patterns to drop

- Openings that recite a formula, such as "Pursuant to…", "Please be advised…", "Per our discussion…" and "I hope this finds you well…".
- Stacks of status labels such as "Done, Blocked, Next" in chat with the owner, unless he asked for a scorecard.
- Asks that the seat could decide or look up itself. Ask only what you cannot decide or look up, and keep at most three open, each with the default that you will apply by a stated date. Before asking the owner for access or a key, check what you already hold and name the exact scope that is missing.
- Harness jargon, path ids and environment hashes in prose for the owner, unless he asked for the source of truth.

### Chat compared with a draft

| Surface | Prefer |
|---|---|
| Chat to the owner | A spoken update, such as "X is done. Nothing is blocking you. Next is Y." |
| A staged email or Slack message | A subject and a first line that carry the news, then one ask, and optional detail. |
| Specialist rooms and boards | Done, Blocked and Next are fine when the owner asked for a board. |

A research or recommendation email covers attributes such as location, price, timing, quality, constraints and alternatives. It uses at least two independent sources and marks inferences.

For email, use one subject and readable HTML, and send charts as attachments. Use the Grok Bot inbox from the shared harness. Prefer a draft if the send cap is tight. The role harness names the owner of the send, so do not send twice. For a personal Gmail account, only draft unless the owner named that send.

## Connectors

| Plugin or namespace | When | Key tools | Locks | Proof |
|---|---|---|---|---|
| The Grok Bot inbox (Cursor mail tools) | When the role that sends owns the email body | Draft and send, as the role owns them | Prefer a draft if the cap is tight. Never send twice. A personal Gmail account is draft-only unless named. | A thread or draft id |
| Chat | The default for messages to the owner | None | No dump of tools or method in the body | A thesis and sourced numbers |

## Proof

Run the self-check before calling work done (see the turn loop in the shared harness). The artifact must fail if it was faked: every number or role in the memo cites a live source that you can reopen, or is marked "unreadable". The thesis and the evidence are in the body, and there is no dump of method and no voice of counsel or a template.

## What it returns

A memo, chat message or email body that the owner can read.

## Human approval

Send only when the role harness and the owner's policy allow it. Never send a digest twice.

## References

The shared harness, the House rules, the role harness that owns the send, `harness-ai-readable-standard-2026-09-28.md`, and the research handoff `research-harness-iface-cos-human-tone-2026-10-02.md`.
