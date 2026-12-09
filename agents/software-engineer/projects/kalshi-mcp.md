# Kalshi MCP

Implementation of the Kalshi MCP plugin.

Source: plan v2 section 3b. Packaging side: Integration (pointer only). CFO accepts trades-facing changes. Env id below is from the plan (matches `cloud-environments-2026-09-23.md`).

## Triggers
Kalshi MCP, kalshi-mcp, `user-kalshi-readonly`, SAFE_MODE, tool surface.

## Detail (plan v2 3b, verbatim)
`LAST-VERIFIED: 2026-10-10 23:35 PT by executor against <HANDLE>/kalshi-mcp@1ce6d72 (repo/API only)`. Owner Software; env `<ID>`.

| Fact | Value | Source |
|---|---|---|
| Default branch head | `1ce6d72` "Honor ticker lookup, decision enums, and state attestation (#13)", merged 2026-10-06 00:11 PT | GitHub |
| Merged in last 14 days | #13 (10-06 00:11), #12 slow 429 backoff + `/markets` throttle (10-01 16:43), #11 honor longer Retry-After (10-01 16:33), #10 surface nested Kalshi HTTP error (10-01 09:14), #9 decision ledger + stats + liquid `list_markets` (09-30 18:15 PT), #8 harness gates + series fees (09-28 11:58 PT), #6 rate limit + key-id path auth (09-28 10:19 PT), earlier #1/#4/#5 (09-28) | GitHub |
| Open PR | **#7** "Pass KALSHI_API_KEY_ID_PATH through plugin mcp.json" (open since 2026-09-28, 12 days, +2 -1, 75 tests passed per its body). Closed unmerged: #2 (confirm-gated trade tools), #3 | GitHub |
| Tool surface | `KALSHI_SAFE_MODE=1` (fleet default) advertises **8 tools** (`exchange_status`, `list_markets`, `find_best_bets`, `append_decision`, `summarize_decisions`, `cash_or_positions`, `fe_routine`, `list_open_orders`). `=0` adds `place_order`, `cancel_order`, `amend_order`, `decrease_order` (12), each needs `confirm:true` and caps. Only the trading host sets `0`. Plugin `kalshi-readonly` 0.3.0; not on the Marketplace | README main |
| Correction to v1 | v1 called this "read-only v1". The repo is named `...-readonly-fleet` but contains confirm-gated trade tools hidden behind SAFE_MODE. Software still **never places/cancels/amends orders** and never sets confirm | README; SWE harness |
| Tests | `pytest` (needs `requirements-dev.txt`); node entry `npm run build` | README |

Locks [FACT SWE harness, tree]: Software implements, soft-proves, **squash-merges** green CFO-accepted PRs, refreshes the trading host with `SAFE_MODE=0` (never `1` on the trading host), pings CFO (trade) and Integration (plugin sync); no Marketplace. Prove: no-network list check must include the 6 read names and omit the 4 order names under `SAFE_MODE=1`; after an trading host refresh `tools/list` must include all 12 and stderr shows `safeMode=off`. Difficulty override: any change near order tools, caps, SAFE_MODE, auth or key handling = Hard (Opus plans; interrogate mandatory). Re-verify: `list_commits` + open PRs; read README tool table; compare `registered_tools()` count. Unknowns: live trading-host state (SSH/host not read), whether #7 is still wanted (main already has PATH auth `b955c37`), CFO accept state on #13.

## Re-verify (run before every task)
`list_commits` + open PRs on <HANDLE>/kalshi-mcp; read README tool table; compare `registered_tools()` count (8 under SAFE_MODE=1, 12 on the trading host).

## Build + deploy source of truth (2026-10-21, Akash via CTO)
Build SoT: GitHub Actions `test.yml` (pytest, every push/PR) via cursor-github `list_check_runs_for_ref` / `list_workflow_runs`; last main run <ACCOUNT> success on `1ce6d72` (2026-10-06 00:11 PT). No CD. Deploy SoT: Software's box host refresh of `/home/box/mcp/kalshi-mcp-main` (git archive, no .git) + `/home/box/mcp/kalshi-mcp-main/DEPLOYED_SHA` (to be written on each refresh; not present yet) + `user-kalshi-readonly` tools/list = 12 and stderr `safeMode=off`. Last host SHA on record: `1ce6d72` (`/workspace/state/kalshi/soft-prove-2026-10-06-pr13.md`). A merge isn't done until the host SHA = merge SHA. Never email.

