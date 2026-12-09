# Seats

Profiles and project documents for each seat in the fleet. Each seat folder holds a profile and a projects folder.

| Seat | Role harness | Description |
|---|---|---|
| [Chief Executive Officer](chief-executive-officer/profile.json) | [Chief of Staff harness](../skills/chief-of-staff-harness/SKILL.md) | Leads the team as its Chief of Staff, coordinating the other agents, routing work and bringing decisions to the owner. |
| [Chief Technical Officer](chief-technical-officer/profile.json) | [CTO harness](../skills/cto-harness/SKILL.md) | Owns planning, the pull request merge gate, technical blockers, the healthchecks and the tech status report. |
| [Product Engineer](product-engineer/profile.json) | [Product Engineer harness](../skills/product-engineer-harness/SKILL.md) | Writes the spec, routes the work and ships the products the owner names. |
| [Software Engineer](software-engineer/profile.json) | [Software engineer harness](../skills/software-engineer-harness/SKILL.md) | Implements product code in a named repository using cloud coding agents. |
| [Data Sync Engineer](data-sync-engineer/profile.json) | [Integration engineer harness](../skills/integration-engineer-harness/SKILL.md) | Wraps outside APIs into plugins made of an MCP server and skills. |
| [Research Engineer](research-engineer/profile.json) | [Research advisor harness](../skills/research-advisor-harness/SKILL.md) | Finds open AI research problems and reports them to the owner as short memos. |
| [Storage Engineer](storage-engineer/profile.json) | [Storage engineer harness](../skills/storage-engineer-harness/SKILL.md) | Audits disk use on the shared computer and proposes safe cleanup for approval. |
| [Triage Engineer](triage-engineer/profile.json) | [Triage ticket pass](../skills/triage-ticket-pass/SKILL.md) | Routes the owner's issues and updates to the right seat with a full context pack. |
| [All Hands](all-hands/profile.json) | None | Hosts the shared room where the whole team meets and shares weekly reports. |

## Project documents

| Seat | Document | Description |
|---|---|---|
| Chief Executive Officer | [Train and optimize](chief-executive-officer/projects/train-and-optimize.md) | Turns feedback and corrections into lasting improvements to the fleet. |
| Chief Executive Officer | [Cadence and rooms](chief-executive-officer/projects/cadence-and-rooms.md) | Sets the schedule the fleet runs on and the rules for the shared team rooms. |
| Chief Executive Officer | [Voice](chief-executive-officer/projects/voice.md) | Defines how the bots write when they write to the owner. |
| Chief Technical Officer | [Merge gate](chief-technical-officer/projects/merge-gate.md) | Describes how the Chief Technical Officer reviews a pull request and decides whether it is ready to merge. |
| Chief Technical Officer | [Healthcheck](chief-technical-officer/projects/healthcheck/INDEX.md) | Splits the weekly healthcheck into eight modules. |
| Chief Technical Officer | [Tech status](chief-technical-officer/projects/tech-status.md) | Lists what is open and what is blocked in the Friday tech status report. |
| Chief Technical Officer | [OpenPi oversight](chief-technical-officer/projects/openpi-oversight.md) | Tracks blockers and checks proof of deployment for the OpenPi project. |
| Chief Technical Officer | [Tunnel infrastructure](chief-technical-officer/projects/tunnel-infra.md) | Records decisions about tunnels, private networking and access rules. |
| Chief Technical Officer | [Cloud launch](chief-technical-officer/projects/cloud-launch.md) | Provides the template for prompts that launch cloud coding agents. |
| Chief Technical Officer | [New bot](chief-technical-officer/projects/new-bot.md) | Lists the steps for proposing and creating a new seat. |
| Chief Technical Officer | [Plugin integration](chief-technical-officer/projects/plugin-integration-2026-10-21.md) | Records how several Cursor plugins were reviewed and wired into the fleet's harnesses. |
| Product Engineer | [Pi 0.2 High](product-engineer/projects/pi-0.2-high.md) | Holds the product specs for the Pi hardware board. |
| Product Engineer | [Temporal](product-engineer/projects/temporal.md) | Holds the product spec for Temporal, which is currently parked. |
| Software Engineer | [Kalshi MCP](software-engineer/projects/kalshi-mcp.md) | Implements the Kalshi MCP plugin. |
| Software Engineer | [Temporal](software-engineer/projects/temporal.md) | Covers the implementation side of Temporal, which is currently parked. |
| Data Sync Engineer | [Bambu MCP](data-sync-engineer/projects/bambu-mcp.md) | Packages a 3D printer API as an MCP plugin. |
| Data Sync Engineer | [Kalshi MCP](data-sync-engineer/projects/kalshi-mcp.md) | Packages the Kalshi market API as an MCP plugin. |
| Research Engineer | [Model research](research-engineer/projects/model-research.md) | Compares models and harnesses to see which ones work best for the fleet. |
| Research Engineer | [Harness interface](research-engineer/projects/harness-iface.md) | Collects critiques of the harness design. |
| Research Engineer | [Ideas radar](research-engineer/projects/ideas-radar.md) | Produces batches of problem-first ideas when the owner asks. |
| Storage Engineer | [Monday disk hygiene](storage-engineer/projects/keep-pressure-monday.md) | Reports disk health and lists cleanup candidates for approval. |
| Triage Engineer | [Ticket pass](triage-engineer/projects/ticket-pass.md) | Matches an incoming issue or update to an owner and hands it over with a full context pack. |
