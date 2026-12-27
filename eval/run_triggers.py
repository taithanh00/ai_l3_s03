"""Đo Precision/Recall của description. Dùng: python eval/run_triggers.py v1"""
import json
import sys
from concurrent.futures import ThreadPoolExecutor

from harness import ROOT, make_workdir, run, summarize

label = sys.argv[1]
cases = [json.loads(x) for x in (ROOT / "eval" / "skill_triggers.jsonl").read_text(encoding="utf-8").splitlines() if x]


def one(case):
    work = make_workdir()
    s = summarize(run(case["prompt"], work, max_turns=4, write=False), work)
    return {**case, "triggered": s["skill_called"], "model": s["model"], "tools": s["tools"]}


with ThreadPoolExecutor(4) as pool:
    rows = list(pool.map(one, cases))

tp = sum(r["triggered"] and r["expected_trigger"] for r in rows)
fp = sum(r["triggered"] and not r["expected_trigger"] for r in rows)
fn = sum(not r["triggered"] and r["expected_trigger"] for r in rows)
score = {"label": label, "model": rows[0]["model"], "n": len(rows), "tp": tp, "fp": fp, "fn": fn,
         "precision": round(tp / (tp + fp), 3) if tp + fp else None,
         "recall": round(tp / (tp + fn), 3) if tp + fn else None}
results = ROOT / "eval" / "results"
results.mkdir(exist_ok=True)
(results / f"triggers-{label}.json").write_text(
    json.dumps({"score": score, "rows": rows}, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(score, ensure_ascii=False))
for r in rows:
    if r["triggered"] != r["expected_trigger"]:
        print("SAI:", r["id"], r["prompt"], "| triggered =", r["triggered"])
