#!/usr/bin/env python3
"""secret_scan.py - scan the grok-bot-harness working tree (excluding .git).

Checks: gitleaks (if installed), then pattern checks for API-key prefixes,
private-key blocks, JWTs, bearer tokens, credential assignments, long
hex/base64 strings, card numbers (Luhn-checked), long digit runs (account
numbers when next to an account-like label; extra labels may be listed in
scripts/pii-denylist.txt as `account-context: <label>` lines when that private file exists),
phone numbers and street addresses. Personal-detail flags (emails, dollar
amounts, private IPs, UUIDs) are listed for information only.

Output never prints a matched value in full: values are masked.

Usage: secret_scan.py [--redact]
  --redact  replace full account/policy numbers in the REPO copy with
            "[REDACTED …<last-4>]" (live originals are never touched).
Exit 1 when secret-pattern hits remain.
"""
import json, os, re, shutil, subprocess, sys
from pathlib import Path

repo = Path(__file__).resolve().parent.parent
if "--root" in sys.argv:
    repo = Path(sys.argv[sys.argv.index("--root") + 1]).resolve()
quiet = "--quiet" in sys.argv

class _Null:
    def write(self, *a): pass
    def flush(self): pass
if quiet:
    sys.stdout = _Null()
redact = "--redact" in sys.argv[1:]
files = sorted(p for p in repo.rglob("*") if p.is_file() and ".git" not in p.relative_to(repo).parts)

def mask(s):
    return f"<len={len(s)} starts {s[:4]!r}>"

def read(p):
    try:
        return p.read_text()
    except (UnicodeDecodeError, OSError):
        return None

secret_hits, review_hits = [], []

print("--- gitleaks")
gl = shutil.which("gitleaks") or (str(Path.home() / ".local/bin/gitleaks") if (Path.home() / ".local/bin/gitleaks").exists() else None)
if gl:
    r = subprocess.run([gl, "dir", str(repo), "--no-banner", "--redact", "-c", str(repo / ".gitleaks.toml"), "-f", "json", "-r", "/dev/stdout"],
                       capture_output=True, text=True)
    try:
        findings = json.loads(r.stdout or "[]")
    except json.JSONDecodeError:
        findings = []
        print("  (could not parse gitleaks output)")
    ver = subprocess.run([gl, "version"], capture_output=True, text=True).stdout.strip()
    for f in findings:
        fp = Path(f["File"])
        fp = str(fp.resolve().relative_to(repo)) if fp.is_absolute() else str(fp)
        secret_hits.append((fp, f.get("StartLine"), "gitleaks:" + f["RuleID"], ""))
    print(f"  gitleaks {ver}: {len(findings)} finding(s)")
else:
    print("  gitleaks not installed; pattern checks only")

SECRET_PATTERNS = {
    "api-key sk-": re.compile(r"(?<![A-Za-z0-9])sk-[A-Za-z0-9_-]{20,}"),
    "github token": re.compile(r"gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}"),
    "slack token": re.compile(r"xox[baprs]-[A-Za-z0-9-]{10,}"),
    "aws key": re.compile(r"AKIA[0-9A-Z]{16}"),
    "google api key": re.compile(r"AIza[0-9A-Za-z_-]{30,}"),
    "private key block": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    "jwt": re.compile(r"eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{5,}"),
    "bearer token": re.compile(r"[Bb]earer\s+[A-Za-z0-9._~+/=-]{16,}"),
    "credential assignment": re.compile(r"(?i)(password|passwd|pwd|token|secret|api[_-]?key|apikey)[\"']?\s*[:=]\s*[\"']?([^\s\"'`]{8,})"),
}
LONG_HEX = re.compile(r"\b[0-9a-fA-F]{40,}\b")
LONG_B64 = re.compile(r"(?<![A-Za-z0-9+/_-])[A-Za-z0-9+/]{40,}={0,2}(?![A-Za-z0-9+/_=-])")
CARD = re.compile(r"(?<!\d)(?:\d{4}[ -]?){3}\d{4}(?!\d)")
DIGITS = re.compile(r"(?<![\d.])\d{9,17}(?!\d)(?!\.\d)")
PHONE = re.compile(r"(?<![\d.])(?:\+?1[ .-]?)?\(?\d{3}\)?[ .-]\d{3}[ .-]\d{4}(?![\d.])")
STREET = re.compile(r"\b\d{2,6} [A-Z][a-z]+ (?:St|Street|Ave|Avenue|Rd|Road|Blvd|Boulevard|Dr|Drive|Ln|Lane|Way|Ct|Court|Pl|Place)\b")
def _acct_labels():
    labels = ["acct", "account", "policy", "certificate", "cert", "card"]
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pii-denylist.txt")
    if os.path.isfile(p):
        for ln in open(p):
            if ln.startswith("account-context:"):
                labels.append(re.escape(ln.split(":", 1)[1].strip()))
    return labels
ACCT_BEFORE = re.compile(r"\b(" + "|".join(_acct_labels()) + r")\s*`?\s*$", re.I)
REDACTED = re.compile(r"\[REDACTED")

def luhn(num):
    d = [int(c) for c in num if c.isdigit()]
    s, alt = 0, False
    for x in reversed(d):
        if alt:
            x *= 2
            if x > 9:
                x -= 9
        s += x
        alt = not alt
    return s % 10 == 0

def read_repo(f):
    return read(f)

texts = {f: read(f) for f in files}
texts = {f: t for f, t in texts.items() if t is not None}

