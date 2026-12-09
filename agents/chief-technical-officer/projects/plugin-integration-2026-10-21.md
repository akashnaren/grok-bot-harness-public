# plugin-integration-2026-10-21   | owner: CTO | status: PARTIAL — CTO-owned 4c/4g/4i(M8) applied 2026-10-21 ~15:20 PT (backups `/workspace/state/backups/*.bak-2026-10-21`); CoS items pending | LAST-VERIFIED: 2026-10-21 ~15:40 PT against upstream github.com/cursor/plugins@699e1e74 (2026-10-21 14:19 PT) + live harness files
One combined batch for CoS: Software's signed-off Team Kit / CLI / SDK diffs (fixed, referenced, not redrafted) plus the CTO's Continual Learning and fleet-wide additions for non-SWE roles. Plugins stay unmodified. No routine changes. No lock text touched.
Software's patch (fixed): `/workspace/state/software/plugin-integration-2026-10-21.md` §4 (diffs), §5 (launch-prompt lines for Software's own sub-harnesses).

## 0. Where the files actually are
- **Continual Learning is installed** (Skill loader loads it, like cursor-team-kit, cli-for-agents and cursor-sdk) but its files are not visible to Shell, so `find` returns nothing. Behaviour notes come from upstream `cursor/plugins/continual-learning` v1.0.0 (copy in `/workspace/tmp/cto/src/continual-learning/`). Resolve plugin names through the skill catalog, never `find`. Owner: Software only, on ask (Akash 2026-10-21).
- **Team Kit, CLI for Agents and Cursor SDK** also aren't on the box (Software §0). Scratch copies are in `/workspace/tmp/software/src/`.
- **Agent Compatibility (`check-agent-compatibility`) *is* on the box**, at `/home/box/agent-data/plugins/cache/cursor-public/agent-compatibility/<ID>/`. It's a separate plugin from cli-for-agent, and Software's patch doesn't cover it. It's covered below.
- **PR Review Canvas (standalone)** is on the box, at `…/cursor-public/pr-review-canvas/`. Decision: it wins over the Team Kit copy, and runs only when Akash asks.
- **pstack** is on the box, auto-updating and never pinned. It now ships `ketchup`, so the `pstack-wiring.md` row that calls it "not found" is stale (see 4f).
- **Disk transcripts:** `~/.cursor/projects/workspace/agent-transcripts/` has 18 CLI-probe sessions, the newest from 2026-10-16 23:38 PT (e.g. "Reply with exactly: CLI_OK"). They aren't fleet-seat chats. The live fleet corpus is cursor `ReadTranscript`, which CTO M3 already uses.

## (a) What each plugin contains
1. **Continual Learning v1.0.0** (<PERSON>, MIT) has three parts:
   - a `stop` hook (`bun run hooks/continual-learning-stop.ts`). It counts completed turns and, after ≥10 turns, ≥120 min and an advanced transcript mtime, emits a `followup_message` telling the agent to run the skill. Trial mode (3 turns / 15 min for 24 h) applies only if `CONTINUAL_LEARNING_TRIAL_MODE` is set. It writes state to `./.cursor/hooks/state/continual-learning.json` in the **current working directory**;
   - the skill `continual-learning` (`disable-model-invocation: true`: explicit or hook-triggered only), which is orchestration-only and just calls the subagent;
   - the subagent `agents-memory-updater` (model inherit). It reads or creates **`AGENTS.md` in cwd**, scans only new or changed `~/.cursor/projects/<workspace-slug>/agent-transcripts/*`, and keeps two sections, `## Learned User Preferences` and `## Learned Workspace Facts`, with ≤12 plain bullets each and no metadata. It refreshes `.cursor/hooks/state/continual-learning-index.json`, excludes secrets, PII and one-offs, and otherwise replies exactly `No high-signal memory updates.`
   It has no rules, commands or MCP. **Net:** it's a Cursor-IDE/CLI-session memory loop for one repo's AGENTS.md. It can't see fleet seat transcripts, it never writes skills, and it would create two new files in whatever cwd the hook fires in.
