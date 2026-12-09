# Kalshi MCP

Kalshi MCP Plugin Implementation

The facts come from plan v2, section 3b. The Integration Engineer owns the packaging side, which this document only points to. The finance seat accepts changes that affect trading. The environment id matches `cloud-environments-2026-09-23.md`.

## Triggers

Kalshi MCP, the kalshi-mcp repository, the `user-kalshi-readonly` server, SAFE_MODE, and the tool list.

## Facts

These facts were last verified on 2026-10-10 at 11:35 pm Pacific by an executor, against kalshi-mcp at commit `1ce6d72` (repository and API only). The Software Engineer owns the project.

| Fact | Value | Source |
|---|---|---|
| Default branch head | `1ce6d72`, "Honor ticker lookup, decision enums, and state attestation (#13)", merged 2026-10-06 at 12:11 am Pacific. | GitHub |
| Merged in the last 14 days | Pull request 13 (10-06); 12, a slower 429 backoff and a `/markets` throttle (10-01); 11, honoring a longer Retry-After (10-01); 10, surfacing a nested Kalshi HTTP error (10-01); 9, a decision ledger, statistics and a liquid `list_markets` (09-30); 8, harness gates and series fees (09-28); 6, a rate limit and key-id path authentication (09-28); and earlier pull requests 1, 4 and 5 (09-28). | GitHub |
| Open pull request | Pull request 7, "Pass KALSHI_API_KEY_ID_PATH through plugin mcp.json". It has been open since 2026-09-28 (12 days), changes +2 and -1 lines, and its description reports 75 passing tests. Pull requests 2 (confirm-gated trade tools) and 3 were closed without merging. | GitHub |
| Tool list | With `KALSHI_SAFE_MODE=1`, the fleet default, the server offers 8 tools: `exchange_status`, `list_markets`, `find_best_bets`, `append_decision`, `summarize_decisions`, `cash_or_positions`, `fe_routine` and `list_open_orders`. With `KALSHI_SAFE_MODE=0` it adds `place_order`, `cancel_order`, `amend_order` and `decrease_order`, for 12 tools in total. Each of these four needs `confirm:true` and respects caps. Only the trading host sets the value to 0. The plugin `kalshi-readonly` is at version 0.3.0 and is not on the Marketplace. | README on main |
| Correction to version 1 | Version 1 called this "read-only v1". The repository name ends in "-readonly-fleet", but it contains confirm-gated trade tools hidden behind SAFE_MODE. The Software Engineer still never places, cancels or amends orders and never sets confirm. | README and the Software Engineer harness |
| Tests | `pytest`, which needs `requirements-dev.txt`. The Node entry point builds with `npm run build`. | README |

## Locks

These locks come from the Software Engineer harness and the responsibility tree.

- The Software Engineer implements the change, runs the soft prove, and squash-merges pull requests that are green and accepted by the finance seat.
- The Software Engineer refreshes the trading host with `SAFE_MODE=0` and never sets it to 1 on the trading host.
- The Software Engineer tells the finance seat about trade changes and the Integration Engineer about plugin syncs. There is no Marketplace publishing.

## Prove

- Under `SAFE_MODE=1`, a no-network list check must include the six read tools by name and omit the four order tools.
- After a refresh of the trading host, `tools/list` must include all 12 tools, and stderr must show `safeMode=off`.

## Difficulty override

Any change near the order tools, caps, SAFE_MODE, authentication or key handling is Hard. Opus plans it, and `interrogate` is mandatory.

## Re-verify

Before every task, list the commits and open pull requests on the kalshi-mcp repository, read the tool table in the README, and compare the count from `registered_tools()`. The count is 8 under SAFE_MODE=1 and 12 on the trading host.

## Unknowns

The live state of the trading host (its SSH and host were not read), whether pull request 7 is still wanted (main already has path authentication in `b955c37`), and whether the finance seat accepted pull request 13.

## Build and deploy source of truth

The CTO approved this section on the owner's instruction of 2026-10-21.

- **Build:** the GitHub Actions workflow `test.yml` runs pytest on every push and pull request. Read it through the GitHub tools `list_check_runs_for_ref` and `list_workflow_runs`. The last run on main succeeded on `1ce6d72` (2026-10-06). There is no continuous deployment.
- **Deploy:** the Software Engineer refreshes the box host at `/home/box/mcp/kalshi-mcp-main`. It is a `git archive` without a `.git` directory. A `DEPLOYED_SHA` file in that directory records the deployed commit. It is written on each refresh and did not exist yet when this section was added. The deployment is confirmed when the `user-kalshi-readonly` server lists 12 tools and stderr shows `safeMode=off`.
- **Last host commit on record:** `1ce6d72`, noted in `/workspace/state/kalshi/soft-prove-2026-10-06-pr13.md`.
- A merge is not done until the commit on the host equals the merge commit. Never use email as the signal.

## Deployment history

Each refresh ran `scripts/refresh-host.sh` after a dry run, and none of them placed an order.

| Date | Change |
|---|---|
| 2026-10-21 | Pull request 14 was squash-merged and the host was refreshed (121 tests passed, 15 skipped). The live server was not restarted at first, because no restart tool was available, so it still ran the old code. A fresh stdio instance of the new build reported 12 tools. Later that day the stale processes were stopped and the servers restarted, and the live `exchange_status` reported the new build. A restart alone does not respawn stdio servers after a refresh. The old processes must be stopped first. |
| 2026-10-21 | Pull request 15 was squash-merged and the host was refreshed from a temporary worktree (121 passed, 20 skipped). The live build reported 12 tools. The live attestation showed as expired on 2026-10-20. The CTO noted that an empty `.refresh.lock` is left behind when a race refuses a refresh. |
| 2026-10-22 | After a fleet restart, `user-kalshi-readonly` failed to load and showed 0 tools, although the server ran fine by hand. With the owner's approval it was uninstalled and added again. It then connected with 12 tools. The connector's custom instructions were lost, and the trading seat was asked to set them again. |
| 2026-11-11 | Pull request 16 was merged on the owner's instruction and the host was refreshed (147 passed, 20 skipped). The live build reported 14 tools, which adds `shard_balances` and `transfer_between_shards`. No order or transfer calls were made. Queued follow-ups: a category filter by series category, keeping strike fields, and renaming `close_time` to `resolves_at`. |
| 2026-11-30 | Pull request 18 was squash-merged and the host was refreshed (151 passed, 20 skipped, matching CI at 169 passed and 2 skipped). The primary host respawned with `KALSHI_SAFE_MODE=0`, and the live build reported 14 tools, including the four order tools. This change only updated wording, from the finance seat's old title to its current one. The tool name `fe_routine` is unchanged. |
