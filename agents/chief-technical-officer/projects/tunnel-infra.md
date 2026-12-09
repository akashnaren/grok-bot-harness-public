# Tunnel Infrastructure

Tunnels, Private Networking and Access Rules

## Triggers

Tunnel, trycloudflare, cloudflared, named tunnel, workers.dev, Tailscale, ACL, box reset, recovery kit.

## Locks

| Lock | Value | Source |
|---|---|---|
| OpenPi infrastructure (sudo, tailscaled and cloudflared on pi2, pi3 and pi4) | The Software Engineer has full autonomy. This replaces the older rule never to touch pi4 or use sudo. | Owner, 2026-10-19, in the CTO chat |
| Hardware (power and cables) | The owner. | Plan v2, section 3a |
| Domain, Cloudflare account and money | The owner. | The CTO core harness, "Do not" list |
| Execution | The Software Engineer executes. The CTO decides and plans. | Audit, section 2.1 |

## Facts

| Fact | Value | Source | Verified | Method | Time to live |
|---|---|---|---|---|---|
| Public link | A permanent Tailscale Funnel address, described in the README of pull request 115. The cloudflared tunnel was retired on 2026-10-18 and its binary is kept as a fallback. | Software Engineer, 2026-10-18, and a CTO probe | 2026-10-18 | curl | 7 days |
| Uptime | Watchdog timers on pi2, pi3 and pi4, plus the Software Engineer's `berrymind-uptime.sh` script. The script runs every 5 minutes without an LLM and posts to a webhook named "BerryMind uptime alert". | Software Engineer, 2026-12-01 | 2026-12-01 | Report | 7 days |
| Tailscale ACL | Two files in the trust directory: the rollback backup `tailscale-acl-backup-2026-10-02.hujson` and the proposed policy `tailscale-acl-proposed-2026-10-02.hujson`. Whether a decision was recorded is unknown. | Trust directory | 2026-10-11 | Document (not opened) | 30 days |
| Box recovery kit | Debian packages under `/workspace/openpi-qa/libs/`, used to rebuild openssh and Tailscale after a box reset (inferred). | Plan v2, B1 item 8 | 2026-10-10 | Document | 30 days |

## Re-verify

Use curl on the Funnel address and its `/healthz` path, and read the README on the main branch.

## Unknowns

Whether the tunnel is reachable today, what was decided about the ACL, and whether the box recovery kit is complete are all unknown.
