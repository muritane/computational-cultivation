"""Run a controlled, synthetic search-compression experiment."""
import argparse
from dataclasses import asdict
import hashlib
import json
from pathlib import Path
import random

from .search import (
    DOMAIN, PRIMITIVES, apply, discover, named_program, retain, validate,
)

# Synthetic task generators. Search receives only input/output examples.
SOURCE = ("rotate", "toggle", "neighbor")
UNRELATED = ("reflect", "shift", "toggle")
TARGETS = (
    SOURCE + ("shift",),
    SOURCE + ("reflect",),
    SOURCE + ("toggle",),
)


def split(names: tuple[str, ...], seed: int):
    rng = random.Random(seed)
    train = tuple(rng.sample(DOMAIN, 16))
    train_set = set(train)
    generator = named_program(names)
    examples = lambda xs: tuple((x, apply(generator, x)) for x in xs)
    return examples(train), examples(x for x in DOMAIN if x not in train_set)


def trial(names, operators, seed, max_depth=4):
    train, test = split(names, seed)
    discovery = discover(train, operators, max_depth)
    correct, validation_work = validate(discovery.program, test)
    report = {
        "program": None if discovery.program is None else
                   [op.name for op in discovery.program],
        "training_examples": len(train),
        "held_out_correct": correct,
        "held_out_total": len(test),
        "verified": discovery.program is not None and correct == len(test),
        "search": asdict(discovery.work),
        "validation": asdict(validation_work),
        "max_depth": max_depth,
    }
    return discovery.program, report


def cost(report):
    """Count primitive applications in search AND validation, not FLOPs."""
    return sum(report[k]["primitive_applications"] for k in ("search", "validation"))


def acquire(name, names, seed):
    program, report = trial(names, PRIMITIVES, seed)
    manifest = {
        "name": name,
        "domain": "3x3 binary grid encoded as integer 0..511",
        "source_task": list(names),
        "source_seed": seed,
        "source_evaluation": report,
        "acquisition_primitive_applications": cost(report),
        "implementation": "cultivation.search:PRIMITIVES v1",
    }
    canonical = json.dumps(manifest, sort_keys=True).encode()
    manifest["manifest_sha256"] = hashlib.sha256(canonical).hexdigest()
    if not report["verified"] or not program:
        return None, manifest
    return retain(name, program), manifest


def run(seed=7):
    relevant, relevant_manifest = acquire("source_macro", SOURCE, seed)
    unrelated, unrelated_manifest = acquire("other_macro", UNRELATED, seed)
    manifests = [relevant_manifest, unrelated_manifest]
    routes = {"scratch": (PRIMITIVES, 0)}
    if relevant:
        routes["relevant"] = (PRIMITIVES + (relevant,), relevant_manifest["acquisition_primitive_applications"])
    if unrelated:
        routes["unrelated"] = (PRIMITIVES + (unrelated,), unrelated_manifest["acquisition_primitive_applications"])

    trials = []
    for index, names in enumerate(TARGETS):
        for route, (operators, _) in routes.items():
            _, report = trial(names, operators, seed + index + 1)
            trials.append({"target": list(names), "route": route,
                           "task_seed": seed + index + 1, **report})

    summary = {}
    for route, (_, acquisition) in routes.items():
        reports = [r for r in trials if r["route"] == route]
        downstream = sum(cost(r) for r in reports)
        summary[route] = {
            "verified_targets": sum(r["verified"] for r in reports),
            "total_targets": len(reports),
            "downstream_primitive_applications": downstream,
            "acquisition_primitive_applications": acquisition,
            "total_primitive_applications": downstream + acquisition,
        }
    baseline = summary["scratch"]
    for result in summary.values():
        comparable = (result["verified_targets"] == baseline["verified_targets"]
                      == baseline["total_targets"])
        result["net_saved_primitive_applications"] = (
            baseline["total_primitive_applications"] - result["total_primitive_applications"]
            if comparable else None
        )
    return {"schema_version": 1, "seed": seed, "manifests": manifests,
            "trials": trials, "summary": summary}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=7)
    parser.add_argument("--output", type=Path, default=Path("results/search.json"))
    args = parser.parse_args()
    result = run(args.seed)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result["summary"], indent=2))


if __name__ == "__main__":
    main()
