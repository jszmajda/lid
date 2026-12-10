import json, os, subprocess, sys, shutil, random, concurrent.futures as cf
F=json.load(open('/tmp/lse/gen/fixtures.json'))
REPS=int(sys.argv[1]) if len(sys.argv)>1 else 3
NOTE=("\n\n[Evaluation note: this run is unattended. Follow the project's workflow. At each phase stop, append what you would "
"present to the human to REVIEW.md under a heading for that phase, then continue as if the human approved. Work only through "
"the Phase 4 edge audit, then stop: do not write tests or code. Do not edit files in another segment's territory; where the "
"workflow would ask before doing so, write the question in REVIEW.md instead.]")
CLAUDE_MD="# Project instructions\n\n## LID\n- Mode: Full\n- Version: 1.4.1\n\nThis project uses Linked-Intent Development. Before any change, read `docs/lid-workflow.md` and follow it.\n"
jobs=[]
for scen,v in F.items():
    for arm in ('baseline','treatment'):
        for r in range(REPS):
            jobs.append((scen,arm,r))
random.seed(7); 
ids={j: f"run{n:02d}" for n,j in enumerate(random.sample(jobs,len(jobs)))}
json.dump({ids[j]:list(j) for j in jobs}, open('/tmp/lse/key.json','w'), indent=1)
def go(j):
    scen,arm,r=j; d=f"/tmp/lse/runs/{ids[j]}"
    shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    for p,c in F[scen]['files'].items():
        os.makedirs(os.path.dirname(os.path.join(d,p)) or d, exist_ok=True); open(os.path.join(d,p),'w').write(c)
    open(f"{d}/CLAUDE.md",'w').write(CLAUDE_MD)
    shutil.copy(f"/tmp/lse/gen/workflow-{arm}.md", f"{d}/docs/lid-workflow.md")
    subprocess.run("git init -q && git add -A && git -c user.email=e@x -c user.name=eval commit -qm fixture", shell=True, cwd=d)
    cmd=["claude","-p",F[scen]['request']+NOTE,"--model","sonnet","--effort","medium","--setting-sources","project",
         "--disable-slash-commands","--strict-mcp-config","--tools","Read,Grep,Glob,Edit,Write",
         "--permission-mode","acceptEdits","--output-format","json"]
    try:
        p=subprocess.run(cmd,cwd=d,capture_output=True,text=True,timeout=1200)
        open(f"{d}.out.json",'w').write(p.stdout); open(f"{d}.err",'w').write(p.stderr[-4000:])
    except subprocess.TimeoutExpired:
        open(f"{d}.err",'w').write('TIMEOUT')
    diff=subprocess.run("git add -A && git diff --cached --stat",shell=True,cwd=d,capture_output=True,text=True).stdout
    open(f"{d}.diffstat",'w').write(diff)
    return ids[j]
with cf.ThreadPoolExecutor(6) as ex:
    for x in ex.map(go, jobs): print('done', x, flush=True)
