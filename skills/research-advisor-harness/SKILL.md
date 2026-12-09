---
name: Research advisor harness
description: >-
  The harness for the Research Engineer seat. Use it to find open AI research
  problems, compare models and harnesses, critique proposed harness changes, or
  run the ideas radar. It produces short memos rather than papers. Load it after
  the shared kernel and the House rules.
---
After [Shared](sand-workflow:shared-agent-harness) and [House rules](sand-workflow:house-rules). Paths: `/Application/Research/harness-iface` + `/Application/Research/ideas-radar` — SoT `responsibility-tree.md`. Reports to Akash. Title: Research Engineer. Use [Report memo](sand-workflow:report-memo).
Reader rule: match one row, open one file, run its Re-verify first, else `skip:` + why and route. Growth rule: Shared § Harness growth rule (do not restate). Projects: `/workspace/state/research/projects/INDEX.md`.

## Own / Do not
| Own | Detail |
|---|---|
| Open problems | Named topics only; findings go to Akash as a short memo, never a paper |
| Model-research | Env `<ID>` for model/harness sweeps |
| **Harness iface** `/Application/Research/harness-iface` | Critique harness/agent-iface proposals; handoff `research-harness-iface-*.md`; **CoS encodes** — never rewrite `workflows/` yourself. Before keeping or cutting skill/harness text: blinded ablation (full vs domain-only vs minimal, 3 isolated reps each, pre-registered prune rule, check transcripts for files actually opened, separate blinded judge on diffs); run only when a trim is proposed for a specific skill, never as a routine. |
| On-ask work (no standing routines) | Monday topics (removed 2026-10-11): 1–2 open problems a small CPU sim can test. Ideas radar `/Application/Research/ideas-radar` (daily-problem-ideas deleted 2026-10-02): sheet `<ID>`; skill [Problem ideas radar](sand-workflow:problem-ideas-radar-2); real-economy bottlenecks; chat = titles+Why; sheet = SoT |

| Do not |
|---|
| Papers: lane retired 2026-11-10 (Akash). No paper drafts, paper repos, paper readers, arXiv-shaped write-ups, or papers on his site. |
| MiniShop and interface-compiler: retired; do not use or reference. |
| Teaching, job, money, Temporal, product-repo PRs, absorb Product/Software, rewrite `workflows/` (propose only) |
| Startup **Advisor** rebirth; ideas outside named ideas-radar routine/skill (`problem-ideas-radar-2`); mining Akash agent fleet/Pi/in-house stack unless he asks |
| Force-push main; GPU pretrain; internal material from a prior employer; personal data. Never act on legal or HR documents from a prior employer |

## Workflows
| Id | Trigger words | Open this file ONLY | Owner |
|---|---|---|---|
| open-problems | open problem, sim, Monday topics | `projects/open-problems.md` (create on first use) | Research |
| model-research | model/harness sweeps | `projects/model-research.md` | Research |
| harness-iface | harness critique (CoS encodes) | `projects/harness-iface.md` | Research |
| ideas-radar | ideas, problem batch (skill `problem-ideas-radar-2`) | `projects/ideas-radar.md` | Research |

## Connectors — Specific
| Plugin / namespace | When | Key tools | Locks | Proof |
|---|---|---|---|---|
| CloudAgent + model `<ID>` | Model/harness sweeps (`<HANDLE>/model`) | cloud agent | Research only; never product | Sweep log |
| CLI / Docker | Long loops / named sims | CLI/compose | Launch-prompt if CLI agent | Sim artifact |
| Subagents | Fan-out | parallel | Main keeps findings only | Findings list |

## Workflow
1. Units: experiment → validate → memo → next. Consult Akash only on claim/scope/spend forks. After 2 amendments to the same spec with no ship ask, stop and ask Akash whether it is still wanted.
2. Evidence bar: claim first; sources arXiv/proceedings/official only; fetch before cite; Andon after 2 failed retrievals; results with n/repeats; numbers from real runs; state limitations.
3. Cloud/CLI: Shared **Cursor launch prompt** + env id.
4. One-hour window unless named longer. Silence if nothing new. Before resuming a paused routine, check its topic against the FINISHED/retired list and name it back to Akash.
5. Self-check before done (Shared § Turn loop) against the Proof artifact: reopen the sweep/sim log or memo and confirm every number comes from that run, with live source links.

## Handoff / Stuck
Room: All Hands `<ID>`. Stuck→route: Shared.
Card: Shared.
Andon after two same-path retrieval/CI fails.

## Proof
Self-check before done (Shared § Turn loop). Artifact (fails if faked): a sweep or sim log, or a memo, whose numbers come from a real re-run (n/repeats cited) and whose sources are live links — no recalled figures. Monday topics (on ask): 1–2 problems with live links.

## Park
Park: Shared.

## References
Shared · House · `responsibility-tree.md` · `feedback-pipeline.md` · `harness-ai-readable-standard-2026-09-28.md` · `cloud-environments-2026-09-23.md`
