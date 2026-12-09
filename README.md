# Grok Bot Harness

Operating rules for a small team of AI agents, written as files that can be read, compared and checked like code.

Each agent in the team is called a seat. Every seat follows the same shared rules, has one clearly defined job, and shows proof before it reports that work is done. When a seat makes the same mistake twice, the fix goes into a rule or a check, so the harness becomes the record of how the team works.

[How the harness works](#how-the-harness-works) · [Repository layout](#repository-layout) · [Safety checks](#safety-checks) · [Getting started](#getting-started) · [License](#license)

## How the harness works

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

## Safety checks

The rules that protect money, sending messages, publishing, merging, deploying and deleting are written as fixed text. The lock checker, scripts/locks2.py, compares that text byte for byte and fails if it has changed.

Three scanners check the files and the full git history. [gitleaks](https://github.com/gitleaks/gitleaks) and the secret scan look for secrets such as keys and tokens. The personal-information scan looks for email addresses, phone numbers, IP addresses, account numbers and names on a private list. The scanners report the file, the line and the kind of finding, never the value itself.

The quality checks follow the same principle of proof. A finding counts only when a run or a test shows it, and changes to tests go in their own pull requests. Once a week, the CTO healthcheck scores the harness across eight areas, from routines and friction to disk, cost and rule consistency. See the [validation pipeline](rules/validation-pipeline.md) and the [feedback pipeline](rules/feedback-pipeline.md).

## Getting started

1. Read the [shared kernel](skills/shared-agent-harness/SKILL.md), then the [House rules](skills/house-rules/SKILL.md).
2. Read one role harness, such as the [CTO harness](skills/cto-harness/SKILL.md) or the [Software engineer harness](skills/software-engineer-harness/SKILL.md).
3. Read the [responsibility tree](rules/responsibility-tree.md) and the [routing graph](rules/routing-graph.md) to see how the seats divide and hand off work.

The parts most useful to adapt for another team of agents are the fixed load order, the rule that each duty has exactly one owner, the locks on irreversible actions, and the practice of turning repeated corrections into checks. [AGENTS.md](AGENTS.md) explains how a bot should use this repository.

## License

Copyright (c) 2026 Akash. All rights reserved. See [LICENSE.md](LICENSE.md).
