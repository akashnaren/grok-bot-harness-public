# New Bot

New Seat Proposal and Creation Checklist

The procedure itself lives in the `design-a-grok-bot` skill, which starts with a census of existing bots. This file holds only the facts that belong to the CTO, and it is the document most likely to fold back into that skill under the growth rule.

## Triggers

New seat, CreateAgent, census, persona.

## Locks

- Do not create a twin. Before proposing a seat, list the names in the live `agents/*/profile.json` files. If the same name or role already exists, reuse it or ask the owner.
- Never delete an agent, and never create a new bot, as a way to clean up a chat.
- The CEO encodes the harness. The CTO never edits `workflows/`.

## Re-verify

Run a read-only listing of the names in `/home/box/agent-data/agents/*/profile.json` before proposing a seat.
