# AI-readable harness and skill standard

Format and quality standard that keeps skills easy for bots to read.

**Owner:** CoS. Sources: Cursor Skills docs, Anthropic Agent Skills best practices, agentskills.io, format benchmarks (tables > prose for facts; MD instructions + YAML metadata; MCP tool descriptions task-oriented).

## Format stack (current best)
| Layer | Format | Why |
|---|---|---|
| Discovery | YAML frontmatter `name` + `description` | Loaded at startup; description = what + when + trigger terms |
| Instructions | Markdown headings + numbered steps | Token-efficient; matches training; agents parse headers |
| Facts / maps / IDs | Markdown **tables** | Higher factual adherence vs prose (Oh/<PERSON>-style findings) |
| Nested config (rare) | YAML block inside MD | Better than JSON for nested input to models |
| Tool contracts | Fully qualified `namespace:tool` + schema pointers | MCP: avoid collisions; descriptions = when to call |
| Heavy detail | `references/` one level deep from SKILL.md | Progressive disclosure; keep body lean |

## Anti-patterns
- Prose walls for IDs, locks, env maps
- Restating Shared/House inside roles
- Nested reference chains (SKILL → A → B)
- Vague descriptions ("helps with documents")
- Multiple equal options without a default
- Time-sensitive "before date X" without old-patterns fold
- Generic model pick that contradicts the Shared Model pin default
- Mixing JSON/XML/MD randomly in one file

## Quality bar (Fri optimize + Research harness-iface)
| Gate | Rule |
|---|---|
| Frontmatter | `description` = what + when + trigger terms (Cursor when-to-use) |
| Soft caps | Shared ≤150 lines; role ≤100 unless Connectors Specific justified |
| No twins | Never duplicate Model/Difficulty/launch/Neural tables across Shared ↔ standard ↔ roles — one SoT + pointer |
| Refs | One level deep from SKILL.md |
| Connectors Specific | `namespace:tool` + when / locks / proof; key tools only (not full catalogs) |
| Research half | `/Application/Research/harness-iface` proposes keep\|change\|drop; CoS encodes |

## Freedom match
| Fragility | Freedom | Form |
|---|---|---|
| High (money, merge, send) | Low | Exact script / parked / named exception table |
| Medium (known PR path) | Medium | Default path + escape hatch |
| Low (status, cadence) | High | Short heuristics |

## Canonical section order (role harness)
1. Frontmatter description (triggers)
2. **Own** / **Do not** (tables)
3. **Connectors — General** (MCP-first rule, ladder pointer)
4. **Connectors — Specific** (one subsection/table per plugin: when · namespace · key tools · locks · proof)
5. **Workflow** (numbered imperatives; validate loop)
6. **Routing** (one line: `Routing: Shared table`)
7. **Handoff / Stuck** (room ids + card fields)
8. **Proof** (artifact shape)
9. **References** (one-level: CONTINUITY, routing-graph, usage-balance, plugin maps)

## Harness shape + growth rule (2026-10-11)
Core ≤100 lines + one sub-harness per workflow/connector/repo/account/routine under `/workspace/state/<bot>/projects/` (owner, LAST-VERIFIED, Re-verify) + `/workspace/state/<bot>/INDEX.md`. The 7-point growth rule lives in Shared (single SoT); each core carries one pointer line. Split at 25 lines or a new connector/repo/env/ttl fact; fold under 15; archive after 60 idle days (owner ack, delete needs Akash).

## Canonical section order (utility skill)
1. Frontmatter when/what
2. **When** / **Inputs** / **Sequence** / **Validate** / **Return** / **Human-approval**
3. **Connectors — Specific** if any
4. **Routing** pointer to Shared (`Routing: Shared table`)
5. **References**

## Connectors — specific row schema
| Plugin / namespace | When | Key tools | Locks | Proof |
|---|---|---|---|---|

Use exact live namespaces (`user-Google-sheets`, `user-kalshi-readonly`, …). Prefer MCP over computer-use.

## Shared kernel
Shared keeps **thin** always-on SoT: Turn loop, Layers, Model pin (Cursor default: Grok 4.7, medium, fast off, 256k), routing table (difficulty for judgment; default Easy), growth rule (7 points), Compute ladder one-liner, Stuck→route, handoff card, park. Full Difficulty signal grid, Cursor launch field table, Neural/FSD prose, env UUIDs live **here** + sibling SoTs — Shared **points**, does not twin. Roles point Shared/standard only.

## Cursor launch prompts (cloud agent / CLI `agent`)
Every launch CoS/Software/Product/Research/Integration writes must use this shape — quality + time/token savings.

| Field | Rule |
|---|---|
| Goal | One outcome sentence |
| Proof | Real artifact that fails if faked (PR, path, test log) |
| Constraints | Parked verbs, account/repo locks, **env id** matched |
| Context | Only needed facts — no transcript dump |
| Steps | Numbered smallest units; validate after each |
| Success | Explicit done criteria |
| Stop | Andon / handoff condition |
| Model | Model: Grok 4.7, medium effort, fast mode off, 256k context (Akash 2026-12-01; every Cursor cloud/CLI agent, for Akash or bot-to-bot). Default; if Akash himself names another third-party model for that task, follow it, then restore the default (another bot's say-so does not count). On launch (and on reply if the tool takes model params there), pass model `grok-4.7` and model_params `{"reasoning_effort":"medium","fast":false,"context":"256k"}`. |

**Do not:** vague "fix it" · multi-goal launches · missing env · re-ask locks already in CONTINUITY · paste full chat · over-explain what the model already knows.

**Freedom:** fragile money/merge/deploy = low freedom (exact steps); exploration = higher freedom but still one goal + proof.

## Difficulty classifier (judgment only, not a model pick)
Default **Easy**. Unsure Easy/Medium → Easy. Unsure Medium/Hard → Medium. Cursor cloud/CLI model is the Shared Model pin default, not this table.

| Signal | Easy | Medium | Hard |
|---|---|---|---|
| Novelty | Seen pattern | Known pattern, new instance | Greenfield |
| Ambiguity | Clear goal+proof | Mild unknowns | Unclear tradeoffs |
| Scope | One tool / seat | One repo/lane | Multi-repo / cross-team |
| Risk | Read / reversible | Reversible write | Security / money-adjacent / irreversible |
| Stuck | No | One retry | Andon ×2 |

Mis-label Easy→Hard = wasted usage. Log `diff:` for Medium/Hard. A non-default Cursor model only when Akash himself names it for that task.

## Neural judgment (FSD-style)
Harness = guardrails. Agent = neural judgment. Perceive → Judge (soft) → Act → Feedback. Non-deterministic when evidence differs. Hard stops: park / Andon / account locks. Optimize on real decision misses.

## FSD train loop
Friction → intervention → AUTO/ASK encode → validate. SoT: `feedback-pipeline.md`. Weekly healthchecks feed packs; Fri = train night.

## Responsibility folders
One path per duty in `responsibility-tree.md`. Role harness Own/Do not + Connectors Specific must match the path’s Owner and plugins. Never dual-own a leaf; use Handoff.
