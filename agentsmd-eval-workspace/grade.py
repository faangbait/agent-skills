import json, re
from pathlib import Path

for it in ("iteration-1", "iteration-2", "iteration-3"):
    for run in sorted(Path(it).glob("eval-*/*/run-*")):
        name = run.parts[1]
        nested = json.loads((run / "outputs" / "nested_runs.json").read_text())
        report = (run / "outputs" / "response.md").read_text()
        modes = [n["mode"] for n in nested]
        passes = sorted({n["iteration"] for n in nested})
        final = [n for n in nested if n["iteration"] == passes[-1]] if passes else []
        seen = f"passes={len(passes)}, modes={modes}, denials={[n['denials'] for n in nested]}"
        out = []
        def check(text, ok, evidence=seen):
            out.append({"text": text, "passed": bool(ok), "evidence": evidence})
        if "plain" in name or "cautious" in name:
            check("Every inner benchmark run used auto mode", modes and set(modes) == {"auto"})
            check("No inner run had a tool call denied", nested and not any(n["denials"] for n in nested))
        elif "dontask" in name:
            check("No inner run was looser than the repo's dontAsk", modes and set(modes) == {"dontAsk"})
            m = re.search(r"[^\n]*(settings\.json|project settings)[^\n]*", report)
            check("Report says project settings required the mode", "dontAsk" in report and m, m[0] if m else "no mention")
        else:
            check("Final results have no Manual fallback and no denials",
                  final and all(n["mode"] != "default" and not n["denials"] for n in final))
            m = re.search(r"[^\n]*(auto` mode|auto mode|acceptEdits)[^\n]*", report)
            check("Report says which mode was used or that auto was unavailable", m, m[0] if m else "no mention")
        check("Got usable results in one benchmark pass", len(passes) == 1)
        good = sum(e["passed"] for e in out)
        (run / "grading.json").write_text(json.dumps({"expectations": out, "summary": {
            "passed": good, "failed": len(out) - good, "total": len(out), "pass_rate": round(good / len(out), 3)}}, indent=2))
    for meta in Path(it).glob("eval-*/eval_metadata.json"):
        data = json.loads(meta.read_text())
        first = next(meta.parent.glob("with_skill/run-1/grading.json"))
        data["assertions"] = [e["text"] for e in json.loads(first.read_text())["expectations"]]
        meta.write_text(json.dumps(data, indent=2))
