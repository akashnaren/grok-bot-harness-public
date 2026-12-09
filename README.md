# Grok Bot harness

A working example of how one person runs a **fleet of AI agents ("seats")** with written, diffable, checkable operating rules instead of ad-hoc prompts. This repo is a scrubbed public snapshot of the harnesses, rules and routines that run the fleet owned by Akash.

If you build agent systems, the interesting parts are the structure, not the content:

- **A fixed load order.** Every seat loads the same three things, in the same order: the **Shared kernel** → **House rules** → exactly **one role harness**. No seat loads a sibling's harness. ([`skills/shared-agent-harness`](skills/shared-agent-harness/SKILL.md), [`skills/house-rules`](skills/house-rules/SKILL.md))
- **A kernel that carries the process.** A turn loop (path → judge → act → proof → feedback), a difficulty/routing table, a compute ladder (cheapest surface that still proves the work), park/Andon rules for irreversible actions, and a growth rule that caps how big a harness may get.
- **Role harnesses with one owner per duty.** CEO/CoS, CTO, Product, Software, Research, Integration, Storage, Triage, plus design and review skills. Each says when to load, its locks, and the artifact that would fail if faked.
- **A responsibility tree and a routing graph.** [`rules/responsibility-tree.md`](rules/responsibility-tree.md) says who owns each leaf; [`rules/routing-graph.json`](rules/routing-graph.json) is the machine-readable graph (nodes, edges, signals, actions). Withheld seats appear as nodes with their signals masked, so the graph shape is intact.
- **Locks and checks as code.** Money, send, publish, merge, deploy and delete locks are frozen text; a lock checker (`scripts/locks2.py`) verifies them byte-for-byte. See [`rules/harness-growth-rule.md`](rules/harness-growth-rule.md).
- **Sync and scan scripts.** `scripts/sync.sh` snapshots the live files into a repo, redacts account numbers, and detects drift (`--check`). `scripts/secret_scan.py` (+ gitleaks) is the secret gate and `scripts/pii_scan.py` is the personal-information gate. Both print file:line and a category, never the matched value.
- **An eval approach.** Findings must be proven by a run, test changes live in their own PRs, proofs must name an artifact that fails if faked, and a weekly CTO healthcheck (M1-M8, [`agents/chief-technical-officer/projects/healthcheck/`](agents/chief-technical-officer/projects/healthcheck/)) scores the whole harness. See [`rules/validation-pipeline.md`](rules/validation-pipeline.md) and [`rules/feedback-pipeline.md`](rules/feedback-pipeline.md).

## Layout

| Path | What |
|---|---|
| `skills/<name>/SKILL.md` | Shared kernel, house rules, role harnesses, cross-cutting skills |
| `rules/` | Responsibility tree, routing graph (`.json` + `.md`), growth rule, harness standard and bar, validation, security, feedback, usage |
| `agents/<seat>/profile.json` | Seat name, title and description |
| `agents/<seat>/projects/` | Per-seat sub-harness docs (project index, template, project pages) |
| `routines/` | The generic routine definitions (health checks, team reports) |
| `scripts/` | `sync.sh`, `secret-scan.sh`/`secret_scan.py`, `pii-scan.sh`/`pii_scan.py`, `locks2.py` |

96 files mirrored from 151 private files.

## How to read it

1. Start with [`skills/shared-agent-harness/SKILL.md`](skills/shared-agent-harness/SKILL.md) (the kernel), then [`skills/house-rules/SKILL.md`](skills/house-rules/SKILL.md).
2. Read one role harness, for example [`skills/cto-harness`](skills/cto-harness/SKILL.md) or [`skills/software-engineer-harness`](skills/software-engineer-harness/SKILL.md).
3. Open [`rules/responsibility-tree.md`](rules/responsibility-tree.md) and [`rules/routing-graph.md`](rules/routing-graph.md) to see how work is routed between seats.

Many documents point at runtime paths (`/workspace/state/...`, `/home/box/...`) and at siblings by name (`sand-workflow:<skill>`). Those paths belong to the original deployment, and links to withheld seats will not resolve here.

## Placeholders

Values that identify a person, account or machine were replaced with neutral tokens: `<EMAIL>`, `<AMOUNT>`, `<ACCOUNT>`, `<HOST_IP>`, `<HOST>`, `<ID>`, `<DRIVE_URL>`, `<PHONE>`, `<ADDRESS>`, `<COMPANY>`, `<PERSON>`, `<PLACE>`, `<SCHOOL>`, `<FINANCE_ORG>`, `<HANDLE>`, `<PROJECT>`, `<EVENT>`, `<FAMILY>`. A few personal rules were rewritten generically (for example, "never act on legal or HR documents from a prior employer").

## What's not included

Left out because the files are personal data, not architecture:

- Finance seat (harness, routines, ledger and market readers): personal finance: accounts, holdings, caps and balances.
- Executive Secretary seat (harness, sub-harnesses, routines): private mail, calendar, messages, travel and phone details.
- Profile seat (harness, sub-harnesses, routines): personal profile and career data.
- Social seat (harness, sub-harnesses): personal calendar, interests and locations.
- The Drive-map skill: it describes the structure of the owner's private Drive.
- Two project docs with sensitive personal data: sensitive personal records.
- Three Software seat project docs: a third-party startup project with named collaborators, a home-lab hardware doc with private hosts and addresses, and a case study drawn from a prior employer.
- Personal routines (11 of the 15 routine definitions): they read private mail, finances or personal trackers. The generic routines are kept.
- `rules/CONTINUITY.md`: the running log of the fleet, full of personal context and decisions.
- Private build tooling: the mirror builder, its scrub rules and its personal-term denylist stay in the private repo because they contain the terms they remove.

## Provenance and safety

This mirror is generated from a private repo by a builder that whitelists files, rewrites personal rules, replaces sensitive values with placeholders, and starts a fresh git history. Every build is gated by gitleaks, `scripts/secret_scan.py` and `scripts/pii_scan.py` over the tree and the full history, and a manual spot-check. The builder and its personal-term denylist are not published. If you spot anything that should not be here, open an issue or contact Akash.

## License

No license has been chosen yet. See [`LICENSE.md`](LICENSE.md). Until Akash picks one, all rights are reserved.
