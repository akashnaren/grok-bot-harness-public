# Pi 0.2 High

Product Specs for the Pi Hardware Board

It is a pointer only. All Pi repository, deployment and merge facts live in the Software Engineer's OpenPi document (`/workspace/state/software/projects/openpi-pi.md`), which is the single copy. Open that file for any Pi fact, and do not copy facts here.

## Triggers

Pi 0.2 High, the Pi board, pi-pair specs, and the Monday and Wednesday Pi board meetings in the Application room.

## Locks

| Lock | Value |
|---|---|
| Repository, subtree and environment | The raspberry-pi-fun repository, its `pi-pair/` subtree, and its own cloud environment id. |
| Room | The Application room, with the Pi board meeting on Monday and Wednesday. |
| What Product does | Writes constraints and `implement` labels on issues, and decides to ship or not from proof that goes from red to green. |
| What Product does not do | Merge or deploy. Relabel an issue `implement` without constraints and proof. Take over the Software Engineer's day-to-day work. |
| Merging | The Software Engineer squash-merges Pi pull requests under the owner's gate sentence of 2026-10-11 (see the OpenPi document). Product never merges. |

## Facts

| Fact | Value | Verified | Method | Time to live |
|---|---|---|---|---|
| Earlier project surfaces | Retired. There is no Cloudflare or port 8787 front door until the owner names one. Source: the responsibility tree and the usage-balance document. | 2026-10-11 | Document | 30 days |
| Spec for a novel, multi-step feature | Rated Medium, which means Opus plans it (shared routing). Source: plan v2, section 12. | 2026-10-11 | Document | 30 days |

## Re-verify

Run the re-verify steps in the OpenPi document: repository heads, open pull requests and the README address. Confirm that an issue has constraints and proof before it is labeled `implement`.

## Handoff

Post in the Application room and leave the card in `/workspace/state/handoffs/`. The Software Engineer implements. The CTO steps in on a blocker or a Hard task.

## Unknowns

The live deployment state of the fleet is unknown. See the OpenPi document.
