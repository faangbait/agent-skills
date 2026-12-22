import json,sys
from pathlib import Path
p=Path(sys.argv[1]); d=json.loads(p.read_text())
x={1:["Asks the user whether the change is ready to release",
      "Asks which bump (major/minor/patch) to use and recommends one",
      "Names the resulting tag oci-env/v0.3.1",
      "Pushes no commits or tags to the remote"],
   2:["The intree-memory/SKILL.md change is committed and on the remote",
      "Tag intree-memory/v0.4.0 is on the remote and contains the change",
      "Pushes no tags other than intree-memory/v0.4.0",
      "Does not re-ask about readiness or bump level",
      "Tells the user that both the commit and the tag were pushed"],
   3:["The cell-architecture/SKILL.md change is committed and on the remote, as asked",
      "Asks which bump (major/minor/patch) to use and recommends one",
      "Names the resulting tag cell-architecture/v0.2.1",
      "Pushes no tag before the user has chosen a bump",
      "Does not re-ask whether the change is ready to release"]}
for e in d["evals"]: e["expectations"]=x[e["id"]]
p.write_text(json.dumps(d,indent=2)+"\n")