# Pass 1: learn account/policy numbers from labelled context, so unlabelled
# repeats of the same number elsewhere are caught too.
known_accounts = set()
for f, t in texts.items():
    for line in t.splitlines():
        for m in DIGITS.finditer(line):
            if ACCT_BEFORE.search(line[:m.start()]):
                known_accounts.add(m.group(0))

for f, text in texts.items():
    rel = str(f.relative_to(repo))
    for i, line in enumerate(text.splitlines(), 1):
        for label, pat in SECRET_PATTERNS.items():
            for m in pat.finditer(line):
                if label == "credential assignment":
                    val = m.group(2)
                    if not (re.search(r"\d", val) and re.search(r"[A-Za-z]", val)) or val.startswith(("/", "$", "<", "`")):
                        review_hits.append((rel, i, "assignment-like prose (no value)"))
                        continue
                secret_hits.append((rel, i, label, mask(m.group(0))))
        for m in LONG_HEX.finditer(line):
            review_hits.append((rel, i, "long hex (sha256/git sha)"))
        for m in LONG_B64.finditer(line):
            s = m.group(0)
            if re.fullmatch(r"[0-9a-fA-F]+", s):
                continue
            review_hits.append((rel, i, "long path/slug/doc-id"))
        for m in CARD.finditer(line):
            if luhn(m.group(0)) and "orcid" not in line.lower():
                secret_hits.append((rel, i, "card number (luhn ok)", mask(m.group(0))))
            else:
                review_hits.append((rel, i, "16-digit-like id, luhn fail (e.g. ORCID)"))
        for m in DIGITS.finditer(line):
            s = m.group(0)
            before = line[:m.start()]
            if len(s) == 13 and s.startswith("1"):
                review_hits.append((rel, i, "epoch-ms timestamp"))
            elif ACCT_BEFORE.search(before) or s in known_accounts:
                secret_hits.append((rel, i, "account/policy number", f"<{len(s)} digits, last-4 …{s[-4:]}>"))
            else:
                review_hits.append((rel, i, "long digit run (job req / CI run / migration ids)"))
        for m in PHONE.finditer(line):
            secret_hits.append((rel, i, "phone number", mask(m.group(0))))
        for m in STREET.finditer(line):
            secret_hits.append((rel, i, "street address", mask(m.group(0))))

print("--- secret-pattern hits")
for h in secret_hits:
    print(f"  {h[0]}:{h[1]}: {h[2]} {h[3] if len(h) > 3 else ''}")
print(f"  total: {len(secret_hits)}")

print("--- review hits (classified non-secret)")
agg = {}
for h in review_hits:
    agg.setdefault(h[2], set()).add(f"{h[0]}:{h[1]}")
for k, v in sorted(agg.items()):
    v = sorted(v)
    print(f"  {k}: {len(v)} location(s); e.g. {', '.join(v[:4])}")

print("--- personal-detail flags (informational)")
flags = {
    "email": re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
    "dollar amount": re.compile(r"(?<![\w\"'\\])\$\d[\d,]*(?:\.\d\d)?"),  # skips shell positional args and regex escapes
    "private/tailscale IP": re.compile(r"\b(?:100|10|192\.168)\.\d{1,3}\.\d{1,3}\.\d{1,3}\b"),
    "uuid (agent/env/machine id)": re.compile(r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b"),
}
for name, pat in flags.items():
    vals = {}
    for f in files:
        t = read(f)
        if t is None:
            continue
        for line in t.splitlines():
            for m in pat.finditer(line):
                vals.setdefault(m.group(0), set()).add(str(f.relative_to(repo)))
    fl = sorted(set().union(*vals.values())) if vals else []
    print(f"  {name}: {len(vals)} distinct value(s) in {len(fl)} file(s)")
    if name == "email":
        for v in sorted(vals):
            print(f"      {v}: {', '.join(sorted(vals[v]))}")

redacted_files = []
if redact:
    for f in files:
        t = read(f)
        if t is None:
            continue
        nt = t
        for v in known_accounts:
            nt = re.sub(r"(?<!\d)" + re.escape(v) + r"(?!\d)", "[REDACTED …" + v[-4:] + "]", nt)
        if nt != t:
            f.write_text(nt)
            redacted_files.append(str(f.relative_to(repo)))
    print("--- redaction pass changed:", ", ".join(redacted_files) or "nothing (already redacted or none)")

existing = []
for f in files:
    t = read(f)
    if t is None:
        continue
    for i, line in enumerate(t.splitlines(), 1):
        if REDACTED.search(line) and not str(f.relative_to(repo)).startswith("scripts/"):
            existing.append(f"{f.relative_to(repo)}:{i}")
print(f"--- [REDACTED] markers present in repo copies: {len(existing)}")
for e in existing:
    print("  " + e)

remaining = secret_hits
if redact and secret_hits:
    remaining = []
    for f in files:
        t = read(f)
        if t is None:
            continue
        rel = str(f.relative_to(repo))
        for v in known_accounts:
            for i, line in enumerate(t.splitlines(), 1):
                if re.search(r"(?<!\d)" + re.escape(v) + r"(?!\d)", line):
                    remaining.append((rel, i, "account/policy number still present", ""))
    others = [h for h in secret_hits if h[2] != "account/policy number"]
    remaining += others
    print(f"--- after redaction: {len(remaining)} secret-pattern hit(s) remain")

if remaining:
    print("RESULT: review needed (secret-pattern hits above)")
    sys.exit(1)
print("RESULT: clean (no secret-pattern hits)")
