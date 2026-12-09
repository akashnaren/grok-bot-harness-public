# Scripts

Scripts that keep the harness repository up to date and check it for secrets and personal information.

| Script | Description |
|---|---|
| [sync.sh](sync.sh) | Copies the live skills, rules, seat profiles and routine definitions into the repository and reports drift when run with the check option. |
| [secret-scan.sh](secret-scan.sh) and secret_scan.py | Look for secrets such as API keys, private keys, tokens and account numbers. |
| [pii-scan.sh](pii-scan.sh) and pii_scan.py | Look for personal information such as email addresses, phone numbers, IP addresses and account numbers, and exit with an error on any finding. |
| [locks2.py](locks2.py) | Checks that the protected lock text is present and unchanged byte for byte. |

## Usage

Check the repository for drift, secrets and personal information:

```bash
scripts/sync.sh --check
scripts/secret-scan.sh
scripts/pii-scan.sh --history
```
