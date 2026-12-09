# Fleet architecture index

Map of the layers of the system, the seats, the channels they use and where each rule document fits.

Machine routing: `routing-graph.json`. **Folder duties:** `responsibility-tree.md`. Human: this file + `routing-graph.md`.

## Layer stack (every live seat)
```
Shared agent harness
  → House rules
    → Report memo (when writing to Akash)
      → ONE role harness
```
Specialists do **not** load wiki, pstack skill dump, or sibling roles.

## Live seats (nodes)
| Seat | Role harness | Room | Primary sources |
|---|---|---|---|
| Chief of Staff | chief-of-staff-harness | All Hands | routing, harnesses, wiki, trust |
| Executive Secretary | secretary-harness | All Hands | Grok Bot inbox, Gmail read+draft+calendar |
| Profile Engineer (ex Profile Engineer) | profile-assistant-harness | All Hands | public profiles, personal site |
| Product Engineer | product-engineer-harness | All Hands | Temporal issues |
| Software Engineer | software-engineer-harness | All Hands | cloud agent PRs |
| Integration Engineer | integration-engineer-harness | All Hands | named API → MCP+skills plugin |
| Research Advisor | research-advisor-harness | All Hands | open problems as memos, harness-iface, ideas-radar |
| CTO (ex Task Controller; one seat) | cto-harness + design-a-grok-bot + cto-healthcheck | All Hands | merge gate, ALL healthchecks, new bots |
| Storage Engineer | storage-engineer-harness | All Hands | disk execute (approved items only) |

## Retired seats (do not recreate)

## Study-only harnesses (no live seat)
Study-only and retired harness files exist for a few seats; do not route there and do not recreate without the owner's yes.

## Channels (updated 2026-12-01)
| Channel | id | Members |
|---|---|---|
| All Hands | `<ID>` (old numeric `<ID>`) | all seats; only group chat |

Removed 2026-12-01: Executive Team, Application Engineering Team, Operations Team, Finance Team. Anything one bot says to all bots goes in All Hands.


## Trust doc map
| Doc | Purpose |
|---|---|
| responsibility-tree.md | folder layout of every duty (owner/coordinator/proof) |
| routing-graph.json | programmatic triage edges + `responsibilities[]` |
| validation-pipeline.md | E2E gates + Andon |
| feedback-pipeline.md | correction → encode → validate |
| scripts/ | computer-use → script warehouse |
| harness-bar.md | standard role harness shape |
| skill-maintain.md | CoS maintain pass |
| usage-balance.md | cheapest surface ladder |
| security-validation.md | untrusted data |
| pstack-gap.md / pstack-reconcile-*.md | APPLY vs SKIP study (pstack-gap SUPERSEDED-BY `pstack-wiring.md`) |
| evals/playbook.md | blind checks |
| pstack-wiring.md | pstack by name, role mapping, trust card, merge gate, precedence (SoT) |
| INDEX.md | owner/purpose/last-verified for every trust doc |

## How to template a new ability
1. Draw node (seat or source) + edge (signal → owner) in routing-graph.
2. Pick encode rung: skill patch → routine → new bot.
3. Name proof + alternate plan.
4. Validate once (blind if behavior change).
5. Akash sees result after validation only.

## Mermaid (overview)
```mermaid
flowchart TD
  Akash --> CoS
  CoS -->|classify| Graph[routing-graph]
  Graph --> Secretary
  Graph --> Travel
  Graph --> Job
  Graph --> Profile
  Graph --> CFO
  Graph --> Product
  Graph --> SWE[Software Engineer]
  Graph --> Research
  Graph --> Startup
  Graph --> TC[Task Controller]
  Feedback[feedback-pipeline] --> Wiki
  Wiki --> SkillPatch[Shared/House/role]
  SkillPatch --> Blind[blind validate]
  Blind --> Akash
  TC --> Routines
  CoS --> Harnesses
```

## All Hands
Only group chat (Akash 2026-12-01). Anything one bot says to all bots goes here. Id `<ID>` (old numeric `<ID>`). The 6-seat cap and subgroup rooms are retired.

## Box disk health (2026-09-16)
Script `/workspace/state/scripts/box-disk-health.sh` + Monday CoS routine. Thresholds 70/80/90. Safe cleans only.

## Google MCP (2026-09-22)
Docs / Sheets / Slides MCP live (`user-Google-docs`, `user-Google-sheets`, `user-Google-slides` + `--secondary`). Prefer MCP over computer-use/CDP for content. Drive still for file ops. Tracker cells → Sheets **default** (secondary 403). Inventory: `google-mcp-map-2026-09-22.md`.

## Raspberry Pi Engineering (2026-09-28 role lock)
Repo `<HANDLE>/raspberry-pi-fun` — mesh / `pi-pair/` only; <PROJECT> retired. Day-to-day: Product board/specs; Software mesh/Tailscale/SSH/deploy; status in All Hands. CTO = plan / Akash tech status / merge / deploy / blockers only — not Pi POC worker. CoS cadence: Mon/Wed App Pi sync kick (deleted 2026-10-14). CTO tech-status Mon/Wed/Fri — ASK restore vs retire (automation absent 2026-09-28). Env `<ID>`. Fishbowl/FishBowl = history aliases only.


## Update 2026-10-11 (Akash-approved rollout)
CTO tech-status is **Friday 09:13 PT only** (module M1 of `/Executive/healthchecks`); the "Mon/Wed/Fri — ASK restore vs retire" note above is superseded. Pi PR squash-merge is allowed only under the gated sentence in CONTINUITY 2026-10-11 (kalshi-mcp exception unchanged). Harness shape: core ≤100 + `/workspace/state/<bot>/projects/` sub-harnesses + `/workspace/state/<bot>/INDEX.md` (growth rule in Shared).

## CEO operating model (2026-09-22)
Head of fleet. Leadership via All Hands + Fri reports. Specialist project chat in All Hands. CEO routines = cadence + dispatch; not implement.
