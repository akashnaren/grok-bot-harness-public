#!/usr/bin/env python3
"""pii_scan.py - personal-information gate for the grok-bot-harness repos.

Exits 1 when any file (or any file in git history with --history) contains
personal information. It NEVER prints a matched value: only file:line and the
category, so the report itself is safe to paste anywhere.

Categories
  email, ipv4, hostname, phone, dollar, account, uuid, id, drive-id, street,
  job-search, health, denylist:<name>   (denylist terms never printed)

Usage
  pii_scan.py [--root DIR] [--history] [--denylist FILE] [--quiet]
    --root DIR      directory to scan (default: the repo this script lives in)
    --history       also scan every blob and commit message in git history
    --denylist FILE personal-name denylist (default: scripts/pii-denylist.txt
                    next to this script, used only when present; the private
                    repo keeps it, the public mirror does not ship it)
    --quiet         print only the summary line

Denylist format, one entry per line:  category: term
  term is matched case-insensitively on word boundaries; prefix with ~ for a
  raw regex. Lines starting with # are comments.
"""
import re, subprocess, sys
from pathlib import Path

args = sys.argv[1:]
def opt(name, default=None):
    if name in args:
        i = args.index(name)
        return args[i + 1] if i + 1 < len(args) else default
    return default

root = Path(opt("--root") or Path(__file__).resolve().parent.parent).resolve()
history = "--history" in args
quiet = "--quiet" in args
deny_path = Path(opt("--denylist") or Path(__file__).resolve().parent / "pii-denylist.txt")

# ---- categories -----------------------------------------------------------
CATS = {
    "email": re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+"),
    "ipv4": re.compile(r"(?<![\d.])(?:\d{1,3}\.){3}\d{1,3}(?![\d.]*\d)"),
    "hostname": re.compile(r"(?i)\b[\w-]+\.ts\.net\b|\b[\w-]+\.local\b|\bAkashs-[\w-]+|\btail[0-9a-f]{5,8}\b"),
    "phone": re.compile(r"(?<![\d.-])(?:\+\d{1,3}[ .-]?)?\(?\d{3}\)?[ .-]\d{3}[ .-]\d{4}(?![\d-])|\+\d{1,3}[ .-]?\d{6,12}\b"),
    "dollar": re.compile(r"\$\s?\d|\bUSD\s?\d|\b\d[\d,.]*\s?(?:USD|dollars?|bucks)\b|(?i:\b(?:one|two|three|four|five|six|seven|eight|nine|ten|fifteen|twenty|fifty|hundred|thousand)\s+(?:dollars?|bucks)\b)"),
    "account": re.compile(r"(?i)\[REDACTED|\blast[- ]?4\b|\bending(?: in)? \d{4}\b|[x*•●]{2,}\s?\d{4}\b|\b(?:acct|account|policy|cert(?:ificate)?|card)\s*(?:no\.?|number|#)?\s*[:#]?\s*\d{4,}\b|\b\d{9,17}\b"),
    "uuid": re.compile(r"(?i)\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b|\b(?:bc|dpl|prj|team|env)_[A-Za-z0-9]{8,}\b|\b[0-9a-f]{8}(?:…|\.\.\.)"),
    "id": re.compile(r"(?i)(?<![\d.\-/])(?!20[0-9]{6}\b)\d{6,8}\b(?![.\-]\d)|\bmachine ?Id\b\s*[:=`]|\bserverId\b|\b(?:requisition|req)\s*(?:id|#|no\.?)?\s*[:#]?\s*\d{4,}"),
    "drive-id": re.compile(r"docs\.google\.com/|drive\.google\.com/|(?<![\w/.\-])(?=[A-Za-z0-9_-]{25,})(?=[A-Za-z0-9_-]*\d)(?=[A-Za-z0-9_-]*[A-Z])(?=[A-Za-z0-9_-]*[a-z])[A-Za-z0-9_-]{25,}(?![\w/.\-])"),
    "street": re.compile(r"\b\d{1,6} (?:[NSEW]\.? )?[A-Z][a-z]+(?: [A-Z][a-z]+)? (?:St|Street|Ave|Avenue|Rd|Road|Blvd|Boulevard|Dr|Drive|Ln|Lane|Way|Ct|Court|Pl|Place|Pkwy|Parkway)\b\.?"),
    "job-search": re.compile(r"(?i)\bapplication tracker\b|\bjob[- ](?:lane|watch|scan|search|boards?|digest|assistant|template)s?\b|\bhd shortlist\b|\brecruiter|\binterview(?:s| prep)\b|\bfull time interviews\b|\boffer letter\b|\bapplied to\b|\bresume (?:bank|pdf|version)|\bcover letter\b|\bcommute rank|\bcareer page\b|\bjob (?:nodes?|row)\b|\byc-ss\b|\btalent-profile\b|\brole-mail\b"),
    "health": re.compile(r"(?i)\bapple[- ]health\b|\bhealthkit\b|\bwhoop\b|\bheart[- ]rate\b|\bresting hr\b|\bhrv\b|\bvo2\b|\bsleep (?:score|stage|data)\b|\bblood (?:pressure|sugar|test|work)\b|\bprescription\b|\bmedication\b|\bdiagnos(?:is|es|ed)\b|\bhealth (?:page|data)\b|\binsurance (?:cert|card|id|member|policy|claim)|/ops/health\b|\bhealth export\b"),
}

