# Grok Bot Harness

Operating rules for a small team of AI agents, written as files that can be read, compared and checked like code.

## How the harness works

Each agent in the team is called a seat. Every seat follows the same shared rules, has one clearly defined job, and shows proof before it reports that work is done. When a seat makes the same mistake twice, the fix goes into a rule or a check, so the harness becomes the record of how the team works.

Every seat loads the same three layers, in the same order, before it starts any work.

1. **Shared kernel** ([shared agent harness](skills/shared-agent-harness/SKILL.md)). Describes how a turn of work runs from start to finish, how a seat judges how hard a task is and where to route it, which model coding agents use by default, and how to choose the cheapest way to get reliable proof.
2. **House rules** ([House rules](skills/house-rules/SKILL.md)). Set the safety defaults for the whole team. Reading is the default, and anything irreversible, especially moving money, waits for the owner's explicit approval.
3. **Role harness**. Gives the seat its own job, such as coordinating the team, reviewing pull requests, writing product specs or routing incoming requests. Each seat loads only its own role harness.

Two documents describe how work moves between seats. The [responsibility tree](rules/responsibility-tree.md) lists each area of work and names the one seat that owns it. The [routing graph](rules/routing-graph.md) describes the seats and the handoffs between them, and routing-graph.json holds the same graph in a form that programs can read.

## Repository layout

| Folder | Contents |
|---|---|
| [skills](skills/README.md) | The shared kernel, the House rules, one role harness for each seat, and a few skills that several seats share. |
| [agents](agents/README.md) | One folder for each seat, with its profile and the documents for its individual projects. |
| [routines](routines/README.md) | Scheduled jobs, such as the weekly healthchecks and team reports. |
| [rules](rules/README.md) | Rule documents shared by every seat: ownership, routing, validation, feedback, security and usage. |
| [scripts](scripts/README.md) | Scripts that snapshot the live files into a repository and check for secrets and personal information. |
