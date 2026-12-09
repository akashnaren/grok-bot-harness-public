# pstack Wiring

pstack Plugin Use, Skill by Skill

The Chief of Staff encodes it, and the CTO's healthcheck module M6 checks that the skill names are present, without versions. It was copied from sections 5.3 to 5.8 of `swe-harness-pstack-plan-v2-2026-10-10.md`, which the owner approved on 2026-10-11. It supersedes the skip and apply verdicts in `pstack-gap.md` wherever they conflict (poteto-mode, architect, interrogate, arena, and how and why).

The owner's decision of 2026-12-01 supersedes the Cursor and cloud model columns in the plan. Every Cursor cloud or CLI agent uses the shared model default (Grok 4.7, medium effort, fast mode off, 256k context). The exception is when the owner himself names another third-party model for a task, after which the default is restored. Another bot's say-so does not count. The pstack skill names and the rigor by tier stay. Do not launch Opus, or any other non-default model, as a Cursor agent.

## Rules in force

These summarize sections 5.1 and 5.2 of the plan.

1. There are two layers, in one order. The authority layer comes first: the shared harness, then the House rules, then the role core, then the project sub-harness, which holds who is responsible, the locks and the proof contract. The workflow layer comes second: the `/poteto-mode` playbooks and the pstack skills. Authority wins (section 5.8).
2. Use pstack by name only. Never write a version, install, update or pin it, and never edit the plugin. The CTO's module M6 catches a missing name, and the CEO adjusts this file. Do not treat `/workspace/pstack-src` as a source of truth.
3. Launch prompts name the skills (`pstack: /poteto-mode; skills: <list>`). If the slash command is unavailable, read the named `SKILL.md` by path. Whether a cloud environment has the plugin enabled is unknown (item U7 of the plan).
4. Rigor scales with the tier. Easy uses the lite path, Medium uses the full path, and Hard uses the full path plus `architect`. The Cursor cloud or CLI model is the shared model default, and not a per-role choice of Opus or Grok.
5. The file `~/.cursor/rules/pstack-models.mdc` must not override the shared model default (owner, 2026-12-01). A backup of the 2026-10-11 copy is at `backups/harness-2026-10-11/pstack-models.mdc.bak-2026-10-11`.

## Section 5.3: Role mapping

Every role uses the shared default model.

| Harness role | pstack role | Notes |
|---|---|---|
| Seat lead ("you own the design, plan, review and verify") | The `poteto-mode` parent chat | The Cursor parent uses the model default. |
| Planner, Medium | `judgment and prose`, as a single task running `architect` lite: a usage-first sketch and an alternate plan | One call, and a plan file of at most one page. |
| Planner, Hard | `architect runners`, with a synthesis by `judgment and prose` | Design twice, because pstack requires at least two structurally distinct candidates. Use a runner from a second model family only if the owner names that model for the task. |
| Planner, Easy | The seat lead, inline | None. |
| Explorer before planning | `how explorer` and `why investigators` | Use `how` over the subsystem, and `why` for regressions, which uses git and issue history. |
| Explainer or synthesizer of prose | `how explainer`, `why synthesizer`, and `reflect` judgment, divergent and synthesizer | Only when those skills run. |
| Code writers | `feature`, `refactoring`, `bug-fix`, `perf-issue`, `hillclimb` and `hardest tasks` | They inherit the parent's model. Do not switch `hardest tasks` to another model. |
| Parallel workers | `swarm workers` | Only for a named run that covers several boards or pull requests. |
| Adversarial review | `interrogate reviewers` | Two reviewers. A second-family model only if the owner names it for the task. |
| Cross-judge pool | `arena cross-judge pool` | Use arena only inside a Hard architect run or a named bakeoff. |
| Skill reflection | `reflect` tooling and judgment | The CTO's healthcheck feeds proposals to the CEO (section 5.7). |

## Section 5.4: Workflow by tier

This is the run-sheet that each launch prompt points to.

