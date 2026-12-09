# Trust Before Scale

Trust Ladder From Reading and Reporting to Automatic Merges and Deploys

The owner's graph shows trust climbing steeply from 1 to about 20 seats, and then flattening out into hundreds or thousands. Adding bots without verification leads to that plateau. Automatic pull requests and automatic deploys stay as later privileges.

The machinery comes from the Cursor `plugins` repository, especially **pstack** and the **orchestrate**, **continual-learning**, **cursor-team-kit**, **thermos** and **teaching** plugins. The fleet copies their enforcement, not their personalities.

## The ladder

The ladder applies to every seat.

| Level | What is allowed | Proof required | Who |
|---|---|---|---|
| T0 | Read, draft and report. | A named source, or a note that it was unreadable. | The default |
| T1 | Act on reversible work. | A real artifact, not a self-report. | A specialist, within its lane |
| T2 | Open a pull request or send a parked draft. | An independent check of the artifact. | A cloud agent and the Chief of Staff |
| T3 | Merge. | The owner, after T2 holds. | Parked |
| T4 | Merge or deploy automatically. | A passing eval suite and a written grant. | Not granted |

Money, sending, deleting, signing and installing plugins stay at T0 unless the owner names them in the Chief of Staff's chat.

## Before work starts

1. Name the playbook: investigation, bug, feature, report, eval or babysit. Copy its steps. Skipping a step silently is not allowed.
2. Name the proof: a diff, a screenshot, a live drive, an official balance, or the check that would fail if the work were fake.
3. Name the window: one hour on one project unless the owner names longer. Cloud agents take repository work, and nothing is cloned onto this computer.
4. Name the constraints: types, tests, the directory, dependencies and parked actions. If a class of pull request comment has already come up, the next run uses the structural fix and not a reminder.

## After a miss

Encode the fix and do not lecture. This follows the pstack principle of encoding lessons in structure: if the same instruction is written a second time, encode it as a lint, a type, a script or a harness check, and then delete the lecture. Use the strongest option that fits, in this order: a type that cannot represent the mistake, a CI or lint check, a helper, a runtime check, and a prominent example.

The Chief of Staff owns routing this loop. Specialists do not load the wiki.

## Evals

The playbook is `/workspace/state/evals/playbook.md`. Candidates stay blind, and they are not told they are being evaluated. This comes from the pstack eval document and is not optional.

## Seats that do not code

The same ladder applies. A seat's proof is a live page, a thread or a connector read, and never a remembered or invented figure.

## Cloud agents

Repository work goes to a Cursor cloud agent, with the proof written into the launch prompt. Fan-out in the style of the orchestrate plugin is for a standing program of several pull requests, not for a one-session task. Do not merge. Do not land overnight stacks of changes unless the owner grants T4.

## Mechanisms adopted

These mechanisms come from the first-party Cursor plugins and are mapped onto this fleet. Installing the plugins is still parked.

- The planner does not code. The worker is isolated. The verifier does not edit product files. A structured handoff is the only interface between seats. Chat is a mirror and not the source of truth, which is `/workspace/state/` plus GitHub issues.
- A verifier's verdict is one of `live-ui-verified`, `unit-test-verified`, `type-check-only`, `verifier-blocked` or `verifier-failed`. For reports it is `VERIFIED`, `NOT VERIFIED` or `INCONCLUSIVE`. A blocked result or a self-report is never promoted to verified.
- The coordinator re-runs numbers. Do not trust a specialist's score if it can drift.
- After two failed retries on the same spawn, abandon it. Stop starting new work on a bad plan (the Andon rule).
- Memory holds at most 12 durable bullets per profile section. It is updated on a cadence, not every turn, has no confidence tags, and leaves one-offs out.
- Any self-loop needs a maximum iteration count. A completion phrase without an independent check does not mean the work is done.
- Fleet command-line tools and scripts use non-interactive flags, are idempotent, support a dry run, and show an example on error. They have no menus.
- Reviews make two independent passes, and overlap is weighted more. They are scoped to the diff and do not raise false alarms.
- A repository's "agentable" rating is a workspace score and is not a merge gate.

## Names that must not be confused

- The pstack "orchestrate" playbook means one coordinator chat. The Cursor "orchestrate" plugin means a tree of cloud agents. The fleet uses cloud agents for repository work and the Chief of Staff's chat as the coordinator. Do not run both planners.
- `deslop` is for code and `unslop` is for prose.
- The pstack `/teach` explains a change. The teaching plugin is for human courses and is ignored.

## Not adopted

- The default model panel of pstack.
- The fully autonomous mode that merges while the team sleeps.
- Slack triage.
- Comment Sicko as a personality.
- Loops with unlimited iterations.
- Thermos as an automatic merge.
- Landing changes overnight even if CI is flaky. The playbooks exist in the installed pstack, and this is still not granted.

## Status

The pstack plugin was installed on 2026-09-01. Merging and deploying are still parked.
