# AI-Readable Harness and Skill Standard

Format and Quality Standard for Skills

The Chief of Staff owns it. Its sources are the Cursor Skills documentation, the Anthropic Agent Skills best practices, agentskills.io, and format benchmarks. The benchmarks found that tables beat prose for facts, that Markdown instructions with YAML metadata work well, and that MCP tool descriptions should be task-oriented.

## Format stack

| Layer | Format | Reason |
|---|---|---|
| Discovery | YAML frontmatter with `name` and `description` | It is loaded at startup. The description states what the skill does, when to use it, and its trigger terms. |
| Instructions | Markdown headings and numbered steps | It is token-efficient, matches training data, and agents parse the headers. |
| Facts, maps and ids | Markdown tables | Models follow facts in tables more accurately than facts in prose. |
| Nested configuration (rare) | A YAML block inside Markdown | It works better than JSON for nested input to models. |
| Tool contracts | Fully qualified `namespace:tool` names, with pointers to schemas | This avoids collisions between MCP servers. Descriptions say when to call a tool. |
| Heavy detail | A `references/` folder one level below `SKILL.md` | Detail is disclosed progressively, and the body stays lean. |

## Anti-patterns

- Walls of prose for ids, locks and environment maps.
- Restating the shared harness or the House rules inside a role harness.
- Chains of references, such as a skill that points to A, which points to B.
- Vague descriptions, such as "helps with documents".
- Several equal options without a default.
- Time-sensitive instructions such as "before date X", without folding them into an old-patterns section.
- A generic model choice that contradicts the shared model default.
- Mixing JSON, XML and Markdown at random in one file.

## Quality bar

The Friday optimization and the Research Engineer's harness interface review apply this bar.

| Gate | Rule |
|---|---|
| Frontmatter | The description says what the skill does, when to use it, and its trigger terms (in Cursor terms, the when-to-use text). |
| Soft caps | The shared harness has at most 150 lines. A role harness has at most 100, unless its connector-specific section justifies more. |
| No twins | Never duplicate the Model, Difficulty, launch or neural-judgment tables across the shared harness, this standard and the roles. Keep one source of truth and point to it. |
| References | One level deep from `SKILL.md`. |
| Connector-specific section | Gives the `namespace:tool` name with when to use it, its locks and its proof. It lists key tools only, not full catalogs. |
| Research half | The `/Application/Research/harness-iface` review proposes what to keep, change or drop, and the Chief of Staff encodes it. |

## Matching freedom to fragility

| Fragility | Freedom | Form |
|---|---|---|
| High (money, merging, sending) | Low | An exact script, parked actions, or a table of named exceptions. |
| Medium (a known pull request path) | Medium | A default path with an escape hatch. |
| Low (status, cadence) | High | Short heuristics. |

## Section order for a role harness

1. The frontmatter description, with triggers.
2. Own and Do not, as tables.
3. Connectors, general: the MCP-first rule and a pointer to the ladder.
4. Connectors, specific: one subsection or table per plugin, with when to use it, its namespace, key tools, locks and proof.
5. Workflow: numbered imperatives, with a validation loop.
6. Routing: one line that says "Routing: Shared table".
7. Handoff and stuck: room ids and the fields of the card.
8. Proof: the shape of the artifact.
9. References, one level deep: the continuity record, the routing graph, the usage balance and the plugin maps.

## Harness shape and growth rule

Added on 2026-10-11. A core of at most 100 lines is accompanied by one sub-harness for each workflow, connector, repository, account or routine, kept under `/workspace/state/<bot>/projects/`. Each sub-harness carries an owner, a last-verified date and a re-verify step. An index lives at `/workspace/state/<bot>/INDEX.md`.

The seven-point growth rule lives in the shared harness as its single source of truth, and each core carries one pointer line. Split a file at 25 lines or when a new connector, repository, environment or time-to-live fact appears. Fold it back in below 15 lines. Archive it after 60 idle days with the owner's acknowledgement. Deleting it needs the owner's approval.

## Section order for a utility skill

