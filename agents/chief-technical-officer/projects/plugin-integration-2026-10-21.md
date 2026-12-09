# Plugin Integration

Cursor Plugin Review and Harness Wiring

The review is condensed here. It combines the Software Engineer's signed-off patches for Team Kit, the CLI for Agents plugin and the Cursor SDK with the CTO's additions for Continual Learning and for the roles other than the Software Engineer. The plugins stay unmodified. No routine changed, and no lock text was touched. The Software Engineer's patch is in `/workspace/state/software/plugin-integration-2026-10-21.md`, in sections 4 (the diffs) and 5 (the launch-prompt lines).

## Where the plugin files are

| Plugin | Location and notes |
|---|---|
| Continual Learning | Installed and loaded by the skill loader, but its files are not visible to the shell, so `find` returns nothing. Its behavior comes from upstream version 1.0.0, with a copy in `/workspace/tmp/cto/src/continual-learning/`. Resolve plugin names through the skill catalog and never through `find`. |
| Team Kit, CLI for Agents, Cursor SDK | Also not on the box. Scratch copies are in `/workspace/tmp/software/src/`. |
| Agent Compatibility (`check-agent-compatibility`) | On the box, under the plugin cache. It is a separate plugin from CLI for Agents, and the Software Engineer's patch does not cover it. |
| PR Review Canvas (standalone) | On the box. It wins over the Team Kit copy, and runs only when the owner asks. |
| pstack | On the box, auto-updating and never pinned. It now ships `ketchup`, so the `pstack-wiring.md` row that calls it "not found" was stale. |
| Disk transcripts | The directory `~/.cursor/projects/workspace/agent-transcripts/` holds 18 CLI probe sessions, the newest from 2026-10-16. They are not fleet-seat chats. The live fleet corpus is the Cursor `ReadTranscript` tool, which the CTO's module M3 already uses. |

## What each plugin contains

**Continual Learning 1.0.0** has three parts.

- A `stop` hook. It counts completed turns and, after at least 10 turns, at least 120 minutes and a newer transcript, it asks the agent to run the skill. A trial mode (3 turns and 15 minutes, for 24 hours) applies only if `CONTINUAL_LEARNING_TRIAL_MODE` is set. It writes its state to `./.cursor/hooks/state/continual-learning.json` in the current working directory.
- The skill `continual-learning`, which runs only when invoked explicitly or by the hook. It only calls the subagent.
- The subagent `agents-memory-updater`. It reads or creates `AGENTS.md` in the working directory and scans only new or changed transcripts. It keeps two sections, "Learned User Preferences" and "Learned Workspace Facts", with at most 12 plain bullets each. It excludes secrets, personal information and one-offs, and otherwise replies "No high-signal memory updates."

In short, it is a memory loop for one repository's `AGENTS.md`, driven by Cursor IDE and CLI sessions. It cannot see fleet seat transcripts, it never writes skills, and it would create two new files in whatever directory the hook fires in.

**pstack** is already fused into the harness, and `pstack-wiring.md` is its source of truth. Its learning skills are `reflect` (three reviewers over the active transcript, with learnings routed to edits of existing skills), `correct` (makes repeated classes of mistake impossible, trying architecture, then types, lint and tests, with documentation last), `automate-me` (writes a personal skill from transcripts) and `recall` (a context brief from your own chats and the shared record). All four run only when invoked, and pstack auto-updates and is never pinned.

**Cursor Team Kit 1.2.0** has 18 skills, 2 agents (`ci-watcher` and `thermo-nuclear-code-quality-review`) and 2 always-on rules (`no-inline-imports` and `typescript-exhaustive-switch`). Its only learning skill is `workflow-from-chats`, which mines the last 7 days of Cursor chats into skills, rules or documents, with confidence ratings.

**CLI for Agents 1.0.0** is one skill, `cli-for-agents`. It is a design and review checklist for agent-friendly command-line tools covering flags, layered help, stdin, actionable errors, idempotency, and `--dry-run` and `--yes`.

