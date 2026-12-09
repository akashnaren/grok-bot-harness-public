# tunnel-infra   | owner: CTO | status: active (Funnel live; Software owns OpenPi infra end to end) | LAST-VERIFIED: 2026-10-19 by CTO (Akash confirmed in chat 2026-10-19; Funnel URL 200 + /healthz ok 2026-10-18)

## Triggers
tunnel, trycloudflare, cloudflared, named tunnel, workers.dev, Tailscale, ACL, box reset, recovery kit.

## Locks
| Lock | Value | Source |
|---|---|---|
| OpenPi infra (sudo, tailscaled, cloudflared on pi2/3/4) | Software has full autonomy; supersedes old 'never touch pi4 / no sudo' lock | Akash 2026-10-19 (CTO chat) |
| Hardware (power, cables) | Akash | plan v2 3a |
| Domain, Cloudflare account, money | Akash | CTO core Do not |
| Executes | Software; CTO decides + plans | audit 2.1 |

## Facts
| Fact | Value | Source | verified-on | method | ttl |
|---|---|---|---|---|---|
| Public link | permanent Tailscale Funnel https://<HOST>/ (README PR #115); cloudflared retired 2026-10-18, binary kept as fallback | Software 2026-10-18; CTO probe | 2026-10-18 | curl | 7d |
| Uptime | on-Pi watchdog timers pi2/3/4 + Software berrymind-uptime.sh (5-min no-LLM, webhook "BerryMind uptime alert") | Software 2026-12-01 | 2026-12-01 | report | 7d |
| Tailscale ACL | files `trust/tailscale-acl-backup-2026-10-02.hujson` (rollback) and `...proposed-2026-10-02.hujson`; decision recorded? UNKNOWN | trust dir | 2026-10-11 | doc (not opened) | 30d |
| Box recovery kit | debs under `/workspace/openpi-qa/libs/` used to rebuild openssh/Tailscale after box resets (INFER) | plan v2 B1 #8 | 2026-10-10 | doc | 30d |

## Re-verify
curl the Funnel URL and /healthz; read README on main.

## Unknowns
Live tunnel reachability today; ACL decision; whether the box recovery kit is complete: UNKNOWN.

## Changelog
- 2026-10-11 created.
