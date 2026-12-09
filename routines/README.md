# Routines

Routines are scheduled jobs that a seat runs on a timer. Each routine is stored as an `automation.json` file that holds its name, its prompt, its schedule and its trigger. One routine here is a checklist in Markdown instead.

This folder contains only the routine definitions that are safe to share. Run history and timestamps have been removed, and the routines that touch personal data were left out. The main README explains what was left out under "What's not included".

| Routine | Seat | What it does |
|---|---|---|
| [`routine-healthcheck`](chief-technical-officer/routine-healthcheck/automation.json) | CTO | Runs every week and checks whether the other scheduled routines are doing useful work or wasting effort. |
| [`transcript-healthcheck`](chief-technical-officer/transcript-healthcheck/automation.json) | CTO | Runs on weekdays and reads recent run transcripts to find failures, friction and corrections that keep coming up. |
| [`weekly-team-reports`](chief-executive-officer/weekly-team-reports/automation.json) | CEO | Runs on Fridays and gathers each seat's report into one weekly digest. |
| [`weekly-workforce-review`](chief-executive-officer/weekly-workforce-review/automation.json) | CEO | Runs on Fridays and reviews the seats, how much work each one carries, and whether any should be retired. |
| [`KEEP-PRESSURE-monday.md`](storage-engineer/KEEP-PRESSURE-monday.md) | Storage | A Monday checklist for checking disk space and proposing cleanup for approval. |