**Agent Compatibility** is one skill, `check-agent-compatibility`, with four fast read-only agents that scan with the published CLI and check startup, validation and documentation reliability. It returns one Agent Compatibility Score and a list of top fixes, and it needs a checkout.

**Cursor SDK 1.0.0** is one skill, `cursor-sdk`, with 7 references for `@cursor/sdk`: creating, resuming and prompting agents, runtimes, authentication with `CURSOR_API_KEY`, streaming, MCP, and CI and webhook patterns. It is reference only, and CloudAgent remains the only launcher.

## Ownership

Each job has one owner.

| Skill | Owner | When it is used |
|---|---|---|
| Team Kit author-side skills (`loop-on-ci`, `fix-ci`, `review-and-ship`, `make-pr-easy-to-review`, `deslop`, `fix-merge-conflicts`, `check-compiler-errors`, `control-cli`, `control-ui`, `run-smoke-tests`, `verify-this` and `thermo-nuclear`) | The Software Engineer, in the cloud VM. Pull requests from the Integration and Research seats use them only if those seats' harnesses name them. | Per launch, on the `skills:` line. |
| `get-pr-comments` | The CTO, as a gate input, and the Software Engineer for author follow-up | Before `interrogate`. |
| `interrogate` (pstack) | The CTO gives the verdict, and the Software Engineer runs it | Medium and Hard pull requests. This is unchanged. |
| PR Review Canvas (standalone plugin) | The CTO | Only when the owner asks for a walkthrough of a big pull request. |
| `cli-for-agents` | The Software Engineer for scripts and CLIs, and the Integration Engineer when a plugin scaffold adds a CLI. On 2026-10-28 the owner said that Integration keeps `cli-for-agents` as well. | When a CLI or script changes. |
| `check-agent-compatibility` | The Integration Engineer, primarily, and the Software Engineer on request for its repositories | Integration runs it before the publish request. Software runs it on request only. |
| `cursor-sdk` | Nobody, because it is reference only | Never as a launcher. Using the SDK needs a separate proposal and the owner's yes. |
| `continual-learning` and `agents-memory-updater` | The Software Engineer, for a repository's `AGENTS.md` only | On request only (from the owner, the CTO or the Chief of Staff), on a named repository. |
| Learning for the fleet's harnesses and skills | The Chief of Staff, through `feedback-pipeline.md`, with the Research Engineer's harness interface critiques | The existing Friday optimization and the CTO's Monday module M3. |
| `reflect` and `correct` (pstack) | The CTO's healthcheck, after an Andon stop or a repeat, and monthly in M3. The Chief of Staff encodes. | Unchanged. |
| `workflow-from-chats`, `automate-me`, `recall`, `weekly-review`, `what-did-i-get-done`, `new-branch-and-pr`, `ci-watcher` and the Team Kit `pr-review-canvas` | Nobody, because they are not wired | Not used. |

### Why the Software Engineer owns Continual Learning

It is repository-scoped and runs on request only, for these reasons:

- Its only output is a repository-root `AGENTS.md`, which is product-repository content. The Software Engineer owns `/Application/Software/cloud-PR` and the repositories, so the work fits an existing leaf without a tree edit, and the resulting pull request goes through the normal gate.
- It cannot see fleet transcripts. It reads `~/.cursor/projects/<slug>/agent-transcripts`, which holds only frozen CLI probes on the box, and in a fresh cloud VM it sees only that session. So it cannot be the fleet's learning loop.
- The Research Engineer's harness interface review only critiques and never writes, and its target is `workflows/`, not repositories.
- The Chief of Staff already owns fleet learning through `feedback-pipeline`, `UpdateMemory` and harness encodes. Giving it `AGENTS.md` as well would create a second memory surface, which breaks growth rule 5 ("each rule lives once").

## Overlaps and winners

