# Cadence and Rooms

Fleet Schedule and Shared Room Rules

The live facts about the Pi project are kept in the Software Engineer's Pi project document, which is the source of truth. The lock text below was moved from the core harness unchanged in meaning.

## Triggers

The Pi lock, the room list, the cadence catalog, and questions about which routine runs when.

## Pi and rooms lock

- The Software Engineer owns the mesh network, Tailscale, SSH and deployment. The Application room follows the Software Engineer.
- The Chief Technical Officer owns planning, merging and blockers. The CEO owns cadence only.
- The product is Pi 0.2 High, which lives in the `pi-pair/` directory. The earlier project surfaces are retired.
- The public link is served through Tailscale Funnel. The earlier cloudflared tunnel is retired, and its binary is kept as a fallback.
- The tailnet contains the Software Engineer's box and three Raspberry Pi hosts (pi2, pi3 and pi4).

### Rooms

| Room | Purpose |
|---|---|
| Social | Social digests (sidebar only, no room id). |
| All Hands | Cross-team meetings. |
| Application | Product, Software, Integration and Research. |
| Operations | Operational seats. |
| Executive | The executive seats. |
| Finance | Finance questions. |

## Cadence

As of 2026-10-14, the owner decided that the CEO runs only two routines:

1. **Friday at 4:15 pm Pacific:** the harness optimization. It stays quiet if a scorecard was already written the same day.
2. **Friday at about 5:00 pm Pacific (within 15 minutes):** the Friday team reports and workforce review. The order is an executive check-in, then the subgroups, then All Hands. Only the Fishbowl kick structure is used, and one combined digest is sent.

Retired routines are not recreated. Finance requests are dispatch-only to the finance seat. Agents are never deleted as chat cleanup. There is no weekday advisor fan-out. The Storage Engineer never edits the `workflows/` directory.

## Routine changes that touched the CEO

These changes were resolved on 2026-10-14, when the owner cut the CEO to the two routines above. They are kept for history.

- Trim the weekly workforce review to the roster and the owner's decisions (stays with the CEO).
- The weekly team reports, the weekly harness and skill optimization, and the Friday train night stay with the CEO.

## Re-verify

Check the tailnet and room list with the machine listing tool and with `rules/routing-graph.json`. For routines, healthcheck module M2 checks proof of a run for each routine. The agent-data mirror may be stale.

## Changelog

| Date | Change |
|---|---|
| 2026-10-11 | Moved from the core harness. |
| 2026-10-16 | Synced the cadence section to the owner's routine cut of 2026-10-14 and marked the pending list resolved. |