1. The frontmatter, with what the skill does and when to use it.
2. When, Inputs, Sequence, Validate, Return and Human approval.
3. Connectors, specific, if there are any.
4. A routing pointer to the shared harness ("Routing: Shared table").
5. References.

## Row schema for connector-specific sections

| Plugin or namespace | When | Key tools | Locks | Proof |
|---|---|---|---|---|

Use the exact live namespaces, such as `user-Google-sheets` and `user-kalshi-readonly`. Prefer MCP over computer use.

## The shared kernel

The shared harness keeps a thin, always-on source of truth with these parts:

- The turn loop.
- The layers.
- The model default (Cursor default: Grok 4.7, medium effort, fast mode off, 256k context).
- The routing table, in which difficulty is for judgment and the default is Easy.
- The growth rule, in seven points.
- A one-line compute ladder.
- Routing when stuck.
- The handoff card.
- The list of parked actions.

The full difficulty signal grid, the Cursor launch field table, the neural-judgment prose and the environment ids live in this standard and its sibling sources of truth. The shared harness points to them and does not duplicate them. Roles point to the shared harness and this standard only.

## Cursor launch prompts

This applies to cloud agents and to the CLI `agent`. Every launch written by the Chief of Staff or the Software, Product, Research or Integration seats must use this shape, for quality and for savings in time and tokens.

| Field | Rule |
|---|---|
| Goal | One sentence stating the outcome. |
| Proof | A real artifact that would fail if the work were faked, such as a pull request, a path or a test log. |
| Constraints | Parked actions, account and repository locks, and the matching environment id. |
| Context | Only the facts that are needed. No transcript dump. |
| Steps | Numbered, in the smallest possible units. Validate after each one. |
| Success | Explicit criteria for done. |
| Stop | The Andon or handoff condition. |
| Model | Grok 4.7, medium effort, fast mode off, 256k context. The owner set this on 2026-12-01 for every Cursor cloud or CLI agent, whether it works for the owner or for another bot. It is the default. If the owner himself names another third-party model for a task, follow him and then restore the default. Another bot's say-so does not count. At launch, and on a reply if the tool takes model parameters there, pass the model `grok-4.7` and the parameters `{"reasoning_effort":"medium","fast":false,"context":"256k"}`. |

Avoid these: a vague "fix it", launches with several goals, a missing environment, re-asking locks that the continuity record already holds, pasting a full chat, and over-explaining what the model already knows.

Match freedom to fragility. Fragile work involving money, merging or deploying has low freedom and uses exact steps. Exploration has more freedom but still has one goal and proof.

## Difficulty classifier

The classifier is for judgment only, and it does not pick a model. The default is Easy. If unsure between Easy and Medium, choose Easy. If unsure between Medium and Hard, choose Medium. The Cursor cloud or CLI model is the shared model default, not a result of this table.

| Signal | Easy | Medium | Hard |
|---|---|---|---|
| Novelty | A pattern seen before | A known pattern with a new instance | Greenfield |
| Ambiguity | A clear goal and proof | Mild unknowns | Unclear tradeoffs |
| Scope | One tool or seat | One repository or lane | Several repositories or teams |
| Risk | Read-only or reversible | A reversible write | Security, money-adjacent or irreversible |
| Stuck | No | One retry | Andon twice |

Labeling an Easy task as Hard wastes usage. Log a `diff:` rating for Medium and Hard tasks. A non-default Cursor model is used only when the owner himself names it for that task.

## Neural judgment

The harness provides guardrails, and the agent provides neural judgment in the style of a self-driving system. The loop is perceive, judge softly, act and feed back. Results can differ when the evidence differs. The hard stops are the parked actions, the Andon stop and the account locks. Optimization targets real misses in decisions.

## The training loop

Friction leads to an intervention, then an automatic or asked encode, and then validation. The source of truth is `feedback-pipeline.md`. The weekly healthchecks feed the packs, and Friday is the training night.

## Responsibility folders

Each duty has one path in `responsibility-tree.md`. A role harness's Own and Do not sections and its connector-specific section must match the owner and plugins of that path. Never give a leaf two owners. Use a handoff instead.