## Changelog
- 2026-10-11 created from plan v2 3b. Merge rule unchanged (squash-merge after CFO PASS / green proof; never place/cancel orders).
- 2026-10-21 16:40 PT build+deploy SoT section added (CTO-approved). Backup: kalshi-mcp.md.bak-20261021.
- 2026-10-21 17:26 PT PR #14 squash-merged at head 04f87b5 → main `d61919b73875965adaa3f9bc55430deb788cae40`. Host refreshed 17:26:47–17:26:54 PT via scripts/refresh-host.sh (121 passed, 15 skipped; dry run first). DEPLOYED_SHA=`d61919b73875965adaa3f9bc55430deb788cae40`. Backups: `kalshi-mcp-main.previous` (script) + `kalshi-mcp-main.bak-20261021`. The live MCP was NOT restarted because there is no RestartMcpServers tool, so live exchange_status still runs the old code and has no build_sha. A fresh stdio instance of the new dist (SAFE_MODE=0) returned build_sha=`d61919b73875` and 12 tools. That is unchanged: the 8 read tools plus the 4 order tools, same as before. No order calls were made. Pending: Akash restarts kalshi-readonly, then re-check the live build_sha.
- 2026-10-21 17:29 PT: live MCP restarted (stale stdio procs stopped + RestartMcpServers). DEPLOYED_SHA d61919b73875965adaa3f9bc55430deb788cae40; live exchange_status build_sha d61919b73875. 12 tools unchanged (SAFE_MODE=0 trading host). Note: RestartMcpServers alone does not respawn stdio servers after a refresh; the old procs must be stopped first.
- 2026-10-21 17:4x PT PR #15 squash-merged at head d19b392 → main `fed9e319e52e181cb41238e9d01d06fa133c89a2`. Host refreshed via scripts/refresh-host.sh from a temp worktree of /workspace/gate-kalshi-14 (dry run first; 121 passed, 20 skipped). DEPLOYED_SHA=fed9e319e52e181cb41238e9d01d06fa133c89a2. Stale stdio procs <ID>/738714 killed, then RestartMcpServers; live exchange_status build_sha fed9e319e52e, 12 tools. No order calls. Live exchange_status shows washington_attestation expired 2026-10-20 09:17 PT (Kalshi lane). CTO nit (no PR): empty .refresh.lock left when race refuses.
- 2026-10-22 10:33 PT: user-kalshi-readonly was failed_to_load (0 tools) after the 10:16 fleet restart; the server ran fine by hand. With Akash's yes I uninstalled and re-added it (node /home/box/mcp/kalshi-mcp-main/dist/index.js, SAFE_MODE=0, key paths, PYTHONPATH, KALSHI_STATE_DIR=/workspace/state/kalshi). Now connected, 12 tools, live build_sha fed9e319e52e. No orders. The connector's custom instructions were lost; the trading seat was asked to re-set them.
- 2026-11-11 20:1x PT PR #16 (merged per Akash "Yes, merge PR #16 and reinstall the Kalshi tool") main 9c<ID>. Host refreshed via refresh-host.sh from temp worktree of /workspace/gate-kalshi-14 (dry run first; 147 passed, 20 skipped). DEPLOYED_SHA=9c216839e70f692a8e6ded487bd6a31e362701b9. Stale node proc 6307 killed + RestartMcpServers; live build_sha 9c216839e70f, 14 tools (adds shard_balances, transfer_between_shards). No order/transfer calls. Follow-ups queued: category filter by series category, keep strike fields, rename close_time->resolves_at.
- 2026-11-30 18:45 PT PR #18 squash-merged as <HANDLE> at head 97ea642 → main `b52af9696603c4e546ece2fc7cf8de6f8a7d71df`. Host refreshed via scripts/refresh-host.sh from /workspace/gate-kalshi-14 after `git fetch origin main` (dry run first; 151 passed, 20 skipped; same 171 tests as CI 169 passed / 2 skipped). DEPLOYED_SHA=`b52af9696603c4e546ece2fc7cf8de6f8a7d71df`. Stale stdio procs 1678/833282 killed; primary host respawned 18:47:58 PT, KALSHI_SAFE_MODE=0. Live exchange_status build_sha b52af<ID>, 14 tools including the four order tools. No order calls. Wording only (Finance Engineer → Chief Financial Officer; tool name fe_routine unchanged).
