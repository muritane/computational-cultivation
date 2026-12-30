# Computational Cultivation

**Accumulation of reusable leverage over complexity through grounded relationship resolution.**

Rapidly changing requirements make capability acquisition and integration continuous operational problems. A system that learns every new configuration independently may develop more slowly than its environment changes. A system that acquires applicable relationships can instead derive, calibrate or compose solutions, investigating only what remains unresolved.

A new configuration is not necessarily a new principle.

## Research question

Which forms of acquired organization allow increasingly large classes of configurations to be resolved reliably, within finite resources, without repeating previous discovery?

The unit of organization is a relationship: a constraint or transition among distinguished configurations. Complexity is not the number of such relationships; it depends on their coupling, organization, representation and cost of discovery and resolution.

Cultivation here concerns actual acquired or newly accessible organization, not a fictional level counter, qualification for learning, or recognition of personal worth. A description of a capability is not its realization; an existing tool or guide can reduce acquisition costs without being an inherent prerequisite of investigation. See [cultivation and qualification](docs/relationship-resolution.md#cultivation-is-not-qualification-for-cultivation).

## Developmental progression

```text
realized events -> observations -> instances -> patterns
  -> relationships -> invariants -> mechanisms -> principles
  -> architectures -> discovery methods
```

These are forms of organization, not a mandatory universal sequence. Higher-order claims require adequate support from observations, interventions, definitions, proofs or inherited knowledge. Factorization distinguishes relationships AND their dependencies; difficulty of factorization is a research problem, not a reason to abandon it.

The common evaluation interface is resolution: connect a claim to the evidence, assumptions, available transformations, resources and actual outcome needed to establish it. Compilability alone is not correctness. An unresolved obligation must remain visible.

Leverage is measured by expanded correct resolution coverage, reduced cost for comparable outcomes, and improved capacity to resolve future unknowns. Exponential potential coverage is possible through composition, but is not exponential execution throughput or a universal growth law.

## Read and run

- [Grounded relationship resolution](docs/relationship-resolution.md): central research direction, stages, factorization, grounding, resolution and leverage.
- [Arithmetic](docs/arithmetic.md): local observations, unresolved cases, compositional arithmetic and the distinction between supplied and acquired knowledge.

Python 3.10+; no third-party dependencies for the arithmetic experiment.

```sh
python -m unittest discover -s tests -v
python -m cultivation.arithmetic --seed 7
```

The arithmetic experiment produces `results/arithmetic.json`. Eight local input/output observations populate a full-adder truth table; a supplied carry architecture then resolves unsigned addition at varying widths. Partial tables explicitly abstain when a required local row is unknown. Exhaustive tests at small widths and a mathematical argument conditioned on the supplied wiring distinguish checked cases from justified potential coverage at larger widths.

The demonstration does **not** discover binary encoding, the factorization, wiring or proof structure. It establishes a mechanism under declared priors. Discovering useful relationships and factorization from less structured observations, including physical measurements and learned models, is the subsequent research problem.

## License

Research prose in README and docs: [CC BY 4.0](LICENSE).
Software, tests and workflow configuration: [MIT](LICENSE-CODE).
External linked repositories retain their own licenses.
