# M1: Tech Status

Friday Report on Open Items and Blockers

## Triggers

Healthcheck module M1 (tech status). It runs as the Friday 9:13 am Pacific tech-status routine, as part of the full Monday 8:49 am Pacific healthcheck, or on an event.

## Checks

- Repositories, open pull requests and blockers.
- For each deployed project, whether production matches the main branch. Cite the build checks and the hosting service's deploy record, never email. Also report its number of open pull requests.
- Finished projects are not checked.

## Facts

| Item | Value |
|---|---|
| Absorbs | The earlier `cto-tech-status` routine. |
| Findings go to | The owner, and only if they are material. |
| Facts to date-stamp | Repository heads (7 days or the next merge). iCloud IMAP tunnel and box-rejoin health (24 hours). |
| Output | On the Friday run, `/workspace/state/handoffs/cto-tech-status-YYYY-MM-DD.md`: either the full status, or a dated quiet line listing the sources checked. The Monday healthcheck writes `/workspace/state/handoffs/cto-healthcheck-YYYY-MM-DD.md`. A capsule of at most 8 lines goes to the owner only when something needs him. |
| Rule | Send findings to the owning seat in a single card, with at most one message per owner. The CTO never edits another seat's routines, files or harness. |

## Quiet to the owner

Message the owner only when something needs him. Do not raise these closed items again: the safety filter being off (accepted 2026-10-08), the retired project surfaces, and OpenPi being finished (2026-11-28).

## Re-verify

Before each run, re-read the module inputs named under Checks and stamp the last-verified date. State the window and the age of the corpus before mining it.

## Unknowns

The server-side prompt of the tech-status routine is not stored on disk, so its text is unknown.

## Changelog

| Date | Change |
|---|---|
| 2026-10-11 | Created. |
| 2026-12-01 | Dropped the OpenPi and raspberry-pi-fun checks because the project finished on 2026-11-28. Set the Friday output path to `handoffs/cto-tech-status-YYYY-MM-DD.md`. A dated quiet line is required even when the owner is not messaged. |
