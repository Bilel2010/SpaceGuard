"""Évaluation par essai/scénario: un essai contient ou non une anomalie injectée."""
import json
import csv
from pathlib import Path
from .simulation import run
from .channel import SCENARIOS

def metrics(rows):
    tp = sum(r["actual"] and r["predicted"] for r in rows)
    tn = sum(not r["actual"] and not r["predicted"] for r in rows)
    fp = sum(not r["actual"] and r["predicted"] for r in rows)
    fn = sum(r["actual"] and not r["predicted"] for r in rows)
    div = lambda a, b: a/b if b else None
    return {"tp": tp, "tn": tn, "fp": fp, "fn": fn,
            "precision": div(tp, tp+fp), "recall": div(tp, tp+fn),
            "f1": div(2*tp, 2*tp+fp+fn), "false_positive_rate": div(fp, fp+tn)}

def campaign(repeats=5, udp=False):
    rows = []
    for seed in range(repeats):
        for scenario in SCENARIOS:
            result = run(scenario, seed=seed, udp=udp)
            codes = [e["code"] for e in result["events"] if e["severity"] == "ALERT"]
            expected = result["primary_expected"]
            rows.append({"seed": seed, "scenario": scenario, "actual": expected is not None,
                         "predicted": bool(codes), "expected": expected or "NONE",
                         "primary_detected": expected in codes if expected else not codes,
                         "codes": "|".join(codes), "sent": result["sent"],
                         "accepted": result["accepted"]})
    report = {"unit": "one complete simulated trial", "metrics": metrics(rows), "trials": len(rows),
              "primary_match_rate": sum(r["primary_detected"] for r in rows)/len(rows),
              "rows": rows}
    return report

def export(report, directory="reports"):
    path = Path(directory)
    path.mkdir(parents=True, exist_ok=True)
    (path/"campaign.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    with (path/"campaign.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(report["rows"][0]))
        writer.writeheader()
        writer.writerows(report["rows"])
