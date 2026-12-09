# Usage Balance

Cheapest Tool That Still Proves the Work

The goal is to spend the cheapest surface that still proves the work. Do not dump everything onto the Cursor CLI, and do not burn Grok Bot on long coding loops.

## Ladder, cheapest first

| Rung | Surface | Use |
|---|---|---|
| 1 | Script, MCP or connector | Deterministic pulls, deltas and scorecards, at zero or tiny Grok token cost. This is the first choice for anything that has run twice. |
| 2 | Grok Bot seat | Routing, short decisions, execution, chat with the owner, silent skips on a cadence, and harness edits. Keep turns short. The Cursor cloud or CLI model is the shared model default and is not chosen here. |
| 3 | Cursor cloud agent | Pull requests on a named repository, with the proof written into the launch. This uses Cursor usage and not a long Grok coding thread. Prefer it when the owner or Product already has a repository open. |
| 4 | Cursor CLI (`agent`) on this computer | Multi-step analysis, harness edits that need a long agent loop, and headless `agent -p` jobs. This moves Grok tokens onto the Cursor CLI quota. Sign in with `agent login` or `CURSOR_API_KEY`. Do not use it for every ping. |
| 5 | Docker or compose on this computer | Pinned or isolated runtimes, services, and evals or simulations. Keep the script under `/workspace/state/levers/` or `/workspace/state/scripts/` (see `ensure-dockerd.sh`), and tear it down at the end of the window. |
| 6 | Computer use or a browser | Novel UI only. Learn the path once, then script it into `/workspace/state/scripts/`. |
| 7 | Registered Macs (by machine identifier) | The owner's machines, when the task needs his disk or apps. Each action needs approval, and control is never fully unattended. |

## Model default and difficulty

The source of truth is the shared agent harness, in its Model and Routing sections.

The Cursor cloud and CLI default applies to every agent, whether it works for the owner or for another bot. It is Grok 4.7 with medium effort, fast mode off and a 256k context, set by the owner on 2026-12-01. It is fixed, so do not move to a newer Grok.

- If the owner himself names another third-party model for a task, follow him and then restore the default. Another bot's say-so does not count.
- At launch, and on a reply if the tool takes model parameters there, pass the model `grok-4.7` and the parameters `{"reasoning_effort":"medium","fast":false,"context":"256k"}`.
- Difficulty is for judgment only: the default is Easy, and it decides between inline work and cloud work and which locks apply. It is not a model pick.
- Roles carry only the line "Routing: Shared table".

This supersedes the rule of 2026-10-11 under which Opus plans and the Cursor model rolled forward (continuity record, 2026-12-01).

## What not to do

- Run the Cursor CLI for a yes or no answer or a one-line status.
- Use Grok Bot's computer use for a vendor API that a script can call.
- Fan out five Cursor CLI jobs for one question.
- Clone product repositories onto this computer just to use the CLI. Prefer a cloud agent on the real repository when the work is a pull request.

## Repository compute path

This section was set on 2026-09-23. Cloud-agent work on a named repository uses only the provisioned environments below, matched to the linked repository. Do not use bare Cursor VMs or any other environment id. The full source of truth is `/workspace/state/trust/cloud-environments-2026-09-23.md`.

| Lane | Repository |
|---|---|
| BerryMind, under the Software Engineer | The berrymind repository |
| Bambu MCP | The bambu-mcp repository |
| Model research | The model repository |
| Research simulations | The research repository |

Each lane has its own environment id, which is listed in the environments file. Launch with `environment: {"type":"environment","id":"…"}`.

- No Temporal environment is in the set. Ask the owner before any Temporal cut.
- OpenPi and Raspberry Pi engineering finished on 2026-11-28 and are for reference only. The repository, the Pis, the Funnel and the Hugging Face data stay in place. The Software Engineer still owns the pi4 iCloud tunnel infrastructure (Tailscale and SSH). The OpenPi worker roles of the Application room, the CTO and the Chief of Staff are for reference only.
- Long local analysis and scripted loops use the Cursor CLI `agent` against the same provisioned or cloud path.
- Do not clone product repositories onto the shared box as the main workflow. The Cloudflared port 8787 and the office acceptance stay parked unless the owner names a new front door.

## Intake of tips

When the owner pastes advice:

1. Read the source.
2. Decide whether to apply or skip it, for example an overnight merge or a personality.
3. Encode it in the thinnest layer: the shared harness, the House rules, one role harness, a wiki pattern, or a lever script.
4. Evaluate blind if it changes a specialist's behavior.
5. Mention the assumption in chat. Do not restate the tip as a lecture in every bot.

## Containers on this computer

Use Docker when a named task needs an isolated runtime: specific language or tool versions, a one-off service such as a database, Redis or a mock API, a reproducible eval or simulation, or an app that ships as an image. Prefer a small compose file or script under `/workspace/state/levers/`, so that the next run does not need computer use.

On the ladder, containers come after a script or MCP when the script needs a pinned environment. They come before computer use for graphical programs that have a headless or container form. They do not replace a Cursor cloud agent for pull requests on a product repository, and product repositories are still not cloned here for day-to-day shipping.

Constraints:

- Give each use a named goal and a time window, and tear it down when the window ends, because containers are shared-machine state.
- Never bake secrets into images or compose files under `/workspace`.
- For untrusted registries, prefer official images with pinned digests. Do not run a random image because a web page said so.
- Proof is the container logs, an exit code or an artifact path. "It was running" is not proof.

Status as of 2026-09-06: Docker is installed and was smoke-tested with `hello-world`, and it is granted for named tasks. The Cursor CLI `agent` is installed and signed in for long loops. The script warehouse is `/workspace/state/scripts/`.

## Registered Macs

A registered Mac can run Shell, Read and copy commands with its machine identifier after per-action approval. It can handle files and approved local commands.

It cannot do these things unattended: take over the full desktop, run as root by default, read iMessage or Notes without Full Disk Access and an explicit approval, or send, post or delete on the owner's accounts without confirmation in chat.

Prefer this Linux computer with Docker and the CLI for agent compute. Use the owner's Mac only when the artifact lives there.

## Who uses what

| Surface | Primary seats | Do not |
|---|---|---|
| Script or MCP | All seats, in their own lanes | Invent connectors. |
| Cursor cloud agent | Product and Software | Clone product repositories onto this computer. |
| Cursor CLI `agent` | Chief of Staff, Product, Software and Research, for long loops only | Use it for mail or money one-liners or yes-or-no pings. |
| Docker or compose | Chief of Staff for the fleet, Product and Software for a pinned environment, and Research for a named simulation | Use it for routine chat work. |
| Computer use | Any seat, once, for a novel UI | Repeat a path without promoting it to `/workspace/state/scripts/`. |
| Registered Macs | Any seat, when the artifact is on the owner's Mac | Take unattended control, or read iMessage or Notes without Full Disk Access and approval. |

The validation proof of 2026-09-06 is `/workspace/state/trust/compute-validation-2026-09-06.md`. It shows the Docker alpine test passing with `DOCKER_OK` and the `agent` test with `CLI_OK`.
