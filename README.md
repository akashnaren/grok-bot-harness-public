# Grok Bot harness

This repository contains the written rules that run a small team of AI agents. Each agent in the team is called a seat. Every seat follows the same shared rules, has one clearly defined job, and has to show proof before it claims that work is done.

Because the rules live in plain files, they can be read, compared and checked like code. When a seat makes the same mistake twice, the fix goes into a rule or a check instead of being repeated in chat, so the harness slowly becomes the record of how the team is supposed to work.

This is a scrubbed public copy of those rules. Personal details have been removed or replaced with placeholders, and some seats and documents were left out entirely, but the structure is unchanged.

[How the harness works](#how-the-harness-works) · [Repository layout](#repository-layout) · [Safety checks](#safety-checks) · [Reading or adapting it](#reading-or-adapting-it) · [What's not included](#whats-not-included) · [License](#license)

## How the harness works

Every seat loads the same three things, in the same order, before it starts any work.

1. **The shared kernel** ([`skills/shared-agent-harness`](skills/shared-agent-harness/SKILL.md)) describes how a turn of work runs from start to finish. It covers how a seat decides how hard a task is and where it should go, which model coding agents use by default, how to choose the cheapest way to get reliable proof, and what to do when a seat is stuck.
2. **The House rules** ([`skills/house-rules`](skills/house-rules/SKILL.md)) set the safety defaults for the whole team. Reading is the default, and anything irreversible, especially moving money, waits for the owner's explicit approval.
3. **One role harness** gives the seat its own job, such as coordinating the team, reviewing pull requests, writing product specs or routing incoming requests. A seat loads only its own role harness and never a sibling's.

Two documents describe how work moves between seats. The [responsibility tree](rules/responsibility-tree.md) lists each area of work and names the one seat that owns it. The [routing graph](rules/routing-graph.md) describes the seats and the handoffs between them, and [`routing-graph.json`](rules/routing-graph.json) holds the same graph in a form that programs can read. A few seats were withheld from this public copy. They still appear in the graph, but their details are masked, so the overall shape stays visible.

## Repository layout

| Folder | What you will find there |
|---|---|
| [`skills/`](skills/README.md) | The shared kernel, the House rules, one role harness for each seat, and a few skills that several seats share. |
| [`agents/`](agents/README.md) | One folder for each seat, holding its profile and the short documents for its individual projects. |
| [`routines/`](routines/README.md) | The scheduled jobs that are safe to share, such as the weekly healthchecks and team reports. |
| [`rules/`](rules/README.md) | The cross-cutting rule documents: ownership, routing, validation, feedback, security and usage. |
| [`scripts/`](scripts/README.md) | The scripts that snapshot the live files into a repository and check for secrets and personal information. |

This copy includes 107 files, built from 151 files in the private repository. The rest were left out for the reasons listed below.

## Safety checks

The rules that protect money, sending messages, publishing, merging, deploying and deleting are written as fixed text. A small checker, [`scripts/locks2.py`](scripts/locks2.py), compares that text byte for byte and fails if anyone has changed it. This keeps the most important rules from drifting quietly.

Before anything is published, three scanners look over the files and the full git history. [gitleaks](https://github.com/gitleaks/gitleaks) and [`scripts/secret_scan.py`](scripts/secret_scan.py) look for secrets such as keys and tokens. [`scripts/pii_scan.py`](scripts/pii_scan.py) looks for personal information such as email addresses, phone numbers, IP addresses, account numbers and names on a private list. The scanners report the file, the line and the kind of finding, but never the value itself.

The quality checks follow the same idea of proof. A finding only counts if a run or a test shows it. Changes to tests go in their own pull requests. Whenever a seat says that work is finished, it has to point to something that would fail if the work were fake. Once a week, the CTO healthcheck scores the whole harness across eight areas, from routines and friction to disk, cost and rule consistency. You can read more in the [validation pipeline](rules/validation-pipeline.md) and the [feedback pipeline](rules/feedback-pipeline.md).

## Reading or adapting it

If you are new here, start with the [shared kernel](skills/shared-agent-harness/SKILL.md), then read the [House rules](skills/house-rules/SKILL.md). After that, pick one role harness, such as the [CTO harness](skills/cto-harness/SKILL.md) or the [Software engineer harness](skills/software-engineer-harness/SKILL.md). Finish with the [responsibility tree](rules/responsibility-tree.md) and the [routing graph](rules/routing-graph.md) to see how the seats divide and hand off work.

If you want to adapt the ideas for your own agents, the most useful parts to borrow are the fixed load order, the rule that each duty has exactly one owner, the locks on irreversible actions, and the habit of turning repeated corrections into checks. [AGENTS.md](AGENTS.md) explains how a bot should use this repository, for example to compare its own setup against this snapshot.

Many documents mention file paths from the original setup, such as `/workspace/state/...`, and link to other skills by name, such as `sand-workflow:<skill>`. Those paths and links belong to the original deployment, and links to withheld seats will not open here.

## Placeholders

Where a value identified a person, an account or a machine, it was replaced with a neutral placeholder. The placeholders are `<EMAIL>`, `<AMOUNT>`, `<ACCOUNT>`, `<HOST_IP>`, `<HOST>`, `<ID>`, `<DRIVE_URL>`, `<PHONE>`, `<ADDRESS>`, `<COMPANY>`, `<PERSON>`, `<PLACE>`, `<SCHOOL>`, `<FINANCE_ORG>`, `<HANDLE>`, `<PROJECT>`, `<EVENT>` and `<FAMILY>`. A few personal rules were also rewritten in general terms.

## What's not included

Some files were left out because they are personal data rather than architecture:

- The finance seat: its harness, routines and readers deal with personal accounts, holdings and balances.
- The executive secretary seat: its harness, project documents and routines deal with private mail, calendar, messages, travel and phone details.
- The profile seat: its harness, project documents and routines deal with personal profile and career information.
- The social seat: its harness and project documents deal with a personal calendar, interests and locations.
- The skill that maps the owner's Google Drive: it describes the layout of a private Drive.
- Two project documents with sensitive personal data: they contain sensitive personal records.
- Three project documents from the software seat: one is about an outside startup project with named collaborators, one describes home-lab hardware with private hosts and addresses, and one is a case study drawn from a former employer.
- Eleven of the fifteen routine definitions: they read private mail, finances or personal trackers. The general-purpose routines are included.
- `rules/CONTINUITY.md`: it is the running log of the team and is full of personal context and decisions.
- The private build tooling: the builder, its scrub rules and its list of personal terms stay in the private repository, because they contain the very terms they remove.

## How this copy is made

A builder in the private repository creates this copy. It starts from a list of allowed files, rewrites personal rules in general terms, and replaces sensitive values with placeholders. Each rebuild adds a new commit on top of this repository's existing history instead of starting over. Every build has to pass gitleaks, `secret_scan.py` and `pii_scan.py` on both the files and the history, and a person also spot-checks a sample by hand. The builder and its private list of personal terms are not published. If you notice anything that should not be here, please open an issue or contact Akash.

## License

All rights reserved. See [`LICENSE.md`](LICENSE.md). No permission is granted to use, copy, modify or redistribute this repository without written permission from Akash.
