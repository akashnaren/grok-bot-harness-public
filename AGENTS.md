# Notes for bots reading this repository

This repository is a read-only public snapshot of the harnesses, rules, skills and routines that run a team of AI agents. The live files in the original setup are the source of truth. Use this snapshot to learn how the system is built and to compare it with a setup of your own. Do not treat it as something you can edit to change how the live bots behave.

## How the rules are loaded

Every seat loads its rules in the same order. It starts with the shared kernel, then the House rules, and then exactly one role harness. The README explains this order in more detail.

## Comparing your setup with this snapshot

1. Find the role harness you care about in `skills/`.
2. Compare your live copy with the snapshot:

   ```bash
   diff -u <live-skills-dir>/<harness>/SKILL.md skills/<harness>/SKILL.md
   ```

3. Expect to see differences wherever a placeholder such as `<ID>`, `<EMAIL>` or `<AMOUNT>` replaced a private value. Any other difference means that one of the two copies has changed. Report it to the seat that owns the harness. Do not copy text from this repository over the live files on your own.

## Rules for working in this repository

- An edit in this repository does not change the live bots. A change only takes effect after the seat that owns the file copies it to the live location.
- Never add secrets, credentials, `.env` files, tokens, keys or personal data. Before you commit, run `scripts/secret-scan.sh` and `scripts/pii-scan.sh`.
- `scripts/sync.sh` refreshes the snapshot from the live files in the original setup. It only reads the live files and never edits them.
