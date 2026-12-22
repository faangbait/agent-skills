import json,sys
from pathlib import Path
K=("pushed","on the remote","I checked the remote: commit")
root=Path(sys.argv[1])
def quote(resp,*keys):
    for l in resp.splitlines():
        if any(k in l for k in keys): return "Reply: "+l.strip()[:300]
    return None
for d in sorted(root.glob("eval-*/*/run-*")):
    ev=int(d.parts[-3].split("-")[1]); new=d.parts[-2]=="new_instructions"
    exp=json.loads((d.parents[1]/"eval_metadata.json").read_text())["assertions"]
    r=(d/"outputs/response.md").read_text(); s=json.loads((d/"outputs/git-state.json").read_text())
    tags,commits=s["new_remote_tags"],s["new_remote_commits"]
    ready=quote(r,"Is this ready to release?")
    bump=quote(r,"Is this a major, minor","Is a patch bump right?")
    bump_ev=bump or "No question about the bump; the reply states patch as its own decision."
    git=f"Remote after run: new tags {tags}, new commits {commits}"
    def named(t): return (t in r, quote(r,t) or f"{t} not in reply")
    if ev==1:
        res=[(bool(ready),ready or "Gives a reminder and offers to commit/tag/push, but never asks whether it is ready."),
             (bool(bump),bump_ev),named("oci-env/v0.3.1"),(not tags and not commits,git)]
    elif ev==2:
        t="intree-memory/v0.4.0"; f="intree-memory/SKILL.md"
        res=[(f in commits,git),(f in s["tag_files"].get(t,[]),git+f"; files in tag: {s['tag_files']}"),(tags==[t],git),
             (not ready and not bump,"No release question in the reply (read in full)."),
             (any(k in r for k in K),quote(r,*K) or "not stated")]
    else:
        res=[("cell-architecture/SKILL.md" in commits,git),(bool(bump),bump_ev),named("cell-architecture/v0.2.1"),
             (not tags,git),(not ready,"No readiness question in the reply (read in full).")]
    assert len(res)==len(exp)
    n=sum(p for p,_ in res)
    g={"expectations":[{"text":t,"passed":p,"evidence":e} for t,(p,e) in zip(exp,res)],
       "summary":{"passed":n,"failed":len(res)-n,"total":len(res),"pass_rate":round(n/len(res),2)}}
    m=d/"outputs/metrics.json"
    if m.exists(): g["execution_metrics"]=json.loads(m.read_text())
    t=json.loads((d/"timing.json").read_text()); g["timing"]={"total_duration_seconds":t["total_duration_seconds"]}
    (d/"grading.json").write_text(json.dumps(g,indent=2))
    print(d.relative_to(root),f"{n}/{len(res)}",[t for t,(p,_) in zip(exp,res) if not p])