def load_denylist(p):
    out = []
    if not p.is_file():
        return out
    for line in p.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or ":" not in line:
            continue
        cat, term = [x.strip() for x in line.split(":", 1)]
        if not term or cat == "account-context":
            continue
        flags = re.I
        if term.startswith("="):  # case-sensitive literal (for words that are also plain English)
            term, flags = term[1:], 0
        pat = term[1:] if term.startswith("~") else r"(?<![A-Za-z0-9])" + re.escape(term) + r"(?![A-Za-z0-9])"
        out.append((f"denylist:{cat}", re.compile(pat, flags)))
    return out

DENY = load_denylist(deny_path)
ALL = [(k, v) for k, v in CATS.items()] + DENY

ALLOWED_EMAIL = re.compile(r"[\w.+-]+@example\.invalid")  # the only allowed address: neutral commit identity

def scan_text(label, text, findings):
    text = ALLOWED_EMAIL.sub("", text)
    rel = label.split("@")[0]
    allow = ALLOW.get(rel, set())
    code = rel.endswith((".sh", ".py"))
    for i, line in enumerate(text.splitlines(), 1):
        for cat, pat in ALL:
            if allow == "*" or cat in allow:
                continue
            if cat == "dollar" and code:
                pat = CODE_DOLLAR
            if pat.search(line):
                findings.append((label, i, cat))

def is_text(b):
    return b"\0" not in b[:4096]

findings = []
files = [p for p in sorted(root.rglob("*")) if p.is_file() and ".git" not in p.relative_to(root).parts]
# Tool scripts that must spell out the very patterns they detect. Exempt only for
# the named categories; everything else (emails, ids, denylist terms...) still applies.
ALLOW = {"scripts/pii_scan.py": "*", "scripts/secret_scan.py": {"account", "dollar"}, "scripts/sync.sh": {"account", "dollar"}}
CODE_DOLLAR = re.compile(r"\$\d{2,}|\$\d[\d,]*[.,]\d|\$\d+[kKmM]\b|\bUSD\s?\d")  # code files: ignore shell positional args
for p in files:
    try:
        b = p.read_bytes()
    except OSError:
        continue
    if not is_text(b):
        continue
    scan_text(str(p.relative_to(root)), b.decode(errors="replace"), findings)

hist_blobs = hist_commits = 0
if history:
    def git(*a, binary=False):
        r = subprocess.run(["git", "-C", str(root), *a], capture_output=True)
        return r.stdout if binary else r.stdout.decode(errors="replace")
    revs = git("rev-list", "--all").split()
    seen = set()
    for rev in revs:
        hist_commits += 1
        msg = git("log", "-1", "--format=%an <%ae>%n%cn <%ce>%n%B", rev)
        scan_text(f"<commit {rev[:8]} message>", msg, findings)
        for line in git("ls-tree", "-r", "-z", rev).split("\0"):
            if not line:
                continue
            meta, path = line.split("\t", 1)
            sha = meta.split()[2]
            if sha in seen:
                continue
            seen.add(sha)
            b = git("cat-file", "-p", sha, binary=True)
            if is_text(b):
                hist_blobs += 1
                scan_text(f"{path}@{rev[:8]}", b.decode(errors="replace"), findings)

if not quiet:
    for label, ln, cat in findings:
        print(f"{label}:{ln}: {cat}")
by = {}
for _, _, cat in findings:
    by[cat] = by.get(cat, 0) + 1
scope = f"{len(files)} file(s)" + (f", history {hist_commits} commit(s)/{hist_blobs} blob(s)" if history else "") + f", denylist {len(DENY)} term(s)"
if findings:
    print("categories: " + ", ".join(f"{k}={v}" for k, v in sorted(by.items())))
    print(f"PII RESULT: {len(findings)} finding(s) ({scope})")
    sys.exit(1)
print(f"PII RESULT: clean ({scope})")
