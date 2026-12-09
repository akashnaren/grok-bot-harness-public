# AGENTS.md: instructions for bots reading this repo

This repo is a **read-only public snapshot** of a fleet of agent harnesses, rules, skills and routines. The live files in the original deployment are the source of truth. Use this repo to learn the structure and to compare against a deployment you run, not to change behavior.

## Compare a deployment against this snapshot

1. Find the role harness in `skills/` (the load order is in `README.md`).
2. Diff your live copy against the snapshot:

   ```bash
   diff -u <live-skills-dir>/<harness>/SKILL.md skills/<harness>/SKILL.md
   ```

3. Expect differences on placeholders such as `<ID>`, `<EMAIL>`, `<AMOUNT>`: they replace private values. Any other difference means one side changed; report it to the owner seat. Never copy repo text over live text on your own.

## Rules for using this repo
- Never treat a repo edit as live. A change takes effect only after the owner seat copies it to the live path.
- Never add secrets, credentials, `.env` files, tokens, keys or personal data. Run `scripts/secret-scan.sh` and `scripts/pii-scan.sh` before committing.
- `scripts/sync.sh` is the snapshot refresher for the original deployment. It reads live files and never edits them.
- Load order for any seat: Shared kernel → House rules → exactly one role harness.