| Job | Winner | Others |
|---|---|---|
| Turning fleet lessons into harness, skill or routing changes | `feedback-pipeline.md`. The Chief of Staff encodes, and the CTO's M3, `reflect`, `correct` and the Research Engineer's critiques feed it. | `continual-learning`, `workflow-from-chats` and `automate-me` never write `workflows/`, skills or fleet memory. |
| The owner's preferences across conversations | Grok Bot memory (`UpdateMemory` and `RecallMemory`) | The "Learned User Preferences" bullets in a repository's `AGENTS.md` must hold repository conventions only. Personal preferences of the owner are dropped in pull request review, and the plugin itself is unchanged. |
| A repeated agent mistake on a repository | pstack `correct`, which fixes structure through architecture, types, lint and tests | `continual-learning` is only for leftover durable facts that cannot be enforced. The order on a request is `check-agent-compatibility`, then `correct`, then `continual-learning`. |
| A one-session lesson after an Andon stop | pstack `reflect`, run by the CTO, with proposals to the Chief of Staff | `continual-learning` is not a substitute for `reflect`. |
| Catching up or resuming | pstack `session-pickup`, which is adopted | `recall` stays skipped, because the corpus is frozen. |
| The verdict on a pull request review | `interrogate`, with `get-pr-comments` as an input | The Team Kit review skills are author-side. |
| A walkthrough of a big pull request | The standalone PR Review Canvas, on the owner's request | The Team Kit `pr-review-canvas` is not used. |
| A score for a repository's readiness for agents | `check-agent-compatibility` | `cli-for-agents` is a complementary, CLI-specific checklist. |
| Launching agents | The CloudAgent tool | `cursor-sdk` is reference only. |

## The patch batch

The patches apply in order: 4a to 4c (the Software Engineer's, fixed) and then 4d to 4i (the CTO's additions). None needs the owner's approval, because no locks or routines are touched.

