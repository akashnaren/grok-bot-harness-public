# Feedback pipeline

How a correction becomes a lasting change to a rule, skill, route or routine.

Not weight fine-tuning. Fleet learns like FSD: **interventions** (friction) → **clips** (evidence packs) → **policy update** (harness/skill/routing/routine patch) → **shadow validate** → keep or roll back.

SoT for learning. Tables elsewhere **point** here.

## Analogy
| FSD | Fleet |
|---|---|
| Intervention / disengage | Akash correction, friction quote, Andon, wrong owner |
| Training clip | Row in `feedback/log.tsv` + evidence under `feedback/interventions/` |
| Neural net update | Harness / skill / routing / routine rewrite |
| Safety envelope | Parked verbs, money locks, account ids — **never auto** |
| Shadow / replay | Next routine fire or blind organic check |
| Fleet training night | Fri: workforce review → harness optimize consumes open interventions |

## Who owns what
| Step | Owner |
|---|---|
| Capture miss | Any seat → append log + hand CoS |
| Label + train pack | **CoS** |
| Auto-encode (High) | **CoS** same day or Fri train night |
| Propose-only (Low / safety) | CoS → Akash widget |
| New bot / exclusive lane | CTO designs (census first); CoS harness |
| Routine efficacy flags | CTO (healthcheck M2); CoS encode |
| Blind validate | CoS rubric; candidate blind |
| Safety / money / park changes | **Akash only** |

## Pipeline
```
Perceive  — friction sources (below)
    │
Judge   — class + confidence tier (auto vs ask)
    │
Act     — encode strongest fit OR propose
    │
Feedback — validate next run; keep if cheaper/safer else roll back
```

### 1. Capture (intervention)
One line in `/workspace/state/feedback/log.tsv`:
`ts | seat | expected | actual | class | encode_path | status`

Optional pack: `/workspace/state/feedback/interventions/YYYY-MM-DD-<slug>.md`
(expected, actual, evidence quotes, candidate patch, confidence).

**Sources (training data):**
| Source | Cadence | Path / owner |
|---|---|---|
| CTO healthcheck M3 (friction; transcripts only if corpus live, else BLIND once) | Mon 08:49 PT | `handoffs/cto-healthcheck-*` (old: `feedback/transcript-health-*`) |
| CTO healthcheck M2 (routine efficacy + single responsibility) | Mon 08:49 PT | `handoffs/cto-healthcheck-*` (old: `trust/routine-healthcheck-*.md`) |
| Workforce review | Fri 7:26pm PT | chat + handoffs |
| Live correction | on event | chat → log |
| `diff:` / bad model pick | on event | handoffs |
| Andon / Stuck→route miss | on event | handoffs |
Plugin chat-miners (Continual Learning, Team Kit `workflow-from-chats`, pstack `automate-me`) are not training sources and never write `workflows/`, skills or bot memory; repo `AGENTS.md` = Software on ask (pstack-wiring §5.7).

### 2. Classify
| Class | Meaning |
|---|---|
| one-off | Log wiki note; no skill unless pattern forms |
| recurring | ≥2 same miss or same instruction restated |
| wrong-owner | Routing edge + handoff |
| new-ability | Ladder below |
| waste | Routine quiet/coarsen/kill rewrite |

### 3. Confidence → act (autonomy)
| Tier | Criteria | Act |
|---|---|---|
| **High — AUTO** | recurring ≥2 **or** same fix already proposed once + clear owner; patch is thin (harness one-liner, quiet-rule, coarsen, routing edge, CU→script ≥2); **not** safety | Patch now; status=`encoded`; brief Akash after validate (or Fri digest) |
| **Med — AUTO soft** | One strong evidence + clear owner; no safety | Patch + one-line notice to Akash |
| **Low — ASK** | New bot, merge/cut seats, plugin install, unclear owner, novel ability | Widget; wait yes |
| **Safety — NEVER AUTO** | Parked verbs, money move, account locks, Delete-agent, personal Gmail send, Agentic trade caps | Akash only |

### 4. Encode (strongest fit)
wiki pattern PROBLEM+ROOT+FIX → harness one-liner (prefer Shared/House) → script/check → routine rewrite → new bot only if standing + no seat (CTO new-bot).

### 5. Validate
- Name proof **before** done
- Next fire or blind organic when behavior changed
- Keep only if cheaper/safer; else roll back skill (wiki stays)
- Log status: `encoded` | `validated` | `rolled-back` | `propose`

### 6. Close
Tell Akash once (or Fri train digest). Delete the lecture.

## New ability ladder
1. Thin skill/harness patch on existing seat → CoS (AUTO if High)
2. Standing + cadence → routine on that seat (AUTO quiet/coarsen; ASK create standing)
3. No exclusive lane → new bot (ASK)
4. Never invent bot for one-shot

## Training night (Friday)
| Order | Routine | Does |
|---|---|---|
| 1 | Workforce review 7:26pm | Ingest week's interventions; top misses; **apply High/Med AUTO**; ASK widget for Low/Safety; roster keep/park proposals only |
| 2 | Harness skill optimize 4:15pm *(before or same Fri window — if both fire, optimize consumes open `encoded`/`propose` packs + Neural judgment bar)* | Patch workflows from train packs; score real-world decision quality; scorecard under handoffs |

Note: optimize fires earlier Fri afternoon; workforce evening. Optimize still pulls open log rows; workforce closes the week + roster asks.

## Files
| File | Role |
|---|---|
| `/workspace/state/feedback/log.tsv` | Intervention index |
| `/workspace/state/feedback/interventions/` | Clip packs |
| `/workspace/state/feedback/training-runs/YYYY-MM-DD.md` | Fri train digest |
| `/workspace/state/wiki/patterns/` | Encoded patterns |
| `/workspace/state/trust/routing-graph.json` | Owner edges |
| `/workspace/state/trust/validation-pipeline.md` | Blind check |
| `/workspace/state/handoffs/harness-skill-optimize-*.md` | Fri optimize scorecard |

## How Akash gives feedback (low curve)
- "Wrong owner: X should do Y" → routing (often AUTO)
- "Never do Z again" → House/Shared park (**ASK** if new park)
- "When A, do B" → skill/routine (AUTO if recurring)
- "New bot for …" → CTO new-bot (**ASK**)

One correction → one encode. You should not re-explain the same miss.

## Discovery loops
| Loop | Cadence | Auto? |
|---|---|---|
| CTO healthcheck M3 (friction) | Mon 08:49 PT | High/Med AUTO encode; Low propose |
| CTO healthcheck M2 (routines) | Mon 08:49 PT | findings card to owner; removals → CoS then Akash; new-bot ASK |
| Workforce review | Fri ~5pm (merged into team reports 2026-10-14) | Train night close + ASK widget |
| Harness optimize | Fri 4:15pm | Consume packs; Neural judgment score |
| After-miss encode | on event | High AUTO same day |

Computer-use warehouse: `/workspace/state/scripts/` — promote ≥2 UI paths; never invent metrics.


Update 2026-10-11 (Akash-approved rollout): the CTO owns ALL healthchecks as one weekly run (`cto-healthcheck`, modules M1-M7, Fri 09:13 PT + on event; **superseded 2026-10-19 (Akash): Mon 08:49 PT `routine-healthcheck` = full M1-M8 (M8 added 2026-10-17); Fri 09:13 PT `cto-tech-status` = tech status only**); CTO produces findings, CoS encodes (`/Executive/train`); the two old healthcheck skills are superseded by `cto-healthcheck` (pointer stubs, never deleted).