| Step | Easy | Medium | Hard |
|---|---|---|---|
| 0. Re-verify the sub-harness | Yes | Yes | Yes, plus a live verification unit |
| 1. Match a playbook. The to-do list copies its steps, and an unused step stays with "skip:" and a reason. | Yes | Yes | Yes |
| 2. Understand | `how`, only if the area is unfamiliar | `how`, with a Grok explorer | `how`, plus `why` for regressions |
| 3. Plan | Inline, as a to-do list | A plan file (`architect` lite) on the default model | Full `architect`, with runners on the default model (a second-family runner only if the owner names one), a plan file, and `figure-it-out` if the work has several phases |
| 4. Prove first | `tdd` when a local test is cheap (all Pi unit tests and the kalshi pytest suite), otherwise say why not | `tdd` and sequencing of verifiable units | The same, plus an opened `show-me-your-work` log |
| 5. Execute | The default model | The default model, unit by unit | The default model, unit by unit. Use `swarm` only for named coverage of each board. |
| 6. Self-checks | `principle-prove-it-works`, and `blast-radius` if the diff touches a shared path | The same, plus `no-comments` | The same, plus `benchmark-checklist` and `principle-explain-the-number` for any performance or latency figure |
| 7. Pull request | `opening-a-pr` (technical-writing, unslop and deslop) | The same | The same |
| 8. Review | A CTO spot check on request | `interrogate` on the default model | `interrogate`, and a CTO re-run if there are Act-on items |
| 9. Evidence | A lite trust card | A trust card | A trust card, with `decisions.tsv` committed or linked |
| 10. Afterwards | None | None | `reflect` when an Andon stop fired or a lesson repeated, with proposals to the CEO |

### Playbooks allowed for each seat

Other playbooks run only when the owner names them.

- **Software Engineer:** feature, bug fix, refactoring, performance issue, hillclimb, runtime forensics (live Pi debugging), investigation, prototype, opening a pull request, multi-phase plan, autonomous run (only with an explicit grant), session pickup and pause safely.
- **CTO:** investigation, eval (for harness and prompt changes), and the `interrogate`, `blast-radius`, `reflect` and `correct` skills.
- **Not enabled:** babysit (the CEO bans polling a pull request every 30 minutes, so it runs on the owner's request only), shipping, autopilot full or stack, orchestrate, worktree cleanup (box hygiene belongs to the CTO's healthcheck and is not a playbook), and visual parity (Product may add it).

## Section 5.5: The trust card

The proof from pstack becomes the trust evidence that the owner sees, in a document called the trust card. There is one file for each Medium or Hard task, and a four-line version for an Easy task. It lives at `/workspace/state/handoffs/<task>/TRUST.md`, and it is linked from the pull request and the handoff reply. The owner reads the header, and everything else is a pointer.

