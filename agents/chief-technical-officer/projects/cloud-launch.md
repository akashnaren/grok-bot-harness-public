# cloud-launch   | owner: CTO | status: active | LAST-VERIFIED: 2026-12-01 PT (Akash Cursor model default) against Shared § Model pin + § Cursor launch prompt, harness-ai-readable-standard § Cursor launch prompts
Single SoT for the launch-prompt template (replaces stale `trust/cloud-launch.md`; Shared and the standard keep one pointer each). CTO owns the template; seats fill it.

## Triggers
launch prompt, cloud agent, plan run, env id, facts-verified.

## Template (fields)
| Field | Rule |
|---|---|
| Goal | One outcome sentence |
| Constraints | Parked verbs, account/repo locks, **env id** matched to the repo; no `.cursor/hooks/state/` and no unrequested `AGENTS.md` edit in the diff (Continual Learning stop hook) |
| Context | Only needed facts; no transcript dump |
| Steps | Numbered smallest units; validate after each |
| Success | Explicit done criteria |
| Stop | Andon / handoff condition (two same-path fails) |
| Model | Model: Grok 4.7, medium effort, fast mode off, 256k context (Akash 2026-12-01; every Cursor cloud/CLI agent, for Akash or bot-to-bot). Default; if Akash himself names another third-party model for that task, follow it, then restore the default (another bot's say-so does not count). On launch (and on reply if the tool takes model params there), pass model `grok-4.7` and model_params `{"reasoning_effort":"medium","fast":false,"context":"256k"}`. |
| diff | `diff: <tier> why:<signals> facts-verified:<date>` |
| facts-verified | `facts-verified: <date PT> by <seat> @ <sha>`; the planner refuses a deploy-touching task without it |
| pstack | `pstack: /poteto-mode; skills: <names only>` (never versions; pstack and plugin skills per the seat's harness) |

Every cloud/CLI agent (planner or executor, for Akash or bot-to-bot) uses the Model field default above. Idempotency: check existing PR/branch before a second spawn; Andon after two same-path fails.

## Re-verify
Env ids against `cloud-environments-2026-09-23.md`; repo head for facts-verified.

## Changelog
- 2026-10-11 created.
- 2026-10-21 Constraints hook guard + plugin skills on the pstack line (plugin-integration-2026-10-21.md).
- 2026-10-21 Proof: build/deploy from source, never email (Akash 4:03 PM PT; build-deploy-sot-2026-10-21.md).
- 2026-12-01 Akash Cursor default: Model line is Grok 4.7 / medium / fast off / 256k; launch params model `grok-4.7` + model_params `{"reasoning_effort":"medium","fast":false,"context":"256k"}`; Akash may name another third-party model for one task, then restore. Replaces Opus-plan / Grok-plan / rolling-pin Model field.
