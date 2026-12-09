#!/usr/bin/env bash
# sync.sh - refresh the grok-bot-harness snapshot from the live Grok Bot computer.
#
# Copies (never moves or edits) the live skills, rule docs, seat profiles,
# seat sub-harnesses and on-disk routine definitions into this repo, prunes
# mirror files whose live source is gone, then runs scripts/secret-scan.sh.
#
# Usage: scripts/sync.sh [--dry-run] [--no-scan] [--no-public] [--check]
#   --dry-run  show what would change, write nothing
#   --no-scan  skip the secret scan/redaction pass at the end
#   --no-public  skip refreshing the scrubbed public mirror (private repo only)
#   --check    read-only drift check (Monday CTO healthcheck): compares the
#              live files (after the same redaction) with the repo HEAD,
#              reports uncommitted changes and unpushed commits. Writes
#              nothing in the repo. Exit 0 = in sync, 1 = drift, 2 = error.
#
# After copying, scripts/secret-scan.sh --redact replaces full account/policy
# numbers in the REPO copies with "[REDACTED …<last-4>]". Live files are never
# edited. A plain `diff` of a live file against its repo copy therefore shows
# those redaction markers as differences; AGENTS.md explains how to compare.
#
# Idempotent: a second run with unchanged live sources changes nothing.
# Never reads or copies: /home/box/.secrets/, box-secrets.json,
# host-secrets.json, /workspace/state/scripts/credentials/, *.env files.
set -euo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
STAGE="$(mktemp -d)"
trap 'rm -rf "$STAGE"' EXIT
SKILLS_SRC="/home/box/agent-data/workflows"
TRUST_SRC="/workspace/state/trust"
AGENTS_SRC="/home/box/agent-data/agents"
STATE_SRC="/workspace/state"

DRY=0; SCAN=1; CHECK=0; PUBLIC=1
for a in "$@"; do
  case "$a" in
    --check) CHECK=1 ;;
    --dry-run) DRY=1 ;;
    --no-scan) SCAN=0 ;;
    --no-public) PUBLIC=0 ;;
    -h|--help) sed -n '2,16p' "$0"; exit 0 ;;
    *) echo "unknown arg: $a" >&2; exit 2 ;;
  esac
done

# Current rule docs (allow-list; nothing else from trust/ is mirrored).
RULES=(
  responsibility-tree.md routing-graph.json routing-graph.md CONTINUITY.md
  harness-growth-rule.md harness-ai-readable-standard-2026-09-28.md
  harness-bar.md INDEX.md README.md all-bots.md architecture-index.md
  sdlc-flow.md validation-pipeline.md security-validation.md skill-maintain.md
  pstack-wiring.md feedback-pipeline.md usage-balance.md
)

# Seat -> state dir holding its sub-harnesses (seat slug = profile name, kebab-case).
declare -A SEAT_STATE=(
  [chief-executive-officer]=ceo
  [chief-technical-officer]=cto
  [chief-financial-officer]=
  [executive-secretary]=secretary
  [product-engineer]=product
  [software-engineer]=software
  [research-engineer]=research
  [data-sync-engineer]=integration
  [profile-lead]=profile
  [social-lead]=social
  [storage-engineer]=storage
  [triage-engineer]=triage
  [all-hands]=
)

# Indexed sub-harnesses that do not use the "# <id> | owner: <seat>" header.
EXTRA_SUBHARNESS=(
)

# mirror_dir <src> <dst> [allow-list...]: copy files (skipping backups, env and
# secret-named files), and delete dst files whose source is gone. Uses python
# (rsync is not installed on the Grok Bot computer).
mirror_dir() {
  python3 - "$@" <<'PY'
import os, shutil, sys
from pathlib import Path
dry = False  # staging dir: always written; --dry-run applies at the final step
src, dst = Path(sys.argv[1]), Path(sys.argv[2])
allow = set(sys.argv[3:])
def skip(rel: Path):
    n = rel.name
    if ".bak" in n or n.endswith(".env") or n.startswith(".env"):
        return True
    if "secret" in n.lower() or n.endswith((".key", ".pem")):
        return True
    if allow and (len(rel.parts) != 1 or n not in allow):
        return True
    return False
wanted = set()
for q in sorted(src.rglob("*")):
    if q.is_symlink() or not q.is_file():
        continue
    rel = q.relative_to(src)
    if skip(rel):
        continue
    wanted.add(rel)
    d = dst / rel
    if d.exists() and d.read_bytes() == q.read_bytes():
        continue
    print(("  would copy " if dry else "  copy ") + str(d))
    if not dry:
        d.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(q, d)
if dst.is_dir():
    for d in sorted(dst.rglob("*"), reverse=True):
        if d.is_file() and d.relative_to(dst) not in wanted:
            print(("  would prune " if dry else "  prune ") + str(d))
            if not dry:
                d.unlink()
        elif d.is_dir() and not any(d.iterdir()) and not dry:
            d.rmdir()
PY
}

echo "== skills/ <- $SKILLS_SRC"
mkdir -p "$STAGE/skills"
mirror_dir "$SKILLS_SRC" "$STAGE/skills"

