# Skills

Skills that define how the fleet's seats work, from the shared kernel to each role harness.

Every seat loads its skills in the same order: the shared kernel, then the House rules, then exactly one role harness.

| Skill | Type | Description |
|---|---|---|
| [Shared agent harness](shared-agent-harness/SKILL.md) | Shared kernel | Defines how a turn of work runs, how a seat judges and routes a task, which model coding agents use, and how to get reliable proof at the lowest cost. |
| [House rules](house-rules/SKILL.md) | House rules | Sets the safety defaults for every seat, including a read-only default and owner approval before any money moves. |
| [Chief of Staff harness](chief-of-staff-harness/SKILL.md) | Role harness | Coordinates the other agents, sets their cadence, maintains the harnesses and brings decisions to the owner. |
| [CTO harness](cto-harness/SKILL.md) | Role harness | Covers the pull request merge gate, infrastructure blockers, the weekly healthchecks, tech status and new-bot design. |
| [Product Engineer harness](product-engineer-harness/SKILL.md) | Role harness | Runs the product loop of writing the spec, routing the work and shipping it. |
| [Software engineer harness](software-engineer-harness/SKILL.md) | Role harness | Implements product code in a named repository, without setting the spec, merging or deploying. |
| [Integration engineer harness](integration-engineer-harness/SKILL.md) | Role harness | Wraps an outside API into a plugin made of an MCP server and skills. |
| [Research advisor harness](research-advisor-harness/SKILL.md) | Role harness | Finds open AI research problems, compares models and harnesses, and reports the results as short memos. |
| [Storage engineer harness](storage-engineer-harness/SKILL.md) | Role harness | Audits disk use on the shared computer and carries out only the cleanup the owner approves. |
| [Triage ticket pass](triage-ticket-pass/SKILL.md) | Role harness | Routes an issue, update or event to the right seat with a full context pack. |
| [CTO healthcheck](cto-healthcheck/SKILL.md) | Shared tool | Reviews the fleet weekly across eight modules, from routines and friction to disk, cost and rule consistency. |
| [Design a Grok Bot](design-a-grok-bot/SKILL.md) | Shared tool | Designs and creates a new Grok Bot, then confirms that its live profile matches the intended persona. |
| [Report memo](report-memo/SKILL.md) | Shared tool | Defines the shared format for chat messages, emails and digests written for the owner. |
| [Problem ideas radar](problem-ideas-radar-2/SKILL.md) | Shared tool | Finds real-world bottlenecks and turns them into batches of problem-first ideas. |
| [Extract taste](extract-taste/SKILL.md) | Shared tool | Captures a visual style from a website, image, video or app so later design work can follow it. |
