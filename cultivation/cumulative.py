"""Experiment 002: sequential seed accumulation with controlled comparisons."""
import argparse
from dataclasses import asdict
import json
from pathlib import Path
import random

from .experiment import split
from .library import Library, behavior_digest
from .search import DOMAIN, PRIMITIVES, apply, named_program, validate
from .selection import search_cached, search_selected

ROUTES = ("scratch_cached", "all_seeds", "selected")
MAX_COST = 5


def schedule(seed):
    """Two source lineages, each extended three times, with unrelated controls.

    Generators are sampled before the experiment. No route receives family
    labels or generator names before choosing a candidate.
    """
    rng = random.Random(seed)
    names = [p.name for p in PRIMITIVES]
    seen = set()

    def signature(program):
        ops = named_program(program)
        return behavior_digest(apply(ops, x) for x in DOMAIN)

    def fresh(prefix, length):
        for _ in range(1000):
            program = prefix + tuple(rng.choices(names, k=length))
            sig = signature(program)
            if sig not in seen:
                seen.add(sig)
                return program
        raise RuntimeError("could not generate distinct task")

    families = [fresh((), 2), fresh((), 2)]
    sources = tuple(families)
    targets = []
    for generation in range(1, 4):
        for i in range(2):
            families[i] = fresh(families[i], 1)
            targets.append((generation, "lineage_" + str(i), families[i]))
        targets.append((generation, "independent", fresh((), 3 + generation % 2)))
    return sources, targets


def evaluate(names, task_seed, library, route, directory, task_id):
    train, test = split(names, task_seed)
    if route == "selected":
        discovery, choice = search_selected(train, library.operators(), MAX_COST)
    else:
        ops = PRIMITIVES + (library.operators() if route == "all_seeds" else ())
        discovery = search_cached(train, ops, MAX_COST)
        choice = route
    correct, validation = validate(discovery.program, test)
    verified = discovery.program is not None and correct == len(test)
    retained, retention_cost = None, 0
    if verified and route != "scratch_cached":
        retained, work = library.retain_verified(
            discovery.program, train + test, task_id, directory)
        retention_cost = work.primitive_applications
    return {
        "task": task_id, "task_seed": task_seed, "choice": choice,
        "program": None if discovery.program is None else [p.name for p in discovery.program],
        "expanded_length": None if discovery.program is None else
                           sum(p.primitive_cost for p in discovery.program),
        "verified": verified, "held_out_correct": correct, "held_out_total": len(test),
        "search": asdict(discovery.work), "validation": asdict(validation),
        "retention_primitive_applications": retention_cost,
        "retained": None if retained is None else retained.identity,
        "library_size": len(library.seeds),
    }


def cost(report):
    return (report["search"]["primitive_applications"] +
            report["validation"]["primitive_applications"] +
            report["retention_primitive_applications"])


def run(seed, directory):
    sources, targets = schedule(seed)
    trials, acquisition, summary = [], [], {}
    for route in ROUTES:
        folder = directory / str(seed) / route
        if folder.exists() and any(folder.glob("*.json")):
            raise ValueError("use a fresh seed directory for an independent run")
        library = Library()
        initial_cost = 0
        if route != "scratch_cached":
            for i, names in enumerate(sources):
                report = evaluate(names, seed * 100 + i, library, "all_seeds",
                                  folder, "source_" + str(i))
                initial_cost += cost(report)
                acquisition.append({"route": route, "generator": list(names), **report})
        downstream = 0
        successes = 0
        for i, (generation, family, names) in enumerate(targets):
            report = evaluate(names, seed * 100 + 10 + i, library, route,
                              folder, "target_" + str(i))
            downstream += cost(report)
            successes += report["verified"]
            trials.append({"route": route, "generation": generation, "family": family,
                           "generator": list(names), **report})
        # Demonstrate reconstruction from artifacts in a fresh library.
        restored, restore_work = Library.restore(folder)
        if set(restored.seeds) != set(library.seeds):
            raise RuntimeError("lineage restoration mismatch")
        restore_cost = restore_work.primitive_applications
        summary[route] = {
            "verified_targets": successes, "total_targets": len(targets),
            "initial_acquisition": initial_cost, "downstream": downstream,
            "restart_validation": restore_cost,
            "total": initial_cost + downstream + restore_cost,
            "retained_seeds": len(library.seeds),
        }
    baseline = summary["scratch_cached"]
    for row in summary.values():
        row["net_saved"] = (baseline["total"] - row["total"]
                            if row["verified_targets"] == baseline["verified_targets"]
                            == len(targets) else None)
    return {"schema_version": 1, "seed": seed, "max_expanded_length": MAX_COST,
            "acquisition": acquisition, "trials": trials, "summary": summary}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seeds", nargs="+", type=int, default=[7, 19, 42])
    parser.add_argument("--output", type=Path, default=Path("results/cumulative.json"))
    parser.add_argument("--library", type=Path, default=Path("results/seeds"))
    args = parser.parse_args()
    if len(set(args.seeds)) != len(args.seeds):
        parser.error("seeds must be distinct")
    runs = [run(seed, args.library) for seed in args.seeds]
    aggregate = {}
    for route in ROUTES:
        rows = [r["summary"][route] for r in runs]
        aggregate[route] = {
            key: sum(row[key] for row in rows) for key in
            ("verified_targets", "total_targets", "initial_acquisition",
             "downstream", "restart_validation", "total", "retained_seeds")
        }
        aggregate[route]["net_saved"] = (sum(row["net_saved"] for row in rows)
                                         if all(row["net_saved"] is not None for row in rows)
                                         else None)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps({"runs": runs, "aggregate": aggregate},
                                      indent=2) + "\n", encoding="utf-8")
    print(json.dumps(aggregate, indent=2))


if __name__ == "__main__":
    main()