2. **pstack** (already fused; SoT `trust/pstack-wiring.md`). The learning-related skills are:
   - `reflect`: 3 reviewers over the *active* transcript, with learnings routed to edits on existing skills;
   - `correct`: makes repeated mistake classes impossible, trying architecture → types → lint → test, with docs last;
   - `automate-me`: writes a personal `-mode` skill from transcripts;
   - `recall`: a context brief from your own chats plus the shared record.
   All four are `disable-model-invocation`. It auto-updates and is never pinned.
3. **Cursor Team Kit 1.2.0** has 18 skills, 2 agents (`ci-watcher`, `thermo-nuclear-code-quality-review`) and 2 alwaysApply rules (`no-inline-imports`, `typescript-exhaustive-switch`). Full table: Software §1. The only learning skill is `workflow-from-chats`, which mines the last 7 days of Cursor chats into skills, rules or docs, with confidence ratings.
4. **CLI for Agents 1.0.0** is one skill, `cli-for-agents`: a design and review checklist for agent-friendly CLIs (flags, layered `--help`, stdin, actionable errors, idempotency, `--dry-run`/`--yes`). **Agent Compatibility** is one skill, `check-agent-compatibility`, plus 4 fast read-only agents (scan via the published CLI, startup, validation, docs reliability). It returns one `Agent Compatibility Score` and `Top fixes`, and it needs a checkout.
5. **Cursor SDK 1.0.0** is one skill, `cursor-sdk`, with 7 references for `@cursor/sdk` (Agent.prompt/create/resume, runtimes, auth with `CURSOR_API_KEY`, streaming, MCP, CI/webhook patterns). It's **reference-only**; CloudAgent stays the only launcher.

## (b) Ownership (one owner per job)
| Skill | Owning bot | When used | Harness line |
|---|---|---|---|
| Team Kit author-side skills (loop-on-ci, fix-ci, review-and-ship, make-pr-easy-to-review, deslop, fix-merge-conflicts, check-compiler-errors, control-cli/ui, run-smoke-tests, verify-this, thermo-nuclear) | Software (in the cloud VM). Integration's and Research's PRs go through the same launch prompt only if their harness names them | per launch, on the `skills:` line | SWE Connectors row (Software 4a) |
| `get-pr-comments` | CTO (gate input) · Software (author follow-up) | before `interrogate` | cto-harness (Software 4b) + merge-gate.md (4c) |
| `interrogate` (pstack) | CTO verdict; Software runs it | Medium/Hard PRs | unchanged (merge-gate step 1-2) |
| PR Review Canvas (standalone plugin) | CTO | only when Akash asks for a big-PR walkthrough | cto-harness (Software 4b) |
| `cli-for-agents` | Software (scripts and CLIs) and Integration (when a plugin scaffold adds a CLI); Akash 2026-10-28: "Integration keeps cli-for-agents as well" | when a CLI or script changes | SWE row (Software 4a); Integration harness row 40 |
| `check-agent-compatibility` | Integration (primary) · Software on ask for its repos | Integration: before the publish ask (step 4). Software: on ask only | Integration row (4d) + SWE row (4e) |
| `cursor-sdk` | nobody (reference only) | never as a launcher; SDK use = separate proposal + Akash's yes | SWE row (Software 4a) |
| **`continual-learning` + `agents-memory-updater`** | **Software** (repo `AGENTS.md` only) | on ask only (Akash/CTO/CoS), on a named repo | SWE row (4e) + cloud-launch guard (4g) |
| fleet harness/skill learning | CoS via `feedback-pipeline.md`; Research harness-iface critiques | existing Fri optimize + CTO Mon M3 | feedback-pipeline line (4h) |
| `reflect` / `correct` (pstack) | CTO healthcheck (after an Andon or repeat / monthly M3); CoS encodes | unchanged | pstack-wiring rows 81-82 (unchanged) |
| `workflow-from-chats`, `automate-me`, `recall`, `weekly-review`, `what-did-i-get-done`, `new-branch-and-pr`, `ci-watcher`, TK `pr-review-canvas` | nobody (not wired) | – | pstack-wiring rows (4f) |

