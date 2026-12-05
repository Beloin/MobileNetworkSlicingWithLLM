"""Run the closed-loop LLM N times per model per scenario; save per-run metrics
plus mean/std.

- `python -m src.run_llm_reps`           -> all models, writes llm_repetitions.json + summary
- `python -m src.run_llm_reps <label>`   -> one model, writes llm_reps_<label>.json (no summary)

Resumable per (scenario, model, run). Use one process per model to parallelize.
"""
import json
import os
import sys
import time

import numpy as np

from . import benchmark as bench
from .dataset import load_result_dir, sorted_by_load
from .kpi_predictor import MLPRegressor, violation_prob
from .forecaster import LinearForecaster
from .llm_compiler import build_payload, call_llm_with_tools

MODELS = {"glm-5.3-flash:cloud": "llm-flash",
          "glm-5.3:cloud": "llm-glm5.3",
          "deepseek-v4-pro:cloud": "llm-deepseek"}
TOOLS = ["inspect_infrastructure", "scale_replicas"]
N = 5
METRICS = ["viol%", "avg_replicas", "under", "over",
           "up_recall", "up_prec", "hold_ok", "mae"]
SCENS = ["ramp", "steady", "spike"]


def scenarios(states):
    ordered = states
    low, high = ordered[:40], ordered[80:]
    return {"ramp": ordered,
            "steady": ordered[30:70] * 2,
            "spike": low[:20] + high[:10] + low[20:40] + high[10:20] + low[:20]}


def aggregate(res, models):
    summary = {}
    for scen in SCENS:
        summary[scen] = {}
        for model, label in models.items():
            runs = [res[f"{scen}|{label}|r{r}"] for r in range(N)
                    if f"{scen}|{label}|r{r}" in res]
            if len(runs) < N:
                summary[scen][label] = {"runs": len(runs)}
                continue
            mean = {k: float(np.nanmean([run[k] for run in runs])) for k in METRICS}
            std = {k: float(np.nanstd([run[k] for run in runs])) for k in METRICS}
            summary[scen][label] = {"runs": len(runs), "mean": mean, "std": std}
    return summary


def main():
    label = sys.argv[1] if len(sys.argv) > 1 else None
    models = MODELS if label is None else {m: l for m, l in MODELS.items() if l == label}
    if label is not None and not models:
        print(f"unknown label {label}")
        return 1
    out = os.path.join(bench.REPO_ROOT, "results",
                       "llm_repetitions.json" if label is None else f"llm_reps_{label}.json")

    states, delays, losses = load_result_dir(bench.DEFAULT_DIR)
    states, delays, losses = sorted_by_load(states, delays, losses)
    cfgs = bench.build_cfgs(states, delays)
    agg_nf = bench.build_agg_nf(states, delays)
    agg = [sum(s.values()) for s in states]
    predictor = MLPRegressor().fit(agg, delays)
    fc = LinearForecaster(window=5)
    scen_states = scenarios(states)

    res = json.load(open(out)) if os.path.exists(out) else {}

    for scen, sstates in scen_states.items():
        for model, mlabel in models.items():
            for r in range(N):
                key = f"{scen}|{mlabel}|r{r}"
                if key in res:
                    print(f"skip {key}", flush=True)
                    continue
                count = {"n": 0}
                t0 = time.time()

                def decide(obs, history):
                    f = fc.predict(history)
                    pv = violation_prob(float(predictor.predict([f])[0]), agg_nf.delay_budget)
                    payload = build_payload(obs, f, pv, cfgs)
                    while True:
                        try:
                            rr = call_llm_with_tools(model, payload, cfgs, TOOLS)
                            break
                        except Exception as e:
                            print(f"    {key} hit {type(e).__name__}; "
                                  f"waiting 30min ({time.strftime('%H:%M:%S')})", flush=True)
                            time.sleep(30 * 60)
                    count["n"] += 1
                    if count["n"] % 20 == 0:
                        print(f"  {key} step {count['n']}/{len(sstates)} "
                              f"({time.time()-t0:.0f}s)", flush=True)
                    time.sleep(5)
                    return rr["actions"]

                out2 = bench.run_method(sstates, cfgs, decide)
                res[key] = bench.metrics(out2)
                json.dump(res, open(out, "w"), indent=1)
                m = res[key]
                print(f"{key}: viol%={m['viol%']:.1f} repl={m['avg_replicas']:.2f} "
                      f"mae={m['mae']:.2f} ({time.time()-t0:.0f}s)", flush=True)
                time.sleep(3)

    if label is None:
        res["summary"] = aggregate(res, models)
    json.dump(res, open(out, "w"), indent=1)
    print("wrote", out, flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
