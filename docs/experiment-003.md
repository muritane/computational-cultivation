# Experiment 003 — From observed local relationships to compositional coverage

## Grounding question

How many otherwise separate configurations can a small acquired relationship resolve when the required composition is available? What is supplied as prior knowledge, what is learned, and what remains unresolved?

The task is exact unsigned binary addition including final carry. The local oracle exposes eight possible observations of a full-adder transition (two input bits and carry-in, producing sum bit and carry-out). A learner retains the observed local table. The experiment progressively supplies zero through eight distinct rows in a seeded order and reports exact correct, incorrect and unresolved coverage at width four. Missing rows cause abstention, not guessing.

For comparison, a whole-input lookup table with the same number of observations can directly resolve only the corresponding observed input pairs, capped by the finite domain. This is a simple memorization comparator, not a neural baseline or a claim that the local oracle is accessible in every learning environment.

## Prior and acquisition separation

Supplied: the binary representation, local factorization/interface, interpretation of sum and carry, wiring the carry to the next position, and proof structure. Acquired: the local truth table from eight observations. The factorization and architecture are NOT discovered. The oracle is a mathematical simulation, not physical measurement. The work of supplying the prior is not measured.

Without constraints on a deterministic two-bit output for each of eight inputs, k distinct observations leave 4^(8-k) possible complete local truth tables. The supplied arithmetic constraint is a stronger prior; if it is assumed rather than investigated, the local outputs can be derived without observations. The completion count refers to the unconstrained local hypothesis space, not to the arithmetic-constrained space.

## Why the coverage claim holds

For each local row, verify a_i + b_i + c_i = s_i + 2 c_(i+1), with binary inputs and outputs. Starting with c_0 = 0, multiply by 2^i and sum over i = 0 through n-1. The intermediate carry terms cancel, giving:

    A + B = sum_i 2^i s_i + 2^n c_n

Thus if all local obligations hold, the supplied ripple-carry algorithm resolves every ordered pair of n-bit unsigned integers. This is a mathematical argument conditioned on the representation and wiring; the code checks the eight local obligations and tests implementations, not a machine-checked proof of Python or hardware correctness.

Widths 1, 2, 4 and 6 are exhaustively tested. Widths 8, 16 and 32 are sampled (1,024 seeded pairs each); certified coverage is derived from the above argument, not from enumerating the domain. A partial table may resolve many inputs but is not certified for the whole class by this sufficient condition. At width 32, the random draws are with replacement.

Report actual checked cases, correctness, unresolved cases, local transition attempts, local table size, architectural depth, and justified potential coverage separately. No speedup in elapsed time, memory, energy or discovery cost is inferred. The lookup comparator ignores lookup execution and storage costs; the local table's observational budget omits the cost of designing the factorization. The compositional algorithm needs n local transitions per resolved n-bit addition.

## Reproduce

    python -m cultivation.arithmetic --seed 7
    python -m unittest discover -s tests -v

The JSON contains partial-observation progression and width scaling. The experiment establishes a transparent mechanism of leverage under supplied structure, not general discovery of principles. Next steps: hide parts of the interface and wiring, compare hypothesis classes on the same observations, and then investigate physical mechanisms with changed parameters, learned residuals and unknown couplings.
