# Feedback Pipeline

How Corrections Become Lasting Rule, Skill, Route and Routine Changes

It is not weight fine-tuning. The fleet learns the way a self-driving system does. An intervention (a point of friction) becomes a clip (a pack of evidence), which produces a policy update (a patch to a harness, skill, route or routine), which is validated in shadow mode and then either kept or rolled back. This document is the source of truth for learning, and tables elsewhere point to it.

## The analogy

| Self-driving system | Fleet |
|---|---|
| An intervention or disengagement | A correction from the owner, a quoted point of friction, an Andon stop, or the wrong owner |
| A training clip | A row in `feedback/log.tsv` with evidence under `feedback/interventions/` |
| A neural network update | A rewrite of a harness, skill, route or routine |
| The safety envelope | Parked actions, money locks and account ids. These are never automatic. |
| Shadow mode or replay | The next routine run, or a blind organic check |
| The fleet training night | On Friday, the workforce review and the harness optimization consume the open interventions. |

## Who owns what

| Step | Owner |
|---|---|
| Capture a miss | Any seat appends to the log and hands it to the Chief of Staff. |
| Label and build the training pack | The Chief of Staff. |
| Automatic encode (high confidence) | The Chief of Staff, on the same day or on the Friday training night. |
| Propose only (low confidence or safety) | The Chief of Staff proposes, and the owner decides through a widget. |
| A new bot or an exclusive lane | The CTO designs it, after a census, and the Chief of Staff writes the harness. |
| Flags on routine efficacy | The CTO raises them in healthcheck module M2, and the Chief of Staff encodes. |
| Blind validation | The Chief of Staff provides the rubric, and the candidate stays blind. |
| Changes to safety, money or parked actions | The owner only. |

## The pipeline

1. **Perceive.** Collect the friction from the sources below.
2. **Judge.** Assign a class and a confidence tier, which decides whether to act automatically or ask.
3. **Act.** Encode the strongest fit, or propose it.
4. **Feedback.** Validate on the next run. Keep the change if it is cheaper or safer, and otherwise roll it back.

### Step 1: Capture

Each intervention is one line in `/workspace/state/feedback/log.tsv`, with the fields timestamp, seat, expected, actual, class, encode path and status.

An optional pack goes in `/workspace/state/feedback/interventions/YYYY-MM-DD-<slug>.md`. It holds the expected and actual behavior, evidence quotes, a candidate patch and the confidence.

| Source | Cadence | Where it goes |
|---|---|---|
| CTO healthcheck module M3 (friction). It reads transcripts only if the corpus is live, and otherwise marks itself blind once. | Mondays at 8:49 am Pacific | `handoffs/cto-healthcheck-*` (formerly `feedback/transcript-health-*`) |
| CTO healthcheck module M2 (routine efficacy and single responsibility) | Mondays at 8:49 am Pacific | `handoffs/cto-healthcheck-*` (formerly `trust/routine-healthcheck-*.md`) |
| Workforce review | Fridays at 7:26 pm Pacific | Chat and handoffs |
| A live correction | On the event | From chat to the log |
| A `diff:` rating or a bad model choice | On the event | Handoffs |
| An Andon stop, or a miss when routing a stuck task | On the event | Handoffs |

Plugin chat miners are not training sources. These are Continual Learning, the Team Kit `workflow-from-chats` skill and the pstack `automate-me` skill. They never write to `workflows/`, skills or bot memory. The repository `AGENTS.md` is written by the Software Engineer on request (pstack-wiring, section 5.7).

### Step 2: Classify

| Class | Meaning |
|---|---|
| One-off | Write a wiki note. Create no skill unless a pattern forms. |
| Recurring | The same miss happened at least twice, or the same instruction was restated. |
| Wrong owner | Fix the routing edge and write a handoff. |
| New ability | Follow the ladder below. |
| Waste | Quiet, coarsen, kill or rewrite the routine. |

### Step 3: Confidence and action

| Tier | Criteria | Action |
|---|---|---|
| High (automatic) | The miss recurred at least twice, or the same fix was already proposed once and the owner is clear. The patch is thin: a one-line harness change, a quiet rule, a coarsened routine, a routing edge, or turning a computer-use path used at least twice into a script. It does not touch safety. | Patch now and set the status to `encoded`. Brief the owner after validation, or in the Friday digest. |
| Medium (automatic, soft) | There is one piece of strong evidence and a clear owner, and no safety issue. | Patch, with a one-line notice to the owner. |
| Low (ask) | A new bot, merging or cutting seats, a plugin install, an unclear owner, or a novel ability. | Show a widget and wait for a yes. |
| Safety (never automatic) | Parked actions, moving money, account locks, deleting an agent, sending from the owner's personal Gmail, and caps on automated trading. | The owner only. |