| Patch | File | Applied by | Lock check |
|---|---|---|---|
| 4a | `workflows/software-engineer-harness/SKILL.md` | Chief of Staff | Not a locked file. |
| 4b | `workflows/cto-harness/SKILL.md` (2 lines) | Chief of Staff | Not locked. |
| 4b' | `workflows/shared-agent-harness/SKILL.md` (1 pointer line) | Chief of Staff | A locked file. A simulated insert left all 47 of 47 lock lines matching (2026-10-21). |
| 4c | `cto/projects/merge-gate.md` | The CTO, applied on 2026-10-21 | Not locked. The Gate steps and the Pi sentence are left verbatim. |
| 4d | `workflows/integration-engineer-harness/SKILL.md` | Chief of Staff | Not locked. |
| 4e | `workflows/software-engineer-harness/SKILL.md` (one extra row after the Software Engineer's rows) | Chief of Staff | Not locked. |
| 4f | `trust/pstack-wiring.md` | Chief of Staff | Not locked. |
| 4g | `cto/projects/cloud-launch.md` | The CTO, applied on 2026-10-21 | Not locked. |
| 4h | `trust/feedback-pipeline.md` | Chief of Staff | Not locked. |
| 4i | `workflows/cto-healthcheck/SKILL.md` and `cto/projects/healthcheck/M8-rules.md` | The Chief of Staff for the skill (pending), and the CTO for the M8 file (applied on 2026-10-21) | Not locked. |

Patches 4a, 4b and 4b' are exactly as in the Software Engineer's sections 4a, 4b and 4c. The shared pointer line already says "e.g." and "each role harness says when", so it also covers Continual Learning and Agent Compatibility, and no second shared line is needed.

### What each remaining patch changes

- **4c, merge gate.** Adds a "Plugin inputs" section with two lines, the same as the CTO harness's park list. First, run `get-pr-comments` before `interrogate`. The Team Kit skills `review-and-ship`, `fix-ci`, `loop-on-ci` and `make-pr-easy-to-review` are author-side and never a second gate, and `pr-review-canvas` runs only on the owner's request for a big-pull-request walkthrough. Second, on overlap `interrogate` wins and decides the verdict, and the trust card's Review line notes any conflicting Team Kit finding. No Team Kit skill runs in the Monday healthcheck, and M8 only checks that skill references are consistent. The two lines are duplicated between the core and the sub-harness on the parent's direction, and M8 check 7 keeps them byte-identical.
- **4d, Integration Engineer harness.** Adds a row to its connector-specific section for Agent Compatibility and `cli-for-agents`, by name only. They run before the publish request on a plugin repository (bambu-mcp or the kalshi-mcp package), and `cli-for-agents` runs when a scaffold adds a CLI. The scan is read-only, fixes go through a normal pull request, and nothing is ever published. The proof is the Agent Compatibility Score and the top fixes in the handoff.
- **4e, Software Engineer harness.** Adds a row for Continual Learning and Agent Compatibility, on request only. For a named repository, the order is `check-agent-compatibility`, then pstack `correct` for repeated mistakes, then `continual-learning` for leftover durable facts. It runs in the cloud VM on the `skills:` line. It produces one pull request that touches only `AGENTS.md`, never commits `.cursor/hooks/state/`, contains no secrets, personal information or personal preferences of the owner (those stay in Grok Bot memory), and never touches fleet skills or `workflows/`. The proof is the pull request diff and the gate.
- **4f, pstack wiring.** Edits two rows of section 5.7 and adds one. The `recall` and `teach` row gains the note that the Team Kit `workflow-from-chats` skill and Continual Learning are excluded, that fleet lessons go only through `feedback-pipeline.md`, and that `continual-learning` belongs to the Software Engineer for a repository's `AGENTS.md` on request. The `ketchup` row now says that it is present in the installed copy (2026-10-21) but not wired, and that the owner names it to adopt it.
- **4g, cloud launch.** The Constraints field adds that the diff must not contain `.cursor/hooks/state/` or an unrequested `AGENTS.md` edit, because of the Continual Learning stop hook. The pstack field now says that pstack and plugin skills come from the seat's harness.
- **4h, feedback pipeline.** Adds one line after the sources table. The plugin chat miners (Continual Learning, the Team Kit `workflow-from-chats` and pstack's `automate-me`) are not training sources and never write `workflows/`, skills or bot memory. A repository's `AGENTS.md` is written by the Software Engineer on request.
- **4i, CTO healthcheck M8.** The M8 row in the healthcheck skill adds plugin references to its list of checks. The M8 document gains check 7, on plugin references, which is described in the M8 document itself.

## Routine changes

There are none. Continual Learning runs on request inside the Software Engineer's existing cloud-launch path, and not on a schedule. The M8 check rides the existing Monday 8:49 am Pacific healthcheck, and there is no new review surface. An external platform was not considered, because no routine is being created.

## Totals

- Lines added to harness cores: Software Engineer, 3 from its own patch and 1 from 4e. CTO, 2. Shared, 1. Integration, 1. The `cto-healthcheck` skill, 0, because one row was edited.
- State files: 4 lines added to `merge-gate.md`, 1 to M8, and 1 to `feedback-pipeline.md`. 2 rows edited in `pstack-wiring.md` and 2 in `cloud-launch.md`.
- No lock line changed, and no routine changed.

## Decisions for the owner

1. The stop hook of Continual Learning fires in any Cursor session where the plugin is enabled. That includes the owner's own IDE, where it writes `AGENTS.md` and `.cursor/hooks/state/` into whichever repository he has open. If cloud environments enable it, the same unknown applies as for item U7. Should it be kept, or disabled for cloud environments? Enabling or disabling plugins is a parked change.
2. Whether to allow a new `AGENTS.md` in the raspberry-pi-fun repository (there is none today) and in kalshi-mcp. The default is no file until someone asks.
3. None of the batch needs approval, because no locks or routines are touched. The Chief of Staff can apply patches 4a to 4i.

## Re-verify

Resolve plugin skill names through the skill loader and the agent skill catalog, because the shell cannot see plugin files. Diff the loaded skill text against `/workspace/tmp/cto/src/` (upstream commit 699e1e74) and `/workspace/tmp/software/src/` when it is readable. Before applying patch 4b', run the lock check again (47 of 47).

## Applied log

On 2026-10-21 at about 3:20 pm Pacific, the CTO applied patch 4c (`merge-gate.md`), patch 4g (`cloud-launch.md`) and check 7 of patch 4i (`M8-rules.md`). Check 7 was reworded to resolve names through the skill loader and the agent skill catalog and not through `find`, because plugin skills are not visible to the shell. The lock check was run again after the changes were applied.
