# Routines

Scheduled jobs that the fleet's seats run on a timer.

Each routine is defined by an automation.json file that holds its name, prompt, schedule and trigger. The Monday disk hygiene routine is a Markdown checklist instead.

| Routine | Seat | Description |
|---|---|---|
| [Routine healthcheck](chief-technical-officer/routine-healthcheck/automation.json) | Chief Technical Officer | Checks weekly whether scheduled routines are doing useful work. |
| [Transcript healthcheck](chief-technical-officer/transcript-healthcheck/automation.json) | Chief Technical Officer | Reads recent run transcripts on weekdays to find failures, friction and repeated corrections. |
| [Weekly team reports](chief-executive-officer/weekly-team-reports/automation.json) | Chief Executive Officer | Gathers each seat's report into one weekly digest on Fridays. |
| [Weekly workforce review](chief-executive-officer/weekly-workforce-review/automation.json) | Chief Executive Officer | Reviews the seats, their workload and whether any should be retired, on Fridays. |
| [Monday disk hygiene](storage-engineer/KEEP-PRESSURE-monday.md) | Storage Engineer | Checks disk space and proposes cleanup for approval. |