echo "== rules/ <- $TRUST_SRC (allow-list of ${#RULES[@]} docs)"
mkdir -p "$STAGE/rules"
mirror_dir "$TRUST_SRC" "$STAGE/rules" "${RULES[@]}"

echo "== agents/ and routines/ <- $AGENTS_SRC + $STATE_SRC/<seat>/projects"
DRY=0 REPO="$STAGE" AGENTS_SRC="$AGENTS_SRC" STATE_SRC="$STATE_SRC" \
SEAT_STATE_JSON="$(for k in "${!SEAT_STATE[@]}"; do printf '%s\t%s\n' "$k" "${SEAT_STATE[$k]}"; done | python3 -c 'import sys,json;print(json.dumps(dict(l.rstrip("\n").split("\t") for l in sys.stdin)))')" \
EXTRA_JSON="$(printf '%s\n' "${EXTRA_SUBHARNESS[@]}" | python3 -c 'import sys,json;print(json.dumps([l.strip() for l in sys.stdin if l.strip()]))')" \
python3 - <<'PY'
import json, os, re, shutil, sys
from pathlib import Path

dry = os.environ["DRY"] == "1"
repo = Path(os.environ["REPO"])
agents_src = Path(os.environ["AGENTS_SRC"])
state_src = Path(os.environ["STATE_SRC"])
seat_state = json.loads(os.environ["SEAT_STATE_JSON"])
extra = set(json.loads(os.environ["EXTRA_JSON"]))

def slugify(name):
    s = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    return s or "unnamed"

def is_backup(p: Path):
    return ".bak" in p.name

def sub_harness(p: Path, rel: str):
    if p.suffix != ".md" or is_backup(p):
        return False
    if rel in extra:
        return True
    try:
        head = p.read_text(errors="replace").splitlines()[:5]
    except OSError:
        return False
    return any(l.startswith("# ") and "| owner:" in l for l in head)

def write_if_changed(dst: Path, data: bytes):
    if dst.exists() and dst.read_bytes() == data:
        return
    print(("  would write " if dry else "  write ") + str(dst.relative_to(repo)))
    if not dry:
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_bytes(data)

def copy_if_changed(src: Path, dst: Path):
    write_if_changed(dst, src.read_bytes())
    if not dry:
        shutil.copystat(src, dst, follow_symlinks=False)

keep_agents = set()   # paths under agents/ that must exist
keep_routines = set() # paths under routines/ that must exist
seat_rows = []

for d in sorted(p for p in agents_src.iterdir() if p.is_dir()):
    prof = d / "profile.json"
    if not prof.is_file():
        continue
    p = json.loads(prof.read_text())
    name = p.get("name") or d.name
    slug = slugify(name)
    out = {k: p.get(k, "") for k in ("name", "title", "description")}
    seat_dir = repo / "agents" / slug
    write_if_changed(seat_dir / "profile.json", (json.dumps(out, indent=2, ensure_ascii=False) + "\n").encode())
    keep_agents.add(seat_dir / "profile.json")

    # sub-harnesses
    sdir = seat_state.get(slug, "")
    subs = []
    if sdir:
        pdir = state_src / sdir / "projects"
        if pdir.is_dir():
            cands = [q for q in pdir.glob("*.md")] + [q for q in pdir.glob("*/*.md")]
            # one level of nesting only (e.g. cto/projects/healthcheck/)
            for q in sorted(set(cands)):
                rel = str(q.relative_to(state_src))
                if any(part in ("backups", "backup") for part in q.relative_to(pdir).parts):
                    continue
                if q.is_symlink() or not q.is_file():
                    continue
                if sub_harness(q, rel):
                    sub_rel = q.relative_to(pdir)
                    dst = seat_dir / "projects" / sub_rel
                    copy_if_changed(q, dst)
                    keep_agents.add(dst)
                    subs.append(str(sub_rel))

    # routines: automation.json definitions and loose .md files; runs.json (run logs) skipped
    routines = []
    adir = d / "automations"
    if adir.is_dir():
        for q in sorted(adir.rglob("*")):
            if q.is_symlink() or not q.is_file() or is_backup(q):
                continue
            if q.name == "automation.json" or q.suffix == ".md":
                dst = repo / "routines" / slug / q.relative_to(adir)
                copy_if_changed(q, dst)
                keep_routines.add(dst)
                routines.append(str(q.relative_to(adir)))
    seat_rows.append((slug, name, subs, routines))

# prune mirror files whose live source disappeared (generated docs are kept)
for top, keep in (("agents", keep_agents), ("routines", keep_routines)):
    base = repo / top
    if not base.is_dir():
        continue
    for q in sorted(base.rglob("*"), reverse=True):
        if q.is_file() and q.name != "README.md" and q not in keep:
            print(("  would prune " if dry else "  prune ") + str(q.relative_to(repo)))
            if not dry:
                q.unlink()
        elif q.is_dir() and not any(q.iterdir()):
            if not dry:
                q.rmdir()

print("== seats")
for slug, name, subs, routines in sorted(seat_rows):
    print(f"  {slug:26s} sub-harnesses={len(subs):2d}  routine files={len(routines):2d}  {', '.join(routines)}")
