# Changelog

## Plain-English rewrite of the README and descriptions

- Rewrote the README, AGENTS.md, this changelog and the routines README in plain, natural English.
- Added a short README to each top-level folder (`skills/`, `agents/`, `rules/`, `scripts/`), with a table that describes every skill and every seat in a sentence or two.
- Rewrote the `description` in each skill's frontmatter and in each seat profile so that it reads as natural sentences. These rewrites apply only to this public copy and come from an override file in the private repository. The live skills were not changed.

## License notice

- Replaced the license placeholder with `LICENSE.md`, which states that all rights are reserved.

## Initial public snapshot

- Published a scrubbed copy of the private harness repository. The builder starts from a list of allowed files, rewrites personal passages and replaces sensitive values with placeholders. The result is checked with gitleaks, `secret_scan.py` and `pii_scan.py` on both the files and the git history.
- Left out the personal seats, the personal routines, the running log and documents that contain personal data. The README lists them under "What's not included".
