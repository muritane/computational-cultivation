# Experiment 002 — Cumulative seeds and evidence-based route selection

## Question

When a library grows across generations, does the cost of choosing, verifying and maintaining reusable operators outweigh their future search savings? Can target observations guide inheritance without knowing the target's generator?

## Protocol

Each independent random seed generates two distinct source transformations of length two. Three generations extend each source lineage by one random primitive and add one independently generated control task. All eleven generator behaviors per run are distinct over the 512-element domain. The independent tasks need not be unrelated to every seed: accidental useful overlap is possible.

All routes receive the same sixteen training examples and 496 held-out examples for each of the nine downstream tasks. Generator names and family labels are reporting metadata, not inputs to search. The target order is fixed before trials. No held-out feedback is used to revise a candidate on that task. A fully verified result may become available to later tasks.

All routes have the same maximum expanded primitive-program length (five), not merely a bound on macro invocations.

- Scratch cached: primitive-only breadth-first search, reusing intermediate outputs on training examples and pruning dominated training signatures.
- All seeds: the same search with every admitted seed plus primitives. The initial two sources and later verified tasks can contribute seeds.
- Selected: probe existing seeds in insertion order, with at most one primitive suffix. A matching probe is returned directly; if none fits, use cached scratch search. This is a deliberately bounded, deterministic selection policy, not a learned optimal selector.

The all-seeds and selected routes use the same initial source acquisition algorithm. Libraries remain independent afterward. Search ordering is by invocation count, not expanded length or wall time. The cached search may conflate programs with identical training signatures but different unseen behavior; held-out validation detects the resulting failures. This is a stronger baseline than the first experiment's repeated full-program enumeration, not an optimal program synthesizer.

## Persistent inheritance

Seed artifacts contain a primitive ABI identifier, a flattened program, a full-domain behavior digest, parent seed identities and task provenance. The identity hashes canonical manifest content. Reloading checks the digest and executes the entire program across the finite domain. Parent availability is checked during restore. The content hash detects corruption, not authenticity or whether provenance was historically truthful. No serialized executable code is accepted.

Only exact full-domain verified nontrivial transformations are admitted. Duplicate behavior is not retained. The library stores one representative, not necessarily the cheapest possible realization; replacement and compaction are future work. Flattening preserves semantics but may lose reusable subprogram structure inside the seed; lineage remains explicit. A fresh library is reconstructed at the end and checked against its original seed set.

## Cost model and limitations

Costs are primitive applications, including those incurred by unsuccessful probes, cached search expansions, held-out validation, full-domain retention checks, artifact reloads and final restart validation. Source acquisition is charged to both reuse routes, even if a source is not retained. The scratch route is not required to solve the source tasks. Source generation and data preparation are common experimental infrastructure; actual storage bytes, I/O time, hashing, CPU time, memory and human design effort are not included. Candidate and invocation counts are also recorded for inspection.

Net savings are reported only when both routes solve all downstream targets exactly. A failed transfer is retained in trial logs, never treated as equivalent to a successful outcome. Report per-run costs as well as aggregate counts, since a summed result can hide variation across task families.

This is a finite symbolic experiment with known primitive operators and deliberately constructed related lineages, not evidence about the general sample efficiency of neural networks. The selector can fail on multi-step reuse, library growth can increase probing costs, and repeated exhaustive revalidation can dominate savings. The experiment intentionally exposes those costs rather than hiding them.

## Reproduce

    python -m cultivation.cumulative --seeds 7 19 42
    python -m unittest discover -s tests -v

For a separate independent replication use a new --library directory and --output file. Existing nonempty artifact directories are refused to avoid silently contaminating the comparison.

Next: evaluate selection indexing, trust and validation tradeoffs, compact representations, seed replacement, and small neural models with matched scratch/relevant/unrelated initialization.
