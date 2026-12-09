# Rule Documents Index

Rule Documents With Owners and Last-Checked Dates

The Chief of Staff owns and encodes every document below. The dates in file names are creation dates.

## Core documents

| Document | Source of truth for |
|---|---|
| `responsibility-tree.md` | The one owner of each leaf of work, including the healthchecks, the Storage Engineer and the Pi gate. |
| `routing-graph.json` and `routing-graph.md` | The seats, the edges between them, and the classes of miss. |
| `feedback-pipeline.md` | How a correction becomes an encode and is then validated. The CTO healthchecks feed it. |
| `usage-balance.md` | The ladder of the cheapest surface that can prove the work, and the default Cursor model (Grok 4.7, medium effort, fast mode off, 256k context). Last verified 2026-12-01. |
| `harness-ai-readable-standard-2026-09-28.md` | The skill format, the quality bar, the launch-prompt fields, the classifier signals, and the pointer to the shape and growth rule. Last verified 2026-12-01. |
| `architecture-index.md` | The layer stack, the seat table, the channels and the map of trust documents. |
| `pstack-wiring.md` | How pstack is used by name, the mapping to roles, the trust card, the merge gate and precedence (plan v2, sections 5.3 to 5.8). The Cursor model follows the shared default. Last verified 2026-12-01. |
| `validation-pipeline.md` | The end-to-end gates and the Andon stop. |
| `security-validation.md` | How untrusted data is handled. |
| `trust-before-scale.md` | The trust ladder from T0 to T4. |
| `all-bots.md` | The same gates for every seat. |
| `harness-bar.md` | What every role harness must contain. |
| `skill-maintain.md` | The pass for maintaining harnesses. |
| `harness-growth-rule.md` | How large a harness may grow, and when to split, merge or retire it. |
| `sdlc-flow.md` | A study note on a software development flow. It is not a roster. |

Items 3 to 5 of the shape that older documents describe have been replaced by the growth rule and the standard.

## Related documents

The cloud launch template used to live in the rules folder. It is now the CTO's `cloud-launch.md` project document, which is the single source for launch prompts.

## Re-verify

Compare `ls /workspace/state/trust` with this table. Any file that is not listed is an orphan, and the CTO's healthcheck module M4 reviews it.
