"""Merge the per-model repetition files into llm_repetitions.json + summary."""
import json
import os

import numpy as np

from . import benchmark as bench

MODELS = ["llm-flash", "llm-glm5.3", "llm-deepseek"]
SCENS = ["ramp", "steady", "spike"]
N = 5
METRICS = ["viol%", "avg_replicas", "under", "over",
           "up_recall", "up_prec", "hold_ok", "mae"]


def main():
    merged = {}
    for label in MODELS:
        p = os.path.join(bench.REPO_ROOT, "results", f"llm_reps_{label}.json")
        if os.path.exists(p):
            d = json.load(open(p))
            for k, v in d.items():
                if k != "summary":
                    merged[k] = v

    summary = {}
    for scen in SCENS:
        summary[scen] = {}
        for label in MODELS:
            runs = [merged[f"{scen}|{label}|r{r}"] for r in range(N)
                    if f"{scen}|{label}|r{r}" in merged]
            if len(runs) < N:
                summary[scen][label] = {"runs": len(runs)}
                continue
            mean = {k: float(np.nanmean([run[k] for run in runs])) for k in METRICS}
            std = {k: float(np.nanstd([run[k] for run in runs])) for k in METRICS}
            summary[scen][label] = {"runs": len(runs), "mean": mean, "std": std}
    merged["summary"] = summary

    out = os.path.join(bench.REPO_ROOT, "results", "llm_repetitions.json")
    json.dump(merged, open(out, "w"), indent=1)

    for scen in SCENS:
        print(f"\n[{scen}]")
        for label in MODELS:
            s = summary[scen][label]
            if s["runs"] < N:
                print(f"  {label:12} incomplete ({s['runs']}/{N})")
                continue
            mm, ss = s["mean"], s["std"]
            print(f"  {label:12} viol%={mm['viol%']:5.1f}±{ss['viol%']:.1f} "
                  f"repl={mm['avg_replicas']:4.2f}±{ss['avg_replicas']:.2f} "
                  f"mae={mm['mae']:4.2f}±{ss['mae']:.2f}")
    print("wrote", out)


if __name__ == "__main__":
    raise SystemExit(main())
