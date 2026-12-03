# Computational Cultivation

**Accumulation of reusable leverage over complexity.**

An experimental laboratory for cumulative capability acquisition, inheritance, specialization, composition and architectural migration in bounded computational systems.

The aim is not to maximize parameters, complexity or a fictional power level. It is to preserve useful discoveries in forms that reduce the cost of future discovery or expand the set of realizable capabilities.

## Operational loop

```text
current configuration
  -> discover / select a transformation
  -> execute and evaluate
  -> retain verified realization + provenance + costs
  -> reuse or compose under declared compatibility conditions
  -> measure changed capability frontier
  -> revise discovery and selection methods
```

A seed is more than weights: it can contain explicit operators, models, learning procedures, dependencies, evaluation evidence and recovery checkpoints. Copying is distinct from successful execution in a new environment.

## Start here

Requires Python 3.10+; no third-party dependencies for the initial experiment.

```sh
python -m unittest discover -s tests -v
python -m cultivation.experiment --seed 7
```

The experiment writes `results/search.json` containing source manifests, per-task evaluations, search costs, validation costs and net reuse benefit. Run with different seeds using `--seed` and choose a destination with `--output`.

## Initial experiment

[Experiment 001](docs/experiment-001.md) compares bounded primitive-program search on synthetic 3x3 binary-grid tasks against search with a relevant or unrelated retained operator. The underlying primitive work of a composed operator is counted; inheritance is not magic execution.

Source acquisition is charged, held-out validation is exhaustive over the remaining finite inputs, and failures are recorded. The deliberately favorable related task family is a mechanism test, not evidence that arbitrary transfer learning works. No neural model is trained in this first experiment.

## Experiment 002 — cumulative inheritance

```sh
python -m cultivation.cumulative --seeds 7 19 42
```

[Protocol](docs/experiment-002.md): randomized task lineages, independent controls, cached scratch search, all-seed search and a bounded evidence-based selector. All routes have equal expanded program-length limits. Source acquisition, unsuccessful probes, retention checks and restart validation are charged.

The run writes `results/cumulative.json` and portable JSON seed artifacts under `results/seeds/`. Use a fresh `--library` directory and `--output` file for a separate replication. Each artifact records behavior, provenance and parent identities; reloading verifies the implementation on the full finite domain.

## Research scope

See [operational foundations and roadmap](docs/foundations.md) for precise distinctions, measures, existing research dependencies and future experiments. Phase 1 implements a small symbolic seed-selection policy, persistent inheritance and multi-generation accumulation. Neural checkpoints, learned selection, architecture migration and open-ended development remain planned extensions.

## License

Research prose in README and docs: [CC BY 4.0](LICENSE).
Software, tests and workflow configuration: [MIT](LICENSE-CODE).
External linked repositories retain their own licenses.
