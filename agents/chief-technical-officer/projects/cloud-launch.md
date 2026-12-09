# Cloud Launch

Launch Prompt Template for Cloud Coding Agents

It is the single source of truth for the launch prompt. It replaces the older `trust/cloud-launch.md`, and the shared harness and the harness standard each keep one pointer to it. The CTO owns the template, and each seat fills it in.

## Triggers

Launch prompt, cloud agent, plan run, environment id, facts-verified.

## Template fields

| Field | Rule |
|---|---|
| Goal | One sentence stating the outcome. |
| Constraints | Parked actions, account and repository locks, and the environment id that matches the repository. The diff must not contain `.cursor/hooks/state/` or an unrequested edit to `AGENTS.md` (the Continual Learning stop hook would otherwise fire). |
| Context | Only the facts that are needed. No transcript dumps. |
| Steps | Numbered, in the smallest possible units. Validate after each one. |
| Success | Explicit criteria for done. |
| Stop | The condition for stopping and handing off: two failures on the same path. |
| Model | See the model default below. |
| diff | `diff: <tier> why:<signals> facts-verified:<date>` |
| facts-verified | `facts-verified: <date Pacific> by <seat> @ <commit>`. The planner refuses a task that touches deployment without it. |
| pstack | `pstack: /poteto-mode; skills: <names only>`. List skill names only, never versions. Pstack and plugin skills come from the seat's harness. |

## Model default

Every Cursor cloud or CLI agent, whether it works for the owner or for another bot, uses Grok 4.7 with medium reasoning effort, fast mode off and a 256k context. The owner set this default on 2026-12-01.

- At launch, pass the model `grok-4.7` and the model parameters `{"reasoning_effort":"medium","fast":false,"context":"256k"}`. Pass them again on a reply if the tool accepts model parameters there.
- If the owner himself names a different third-party model for one task, follow him, and then restore the default. Another bot's say-so does not count.

## Duplicate launches

Check for an existing pull request or branch before starting a second agent. Stop and hand off after two failures on the same path.

## Re-verify

Check the environment ids against `cloud-environments-2026-09-23.md`, and check the repository head for the facts-verified field.

## Changelog

| Date | Change |
|---|---|
| 2026-10-11 | Created. |
| 2026-10-21 | Added the hook guard to Constraints and plugin skills to the pstack field (see the plugin integration document). |
| 2026-10-21 | Proof of a build or deploy must come from the source, never from email (decision of the owner, recorded in `build-deploy-sot-2026-10-21.md`). |
| 2026-12-01 | Replaced the earlier Model field with the owner's Cursor default: Grok 4.7, medium effort, fast mode off, 256k context. The owner may name another third-party model for a single task, after which the default is restored. |