PY

if [ "$SCAN" = 1 ]; then
  echo "== redact account/policy numbers in the staged copies"
  python3 "$REPO/scripts/secret_scan.py" --root "$STAGE" --redact --quiet || true
fi

if [ "$CHECK" = 1 ]; then
  echo "== check: live (after redaction) vs repo HEAD, plus git state"
  CHECK_RC=0
  python3 - "$STAGE" "$REPO" <<'PY' || CHECK_RC=$?
import subprocess, sys
from pathlib import Path
stage, repo = Path(sys.argv[1]), Path(sys.argv[2])
MIRRORED = ("skills", "rules", "agents", "routines")

def git(*args, binary=False):
    r = subprocess.run(["git", "-C", str(repo), *args], capture_output=True)
    return r.returncode, (r.stdout if binary else r.stdout.decode(errors="replace"))

rc, head = git("rev-parse", "--verify", "HEAD")
if rc != 0:
    print("  ERROR: repo has no HEAD commit"); sys.exit(2)

# files committed at HEAD under mirrored folders
rc, out = git("ls-tree", "-r", "--name-only", "-z", "HEAD", "--", *MIRRORED)
head_files = {p for p in out.split("\0") if p}
head_files = {p for p in head_files if Path(p).name != "README.md"}

stage_files = set()
for top in MIRRORED:
    for q in (stage / top).rglob("*") if (stage / top).is_dir() else []:
        if q.is_file() and q.name != "README.md":
            stage_files.add(str(q.relative_to(stage)))

drift = []
for rel in sorted(stage_files | head_files):
    if rel not in head_files:
        drift.append(("not in repo HEAD (live has it)", rel)); continue
    if rel not in stage_files:
        drift.append(("in repo HEAD but live source is gone", rel)); continue
    rc, blob = git("show", f"HEAD:{rel}", binary=True)
    if (stage / rel).read_bytes() != blob:
        drift.append(("differs from repo HEAD", rel))

print(f"  mirrored files: live {len(stage_files)}, repo HEAD {len(head_files)}")
for why, rel in drift:
    print(f"  DRIFT: {rel}: {why}")

# working tree vs HEAD (uncommitted) and local vs origin (unpushed)
rc, st = git("status", "--porcelain")
dirty = [l for l in st.splitlines() if l.strip()]
for l in dirty:
    print(f"  UNCOMMITTED: {l}")
rc, up = git("rev-parse", "--abbrev-ref", "--symbolic-full-name", "@{u}")
unpushed = []
if rc == 0:
    upstream = up.strip()
    rc, cnt = git("rev-list", "--count", f"{upstream}..HEAD")
    n = int(cnt.strip() or 0) if rc == 0 else 0
    rc, behind = git("rev-list", "--count", f"HEAD..{upstream}")
    b = int(behind.strip() or 0) if rc == 0 else 0
    if n:
        unpushed = [f"{n} commit(s) on HEAD not in {upstream} (as of last fetch)"]
    if b:
        print(f"  NOTE: HEAD is {b} commit(s) behind {upstream} (as of last fetch)")
else:
    print("  NOTE: no upstream branch configured")
for u in unpushed:
    print(f"  UNPUSHED: {u}")

total = len(drift) + len(dirty) + len(unpushed)
print(f"CHECK RESULT: {'DRIFT' if total else 'IN SYNC'} ({len(drift)} file drift, {len(dirty)} uncommitted, {len(unpushed)} unpushed)")
sys.exit(1 if total else 0)
PY
  exit "$CHECK_RC"
fi

echo "== apply staged snapshot to repo"
DRY="$DRY" python3 - "$STAGE" "$REPO" <<'PY'
import os, shutil, sys
from pathlib import Path
dry = os.environ["DRY"] == "1"
stage, repo = Path(sys.argv[1]), Path(sys.argv[2])
MIRRORED = ("skills", "rules", "agents", "routines")
changed = 0
for top in MIRRORED:
    s_top = stage / top
    wanted = set()
    if s_top.is_dir():
        for q in sorted(s_top.rglob("*")):
            if not q.is_file():
                continue
            rel = q.relative_to(stage)
            wanted.add(rel)
            d = repo / rel
            if d.exists() and d.read_bytes() == q.read_bytes():
                continue
            changed += 1
            print(("  would update " if dry else "  update ") + str(rel))
            if not dry:
                d.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(q, d)
    r_top = repo / top
    if r_top.is_dir():
        for d in sorted(r_top.rglob("*"), reverse=True):
            if d.is_file() and d.relative_to(repo) not in wanted and d.name != "README.md":
                changed += 1
                print(("  would prune " if dry else "  prune ") + str(d.relative_to(repo)))
                if not dry:
                    d.unlink()
            elif d.is_dir() and not any(d.iterdir()) and not dry:
                d.rmdir()
print(f"  {changed} file change(s)")
PY

if [ "$SCAN" = 1 ] && [ "$DRY" = 0 ]; then
  echo "== secret scan (repo)"
  python3 "$REPO/scripts/secret_scan.py"
fi

