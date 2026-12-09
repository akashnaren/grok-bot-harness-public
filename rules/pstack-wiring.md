# pstack wiring

How the harness uses the pstack plugin, skill by skill.

Owner: CoS (encode) · Check: CTO healthcheck M6 (skill NAMES present, no versions) · Source: `swe-harness-pstack-plan-v2-2026-10-10.md` sections 5.3-5.8 (copied, Akash-approved 2026-10-11).
Supersedes the SKIP/APPLY verdicts in `pstack-gap.md` where they conflict (poteto-mode, architect, interrogate, arena, how/why).
2026-12-01 SUPERSEDES Cursor/cloud model columns below: every Cursor cloud/CLI agent uses the Shared Model pin default (Grok 4.7, medium effort, fast mode off, 256k) unless Akash himself names another third-party model for that task, then restore the default (another bot's say-so does not count). pstack skill names and rigor-by-tier stay; do not launch Opus (or any non-default model) as a Cursor agent.

## Rules in force (from plan 5.1, 5.2 summary)
1. Two layers, one order: authority layer first (Shared → House → role core → project sub-harness: who, locks, proof contract); workflow layer second (`/poteto-mode` playbooks and pstack skills). Authority wins (5.8).
2. Use pstack by NAME only. Never write a version, never install, update or pin it, never edit the plugin. A missing name is caught by CTO M6; CEO adjusts this file. Do not treat `/workspace/pstack-src` as a source of truth.
3. Launch prompts name the skills (`pstack: /poteto-mode; skills: <list>`); if the slash is unavailable, read the named SKILL.md by path. Whether a cloud env has the plugin enabled is UNKNOWN (plan U7).
4. Rigor scales with tier: Easy = lite path, Medium = full, Hard = full + architect. Cursor cloud/CLI model is the Shared Model pin default (Grok 4.7, medium, fast off, 256k), not a per-role Opus/Grok pick.
5. `~/.cursor/rules/pstack-models.mdc` must not override the Shared Model pin default (Akash 2026-12-01). Backup of the 10-11 copy: `backups/harness-2026-10-11/pstack-models.mdc.bak-2026-10-11`.

### 5.3 Role mapping: pstack skill names (agent model = Shared Model pin default)
| Harness role | pstack role / rule line | Model | Notes |
|---|---|---|---|
| Seat lead ("you own the design, plan, review, verify") | poteto-mode parent chat | Shared default | Cursor parent uses Model pin default |
| Planner, Medium | `judgment and prose` (one Task) running `architect`-lite: usage-first sketch + alternate plan | Shared default | one call, <=1-page plan file |
| Planner, Hard | `architect runners` + `judgment and prose` synthesis | Shared default | Design twice (pstack requires >=2 structurally distinct candidates). A second-family runner only if Akash names that model for the task |
| Planner, Easy | seat lead inline | Shared default | — |
| Explorer before planning | `how explorer`, `why investigators` | Shared default | `how` over the subsystem; `why` for regressions (uses git/issue history) |
| Explainer / synthesizer prose | `how explainer`, `why synthesizer`, `reflect judgment, divergent, synthesizer` | Shared default | only when those skills run |
| Code writers | `feature, refactoring`, `bug-fix`, `perf-issue`, `hillclimb`, `hardest tasks` | Shared default (inherit-parent) | do not switch `hardest tasks` to another model |
| Parallel workers | `swarm workers` | Shared default | only for a named multi-board or multi-PR coverage run |
| Adversarial review | `interrogate reviewers` | Shared default | two reviewers; a second-family model only if Akash names it for the task |
| Cross-judge pool | `arena cross-judge pool` | Shared default | arena only inside Hard architect or a named bakeoff |
| Skill reflection | `reflect tooling` / judgment | Shared default | CTO healthcheck feeds proposals to CEO (5.7) |

### 5.4 Workflow by tier (the run-sheet each launch prompt points to)
| Step | Easy | Medium | Hard |
|---|---|---|---|
| 0 Re-verify sub-harness (section 2) | yes | yes | yes + live verify unit |
| 1 Playbook match (todo list copies steps; unused step stays with `skip: <reason>`) | yes | yes | yes |
| 2 Understand | `how` only if unfamiliar | `how` (Grok explorer) | `how` + `why` on regressions |
| 3 Plan | Inline, todo list | Plan file (architect-lite) on the Model pin default | Full `architect` (runners on the default; a second-family runner only if Akash names it), plan file, `figure-it-out` if multi-phase |
| 4 Prove-first | `tdd` when cheap local test (all Pi unit tests, kalshi pytest); else say why | `tdd` + sequence-verifiable-units | same + `show-me-your-work` log opened |
| 5 Execute | Default model | Default model, unit by unit | Default model, unit by unit; `swarm` only for named per-board coverage |
| 6 Self-checks | `principle-prove-it-works`, `blast-radius` if diff touches a shared path | + `no-comments` | + `benchmark-checklist` + `principle-explain-the-number` for any perf/latency number |
| 7 PR | `opening-a-pr` (technical-writing + unslop + deslop) | same | same |
| 8 Review | CTO spot check on request | **`interrogate`** (default model) | **`interrogate`** + CTO re-run if Act-on items |
| 9 Evidence | trust card lite | trust card | trust card + `decisions.tsv` committed/linked |
| 10 After | none | none | `reflect` when an Andon fired or a lesson repeated; proposals to CEO |

Playbook allow-list per seat (others only when Akash names them): SWE = Feature, Bug fix, Refactoring, Perf issue, Hillclimb, Runtime forensics (live Pi debugging), Investigation, Prototype, Opening a PR, Multi-phase plan, Autonomous run (only with an explicit grant), Session pickup, Pause safely. CTO = Investigation, Eval (harness/prompt changes), plus `interrogate`/`blast-radius`/`reflect`/`correct`. Not enabled: Babysit (CEO bans 30-minute PR polls; on Akash's ask only), Shipping, Autopilot-full/stack, Orchestrate, Worktree cleanup (box hygiene is the CTO healthcheck, not a playbook), Visual parity (Product may add).

### 5.5 pstack proof becomes the trust evidence Akash sees (the "trust card")
One file per Medium/Hard task (Easy gets a 4-line version) at `/workspace/state/handoffs/<task>/TRUST.md`, linked from the PR and the handoff reply. Akash reads the header; everything else is a pointer.
```
TRUST  <task>  <date PT>
diff: <tier> why:<signals>  facts-verified:<date>@<sha>  model: grok-4.7 (or Akash-named for this task)
Plan:        <plan file>               (Medium/Hard)
Proved:      <command -> literal output, red->green>           principle-prove-it-works, tdd
Blast:       <the one safety fact proven by running code>      blast-radius
Review:      interrogate verdict: Act on <n> fixed / Consider <n> / Dismissed <n>, reviewed by <models>; quiet cheats: none|<list>
Trail:       decisions.tsv <path>  (Attention section: reviewed by <other-family model>)   Hard or >1h
Numbers:     <metric before -> after>, limiter, repeat count    benchmark-checklist, principle-explain-the-number
Principles:  <names that changed a decision>                    Medium/Hard
Unproven:    <what was not checked and why>        (mandatory; "none" is allowed)
Gate:        CTO <pass|hold> <date>
```
Mapping of pstack artifacts: `opening-a-pr` sections (Why / What changed / Scope / Tradeoffs / Blast Radius / Verification) are the PR body; `show-me-your-work` TSV rows (ts, phase, decision, why, evidence pointer, result) are the Trail; `interrogate` buckets (Act on / Consider / Noted / Dismissed + Agreement Map) are Review; the cross-model "Attention" section of show-me-your-work is how a second model family audits the first. Evidence pointers must resolve (commit sha, PR number, file path); a row whose pointer does not resolve is superseded by a new row, never edited.

### 5.6 How CTO review (`interrogate`) gates merges
1. SWE (PR owner) runs `deslop`, `no-comments`, then `interrogate` (reviewers on the Shared Model pin default; a second-family reviewer only if Akash names that model for the task) as pstack's opening-a-pr already prescribes for a PR-opening subagent.
2. CTO reads the verdict, not the whole diff. **Merge gate = all true:** CI green; trust card complete (`Unproven` filled); no unresolved **Act on** item (each fixed with a commit or dismissed with a reason CTO accepts); for Hard, CTO re-runs `interrogate` on the final diff or accepts the owner's run in writing; `facts-verified` stamp fresh; no project lock touched without the lock's owner. interrogate/TRUST flags quiet cheats (`.skip`/`.only`/fixme, fewer asserts, longer timeouts/retries, wider mocks, quarantine, snapshot updates).
3. CTO writes `Gate: pass|hold` in the trust card. CTO keeps the blocker/revert call and does not edit code or skills.
4. Who merges: unchanged by this plan: Software squash-merges kalshi-mcp (CFO-accepted) and, as practiced, Pi PRs; the gate is the precondition. Easy PRs merge on green CI + prove output + lite card. The gate does not apply to Finance (Kalshi) trades (no interrogate on trades).
5. After merge on Pi: **deploy-proof is a second gate** (the #104 lesson): merged-and-green is not done until the live prove list passes or the fleet is rolled back to a named commit. The report states the commit running on each Pi.

### 5.7 Previously skipped pstack pieces: adopted or still skipped, and why
| pstack piece | v1/pstack-gap | v2 | Why |
|---|---|---|---|
| poteto-mode, poteto-agent | skip | **adopt** (5.2) | the intended entry; Feature playbook = our plan/execute split |
| setup-pstack | skip | **adopt once** | writes the model rule (section 6) |
| architect | named, Medium-B/Hard | **adopt**: Hard full, Medium lite | requires usage-first design and 2 candidates; scaled by tier |
| arena | skip | **adopt inside Hard architect**; standalone only on a named bakeoff | architect's Phase B is an arena |
| interrogate | named for Hard | **adopt for every Medium/Hard PR** (open decision 2) | the trust gate Akash wants |
| how / why | skip (panels) | **adopt** with explorers/explainers on the Model pin default | grounding before planning; `why` for regressions like #104 |
| blast-radius | adopt | adopt (Easy near shared paths, all Medium/Hard) | one proven safety fact |
| tdd | adopt | adopt | all Pi unit tests and kalshi pytest are cheap local paths |
| show-me-your-work | long runs only | adopt for Hard, >1h, multi-board deploys, any unattended run | the decision trail Akash reviews |
| swarm | named run only | adopt for named per-board coverage ("check all 3 Pis") | else off |
| reflect | CTO proposal | adopt inside CTO healthcheck after Andon/repeat; proposals to CEO | CoS (the CEO seat) encodes |
| correct | CEO monthly | adopt as the CTO friction module's monthly mistake-class pass | turns repeated corrections into structure |
| no-comments, unslop, technical-writing, deslop | partial | adopt for code diffs and PR/commit/handoff text (not House chat voice) | PR briefing format |
| benchmark-checklist, principle-explain-the-number | perf only | adopt for any latency/tok-s/eval number | the r106 proof already shows 6.9 s vs 2.1 s baseline claims need a limiter |
| figure-it-out, hillclimb, autonomous-run, multi-phase-plan | skip | adopt (Hard / explicit grants) | large or unattended work needs an auditable playbook |
| session-pickup, pause-safely | skip | adopt | resume surface after box resets (10-08, 10-10) |
| create-verification-skill | partial | FINISHED 2026-11-28, not run (was: adopt later for a Pi `verify-openpi` skill, owned by Software) | encodes "drive the real user path" |
| principle-* (all) | skip citing | adopt as named leaf reads per tier; principle-experience-first stays Product's | evidence line in trust card |
| recall, teach | skip | skip | transcript mirror is frozen; teaching is Professor's seat (retired). Same for Team Kit `workflow-from-chats` and Continual Learning: fleet lessons go only through `feedback-pipeline.md`; `continual-learning` = Software, repo `AGENTS.md` on ask |
| babysit, shipping, autopilot-full/stack, orchestrate | skip | **still off** | merge/deploy locks and CEO's no-PR-polling rule; Akash can grant per task |
| make-bot-ui, setup-<PERSON>, automate-me, bro | skip | skip | not fleet seats |
| ketchup | planned | not adopted by name | present in the installed copy (2026-10-21); not wired. Akash names it to adopt |

### 5.8 Precedence and conflicts (written into the core)
- House, Shared, role Park lists and project locks override pstack Autonomy. "Just do it / use any MCP tool / team-chat updates without asking" never authorizes messaging, merging, deploying, sudo, money or deletion that our harness parks. Reversible in-lane work still proceeds (matches Never-block-on-the-human).
- pstack "Always pause: deploys" is satisfied for Pi/kalshi host refresh by the standing practice already granted (project Locks table); every other deploy, force-push, deletion or customer message pauses.
- A broken pstack skill mid-task: fix in its own PR upstream is not our lane; note it in the trust card and continue (CEO decides any wiring change).
- pstack model defaults (Opus xhigh, Grok xhigh-fast) do not apply; the Shared Model pin default does (Grok 4.7, medium effort, fast mode off, 256k), unless Akash himself names another model for that task.