```
TRUST  <task>  <date PT>
diff: <tier> why:<signals>  facts-verified:<date>@<sha>  model: grok-4.7 (or the model the owner named for this task)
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

The pstack artifacts map onto the card as follows.

| pstack artifact | Where it goes |
|---|---|
| The `opening-a-pr` sections (Why, What changed, Scope, Tradeoffs, Blast Radius and Verification) | The body of the pull request. |
| The `show-me-your-work` rows of a TSV file (timestamp, phase, decision, reason, evidence pointer and result) | The Trail line. |
| The `interrogate` buckets (Act on, Consider, Noted and Dismissed, plus an agreement map) | The Review line. |
| The cross-model "Attention" section of `show-me-your-work` | The way a second model family audits the first. |

Evidence pointers must resolve to a commit hash, a pull request number or a file path. A row whose pointer does not resolve is superseded by a new row, and is never edited.

## Section 5.6: How CTO review gates merges

1. The Software Engineer, who owns the pull request, runs `deslop`, `no-comments` and then `interrogate`, as pstack's `opening-a-pr` already prescribes for a subagent that opens a pull request. The reviewers use the shared model default, and a second-family reviewer is used only if the owner names that model for the task.
2. The CTO reads the verdict and not the whole diff. The merge gate requires all of the following:
   - CI is green.
   - The trust card is complete, including the Unproven line.
   - No Act-on item is unresolved. Each is either fixed with a commit or dismissed with a reason the CTO accepts.
   - For a Hard task, the CTO re-runs `interrogate` on the final diff or accepts the owner's run in writing.
   - The `facts-verified` stamp is fresh.
   - No project lock was touched without the lock's owner.

   `interrogate` and the trust card flag quiet cheats: `.skip`, `.only` or fixme markers, fewer assertions, longer timeouts or retries, wider mocks, quarantined tests, and snapshot updates.
3. The CTO writes `Gate: pass` or `Gate: hold` in the trust card. The CTO keeps the blocker and revert decision, and does not edit code or skills.
4. Who merges is unchanged by this plan. The Software Engineer squash-merges kalshi-mcp, once the finance seat has accepted it, and, as is the practice, Pi pull requests. The gate is the precondition. Easy pull requests merge on green CI, the output of the proof and a lite card. The gate does not apply to finance trades on Kalshi, and `interrogate` does not run on trades.
5. After a Pi merge, deploy proof is a second gate (the lesson of pull request 104). A change that is merged and green is not done until the live prove list passes or the fleet is rolled back to a named commit. The report states the commit running on each Pi.

## Section 5.7: Pieces of pstack that were skipped before

| pstack piece | Earlier verdict | Verdict in v2 | Reason |
|---|---|---|---|
| `poteto-mode`, `poteto-agent` | Skip | Adopt (section 5.2) | It is the intended entry point, and the Feature playbook matches the fleet's plan and execute split. |
| `setup-pstack` | Skip | Adopt once | It writes the model rule (section 6). |
| `architect` | Named for Medium-B and Hard | Adopt: full for Hard, lite for Medium | It requires a usage-first design and two candidates, scaled by tier. |
| `arena` | Skip | Adopt inside a Hard `architect` run, and standalone only for a named bakeoff | Phase B of `architect` is an arena. |
| `interrogate` | Named for Hard | Adopt for every Medium and Hard pull request (open decision 2) | It is the trust gate the owner wants. |
| `how`, `why` | Skip (panels) | Adopt, with explorers and explainers on the default model | They ground the work before planning, and `why` handles regressions such as pull request 104. |
| `blast-radius` | Adopt | Adopt (Easy near shared paths, and all Medium and Hard) | It gives one proven safety fact. |
| `tdd` | Adopt | Adopt | All Pi unit tests and the kalshi pytest suite are cheap local paths. |
| `show-me-your-work` | Long runs only | Adopt for Hard tasks, work over an hour, deploys across several boards, and any unattended run | It is the decision trail that the owner reviews. |
| `swarm` | Named run only | Adopt for named per-board coverage, such as "check all three Pis" | Otherwise off. |
| `reflect` | A CTO proposal | Adopt inside the CTO healthcheck after an Andon stop or a repeat, with proposals to the CEO | The Chief of Staff, which is the CEO seat, encodes them. |
| `correct` | A monthly CEO task | Adopt as the monthly mistake-class pass of the CTO's friction module | It turns repeated corrections into structure. |
| `no-comments`, `unslop`, `technical-writing`, `deslop` | Partial | Adopt for code diffs and for pull request, commit and handoff text, but not for the House chat voice | They set the pull request briefing format. |
| `benchmark-checklist`, `principle-explain-the-number` | Performance only | Adopt for any latency, token-rate or eval number | The proof for release 106 shows that claims such as 6.9 seconds against a 2.1-second baseline need a stated limiter. |
| `figure-it-out`, `hillclimb`, `autonomous-run`, `multi-phase-plan` | Skip | Adopt, for Hard tasks and explicit grants | Large or unattended work needs an auditable playbook. |
| `session-pickup`, `pause-safely` | Skip | Adopt | They give a way to resume after box resets (10-08 and 10-10). |
| `create-verification-skill` | Partial | Finished on 2026-11-28 and not run. It was to be adopted later for a Pi `verify-openpi` skill owned by the Software Engineer. | It encodes "drive the real user path". |
| All `principle-*` skills | Skip, citing | Adopt as named leaf reads by tier. `principle-experience-first` stays with Product. | They supply the evidence line in the trust card. |
| `recall`, `teach` | Skip | Skip | The transcript mirror is frozen, and teaching belonged to a retired seat. The same applies to the Team Kit `workflow-from-chats` skill and to Continual Learning. Fleet lessons go only through `feedback-pipeline.md`, and `continual-learning` is the Software Engineer's, writing the repository `AGENTS.md` on request. |
| `babysit`, `shipping`, `autopilot-full` and `autopilot-stack`, `orchestrate` | Skip | Still off | They conflict with the merge and deploy locks and with the CEO's rule against polling pull requests. The owner can grant them per task. |
| `make-bot-ui`, `automate-me`, `bro`, and the setup skill of a personal tool | Skip | Skip | They are not for fleet seats. |
| `ketchup` | Planned | Not adopted by name | It is present in the installed copy (2026-10-21) but not wired. The owner names it to adopt it. |

## Section 5.8: Precedence and conflicts

This is written into the core harness.

- The House rules, the shared harness, the role park lists and the project locks override pstack's autonomy. "Just do it", "use any MCP tool" and "update the team chat without asking" never authorize messaging, merging, deploying, sudo, money or deletion that the harness parks. Reversible in-lane work still proceeds, which matches the principle of never blocking on the human.
- pstack's rule "always pause: deploys" is satisfied for Pi and kalshi host refreshes by the standing practice already granted in the project locks table. Every other deploy, force-push, deletion or customer message pauses.
- If a pstack skill breaks mid-task, fixing it upstream in its own pull request is not the fleet's lane. Note it in the trust card and continue. The CEO decides any change to the wiring.
- The model defaults of pstack (Opus at extra-high effort, and Grok at extra-high effort with fast mode) do not apply. The shared model default applies (Grok 4.7, medium effort, fast mode off, 256k context), unless the owner himself names another model for that task.
