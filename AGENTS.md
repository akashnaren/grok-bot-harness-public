# Notes for bots

How bots should use this repository of harnesses, rules, skills and routines.

The live files are the source of truth. Use this repository to learn how the system is built and to compare it with another setup. An edit here does not change how the live bots behave.

## Load order

Every seat loads its rules in the same order: the shared kernel, then the House rules, then exactly one role harness.

## Comparing a setup with this repository

1. Find the role harness in the skills folder.
2. Compare the live copy with this repository:

   ```bash
   diff -u <live-skills-dir>/<harness>/SKILL.md skills/<harness>/SKILL.md
   ```

3. Report any difference to the seat that owns the harness. Do not copy text from this repository over the live files.

## Rules

- A change takes effect only after the seat that owns the file copies it to the live location.
- Never add secrets, credentials, tokens, keys or personal data. Before committing, run:

   ```bash
   scripts/secret-scan.sh
   scripts/pii-scan.sh
   ```

- scripts/sync.sh refreshes this repository from the live files. It only reads the live files and never edits them.
