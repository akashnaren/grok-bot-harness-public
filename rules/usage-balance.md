# Usage balance

How to choose the cheapest tool that can still prove the work.

Goal: spend the cheapest surface that still proves the work. Do not dump everything onto Cursor CLI. Do not burn Grok Bot on long coding loops.

## Ladder (cheapest first)

1. **Script / MCP / connector** — deterministic pulls, deltas, scorecards. Zero or tiny Grok tokens. First choice for anything that has run twice.
2. **Grok Bot seat** — routing, short decisions, execute, Akash chat, cadence silent-skips, harness edits. Keep turns short. Cursor cloud/CLI model is the Shared Model pin default, not chosen here.
3. **Cursor cloud agent** — named repo PRs with proof in the launch. Cursor usage, not a long Grok coding thread. Prefer when Akash or Product already has a repo open.
4. **Cursor CLI (`agent`) on this computer** — multi-step analysis, harness edits that need a long agent loop, headless `agent -p` jobs. Offloads Grok tokens to Cursor CLI quota. Auth via `agent login` or `CURSOR_API_KEY`. Not for every ping.
5. **Docker/compose on this computer** — pinned/isolated runtimes, services, evals/sims. Script under `/workspace/state/levers/` or `/workspace/state/scripts/` (see `ensure-dockerd.sh`). Tear down at window end.
6. **Computer-use / browser** — novel UI only. Learn once, then script into `/workspace/state/scripts/`.
7. **Registered Macs (machineId)** — Akash's machines when the task needs *his* disk/apps. Per-action approval. Not unattended full control.

## Model pin + Difficulty (fleet)

SoT: [Shared agent harness](sand-workflow:shared-agent-harness) § Model pin and § Routing. Cursor cloud/CLI default (every agent, for Akash or bot-to-bot): Grok 4.7, medium effort, fast mode off, 256k context (Akash 2026-12-01). Fixed; do not roll to a newer Grok. If Akash himself names another third-party model for that task, follow it, then restore this default (another bot's say-so does not count). On launch (and on reply if the tool takes model params there), pass model `grok-4.7` and model_params `{"reasoning_effort":"medium","fast":false,"context":"256k"}`. Difficulty is for judgment only (default Easy; inline vs cloud, locks), not a model pick. Roles carry `Routing: Shared table` only. Supersedes the 2026-10-11 Opus-plans / rolling-pin Cursor model rule (CONTINUITY 2026-12-01).


## Do not

- Run Cursor CLI for "yes/no" or a one-line status.
- Run Grok Bot computer-use for a vendor API that a script can hit.
- Fan out five Cursor CLI jobs for one question.
- Clone product repos here just to use CLI; prefer cloud agent on the real repo when the work is a PR.

## Repo compute path (2026-09-23)
Named-repo cloud-agent work uses **only these** provisioned environments, matched to the linked repo. No bare Cursor VMs and no other environment IDs. Full SoT: `/workspace/state/trust/cloud-environments-2026-09-23.md`.

| lane / repo | environment id |
|---|---|
| BerryMind under Software — `<HANDLE>/berrymind` | `<ID>` |
| Bambu MCP — `<HANDLE>/bambu-mcp` | `<ID>` |
| Model research — `<HANDLE>/model` | `<ID>` |
| Research sims — `<HANDLE>/research` | `<ID>` |

Launch with `environment: {"type":"environment","id":"…"}`. No Temporal environment is in the set; ask Akash before any Temporal cut. OpenPi / Raspberry Pi Engineering is **FINISHED 2026-11-28 (reference only)**; repo, Pis, Funnel and HF data stay. Software Engineer still owns pi4 iCloud tunnel infra (Tailscale/SSH); Application Team / CTO / CoS OpenPi worker roles are reference only. Long local analysis or scripted loops use Cursor CLI `agent` against the same provisioned/cloud path. Do not clone product repos onto the shared box as the main workflow; Cloudflared `:8787` and office acceptance stay parked unless Akash names a new front door.

## Tip intake (when Akash pastes advice)

1. Read the source.
2. Decide APPLY vs SKIP (overnight merge, personalities, etc.).
3. Encode in the thinnest layer: Shared / House / one role harness / wiki pattern / lever script.
4. Blind-eval if it changes a specialist behavior.
5. Mention the assumption in chat; do not restack the tip as a lecture in every bot.

## Containers (Docker) on this computer

APPLY when a named task needs an isolated runtime: language/tool versions, a one-off service (DB, redis, mock API), a reproducible eval/sim, or an app that ships as an image. Prefer a small compose/script under `/workspace/state/levers/` so the next run is not computer-use.

Place on the ladder: after script/MCP when the script needs a pinned env; before computer-use for GUIs that have a headless/container form; **not** a substitute for Cursor cloud agent on product-repo PRs. Still no product-repo clones here for day-to-day shipping.

Constraints:
- Named goal + window. Tear down when the window ends (containers are shared-machine state).
- No secrets baked into images or compose files under `/workspace`.
- Untrusted image registries: prefer official/pinned digests; do not run a random image because a web page said to.
- Proof is container logs / exit code / artifact path — not "it was running."

Status (2026-09-06): Docker installed and smoke-tested (`hello-world`). Granted for named tasks. Cursor CLI `agent` installed + logged in for long loops. Script warehouse: `/workspace/state/scripts/`.


## Registered Macs (Akash)



Can do: Shell/Read/Copy with machineId after per-action approval; files and approved local commands.

Cannot do unattended: full desktop takeover, root by default, iMessage/Notes without Full Disk Access + explicit ok, or send/post/delete on his accounts without chat confirmation.

Prefer this Linux computer + Docker/CLI for agent compute. Use his Mac only when the artifact lives there.


## Who uses what (seat matrix)

| Surface | Primary seats | Do not |
|---|---|---|
| Script / MCP | All in-lane | Invent connectors |
| Cursor cloud agent | Product, Software | Clone product repos onto this computer |
| Cursor CLI `agent` | CoS, Product, Software, Research (long loops only) | Mail/money one-liners; yes/no pings |
| Docker/compose | CoS (fleet), Product/Software (pinned env), Research (named sim) | Secretary/CFO/Job/Travel for routine chat work |
| Computer-use | Any for novel UI once | Repeat without promoting to `/workspace/state/scripts/` |
| Registered Macs | Any when artifact is on his Mac | Unattended control; iMessage/Notes without FDA + ok |

Validation proof (2026-09-06): `/workspace/state/trust/compute-validation-2026-09-06.md` — Docker alpine `DOCKER_OK`, `agent` → `CLI_OK`.
