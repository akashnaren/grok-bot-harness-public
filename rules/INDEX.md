# Rule documents index

Index of the rule documents, with the owner of each one and when it was last checked.

Owner: CoS (encodes). Created 2026-10-11 from a directory listing + each file's first lines (purpose lines read; content not re-audited). `LAST-VERIFIED` = 2026-10-11 11:5x PT unless noted. Status KEEP = canonical; no file below was deleted or moved. Dates in names are creation dates (mtime is useless after the 10-08 box restore).

## Canonical (KEEP)
| File | Owner | SoT for | Last-verified | Superseded-by |
|---|---|---|---|---|
| `CONTINUITY.md` | CoS | cold-start brief, dated decisions (2026-10-11 routing + Pi merge sentence at ~L84-85) | 2026-10-11 | — |
| `responsibility-tree.md` | CoS | one owner per leaf (healthchecks, Storage, Pi gate added 2026-10-11) | 2026-10-11 | — |
| `routing-graph.json` / `routing-graph.md` | CoS | seats, edges, miss classes (same-day pair; `agent_master` folded into `cto`, `storage` added) | 2026-10-11 | — |
| `feedback-pipeline.md` | CoS | correction → encode → validate; CTO healthchecks feed it | 2026-10-11 | — |
| `usage-balance.md` | CoS | cheapest-surface ladder, Cursor Model pin default (Grok 4.7 / medium / fast off / 256k) | 2026-12-01 | — |
| `harness-ai-readable-standard-2026-09-28.md` | CoS | skill format, quality bar, launch-prompt fields, classifier signals, shape + growth-rule pointer | 2026-12-01 | — |
| `architecture-index.md` | CoS | layer stack, seat table, channels, trust doc map | 2026-10-11 | — |
| `pstack-wiring.md` | CoS | pstack by name, role mapping, trust card, merge gate, precedence (plan v2 5.3-5.8); Cursor model = Shared default | 2026-12-01 | — |
| `validation-pipeline.md` | CoS | E2E gates + Andon | not re-read | — |
| `cloud-environments-2026-09-23.md` | CoS | provisioned cloud env ids | not re-read | — |
| `security-validation.md` | CoS | untrusted data handling | not re-read | — |
| `google-mcp-map-2026-09-22.md` | CoS | Google MCP connector map | not re-read | — |
| `agentmail-platform.md` | Secretary | RETIRED 2026-10-13 — history only (AgentMail removed) | 2026-10-17 | Grok Bot inbox (House § Mail) |
| `trust-before-scale.md` | CoS | trust ladder T0-T4 ("Trust before scale") | not re-read | — |
| `skill-maintain.md`, `harness-bar.md` | CoS | maintain pass; 2026-09-04 harness bar | not re-read | shape now: Shared growth rule + standard |

## Plans and audits (2026-10)
| File | Owner | Purpose | Status |
|---|---|---|---|
| `harness-rollout-consolidated-2026-10-11.md` | CoS | the ONE change list (Akash-approved 2026-10-11 11:41 PT) | KEEP |
| `swe-harness-pstack-plan-v2-2026-10-10.md` | CTO seat | SWE + pstack + healthcheck plan | KEEP |
| `swe-harness-pstack-plan-2026-10-10.md` | CTO seat | v1 plan | superseded by v2 (first-line pointer not added: file untouched) |
| `harness-audit-non-app-team-2026-10-11.md`, `harness-audit-cto-and-coverage-2026-10-11.md` | executor | audits (growth rule text, locks, patches C-1..C-12) | KEEP |
| `backups/harness-2026-10-11/` | CoS | pre-edit copies + `locks-before.txt` + `locks-verify.txt` | KEEP (rollback) |

## Superseded or candidates (nothing deleted)
| File | Why | Superseded-by | Decision owner |
|---|---|---|---|
| `pstack-gap.md` | SKIPs reversed for poteto-mode/architect/interrogate/arena/how/why | `pstack-wiring.md` (first line added 2026-10-11) | CoS |
| `cloud-launch.md` | stale (names Systems/QA, "Do not merge") + duplicate of Shared/standard | `/workspace/state/cto/projects/cloud-launch.md` (first line added 2026-10-11) | CTO writes template, CoS pointer |
| `routine-healthcheck-2026-09-28.*`, `routine-healthcheck-2026-10-05.*` | outputs of the retired routine; new home is `handoffs/cto-healthcheck-*` | first `cto-healthcheck` run | CTO (archive after 2 good runs; Storage executes; Akash for deletes) |
| `pstack-reconcile-2026-09-06.md`, `pstack-pt2-encode-2026-09-09.md`, `harness-audit-2026-09-04.*`, `harness-upgrade-2026-09-06.md`, `compute-validation-2026-09-06.md`, `research-cloud-env-2026-09-10.md` | older than the 09-28 reshapes; 0-4 refs (plan v2 B2) | harness-skill-optimize scorecards | CoS (ARCHIVE with superseded-by; no delete) |
| `sdlc-flow.md`, `sdlc-flow.png` | study note, not a roster | — | KEEP |
| `fleet-features/` | blind-check feature map | — | KEEP |

## Operational files (not docs)
| File | Owner | Note |
|---|---|---|
| `tailscale-acl-backup-2026-10-02.hujson` | CTO / Software | rollback for the ACL change — KEEP |
| `tailscale-acl-proposed-2026-10-02.hujson` | CTO | KEEP until the ACL decision is recorded, then ARCHIVE |
| `pi-cd-secret-rotation.json` | Software | names/dates only expected (TS_AUTHKEY rotation tracker); never open it in checks |
| `transcript-size-census.sh` (+ `.bak-2026-10-05`), `transcript-sizes.tsv`, `pstack-principle-census.sh` | CTO / CoS | scripts and census data used by healthchecks M2/M3 and the pstack presence check (names only) |
| `harness-audit-2026-09-04.json`, `routine-healthcheck-*.summary.txt` | CTO | machine summaries of the above |

Re-verify: `ls /workspace/state/trust` vs this table; any file not listed = orphan for CTO M4.
