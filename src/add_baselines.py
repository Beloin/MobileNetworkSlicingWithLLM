"""Compute and merge the static + greedy baselines into the existing benchmark,
without re-running the LLM rows."""
import json
import os

from . import benchmark as bench
from .dataset import load_result_dir, sorted_by_load
from .baselines import Static, GreedyHeuristic


def scenarios(states):
    ordered = states
    low, high = ordered[:40], ordered[80:]
    return {"ramp": ordered,
            "steady": ordered[30:70] * 2,
            "spike": low[:20] + high[:10] + low[20:40] + high[10:20] + low[:20]}


def main():
    states, delays, losses = load_result_dir(bench.DEFAULT_DIR)
    states, delays, losses = sorted_by_load(states, delays, losses)
    cfgs = bench.build_cfgs(states, delays)

    path = os.path.join(bench.REPO_ROOT, "results", "experiment_results.json")
    res = json.load(open(path))

    for scen, sstates in scenarios(states).items():
        for name, dec in [("static", Static(cfgs).decide),
                          ("greedy", GreedyHeuristic(cfgs).decide)]:
            out = bench.run_method(sstates, cfgs, dec)
            res["benchmark"][scen][name] = bench.metrics(out)

    json.dump(res, open(path, "w"), indent=2)
    for scen, mm in res["benchmark"].items():
        print(f"[{scen}]")
        for m, met in mm.items():
            print(f"  {m:22} viol%={met['viol%']:5.1f} repl={met['avg_replicas']:4.2f} "
                  f"under={met['under']:4.2f} over={met['over']:4.2f} mae={met['mae']:4.2f}")
    print("wrote", path)


if __name__ == "__main__":
    raise SystemExit(main())
