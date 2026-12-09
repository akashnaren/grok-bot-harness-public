# Responsibility tree (folder layout)

Every live duty lives in **one folder path**. Owner executes; coordinator routes/escalates; proof proves. Machine mirror: `routing-graph.json` `owns[]` + `responsibilities[]`. Human triage: this file → then role harness.

Form rules (AI-readable): tables only; one owner per leaf; never duplicate a leaf under two owners. Cross-links use **Handoff** not dual-own.

Lanes for withheld seats (finance, mail/travel, social) are omitted from this public copy. SoT companions: `routing-graph.md` · `architecture-index.md` · `feedback-pipeline.md` · `harness-ai-readable-standard-2026-09-28.md`

---

## Tree

### `/Executive`
| Path | Owner | Coordinator | Cadence / trigger | Connectors / tools | Proof | Do not |
|---|---|---|---|---|---|---|
| `/Executive/routing` | CoS | Akash | on ask / Stuck | routing-graph | handoff card | absorb specialist work |
| `/Executive/harnesses` | CoS | — | Fri optimize + on encode | workflows/ | scorecard handoffs/ | managed-skills edit |
| `/Executive/train` | CoS | — | Fri train night | feedback-pipeline | training-runs/ | auto safety/park/money |
| `/Executive/cadence` | CoS | — | standing routines; CoS owns the catalog (approves add/remove), CTO checks it (M2) | update_state routine | last-run proof | invent metrics |
| `/Executive/tech-status` | CTO | CoS | tech status only: Fri 09:13 PT `cto-tech-status` / on ask (full healthcheck is Mon 08:49 PT) | All Hands | status note | Pi day-to-day worker |
| `/Executive/merge-blockers` | CTO | — | on blocker; per PR gate | github | merge call; trust card `Gate: pass/hold` | absorb Software lane |
| `/Executive/healthchecks` | CTO (ALL healthchecks, modules M1-M8) | CoS (consulted; encode only) | Mon 08:49 PT `routine-healthcheck` (skill `cto-healthcheck`; official full run M1-M8) + on event; Fri 09:13 PT `cto-tech-status` = tech status only | github; `/workspace/state` read; agent-data automations read | `handoffs/cto-healthcheck-YYYY-MM-DD.md` | edit other seats' routines/files; delete; message beyond findings cards |

### `/Ops/Triage`  — SoT [Triage ticket pass](sand-workflow:triage-ticket-pass)
| Path | Owner | Coordinator | Cadence / trigger | Connectors / tools | Proof | Do not |
|---|---|---|---|---|---|---|
| `/Ops/Triage/ticket-pass` | Triage | CoS | on Akash issue/update + out-of-lane handoff from any seat (Akash 2026-10-17; Shared § Stuck → route); event: GitHub issue-assigned + ci-failed on named repos; weekday ~10 AM PT connector sweep; Monday sweep (stale handoffs, unassigned issues, Secretary log — not transcripts) | responsibility-tree + routing-graph; SendToAgent | handoff under `/workspace/state/handoffs/` + Owner ping | absorb specialist work; invent dual-owned leaves; fix anything; take mail/calendar/tasks/iCloud/iMessage/Reminders (Secretary) |

### `/Application/Product`
| Path | Owner | Coordinator | Cadence / trigger | Connectors / tools | Proof | Do not |
|---|---|---|---|---|---|---|
| `/Application/Product/spec` | Product | CTO | issue | github | issue+constraints | research on Temporal |
| `/Application/Product/ship` | Product | — | ship call | github | ship/no-ship | silent scope creep |
| `/Application/Product/Pi-0.2-High` | FINISHED 2026-11-28, reference only (repo, Pis, data stay) | Software (pi4 iCloud tunnel) | — | github `raspberry-pi-fun` | — | — |

### `/Application/Software`
| Path | Owner | Coordinator | Cadence / trigger | Connectors / tools | Proof | Do not |
|---|---|---|---|---|---|---|
| `/Application/Software/cloud-PR` | Software | Product | implement_ready | CloudAgent + github | PR red→green | merge |
| `/Application/Software/Pi-mesh` | Software | CTO (blockers; Gate) | uptime maintenance only (Akash 2026-12-01; berrymind-uptime.sh 5-min no-LLM loop + webhook alert; on-Pi watchdog; rpi-connect fallback) | Tailscale/SSH/Pi Connect | deploy status; Pi PR squash-merge only per Akash 2026-10-11 sentence (CONTINUITY) | CoS as worker |
| `/Application/Software/kalshi-mcp` | Software | CFO (accept) / Integration (package) | CFO PASS or green CI | CloudAgent env `<ID>` + `user-kalshi-readonly` | squash-merge main + host soft-prove | place orders; SAFE_MODE=1 on trading host; Marketplace |

