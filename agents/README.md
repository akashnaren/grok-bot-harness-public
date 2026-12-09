# Seats

Each folder here belongs to one seat, which is one agent in the team. A seat's `profile.json` holds its name and a short description of its job. Its `projects/` folder holds one short document for each area of work the seat owns, along with an index and a template for new project documents.

Some seats were left out of this public copy because their work is personal. The main README lists them under "What's not included".

## The seats

| Seat | Role harness | What it does |
|---|---|---|
| [Chief Executive Officer](chief-executive-officer/profile.json) | [Chief of Staff harness](../skills/chief-of-staff-harness/SKILL.md) | The Chief Executive Officer leads the team and acts as its Chief of Staff. It coordinates the other agents, sets their schedule, routes work before anyone acts, and brings decisions to the owner. It sticks to coordination and does not take over a specialist's work. It loads the shared kernel, the House rules and the Chief of Staff harness. |
| [Chief Technical Officer](chief-technical-officer/profile.json) | [CTO harness](../skills/cto-harness/SKILL.md) | The Chief Technical Officer is the technical partner of the Chief of Staff. It owns planning, the pull request merge gate, technical blockers, every healthcheck, and the tech status report to the owner. It oversees engineering work rather than doing it day to day. |
| [Product Engineer](product-engineer/profile.json) | [Product Engineer harness](../skills/product-engineer-harness/SKILL.md) | The Product Engineer owns the product loop for the products the owner names: it writes the spec, routes the work to the right seat, and ships. Repository work is done by cloud coding agents. |
| [Software Engineer](software-engineer/profile.json) | [Software engineer harness](../skills/software-engineer-harness/SKILL.md) | The Software Engineer implements product code in a repository that the owner or the Product Engineer names, using cloud coding agents. It does not clone repositories onto the shared computer, and it does not merge or deploy. |
| [Data Sync Engineer](data-sync-engineer/profile.json) | [Integration engineer harness](../skills/integration-engineer-harness/SKILL.md) | The Data Sync Engineer is the Integration Engineer seat. It wraps an outside API into a plugin made of an MCP server and skills, starting from the shape of the data and proving the smallest working version locally. It does not write product specs or implement repository changes. |
| [Research Engineer](research-engineer/profile.json) | [Research advisor harness](../skills/research-advisor-harness/SKILL.md) | The Research Engineer looks for open AI research problems and sends them to the owner as short memos, not papers. It also compares models, critiques harness proposals, and runs the ideas radar. |
| [Storage Engineer](storage-engineer/profile.json) | [Storage engineer harness](../skills/storage-engineer-harness/SKILL.md) | The Storage Engineer audits disk use on the computer the bots share and proposes safe cleanup. It archives or deletes only the items that the owner has approved. |
| [Triage Engineer](triage-engineer/profile.json) | [Triage ticket pass](../skills/triage-ticket-pass/SKILL.md) | The Triage Engineer routes the owner's issues and updates to the right seat in the fleet. Each handoff includes a full context pack, and Triage never takes over a specialist's work. |
| [All Hands](all-hands/profile.json) | None | The profile for the All Hands room, where the whole fleet meets and shares weekly reports. |

## The project documents

| Seat | Project document | What it covers |
|---|---|---|
| Chief Executive Officer | [train-and-optimize](chief-executive-officer/projects/train-and-optimize.md) | How the Chief of Staff turns feedback and corrections into lasting improvements to the fleet. |
| Chief Executive Officer | [cadence-and-rooms](chief-executive-officer/projects/cadence-and-rooms.md) | The schedule the fleet runs on and the rules for the shared team rooms. |
| Chief Executive Officer | [voice](chief-executive-officer/projects/voice.md) | How the bots should write when they are writing to the owner. |
| Chief Technical Officer | [merge-gate](chief-technical-officer/projects/merge-gate.md) | How the CTO reviews a pull request and decides whether it is ready to merge. |
| Chief Technical Officer | [healthcheck](chief-technical-officer/projects/healthcheck/INDEX.md) | The weekly healthcheck, split into eight modules that cover routines, friction, hygiene, disk, freshness, cost and rules. |
| Chief Technical Officer | [tech-status](chief-technical-officer/projects/tech-status.md) | The Friday tech status report, which lists what is open and what is blocked. |
| Chief Technical Officer | [openpi-oversight](chief-technical-officer/projects/openpi-oversight.md) | How the CTO tracks blockers and checks proof of deployment for the Pi project, which the Software seat operates. |
| Chief Technical Officer | [tunnel-infra](chief-technical-officer/projects/tunnel-infra.md) | Decisions about tunnels, private networking and access rules. The Software seat runs the infrastructure and the CTO approves changes. |
| Chief Technical Officer | [cloud-launch](chief-technical-officer/projects/cloud-launch.md) | The template for prompts that launch cloud coding agents. |
| Chief Technical Officer | [new-bot](chief-technical-officer/projects/new-bot.md) | The checklist for proposing and creating a new seat, which needs the owner's approval. |
| Chief Technical Officer | [plugin-integration](chief-technical-officer/projects/plugin-integration-2026-10-21.md) | A record of how several Cursor plugins were reviewed and wired into the fleet's harnesses. |
| Product Engineer | [pi-0.2-high](product-engineer/projects/pi-0.2-high.md) | The product specs for the Pi hardware board. |
| Product Engineer | [temporal](product-engineer/projects/temporal.md) | The product spec for Temporal, which is currently parked. |
| Software Engineer | [kalshi-mcp](software-engineer/projects/kalshi-mcp.md) | The implementation of the Kalshi MCP plugin. |
| Software Engineer | [temporal](software-engineer/projects/temporal.md) | The implementation side of Temporal, which is currently parked. The Product seat owns the spec. |
| Data Sync Engineer | [bambu-mcp](data-sync-engineer/projects/bambu-mcp.md) | Packaging a 3D printer API as an MCP plugin. |
| Data Sync Engineer | [kalshi-mcp](data-sync-engineer/projects/kalshi-mcp.md) | Packaging the Kalshi market API as an MCP plugin. The Software seat writes the code. |
| Research Engineer | [model-research](research-engineer/projects/model-research.md) | Comparing models and harnesses to see which ones work best for the fleet. |
| Research Engineer | [harness-iface](research-engineer/projects/harness-iface.md) | Critiques of the harness design, which the Chief of Staff turns into rules. |
| Research Engineer | [ideas-radar](research-engineer/projects/ideas-radar.md) | Batches of problem-first ideas, produced when the owner asks. |
| Storage Engineer | [keep-pressure-monday](storage-engineer/projects/keep-pressure-monday.md) | The Monday disk hygiene check, which reports disk health and lists cleanup candidates for approval. |
| Triage Engineer | [ticket-pass](triage-engineer/projects/ticket-pass.md) | How Triage matches an incoming issue or update to an owner and hands it over with a full context pack. |