### Step 4: Encode

Use the strongest fit, in this order:

1. A wiki pattern that records the problem, root cause and fix.
2. A one-line change to a harness, preferring the shared harness and the House rules.
3. A script or a check.
4. A routine rewrite.
5. A new bot, only if the need is standing and no seat covers it (the CTO's new-bot process).

### Step 5: Validate

- Name the proof before calling the work done.
- Check on the next run, or with a blind organic check if behavior changed.
- Keep the change only if it is cheaper or safer. Otherwise roll the skill back. The wiki stays.
- Log the status as `encoded`, `validated`, `rolled-back` or `propose`.

### Step 6: Close

Tell the owner once, or include it in the Friday training digest. Delete the lecture.

## Ladder for a new ability

1. A thin patch to a skill or harness on an existing seat. The Chief of Staff applies it automatically if confidence is high.
2. A standing need with a cadence becomes a routine on that seat. Quieting and coarsening are automatic, and creating a standing routine needs approval.
3. A need with no exclusive lane becomes a new bot, which needs approval.
4. Never create a bot for a one-shot task.

## Friday training night

| Order | Routine | What it does |
|---|---|---|
| 1 | Workforce review, 7:26 pm | Ingests the week's interventions and the top misses. Applies the high and medium automatic items. Shows a widget for low and safety items. Only proposes roster decisions to keep or park a seat. |
| 2 | Harness and skill optimization, 4:15 pm | Patches workflows from the training packs and scores the quality of real-world decisions. Writes a scorecard under handoffs. If both routines fire in the same window, the optimization consumes the open `encoded` and `propose` packs and applies the neural judgment bar. |

The optimization fires earlier on Friday afternoon, and the workforce review in the evening. The optimization still pulls the open log rows, and the workforce review closes the week and asks the roster questions.

## Files

| File | Role |
|---|---|
| `/workspace/state/feedback/log.tsv` | The index of interventions. |
| `/workspace/state/feedback/interventions/` | The clip packs. |
| `/workspace/state/feedback/training-runs/YYYY-MM-DD.md` | The Friday training digest. |
| `/workspace/state/wiki/patterns/` | The encoded patterns. |
| `/workspace/state/trust/routing-graph.json` | The owner edges. |
| `/workspace/state/trust/validation-pipeline.md` | The blind check. |
| `/workspace/state/handoffs/harness-skill-optimize-*.md` | The Friday optimization scorecard. |

## How the owner gives feedback

| The owner says | It becomes |
|---|---|
| "Wrong owner: X should do Y" | A routing change, often automatic. |
| "Never do Z again" | A parked action in the House rules or the shared harness. A new parked action needs approval. |
| "When A, do B" | A skill or routine, automatic if it recurs. |
| "New bot for …" | The CTO's new-bot process, which needs approval. |

One correction leads to one encode, so the owner should not have to explain the same miss again.

## Discovery loops

| Loop | Cadence | Automatic? |
|---|---|---|
| CTO healthcheck M3 (friction) | Mondays at 8:49 am Pacific | High and medium items are encoded automatically. Low items are proposed. |
| CTO healthcheck M2 (routines) | Mondays at 8:49 am Pacific | Findings go to the owning seat in a card. Removals go to the Chief of Staff and then the owner. A new bot needs approval. |
| Workforce review | Fridays at about 5 pm. It was merged into the team reports on 2026-10-14. | Closes the training night and shows a widget for approvals. |
| Harness optimization | Fridays at 4:15 pm | Consumes the packs and scores neural judgment. |
| Encode after a miss | On the event | High-confidence items are automatic on the same day. |

The warehouse of computer-use scripts is `/workspace/state/scripts/`. Promote a UI path that was used at least twice, and never invent metrics.

## Update of 2026-10-11

The owner approved a rollout in which the CTO owns all healthchecks as one weekly run. That run is `cto-healthcheck`, with modules M1 to M7, on Fridays at 9:13 am Pacific and on events. The owner superseded this on 2026-10-19. The Monday 8:49 am Pacific `routine-healthcheck` is now the full run of modules M1 to M8 (M8 was added on 2026-10-17), and the Friday 9:13 am Pacific `cto-tech-status` covers tech status only.

The CTO produces findings and the Chief of Staff encodes them (`/Executive/train`). The two older healthcheck skills are superseded by `cto-healthcheck`. They remain as pointer stubs and are never deleted.
