# Scripts

These scripts keep the harness repository up to date and check it for secrets and personal information before anything is shared. None of them edits the live files that the bots actually use.

| Script | What it does |
|---|---|
| [`sync.sh`](sync.sh) | Copies the live skills, rules, seat profiles and routine definitions into the private harness repository, and removes copies whose live source is gone. It then runs the secret scan. With `--check`, it only reports whether the repository has drifted from the live files. In the private repository it also rebuilds this public copy. |
| [`secret-scan.sh`](secret-scan.sh), [`secret_scan.py`](secret_scan.py) | Look for secrets such as API keys, private keys, tokens and account numbers. With `--redact`, account numbers in the repository copies are masked. |
| [`pii-scan.sh`](pii-scan.sh), [`pii_scan.py`](pii_scan.py) | Look for personal information such as email addresses, phone numbers, IP addresses, account numbers, machine identifiers and street addresses. They exit with an error if they find anything, and they print only the file, the line and the kind of finding. Add `--history` to scan the git history as well. |
| [`locks2.py`](locks2.py) | Checks that the protected lock text, which covers actions such as moving money, sending and deleting, is still present and unchanged byte for byte. |

The private repository also holds the builder that creates this public copy and the private list of personal terms it removes. Those files are not published, because they contain the terms they are meant to remove.