**Continual Learning owner = Software Engineer, repo-scoped, on ask only.** Reasons:
- Its only output is a repo-root `AGENTS.md`, which is product-repo content. Software owns `/Application/Software/cloud-PR` and the repos (Pi, kalshi-mcp), so it fits an existing leaf with no tree edit. The resulting PR goes through the normal gate.
- It can't see fleet transcripts. It reads `~/.cursor/projects/<slug>/agent-transcripts`, and on the box those are frozen CLI probes; in a fresh cloud VM it sees only that session. So it can't be the fleet learning loop.
- Research harness-iface is critique-only, never writes, and its target is `workflows/`, not repos.
- CoS already owns fleet learning (`feedback-pipeline` → UpdateMemory / harness encode). Giving CoS AGENTS.md as well would create a second memory surface, which breaks growth rule 5 ("each rule lives once").

## (c) Overlap resolutions (one winner per job)
| Job | Winner | Losers / role |
|---|---|---|
| Fleet lessons → harness/skill/routing | `feedback-pipeline.md` (CoS encodes; CTO M3 + `reflect`/`correct` feed it; Research iface critiques) | `continual-learning`, `workflow-from-chats` and `automate-me` never write `workflows/`, skills or fleet memory |
| Akash's preferences across conversations | Grok Bot memory (UpdateMemory / RecallMemory) | the `Learned User Preferences` bullets in a repo AGENTS.md must hold repo-relevant conventions only. Akash-personal prefs get dropped in PR review (the plugin itself is unchanged) |
| A repeated agent mistake on a repo | pstack `correct` (structure: arch/type/lint/test) | `continual-learning` is only for residual durable facts that can't be enforced. Order on an ask: `check-agent-compatibility` → `correct` → `continual-learning` |
| A one-session lesson after an Andon | pstack `reflect` (CTO, proposals → CoS) | `continual-learning` isn't a reflect substitute |
| Catch-up / resume | pstack `session-pickup` (adopted) | `recall` stays skip (corpus frozen) |
| PR review verdict | `interrogate` (+ `get-pr-comments` as input) | Team Kit review skills are author-side (Software §3) |
| Big-PR walkthrough | standalone PR Review Canvas, on Akash's ask | Team Kit `pr-review-canvas` isn't used |
| Repo agent-readiness score | `check-agent-compatibility` | `cli-for-agents` = CLI-specific checklist (complementary) |
| Agent launching | CloudAgent tool | `cursor-sdk` is reference only |

