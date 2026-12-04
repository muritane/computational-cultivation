"""Experiment 003: local observations, supplied composition, global resolution.

Learn a full-adder truth table from observations of an oracle. The bit
encoding, interpretation of the outputs, carry wiring and correctness
argument are supplied, not discovered by this experiment.
"""
import argparse
from itertools import product
import json
from pathlib import Path
import random

LOCAL = tuple(product((0, 1), repeat=3))


def observe(a, b, carry):
    total = a + b + carry
    return total % 2, total // 2


def fit(rows):
    table = {}
    for inputs, outputs in rows:
        if inputs not in LOCAL or outputs not in tuple(product((0, 1), repeat=2)):
            raise ValueError("invalid local observation")
        if inputs in table and table[inputs] != outputs:
            raise ValueError("inconsistent observation")
        table[inputs] = outputs
    return table


def resolve(table, a, b, width):
    """Return exact sum including carry-out, or None for unresolved input.

    The second return value counts attempted local transitions.
    """
    if width < 1 or not 0 <= a < 2**width or not 0 <= b < 2**width:
        raise ValueError("outside declared unsigned input domain")
    carry = total = 0
    for i in range(width):
        key = ((a >> i) & 1, (b >> i) & 1, carry)
        if key not in table:
            return None, i + 1
        bit, carry = table[key]
        total |= bit << i
    return total | (carry << width), width


def certified(table):
    """Check all local obligations of the supplied induction argument."""
    return all(key in table and
               table[key][0] + 2 * table[key][1] == sum(key)
               and table[key] in ((0, 0), (0, 1), (1, 0), (1, 1))
               for key in LOCAL)


def direct_lookup(width):
    """Same eight observations, spent on whole additions instead."""
    return {(a, b): a + b for a, b in
            list(product(range(2**width), repeat=2))[:8]} if width <= 5 else {
                (0, b): b for b in range(8)}


def evaluate(table, width, seed=7, exhaustive_limit=6, samples=1024):
    if width < 1:
        raise ValueError("positive width required")
    domain = 4**width
    bound = 2**width
    exhaustive = width <= exhaustive_limit
    if exhaustive:
        pairs = product(range(bound), repeat=2)
    else:
        rng = random.Random(seed)
        # Unique random input pairs; avoid rejection loops in small domains.
        pairs = ((k // bound, k % bound) for k in rng.sample(range(domain), min(samples, domain))) if domain <= 2**63 - 1 else (
            (rng.randrange(bound), rng.randrange(bound)) for _ in range(samples))
    counts = {"checked": 0, "correct": 0, "incorrect": 0, "unresolved": 0,
              "local_transition_attempts": 0}
    for a, b in pairs:
        answer, work = resolve(table, a, b, width)
        counts["checked"] += 1
        counts["local_transition_attempts"] += work
        status = "unresolved" if answer is None else "correct" if answer == a + b else "incorrect"
        counts[status] += 1
    proof = certified(table)
    return {"width": width, "domain_pairs": domain, "exhaustive": exhaustive,
            **counts, "certified_coverage": domain if proof else None,
            "direct_lookup_coverage_at_same_observation_budget": min(len(table), domain),
            "local_rows": len(table), "supplied_wiring_stages": width}


def run(seed=7):
    order = list(LOCAL)
    random.Random(seed).shuffle(order)
    progression = []
    for count in range(9):
        table = fit((key, observe(*key)) for key in order[:count])
        progression.append({"observed_rows": count,
                            "unconstrained_truth_table_completions": 4**(8-count),
                            "width_4": evaluate(table, 4, seed)})
    table = fit((key, observe(*key)) for key in order)
    return {"schema_version": 1, "seed": seed,
            "supplied": ["bit encoding", "local input/output interface", "carry wiring",
                         "induction proof structure"],
            "acquired": "eight local input/output observations",
            "progression": progression,
            "widths": [evaluate(table, n, seed) for n in (1, 2, 4, 6, 8, 16, 32)]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=7)
    parser.add_argument("--output", type=Path, default=Path("results/arithmetic.json"))
    args = parser.parse_args()
    result = run(args.seed)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result["widths"], indent=2))


if __name__ == "__main__":
    main()
