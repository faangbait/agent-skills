"""List with_skill first so the delta reads new minus old, and state the true run count."""
import json, sys
p = sys.argv[1] + "/benchmark.json"
d = json.load(open(p))
d["runs"].sort(key=lambda r: (r["eval_id"], r["configuration"] != "with_skill", r["run_number"]))
s = d["run_summary"]
new, old = s["with_skill"], s["old_skill"]
d["run_summary"] = {"with_skill": new, "old_skill": old, "delta": {
    k: f"{new[k]['mean'] - old[k]['mean']:+.{n}f}" for k, n in (("pass_rate", 2), ("time_seconds", 1), ("tokens", 0))}}
d["metadata"].update(runs_per_configuration=2, executor_model="claude-sonnet-5-6", analyzer_model="claude-sonnet-5-6")
json.dump(d, open(p, "w"), indent=2)
print(sys.argv[1], {c: round(s[c]["pass_rate"]["mean"], 3) for c in ("with_skill", "old_skill")}, d["run_summary"]["delta"])