## (d) Patch text — one batch. Apply order: 4a-4c (Software, fixed) → 4d-4i (CTO additions)
| # | File | Applies | Akash? | Lock check |
|---|---|---|---|---|
| 4a | `workflows/software-engineer-harness/SKILL.md` | CoS | no | not a locked file |
| 4b | `workflows/cto-harness/SKILL.md` (2 lines) | CoS | no | not locked |
| 4b' | `workflows/shared-agent-harness/SKILL.md` (1 pointer line) | CoS | no | locked file: simulated insert → 47/47 lock lines still match (2026-10-21 15:38 PT) |
| 4c | `cto/projects/merge-gate.md` | CTO (own sub-harness, growth rule 7) — APPLIED 2026-10-21 | no | not locked; the Gate steps and Pi sentence are left verbatim |
| 4d | `workflows/integration-engineer-harness/SKILL.md` | CoS | no | not locked |
| 4e | `workflows/software-engineer-harness/SKILL.md` (+1 row, after Software's rows) | CoS | no | not locked |
| 4f | `trust/pstack-wiring.md` | CoS | no | not locked |
| 4g | `cto/projects/cloud-launch.md` | CTO (own) — APPLIED 2026-10-21 | no | not locked |
| 4h | `trust/feedback-pipeline.md` | CoS | no | not locked |
| 4i | `workflows/cto-healthcheck/SKILL.md` + `cto/projects/healthcheck/M8-rules.md` | CoS (skill, pending) · CTO (M8 file — APPLIED 2026-10-21) | no | not locked |

**4a, 4b, 4b'**: exactly as in Software §4a, §4b and §4c. The Shared pointer line already says "e.g." and "each role harness says when", so it covers Continual Learning and Agent Compatibility too. **No second Shared line.**

### 4c. merge-gate.md (the two gate lines, same text as 4b)
```diff
@@ ## Gate (all true; plan v2 5.6, verbatim)
 5. After merge on Pi: **deploy-proof is a second gate** (the #104 lesson): …
+
+## Plugin inputs (CTO 2026-10-21; same two lines as cto-harness Park)
+- Gate input: run `get-pr-comments` (cursor-github MCP reads) before `interrogate`. Team Kit review-and-ship/fix-ci/loop-on-ci/make-pr-easy-to-review are author-side, never a second gate; `pr-review-canvas` only on Akash's big-PR walkthrough ask.
+- On overlap `interrogate` wins and decides the verdict; the trust card `Review:` line notes any conflicting Team Kit finding. No Team Kit skill runs in the Mon healthcheck; M8 only checks skill references are consistent.
@@ ## Changelog
+- 2026-10-21 plugin inputs added (plugin-integration-2026-10-21.md).
```
(This duplicates two lines between core and sub-harness, which the parent directed. M8 check 7 keeps them byte-identical.)

### 4d. integration-engineer-harness (+1 Connectors row)
```diff
@@ ## Connectors — Specific
 | Cursor CLI `agent` | Long scaffold loops | CLI | Launch-prompt shape | Scaffold proof |
+| Agent Compatibility + cli-for-agents (names only) | Before step 4 publish ask on a plugin repo (bambu-mcp, kalshi-mcp package); `cli-for-agents` when a scaffold adds a CLI | cloud VM, `skills:` line | Read-only scan; fixes go via a normal PR; never publish | `Agent Compatibility Score` + Top fixes in the handoff |
```

### 4e. software-engineer-harness (+1 Connectors row, after Software's Cursor SDK row)
```diff
+| Continual Learning + Agent Compatibility (on ask only) | Named repo agent-readiness: `check-agent-compatibility` → pstack `correct` for repeat mistakes → `continual-learning` for leftover durable facts | cloud VM, `skills:` line | One PR touching only `AGENTS.md`; never commit `.cursor/hooks/state/`; no secrets/PII/Akash-personal prefs (those stay in Grok Bot memory); never fleet skills/`workflows/` | PR diff + Gate |
```

### 4f. pstack-wiring.md §5.7 (edit 2 rows, add 1 row)
```diff
-| recall, teach | skip | skip | transcript mirror is frozen; teaching is Professor's seat (retired) |
+| recall, teach | skip | skip | transcript mirror is frozen; teaching is Professor's seat (retired). Same for Team Kit `workflow-from-chats` and Continual Learning: fleet lessons go only through `feedback-pipeline.md`; `continual-learning` = Software, repo `AGENTS.md` on ask |
-| ketchup | planned | not adopted by name | [UNKNOWN] not found in the installed 0.15.15 copy; auto-update will surface it if it exists |
+| ketchup | planned | not adopted by name | present in the installed copy (2026-10-21); not wired. Akash names it to adopt |
```
(`automate-me` is already in the `make-bot-ui, setup-<PERSON>, automate-me, bro` skip row. No change there.)

### 4g. cloud-launch.md (Constraints + pstack rows)
```diff
-| Constraints | Parked verbs, account/repo locks, **env id** matched to the repo |
+| Constraints | Parked verbs, account/repo locks, **env id** matched to the repo; no `.cursor/hooks/state/` and no unrequested `AGENTS.md` edit in the diff (Continual Learning stop hook) |
-| pstack | `pstack: /poteto-mode; skills: <names only>` (never versions) |
+| pstack | `pstack: /poteto-mode; skills: <names only>` (never versions; pstack and plugin skills per the seat's harness) |
```

### 4h. feedback-pipeline.md (1 line after the Sources table)
```diff
 | Andon / Stuck→route miss | on event | handoffs |
+Plugin chat-miners (Continual Learning, Team Kit `workflow-from-chats`, pstack `automate-me`) are not training sources and never write `workflows/`, skills or bot memory; repo `AGENTS.md` = Software on ask (pstack-wiring §5.7).
```

### 4i. CTO healthcheck M8: plugin reference consistency
`workflows/cto-healthcheck/SKILL.md` (CoS):
```diff
-| M8 rules consistency (contradictions, duplicates, stale refs, lock hashes) | `healthcheck/M8-rules.md` | CoS (the CEO seat) encodes; removals → Akash |
+| M8 rules consistency (contradictions, duplicates, stale refs, lock hashes, plugin refs) | `healthcheck/M8-rules.md` | CoS (the CEO seat) encodes; removals → Akash |
```
`cto/projects/healthcheck/M8-rules.md` (CTO):
```diff
 6. Known contradictions from 2026-10-17 must stay fixed: …
+7. Plugin references: every plugin skill named in a harness, `pstack-wiring.md`, `merge-gate.md` or `cloud-launch.md` resolves in the Skill loader / agent skill catalog (the skills list the seat sees at runtime). Plugin skills are not visible to Shell, so never use `find` for this; a name missing from the catalog is listed UNRESOLVED. Gate lines in cto-harness and merge-gate.md are byte-identical. No harness copies plugin content or pins a version. `interrogate` is the only gate. No stray `/workspace/AGENTS.md` or `.cursor/hooks/state/` on the box.
```

## (e) Routine changes
**None.**
- Continual Learning runs on ask inside Software's existing cloud-launch path, not on a cadence.
- The M8 check rides the existing Mon 08:49 PT healthcheck.
- No new review surface.
- I didn't consider "external platform first", because no routine is being created.

## Totals
- Harness core lines added: SWE +3 (Software) +1 (4e); CTO +2; Shared +1; Integration +1; cto-healthcheck 0 (one row edited).
- State files: merge-gate.md +4, M8 +1, feedback-pipeline +1, pstack-wiring 2 rows edited, cloud-launch 2 rows edited.
- No lock line changes. No routine changes.

## Needs Akash
1. **Continual Learning's stop hook fires in any Cursor session where the plugin is enabled.** That includes his own IDE, where it will write `AGENTS.md` + `.cursor/hooks/state/` into whatever repo he has open. If cloud envs enable it, that's the same unknown as U7. Keep, or disable it for cloud envs? Enabling or disabling plugins is a parked plugin change.
2. Whether to allow a new `AGENTS.md` in `<HANDLE>/raspberry-pi-fun` (there's none today) and kalshi-mcp. The default here is no file until someone asks.
3. None of the batch needs approval: no locks or routines are touched. CoS can apply 4a-4i.

## Re-verify
Resolve plugin skill names through the Skill loader / agent skill catalog (Shell can't see plugin files) and diff the loaded skill text against `/workspace/tmp/cto/src/` (upstream @699e1e74) and `/workspace/tmp/software/src/` when it's readable. Before applying 4b', re-run the lock check (47/47).

## Applied log
- 2026-10-21 ~15:20 PT CTO applied 4c merge-gate.md, 4g cloud-launch.md, 4i M8-rules.md check 7 (reworded: resolve via Skill loader / agent skill catalog, not `find`, because plugin skills aren't visible to Shell). Lock check re-run after apply.
