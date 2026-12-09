# Trust before scale

A ladder of trust, from reading and reporting up to automatic merges and deploys, with the proof required at each level.

Akash's graph: trust climbs steep from 1 to ~20 seats, then flattens into hundreds/thousands. Adding bots without verification is the plateau. Auto-PR and auto-deploy stay later privileges.

Source of the machinery: Cursor `plugins` repo, especially **pstack** (<PERSON> / poteto), plus **orchestrate**, **continual-learning**, **cursor-team-kit**, **thermos**, **<PERSON>-loop**, **teaching**. Not copied as a personality. Copied as enforcement.

## Ladder (all seats)

| Level | What is allowed | Proof required | Who |
|---|---|---|---|
| T0 | Read, draft, report | Named source or "unreadable" | Default |
| T1 | Act on reversible work | Real artifact, not self-report | Specialist in its lane |
| T2 | Open a PR / send a parked draft | Independent check of the artifact | Cloud agent + CoS |
| T3 | Merge | Akash, after T2 holds | Parked |
| T4 | Auto-merge / auto-deploy | Eval suite green + written grant | Not granted |

Money, send, delete, sign, plugin install stay T0 unless named in the CoS chat.

## Before work starts (pathways)

1. Name the playbook (investigation, bug, feature, report, eval, babysit). Copy its steps. Silent skip is not allowed.
2. Name the proof. Diff, screenshot, live drive, official balance, or the check that would fail if the work is fake.
3. Name the window. One hour on one project unless Akash names longer. Cloud agents take repo work. Do not clone onto this computer.
4. Name the constraints. Types, tests, directory, deps, parked verbs. If a class of PR comment already happened, the next run uses the structural fix, not a reminder.

## After a miss (encode, don't lecture)

From pstack `principle-encode-lessons-in-structure`: if the same instruction is written a second time, encode it as a lint, type, script, or harness check, then delete the lecture. Strongest rung that fits: unrepresentable type, then CI/lint, then helper, then runtime check, then prominent example.

CoS owns routing that loop. Specialists do not load the wiki.

## Evals

See `/workspace/state/evals/playbook.md`. Candidates stay **blind**. Do not tell them they are being evaluated. That is pstack eval.md, not optional flavor.

## Non-coding seats

Same ladder. A seat's proof is a live page, thread or connector read, never a remembered or invented figure.

## Cloud agents

Repo work: Cursor cloud agent with the proof in the launch prompt. Orchestrate-style fan-out is for a standing multi-PR program, not a one-session task. Do not merge. Do not land overnight stacks unless Akash grants T4.

## What we are not copying

- poteto's default model panel
- Autopilot-full merge-while-you-sleep
- <PERSON> Slack triage
- Comment Sicko as a personality
- <PERSON> loops with unlimited iterations

## Stolen mechanisms (not personalities)

From first-party Cursor plugins, mapped onto this fleet. Plugin install is still parked.

- Planner does not code. Worker is isolated. Verifier does not edit product files. Structured handoff is the only API between seats. Chat is a mirror, not the source of truth (`/workspace/state/` plus GitHub issues).
- Verifier verdict is one of: `live-ui-verified` | `unit-test-verified` | `type-check-only` | `verifier-blocked` | `verifier-failed`. For reports: `VERIFIED` | `NOT VERIFIED` | `INCONCLUSIVE`. Never promote `blocked` or a self-report to verified.
- Re-run numbers at the coordinator. Do not trust a specialist's score if it can drift.
- After two failed retries on the same spawn, abandon. Stop starting new work on a bad plan (Andon).
- Memory: at most 12 durable bullets per profile section. Cadence, not every turn. No confidence tags. One-offs stay out.
- Any self-loop needs a max iteration count. A completion phrase without an independent check is not done.
- Fleet CLIs and scripts: non-interactive flags, idempotent, dry-run, example-on-error. No menus.
- Review: two independent passes, overlap weighted more. Diff-scoped. Do not cry wolf.
- Repo "agentable?" is a workspace score, not a merge gate.

## Naming (do not collide)

- pstack "orchestrate" playbook = one coordinator chat. Cursor "orchestrate" plugin = cloud-agent tree. We use cloud agents for repo work and this CoS chat as coordinator. Do not run both planners.
- deslop = code. unslop = prose.
- pstack `/teach` = explain a change. teaching plugin = human courses. Ignore the latter.

## Not granted

Overnight land-even-if-CI-flakes (playbooks exist in installed pstack; still not granted). Autopilot-full merge. Slack <PERSON>. <PERSON> unlimited loops. Thermos as auto-merge.

Status: pstack plugin installed 2026-09-01. Merge/deploy still parked.
