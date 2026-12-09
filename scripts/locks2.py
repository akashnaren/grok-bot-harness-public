#!/usr/bin/env python3
"""Lock check v2 (2026-10-19). Reads LIVE files (v1 read stale prune staging for S/H).
rebase <old.json> <new.txt>: find each old lock text in live files, record new line+hash; add OpenPi lock O1.
check <base.json> <out.txt>: verify every recorded text still present byte-identical.
check-staged <base.json> <out.txt> <map.json>: same as check, but each lock is read from the staged path in map.json when the live path is mapped; unmapped paths stay live."""
import hashlib,json,sys
W='/home/box/agent-data/workflows'
LIVE={'shared-agent-harness':f'{W}/shared-agent-harness/SKILL.md','house-rules':f'{W}/house-rules/SKILL.md'}
OP='/workspace/state/software/projects/openpi-pi.md'
sha=lambda s:hashlib.sha256(s.encode()).hexdigest()
def live(p):
    for k,v in LIVE.items():
        if f'/{k}' in p or f'{k}.SKILL' in p: return v
    return p
def find(path,text,sub):
    L=open(path).read().split('\n')
    for i,l in enumerate(L):
        if (text in l) if sub else (l==text): return i+1
    return None
m=sys.argv[1]
if m=='check-staged':
    recs=json.load(open(sys.argv[2])); mapping=json.load(open(sys.argv[4])); bad=set(); out=[]
    for r in recs:
        path=mapping.get(r['file'], r['file'])
        ln=find(path,r['text'],r['sub']); ok=bool(ln)
        if not ok: bad.add(r['rule'])
        out.append(f"{r['rule']}\t{path}:{ln or '-'}\t{'MATCH' if ok else 'FAIL'}")
    open(sys.argv[3],'w').write('\n'.join(out)+'\n'); R={r['rule'] for r in recs}
    print(f"{len(R)-len(bad)}/{len(R)} rules match; {sum(o.endswith('MATCH') for o in out)}/{len(out)} lines; failed: {sorted(bad)}")
elif m=='rebase':
    old=json.load(open(sys.argv[2])); new=[]
    for r in old:
        p=live(r['file']); ln=find(p,r['text'],r['sub'])
        if not ln: sys.exit(f"MISSING {r['rule']} in {p}")
        new.append(dict(rule=r['rule'],file=p,line=ln,sub=r['sub'],text=r['text'],sha256=sha(r['text'])))
    L=open(OP).read().split('\n'); ln=[i+1 for i,l in enumerate(L) if l.startswith('**Locks:**')][0]
    new.append(dict(rule='O1',file=OP,line=ln,sub=False,text=L[ln-1],sha256=sha(L[ln-1])))
    json.dump(new,open(sys.argv[3]+'.json','w'),ensure_ascii=False,indent=1)
    open(sys.argv[3],'w').write('\n'.join(f"{r['rule']}\t{r['file']}:{r['line']}\t{r['sha256']}\t{r['text']}" for r in new)+'\n')
    print(len({r['rule'] for r in new}),'rules',len(new),'lines')
else:
    recs=json.load(open(sys.argv[2])); bad=set(); out=[]
    for r in recs:
        ln=find(r['file'],r['text'],r['sub']); ok=bool(ln)
        if not ok: bad.add(r['rule'])
        out.append(f"{r['rule']}\t{r['file']}:{ln or '-'}\t{'MATCH' if ok else 'FAIL'}")
    open(sys.argv[3],'w').write('\n'.join(out)+'\n'); R={r['rule'] for r in recs}
    print(f"{len(R)-len(bad)}/{len(R)} rules match; {sum(o.endswith('MATCH') for o in out)}/{len(out)} lines; failed: {sorted(bad)}")
