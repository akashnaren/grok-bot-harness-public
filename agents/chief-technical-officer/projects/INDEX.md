# Chief Technical Officer projects

Index of the project documents owned by the Chief Technical Officer.

Reader rule: match the task to ONE row, open only that file, run its Re-verify, else write `skip:` + why and route. Never open sibling project files.

| Project id | Triggers | Env / id | Open this file only | Owner | Status |
|---|---|---|---|---|---|
| merge-gate | PR, merge, review, interrogate, trust card, gate, revert | n/a | `projects/merge-gate.md` | CTO | active |
| openpi-oversight | Pi, OpenPi, blocker, deploy-proof, CD secrets | env `<ID>` (Software owns) | `projects/openpi-oversight.md` | CTO (Software ops) | active |
| tunnel-infra | tunnel, cloudflared, Tailscale, ACL, box reset | n/a | `projects/tunnel-infra.md` | Software owns OpenPi infra incl. sudo (Akash 2026-10-19); CTO gates | active (Funnel live) |
| healthcheck | healthcheck, routine, transcript, friction, hygiene, disk, freshness, cost | n/a | `projects/healthcheck/INDEX.md` | CTO | active (cutover pending) |
| tech-status | status, Friday, what is open | n/a | `projects/tech-status.md` (= M1) | CTO | active |
| cloud-launch | launch prompt, plan run, env id | n/a | `projects/cloud-launch.md` | CTO (template) | active |
| new-bot | new seat, CreateAgent, census | n/a | `projects/new-bot.md` | CTO | Akash yes only |

Template: `projects/_TEMPLATE.md`. Growth rule: Shared § Harness growth rule.

## Changelog
- 2026-10-11 created.