### `/Application/Integration`
| Path | Owner | Coordinator | Cadence / trigger | Connectors / tools | Proof | Do not |
|---|---|---|---|---|---|---|
| `/Application/Integration/API-plugin` | Integration | CoS | named API | MCP scaffold | local prove | publish without Akash |

### `/Application/Research`
| Path | Owner | Coordinator | Cadence / trigger | Connectors / tools | Proof | Do not |
|---|---|---|---|---|---|---|
| `/Application/Research/papers` | retired 2026-11-10 (Akash: "Retire Research's papers lane entirely") | — | — | — | — | — |
| `/Application/Research/harness-iface` | Research | CoS (encode) | Fri optimize + on ask | web/lit + Shared SoTs | handoff `research-harness-iface-*.md` | rewrite workflows/ yourself |
| `/Application/Research/ideas-radar` | Research | CoS | on ask (no standing daily — Akash deleted `daily-problem-ideas` 2026-10-02) | [problem-ideas-radar-2](sand-workflow:problem-ideas-radar-2) + Ideas sheet `<ID>…` | sheet rows + chat titles/Why | Advisor rebirth; mine Akash stack; clone YC/a16z; recreate daily routine |
| `/Application/Research/MiniShop` | — | — | **DEPRECATED 2026-09-28** | historical `minishop-progress.DEPRECATED.md` | — | revive without Akash; MiniShop cadence |

### `/Fleet/Task-Controller`  — seat = CTO (Task Controller is the same seat; one name: CTO)
| Path | Owner | Coordinator | Cadence / trigger | Connectors / tools | Proof | Do not |
|---|---|---|---|---|---|---|
| `/Fleet/Task-Controller/new-bot` | CTO | CoS (harness) | Akash yes | CreateAgent | profile + harness | invent seat |

### `/Ops/Storage`
| Path | Owner | Coordinator | Cadence / trigger | Connectors / tools | Proof | Do not |
|---|---|---|---|---|---|---|
| `/Ops/Storage/disk` | Storage Engineer (executes approved archive/delete) | CTO (checks, healthcheck M5) | Mon KEEP-PRESSURE; approved items only | `box-disk-health.sh`; `df` | `box-disk-health-*` | delete without owner/Akash approval; edit `workflows/` |

---

## Room folders (coordination)
| Room | id | Holds paths |
|---|---|---|
| All Hands | `<ID>` (old numeric `<ID>`) | all path families; only group chat (Akash 2026-12-01) |

Removed 2026-12-01: Executive Team `<ID>`, Finance Team `<ID>`, Operations Team `<ID>`, Application Team `<ID>`.


**Roster note 2026-09-29:** App = Software/Research/Product/Integration; Exec = CEO/CTO/CFO/Secretary; Ops = Triage/Storage; Social = Social Lead/Profile. Sidebar is membership SoT.

**Naming 2026-10-11:** one seat, one name: **Secretary** = Executive Secretary ("Exec Secretary"); **CTO** = Task Controller (old name; `agent_master` node folded into `cto`); **CoS** = the Chief Executive Officer seat (`chief-of-staff-harness`), the one seat that encodes harnesses, tree and graph.

Stuck→route: All Hands first → CoS/Akash (Shared).

---

## How to add a responsibility
1. Pick **one** path under an existing folder (or propose new folder to CoS).
2. Fill Owner · Coordinator · Cadence · Connectors · Proof · Do not.
3. Patch `routing-graph.json` `owns` / `responsibilities` + this file same day.
4. Role harness **Connectors — Specific** row if plugin-bound.
5. Validate once; Fri train night closes if friction formed it.

## Miss classes
| Miss | Fix |
|---|---|
| Two owners on one leaf | Split path or name Handoff |
| Kalshi MCP repo drift | Path is `/Application/Software/kalshi-mcp` → Software auto-merge + host; CFO trades; Integration packages |
| Pi chat to CTO worker | `/Application/Software/Pi-mesh` → Software; CTO blockers only |
| Research on Temporal | `/Application/Research/*` never Product board |
| Triage absorbs specialist work / invents leaf | Path `/Ops/Triage/ticket-pass` → package handoff + Owner ping only; missing leaf → CoS encode |
| Healthcheck by a non-CTO seat / routine-efficacy under Task Controller | Path `/Executive/healthchecks` → CTO only (modules M1-M8); CoS encodes; findings go to the owning seat as one card |
| Pi PR merged without gate | `/Application/Software/Pi-mesh` → squash-merge only with CI green + trust card `Gate: pass` (CTO) + deploy-proof (Akash 2026-10-11, CONTINUITY); every other repo merge-parked except kalshi-mcp |
| Storage leaf missing / Storage deciding | Path `/Ops/Storage/disk` → Storage executes approved items; CTO checks (M5); deletes need owner + Akash |
