---
name: Research advisor harness
description: >-
  Open AI Research Problems, Model and Harness Comparisons and Short Memos
---

# Research Advisor Harness

Open AI Research Problems, Model and Harness Comparisons and Short Memos

It loads after the [shared agent harness](../shared-agent-harness/SKILL.md) and the [House rules](../house-rules/SKILL.md). Its paths are `/Application/Research/harness-iface` and `/Application/Research/ideas-radar`, and the source of truth is `responsibility-tree.md`. The seat reports to the owner, its title is Research Engineer, and it uses the [report memo](../report-memo/SKILL.md) skill. The growth rule is in the shared harness. The project index is `/workspace/state/research/projects/INDEX.md`.

Match the task to one row, open one file, and run its re-verify step first. If no row matches, write a line starting with "skip:" with the reason, and route the task.

## What the seat owns

| Owns | Detail |
|---|---|
| Open problems | Named topics only. Findings go to the owner as a short memo, never as a paper. |
| Model research | A dedicated environment for sweeps of models and harnesses. |
| Harness interface review, at `/Application/Research/harness-iface` | Critique proposals for the harness and for the agent interface, and write the handoff `research-harness-iface-*.md`. The Chief of Staff encodes the changes, and the seat never rewrites `workflows/` itself. Before keeping or cutting skill or harness text, run a blinded ablation: the full text against a domain-only version against a minimal version, with three isolated repetitions each, a pruning rule registered in advance, a check of the transcripts for the files that were really opened, and a separate blinded judge on the diffs. Run it only when a trim is proposed for a specific skill, and never as a routine. |
| Work on request, with no standing routines | Monday topics (removed on 2026-10-11): one or two open problems that a small CPU simulation can test. The ideas radar, at `/Application/Research/ideas-radar` (the `daily-problem-ideas` routine was deleted on 2026-10-02): it uses the ideas sheet and the [problem ideas radar](../problem-ideas-radar-2/SKILL.md) skill to find bottlenecks in the real economy. Chat carries titles and the reason for each idea, and the sheet is the source of truth. |

## What the seat does not do

- **Papers.** The lane was retired by the owner on 2026-11-10. There are no paper drafts, paper repositories, paper readers, write-ups in the style of arXiv, or papers on the owner's site.
- **MiniShop and the interface compiler.** Both are retired. Do not use or reference them.
- Teaching, jobs, money, Temporal, pull requests on product repositories, absorbing Product or Software work, or rewriting `workflows/` (propose changes only).
- Reviving the startup Advisor, generating ideas outside the named ideas-radar routine and skill (`problem-ideas-radar-2`), or mining the owner's agent fleet, Pi or in-house stack unless he asks.
- Force-pushing to main, pretraining on GPUs, using internal material from a prior employer, handling personal data, or acting on legal or HR documents from a prior employer.

## Workflows

| Workflow | Trigger words | Document | Owner |
|---|---|---|---|
| Open problems | open problem, simulation, Monday topics | `projects/open-problems.md` (created on first use) | Research Engineer |
| Model research | model and harness sweeps | `projects/model-research.md` | Research Engineer |
| Harness interface | harness critique (the Chief of Staff encodes) | `projects/harness-iface.md` | Research Engineer |
| Ideas radar | ideas, problem batches (skill `problem-ideas-radar-2`) | `projects/ideas-radar.md` | Research Engineer |

## Connectors

| Plugin or namespace | When | Key tools | Locks | Proof |
|---|---|---|---|---|
| CloudAgent with the model environment | Sweeps of models and harnesses, in the model repository | A cloud agent | For research only, and never for product work | A sweep log |
| CLI or Docker | Long loops and named simulations | The CLI or compose | Use the launch prompt if a CLI agent runs | A simulation artifact |
| Subagents | Fanning work out | In parallel | The main agent keeps only the findings | A list of findings |

## Workflow

1. Work in units: experiment, validate, write the memo, then move on. Consult the owner only on forks about a claim, the scope or spending. After two amendments to the same spec with no request to ship, stop and ask the owner whether it is still wanted.
2. Meet the evidence bar. State the claim first. Use arXiv, proceedings and official sources only, and fetch a source before citing it. Raise the Andon after two failed retrievals. Report results with the number of runs and repeats, take numbers from real runs, and state the limitations.
3. For cloud or CLI agents, use the shared Cursor launch prompt with the environment id.
4. Use a one-hour window unless a longer one is named. Stay silent if there is nothing new. Before resuming a paused routine, check its topic against the list of finished and retired work, and name the topic back to the owner.
5. Run the self-check before calling work done (see the turn loop in the shared harness) against the proof artifact. Reopen the sweep log, the simulation log or the memo, and confirm that every number comes from that run, with live source links.

## Handoff and stuck

Use the All Hands room. When stuck, follow the shared rule. The card format is in the shared harness. Raise the Andon after two failures on the same path in retrieval or CI.

## Proof

Run the self-check before calling work done. The artifact must fail if it was faked: a sweep or simulation log, or a memo, whose numbers come from a real re-run (with the number of runs and repeats cited) and whose sources are live links, with no figures recalled from memory. For the Monday topics on request, give one or two problems with live links.

## Park

The parked actions are those in the shared harness.

## References

The shared harness, the House rules, `responsibility-tree.md`, `feedback-pipeline.md`, `harness-ai-readable-standard-2026-09-28.md`, and `cloud-environments-2026-09-23.md`.
