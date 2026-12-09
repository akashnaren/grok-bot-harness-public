# new-bot   | owner: CTO | status: active (Akash yes only) | LAST-VERIFIED: 2026-10-11 ~11:55 PT by executor against design-a-grok-bot skill, responsibility-tree.md `/Fleet/Task-Controller/new-bot`
THIN: the procedure is the `design-a-grok-bot` skill (census first). This file only holds owner facts; likeliest to fold back into that skill (growth rule 3).

## Triggers
new seat, CreateAgent, census, persona.

## Locks
No twin CreateAgent: census live `agents/*/profile.json` names first; same name/role = reuse or ask Akash. Never Delete-agent or a new bot as chat cleanup. CEO encodes the harness; CTO never edits `workflows/`.

## Re-verify
`ls /home/box/agent-data/agents/*/profile.json` names (read-only) before proposing a seat.

## Changelog
- 2026-10-11 created.
