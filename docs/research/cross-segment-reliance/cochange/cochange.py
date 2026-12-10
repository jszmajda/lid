"""Backtest the co-change signal on a git repo: pair fires when >=3 of last 5 changes touching either touched both."""
import subprocess, sys, re, os, collections, itertools
repo, ref = sys.argv[1], sys.argv[2]
unit = sys.argv[3] if len(sys.argv)>3 else 'first-parent'
maxs = int(sys.argv[4]) if len(sys.argv)>4 else 99
os.chdir(repo)
def sh(*a): return subprocess.run(a, capture_output=True, text=True).stdout
# segment map from current tree: leaf = dir holding *-specs.md; design/spec files + implementing artifacts
seg_of = {}
prefix_to_seg = {}
for root, _, files in os.walk('docs/intent'):
    for f in files:
        if f.endswith('-specs.md'):
            seg = os.path.relpath(root, 'docs/intent')
            for g in files:
                if g.endswith('-design.md') or g.endswith('-specs.md'): seg_of[os.path.join(root,g)] = seg
            txt = open(os.path.join(root,f)).read()
            for m in re.finditer(r'^- ([^\s(]+)', txt.split('Status markers')[0], re.M):
                seg_of.setdefault(m.group(1), seg)
            for m in re.finditer(r'\*\*([A-Z][A-Z0-9-]+?)-\d{3}\*\*', txt):
                prefix_to_seg.setdefault(m.group(1), seg)
def segs_for(sha, files):
    out=set()
    for f in files:
        if f in seg_of: out.add(seg_of[f]); continue
        if f.startswith('docs/') or not os.path.exists(f): continue
        try: txt=open(f,errors='ignore').read()
        except Exception: continue
        for m in re.finditer(r'@spec\s+([A-Z][A-Z0-9-]*?)-\d{3}', txt):
            if m.group(1) in prefix_to_seg: out.add(prefix_to_seg[m.group(1)])
    return out
args = ['git','log','--reverse','--format=%H %s']
args += ['--first-parent'] if unit=='first-parent' else ['--no-merges']
changes=[]
for line in sh(*args, ref).splitlines():
    sha, subj = line.split(' ',1)
    files = sh('git','diff','--name-only',sha+'^1',sha).split() if unit=='first-parent' else sh('git','diff-tree','--no-commit-id','--name-only','-r',sha).split()
    changes.append((sha[:8], subj, segs_for(sha, files)))
hist=[]; fired=collections.OrderedDict(); quiet={}
for i,(sha,subj,segs) in enumerate(changes):
    if len(segs)>maxs: continue
    hist.append(segs)
    if len(segs)<2: continue
    for a,b in itertools.combinations(sorted(segs),2):
        touching=[s for s in hist if a in s or b in s]
        if len(touching)<5: continue
        last5=touching[-5:]; both=sum(1 for s in last5 if a in s and b in s)
        if both>=3:
            key=(a,b)
            if key in quiet and quiet[key]>0: continue
            fired.setdefault(key,[]).append((i,sha,subj[:70],both))
            quiet[key]=3
    # cooldown: count further changes touching both
    for k in list(quiet):
        if k[0] in segs and k[1] in segs and quiet[k]>0 and fired[k][-1][0]!=i: quiet[k]-=1
n=len(changes); crossing=sum(1 for c in changes if len(c[2])>=2)
print(f"{repo} ({unit}): {n} changes, {crossing} touched 2+ segments, {len(set(s for c in changes for s in c[2]))} segments seen")
print(f"(changes touching more than {maxs} segments ignored)")
print(f"pairs firing: {len(fired)}")
for (a,b),evs in sorted(fired.items(), key=lambda kv:-len(kv[1])):
    print(f"  {a} <-> {b}: fired {len(evs)}x; first at change {evs[0][0]} {evs[0][1]} '{evs[0][2]}'")
