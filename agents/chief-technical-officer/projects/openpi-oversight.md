# openpi-oversight   | owner: CTO | status: active | LAST-VERIFIED: 2026-10-11 ~11:55 PT by executor against plan v2 3a, harness-audit-cto-and-coverage 2.1
THIN: points to Software `/workspace/state/software/projects/openpi-pi.md`; never copies Pi facts (one owner).

## Triggers
Pi, OpenPi, pi2/pi3/pi4, blocker, deploy-proof, CD secrets, rollback.

## CTO slice
| Item | Rule | Source |
|---|---|---|
| Blocker / revert call | CTO keeps it | Pi sentence |
| Deploy-proof gate | merged-and-green is not done until the live prove list passes or the fleet is rolled back to a NAMED commit | Pi sentence; plan 5.6 |
| Quiet rule | message Akash only when fully working with no known bugs (OpenPi quiet rule 2026-10-05) | handoffs/cto-tech-status-2026-10-09.md |
| Day-to-day | Software owns mesh/Tailscale/SSH/deploy; CTO is not the Pi worker | tree |

## Re-verify
Open openpi-pi.md Re-verify (do not duplicate); then read newest `/workspace/openpi-qa/REPORT-*.md`.

## Unknowns
Deployed commit per Pi, #106 proof outcome, live tunnel: UNKNOWN (openpi-pi.md U10-U12).

## Changelog
- 2026-10-11 created.
