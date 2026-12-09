# merge-gate   | owner: CTO | status: active | LAST-VERIFIED: 2026-10-11 ~11:55 PT by executor against plan v2 5.5-5.6; harness-audit-cto-and-coverage 2.1; CONTINUITY 2026-10-11

## Triggers
PR, merge, review, interrogate, trust card, gate, revert.

## Locks
| Lock | Value | Source |
|---|---|---|
| Gate is a precondition, never an auto-merge | CTO writes `Gate: pass|hold` in the trust card; CTO does not edit code or skills | plan v2 5.6 |
| interrogate never on Finance trades | the gate does not apply to Finance (Kalshi) trades | plan v2 5.6 |
| Who merges | Software squash-merges kalshi-mcp (CFO-accepted) and, under the Pi sentence below, raspberry-pi-fun PRs; Product/Integration PRs use the same gate; CTO never merges unless Akash names it | plan v2 5.6; CONTINUITY |

## Pi merge authority (Akash-approved 2026-10-11 11:41 PT; the only intended lock change; same sentence as SWE Park and House rule 6)
Software Engineer may squash-merge a PR on <HANDLE>/raspberry-pi-fun only when CI is green, the trust card is complete with 'Gate: pass' written by the CTO, and, if the PR changes the chat request path, a no-restart probe on a pi4 scratch dir passed. A merge is not done until the live prove list passes or the fleet is rolled back to a named commit. CTO keeps the blocker and revert call. Temporal and every other repo stay merge-parked.

## Gate (all true; plan v2 5.6, verbatim)
1. SWE (PR owner) runs `deslop`, `no-comments`, then `interrogate` (reviewer Grok 4.7 medium, per Akash 2026-12-01 default) as pstack's opening-a-pr already prescribes for a PR-opening subagent.
2. CTO reads the verdict, not the whole diff. **Merge gate = all true:** CI green; trust card complete (`Unproven` filled); no unresolved **Act on** item (each fixed with a commit or dismissed with a reason CTO accepts); for Hard, CTO re-runs `interrogate` on the final diff or accepts the owner's run in writing; `facts-verified` stamp fresh; no project lock touched without the lock's owner. interrogate/TRUST flags quiet cheats (`.skip`/`.only`/fixme, fewer asserts, longer timeouts/retries, wider mocks, quarantine, snapshot updates).
3. CTO writes `Gate: pass|hold` in the trust card. CTO keeps the blocker/revert call and does not edit code or skills.
4. Who merges: unchanged by this plan: Software squash-merges kalshi-mcp (CFO-accepted) and, as practiced, Pi PRs; the gate is the precondition. Easy PRs merge on green CI + prove output + lite card. The gate does not apply to Finance (Kalshi) trades (no interrogate on trades).
5. After merge on Pi: **deploy-proof is a second gate** (the #104 lesson): merged-and-green is not done until the live prove list passes or the fleet is rolled back to a named commit. The report states the commit running on each Pi.


## Plugin inputs (CTO 2026-10-21; same two lines as cto-harness Park)
- Gate input: run `get-pr-comments` (cursor-github MCP reads) before `interrogate`. Team Kit review-and-ship/fix-ci/loop-on-ci/make-pr-easy-to-review are author-side, never a second gate; `pr-review-canvas` only on Akash's big-PR walkthrough ask.
- On overlap `interrogate` wins and decides the verdict; the trust card `Review:` line notes any conflicting Team Kit finding. No Team Kit skill runs in the Mon healthcheck; M8 only checks skill references are consistent.

## Build/deploy from source (Akash 2026-10-21 4:03 PM PT; Software owns)
- Trust card `Proved: <run URL | sha> -> <literal output>`. A merge is done only when Software confirms the deploy from source: cd run success + each target's running SHA = merged SHA + /health ok (Pi order pi3, pi2, pi4).

## Trust card (plan v2 5.5, verbatim)
One file per Medium/Hard task (Easy gets a 4-line version) at `/workspace/state/handoffs/<task>/TRUST.md`, linked from the PR and the handoff reply. Akash reads the header; everything else is a pointer.
```
TRUST  <task>  <date PT>
diff: <tier> model:grok-4.7 medium (or the model Akash named) why:<signals>  facts-verified:<date>@<sha>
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
Mapping of pstack artifacts: `opening-a-pr` sections (Why / What changed / Scope / Tradeoffs / Blast Radius / Verification) are the PR body; `show-me-your-work` TSV rows (ts, phase, decision, why, evidence pointer, result) are the Trail; `interrogate` buckets (Act on / Consider / Noted / Dismissed + Agreement Map) are Review; the cross-model "Attention" section of show-me-your-work is how a second model family audits the first. Evidence pointers must resolve (commit sha, PR number, file path); a row whose pointer does not resolve is superseded by a new row, never edited.


## Workflow by tier (plan v2 5.4 row 8-9)
Easy: CTO spot check on request; trust card lite. Medium: `interrogate` (Grok 4.7 medium). Hard: `interrogate` + CTO re-run if Act-on items; trust card + `decisions.tsv`.

## Re-verify
Read the card header and `facts-verified` stamp; compare to `list_commits` since the stamp (cursor-github read-only). For Pi merges check production CD secrets first (U2: a merge to main may auto-sync pi3).

## Unknowns
U2 CD secrets state; U7 whether pstack is enabled in a cloud env.

## Changelog
- 2026-10-11 created from plan v2 and the approved Pi sentence.
- 2026-10-21 plugin inputs added (plugin-integration-2026-10-21.md).
- 2026-10-21 Build/deploy-from-source section (build-deploy-sot-2026-10-21.md).

