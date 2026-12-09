# Merge Gate

PR Review and Merge Readiness Decisions

## Triggers

Pull request, merge, review, interrogate, trust card, gate, and revert.

## Locks

| Lock | Value | Source |
|---|---|---|
| The gate is a precondition, never an automatic merge | The CTO writes `Gate: pass` or `Gate: hold` in the trust card. The CTO does not edit code or skills. | Plan v2, section 5.6 |
| No `interrogate` on finance trades | The gate does not apply to finance trades on Kalshi. | Plan v2, section 5.6 |
| Who merges | The Software Engineer squash-merges kalshi-mcp, once the finance seat has accepted it, and, under the Pi sentence below, raspberry-pi-fun pull requests. Product and Integration pull requests use the same gate. The CTO never merges unless the owner names the CTO. | Plan v2, section 5.6, and the continuity record |

## Pi merge authority

The owner approved this on 2026-10-11 at 11:41 am Pacific. It is the only intended lock change, and it uses the same sentence as the Software Engineer's park list and House rule 6.

The Software Engineer may squash-merge a pull request on the raspberry-pi-fun repository only when CI is green, the trust card is complete with "Gate: pass" written by the CTO, and, if the pull request changes the chat request path, a no-restart probe on a pi4 scratch directory passed. A merge is not done until the live prove list passes or the fleet is rolled back to a named commit. The CTO keeps the blocker and revert decision. Temporal and every other repository stay merge-parked.

## The gate

The text of plan v2, section 5.6, applies word for word. All of the following must be true.

1. The Software Engineer, who owns the pull request, runs `deslop`, `no-comments` and then `interrogate`. The reviewer is Grok 4.7 at medium effort, under the owner's default of 2026-12-01. This is what pstack's `opening-a-pr` already prescribes for a subagent that opens a pull request.
2. The CTO reads the verdict and not the whole diff. The merge gate requires:
   - CI is green.
   - The trust card is complete, including the Unproven line.
   - No Act-on item is unresolved. Each is fixed with a commit or dismissed with a reason the CTO accepts.
   - For a Hard task, the CTO re-runs `interrogate` on the final diff or accepts the owner's run in writing.
   - The `facts-verified` stamp is fresh.
   - No project lock was touched without the lock's owner.

   `interrogate` and the trust card flag quiet cheats: `.skip`, `.only` or fixme markers, fewer assertions, longer timeouts or retries, wider mocks, quarantined tests, and snapshot updates.
3. The CTO writes `Gate: pass` or `Gate: hold` in the trust card. The CTO keeps the blocker and revert decision and does not edit code or skills.
4. Who merges is unchanged by this plan. The Software Engineer squash-merges kalshi-mcp, once the finance seat has accepted it, and, as is the practice, Pi pull requests. The gate is the precondition. Easy pull requests merge on green CI, the proof output and a lite card. The gate does not apply to finance trades on Kalshi, and `interrogate` does not run on trades.
5. After a Pi merge, deploy proof is a second gate (the lesson of pull request 104). A change that is merged and green is not done until the live prove list passes or the fleet is rolled back to a named commit. The report states the commit running on each Pi.

## Plugin inputs

The CTO added these two lines on 2026-10-21, and they match the CTO harness's park list.

- Run `get-pr-comments` (reads through the cursor-github MCP) before `interrogate`. The Team Kit skills `review-and-ship`, `fix-ci`, `loop-on-ci` and `make-pr-easy-to-review` are author-side and are never a second gate. `pr-review-canvas` runs only on the owner's request for a big-pull-request walkthrough.
- On overlap, `interrogate` wins and decides the verdict. The trust card's Review line notes any conflicting Team Kit finding. No Team Kit skill runs in the Monday healthcheck, and module M8 only checks that skill references are consistent.

## Build and deploy from source

This is the owner's rule of 2026-10-21 at 4:03 pm Pacific, and the Software Engineer owns it.

The trust card's Proved line reads `Proved: <run URL | sha> -> <literal output>`. A merge is done only when the Software Engineer confirms the deploy from source. That means the continuous deployment run succeeded, the running commit on each target equals the merged commit, and the health check passes. The Pi order is pi3, pi2, then pi4.

## The trust card

This is the text of plan v2, section 5.5. There is one file for each Medium or Hard task, and an Easy task gets a four-line version. It lives at `/workspace/state/handoffs/<task>/TRUST.md` and is linked from the pull request and the handoff reply. The owner reads the header, and everything else is a pointer.

```
TRUST  <task>  <date PT>
diff: <tier> model:grok-4.7 medium (or the model the owner named) why:<signals>  facts-verified:<date>@<sha>
Plan:        <plan file>               (Medium/Hard)
Proved:      <command -> literal output, red->green>           principle-prove-it-works, tdd
Blast:       <the one safety fact proven by running code>      blast-radius
Review:      interrogate verdict: Act on <n> fixed / Consider <n> / Dismissed <n>, reviewed by <models>; quiet cheats: none|<list>
Trail:       decisions.tsv <path>  (Attention section: reviewed by <other-family model>)   Hard or >1h
Numbers:     <metric before -> after>, limiter, repeat count    benchmark-checklist, explain-the-number
Principles:  <names that changed a decision>                    Medium/Hard
Unproven:    <what was not checked and why>        (mandatory; "none" is allowed)
Gate:        CTO <pass|hold> <date>
```

The pstack artifacts map onto the card as follows.

| pstack artifact | Where it goes |
|---|---|
| The `opening-a-pr` sections (Why, What changed, Scope, Tradeoffs, Blast Radius and Verification) | The body of the pull request. |
| The `show-me-your-work` rows of a TSV file (timestamp, phase, decision, reason, evidence pointer and result) | The Trail line. |
| The `interrogate` buckets (Act on, Consider, Noted and Dismissed, plus an agreement map) | The Review line. |
| The cross-model "Attention" section of `show-me-your-work` | The way a second model family audits the first. |

Evidence pointers must resolve to a commit hash, a pull request number or a file path. A row whose pointer does not resolve is superseded by a new row, and is never edited.

## Workflow by tier

| Tier | Review |
|---|---|
| Easy | A CTO spot check on request, and a lite trust card. |
| Medium | `interrogate` with Grok 4.7 at medium effort. |
| Hard | `interrogate`, a CTO re-run if there are Act-on items, a trust card and `decisions.tsv`. |

This follows rows 8 and 9 of plan v2, section 5.4.

## Re-verify

Read the card header and the `facts-verified` stamp. Compare them with the commits since the stamp, using the read-only `list_commits` tool of cursor-github. For Pi merges, check the production CD secrets first (unknown U2: a merge to main may automatically sync pi3).

## Unknowns

U2, the state of the CD secrets, and U7, whether pstack is enabled in a cloud environment.

## Changelog

| Date | Change |
|---|---|
| 2026-10-11 | Created from plan v2 and the approved Pi sentence. |
| 2026-10-21 | Added the plugin inputs (see the plugin integration document). |
| 2026-10-21 | Added the build and deploy from source section (`build-deploy-sot-2026-10-21.md`). |
