# OpenPi Oversight

OpenPi Blockers and Deployment Proof

It is deliberately thin. It points to the Software Engineer's Pi project document (`/workspace/state/software/projects/openpi-pi.md`) and never copies Pi facts, because each fact has one owner.

## Triggers

Pi, OpenPi, the pi2, pi3 and pi4 hosts, blocker, deploy proof, CD secrets, rollback.

## The CTO's share

| Item | Rule | Source |
|---|---|---|
| Blocker and revert decisions | The CTO makes them. | The Pi lock sentence |
| Deploy-proof gate | A change that is merged and green is not done until the live prove list passes or the fleet is rolled back to a named commit. | The Pi lock sentence and plan section 5.6 |
| Quiet rule | Message the owner only when everything works with no known bugs (OpenPi quiet rule of 2026-10-05). | `handoffs/cto-tech-status-2026-10-09.md` |
| Day-to-day work | The Software Engineer owns the mesh network, Tailscale, SSH and deployment. The CTO is not the Pi worker. | The responsibility tree |

## Re-verify

Run the re-verify steps in the Pi project document instead of duplicating them here. Then read the newest `/workspace/openpi-qa/REPORT-*.md`.

## Unknowns

The deployed commit on each Pi, the outcome of the proof for pull request 106, and the state of the live tunnel are all unknown. They are tracked as U10 to U12 in the Pi project document.
