# storage projects INDEX   | owner: Storage Engineer | LAST-VERIFIED: 2026-10-11 ~11:55 PT (listing only)
Reader rule: match the task to ONE row, open only that file, run its Re-verify, else write `skip:` + why and route. Never open sibling project files.

| Project id | Triggers | Env / id | Open this file ONLY | Owner | Status |
|---|---|---|---|---|---|
| keep-pressure-monday | Monday disk hygiene, df, purge | `box-disk-health.sh` | `projects/keep-pressure-monday.md` | Storage | active |

Proof path: `/workspace/state/scripts/proof/box-disk-health-YYYY-MM-DD.txt`; latest status doc seen: `/workspace/state/handoffs/box-disk-health-2026-10-05.md`.

Template: `projects/_TEMPLATE.md`. Growth rule: Shared § Harness growth rule.

## Changelog
- 2026-10-11 created.
