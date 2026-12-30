# Grounded relationship resolution

## The problem

When requirements change faster than a system can acquire and integrate capabilities, optimizing current performance alone is insufficient. New sensors, environments, interfaces and objectives may arrive continuously. The question is whether each change requires a new discovery process or can be resolved using already acquired organization.

A new configuration is not necessarily a new principle.

Cultivation is the progressive acquisition and organization of grounded relationships through which increasingly large classes of configurations become resolvable, with less independent discovery required for subsequent development. Accumulation is valuable only insofar as it expands reliable resolution, reduces cost, or improves discovery capacity.

## Cultivation is not qualification for cultivation

Cultivation fiction provides an illustrative contrast between represented progression and acquired organization. A narrative can declare a new realm, an enormous energy reserve, universal recognition or an affinity for some technique without specifying how any corresponding operation is realized. Fiction need not implement its imagined world to serve its literary purpose. The distinction matters when its progression architecture is taken as a model for actual development.

A minimal software analogy:

```rust
struct Cultivator {
    level: u64,
}

fn advance(cultivator: &mut Cultivator) {
    cultivator.level += 1_000_000;
    println!("You have advanced a million levels.");
}
```

If executed under suitable conditions, this changes a represented numerical state and produces output. It does not by itself establish an additional perceptual, computational or physical capability. A level can participate in real game mechanics if other implemented relationships interpret it, but the magnitude of the counter alone does not establish those relationships.

Distinguish:

- An acquired or newly accessible operation.
- A description, record or estimate of that operation.
- A classification of a developmental state.
- Recognition of that classification by another participant.
- Access to resources made conditional on the classification.

These can interact without being interchangeable. An affinity-testing stone in a fictional sect may measure an existing property; the sect's use of its reading to regulate admission is an additional implemented relationship. A cultivation manual may save discovery costs through applicable retained knowledge. Its rarity, ceremonial status or restricted distribution does not by itself improve its correspondence or applicability. A guide may facilitate learning without being a necessary authorizer of learning.

In actual computational work, obtaining access to an existing compiler, decoding previously inaccessible asset data, integrating a device interface, or retaining a reusable relationship can change what an agent or coupled organization can do. Such changes need not involve an increase in rank or recognition. A short valid command can mobilize extensive existing organization; a long account of extraordinary abilities may only be a description. Neither the length of a message nor the magnitude of its declared values establishes the capability it refers to.

The developmental forms in this document therefore are not grades, qualification gates, or a measure of a person's worth. Observation, exploration, learning and interaction do not acquire their actuality through a credential. Evaluation applies to a particular claim or purpose when a comparison is introduced; it is not an inherent prerequisite of activity. Authorization may be an actual condition of access to a particular resource without being a general condition of investigation.

Reuse is also part of development. Reconstructing an entire tool to resolve a local question is not inherently superior to invoking an available tool. Conversely, investigating how that tool works can be a distinct worthwhile task. The [resolution economics note](https://github.com/muritane/coupled-learning-economics/blob/main/docs/resolution-economics.md) treats the resource and correspondence tradeoffs between these paths. [Structural Constitution](https://github.com/muritane/structural-constitution) distinguishes actuality from description and evaluation; the [Hutter Prize correspondence and clarification](https://github.com/muritane/miscellaneous/blob/master/Hutter_prize/whitepaper.md) distinguish transmitted references from existing realization mechanisms.

The research question remains which organization is actually acquired, reused or extended, and which relationships or operations thereby become available under the relevant conditions. No universal cultivation level, institutional hierarchy or numerical progression follows from that question.

## Relationship as a unit of organization

A relationship constrains admissible configurations. A general representation is R ⊆ X₁ × ... × Xₙ. Functions, predicates, equations, constraints, probabilistic dependencies and state transitions are particular forms. The increment y = x + 1 and a Boolean operation are simple examples; physical interactions and coupled mechanisms are more involved ones.

A relationship is not an absolute atom of reality. Its boundaries depend on the distinctions, resolution and interfaces under investigation. Counting relationships is not a complexity metric: their arity, coupling, representation, inference cost, uncertainty and required resources differ.

Distinguish:
- Realized relationship: the interaction or regularity actually occurring.
- Observed relationship: evidence available through particular measurements, with uncertainty and provenance.
- Represented relationship: a hypothesis, model, rule, equation or learned implementation.
- Resolution process: the operations that connect representations and requirements to supported conclusions, predictions or actions.

A physical transition does not depend on our description of it. An engineered operation depends on the physical organization that realizes it. Mathematical claims may be grounded by definitions and proof rather than empirical measurements; their physical realization remains a separate question.

## Factorization and propagation

Difficult factorization is not evidence that factorization should be abandoned. It identifies a research problem. An implicit model can predict collective behavior without making the constituent relationships individually accessible. We should investigate whether useful distinctions and interfaces can be recovered, learned or designed.

Factorization means distinguishing parts and identifying their dependencies, not asserting independence. Explicitness, accuracy, causal resolution, scope, composability, executability and revisability are distinguishable aspects of a representation's organization. Their dependencies matter: a precise explicit model can be false; a correct model can be prohibitively expensive; an opaque model can be operationally useful.

Consider a robot: electrical excitation, actuator torque, mechanical transmission, motion, contact, sensor response and feedback. A useful decomposition exposes what propagates across interfaces, at which times and under which conditions. Coupling can be recurrent, bidirectional, simultaneous or cross-scale. There need not be a clean linear hierarchy, and an arbitrary decomposition can lose essential information. Evaluate proposed boundaries through intervention, prediction, replacement and the cost of revision.

## Developmental organization

| Form | What is organized | Grounding or resolution obligation |
|---|---|---|
| Observation | Measurement of an event | Identify measurement process and uncertainty |
| Instance | Evidence of a particular configuration | Identify the occurrence and conditions |
| Pattern | Recurrence across instances | Identify supporting and contrary instances |
| Relationship | Dependencies among distinguishable variables | Predict or constrain configurations under stated conditions |
| Invariant | Structure preserved under specified changes | Test or prove preservation and limits |
| Mechanism | Interacting relationships generating behavior | Resolve intermediate transitions and consequences |
| Principle | Shared generative organization across configurations or mechanisms | Derive or constrain new instances |
| Architecture | Compatible organization of mechanisms and principles | Resolve dependencies into executable processes |
| Discovery method | Organization of investigations | Reduce identified uncertainty using evidence or proof |

These are roles and developmental transitions, not universal ranks or mutually exclusive bins. One system may be at different resolutions for different relationships. Abstraction is advancement only when selected relevant structure survives and the resulting representation is operationally useful.

Higher-order organization depends on lower-order support, but each learner need not rediscover it independently. Multiplicity means enough discriminating evidence, variation, interventions or formal derivation to establish a claim, not an arbitrary number of examples. Prior knowledge can drastically reduce what remains to be identified. With y = ax + b and known a, one exact observation identifies b; without a known functional class, indefinitely many functions fit the same observation. Zero-shot resolution may require no new observations because the needed principle was already supplied or acquired. Its acquisition cost was not necessarily zero.

## Resolution as a neutral evaluation interface

A compiler resolves references, types, dependencies and translations into supported operations. The useful analogy is that a high-level description is not accepted as executable solely because its wording is plausible. Its obligations must connect to an available realization.

Generalize this to declared obligations:
- Referential: what is being distinguished and how is it identified?
- Structural: which dependencies and applicability conditions must hold?
- Inferential: can a conclusion be derived from the available evidence or assumptions?
- Computational: can a representation be evaluated?
- Operational: can the required action be realized with available resources?
- Empirical: do predictions correspond to observations or interventions?

These obligations are coupled. Compilation does not prove that a program solves the intended problem or that a physical model is correct. Formal proof discharges claims relative to definitions and assumptions; empirical validation requires observation and uncertainty. Different claims require different obligations. An unresolved obligation must not be silently promoted to resolved by an executable implementation.

A resolution report should specify the claim, configuration class, assumptions, available support, resource bounds, evidence, remaining obligations and failure conditions. This is a common evaluation interface for explicit code, neural predictions, physical models and discovery procedures, not an omniscient verifier. Some obligations are undecidable, experimentally inaccessible or computationally intractable.

## Directing development toward unresolved relationships

Distinguish a known applicable mechanism from a known mechanism with unknown parameters, an expensive but known transformation, a suspected relation, an unidentified mechanism and a relation that available observations cannot distinguish.

Use calculation, calibration, approximation, hypothesis testing, investigation or new measurement as appropriate. Do not retrain an entire mapping merely to rediscover a known dependency. Equally, do not assert that a supplied equation is applicable just because it is available. If coupling invalidates prior assumptions, reopen the affected obligations.

The frontier of an individual system's knowledge, the frontier of available science, and the limits of physical realization are different boundaries.

## Measuring leverage

For organization K, declared configuration/task class Q, environment E, resource bound B and acceptance criterion ε, define R(K; Q,E,B,ε) as the subset that can be correctly resolved under those conditions.

Measure:
- Expansion: newly resolved configurations R(new) minus R(old); also record lost coverage.
- Compression: reduced cost for comparable already-resolved outcomes.
- Discovery: reduced cost of expanding resolution under subsequent changes.
- Retention: preservation of earlier resolution after integration.

For a finite declared class, coverage can be counted. For continuous or infinite classes, use justified measures, distributions, bounds or formal domain descriptions; raw cardinality is uninformative. Count distinct relevant situations, not repeated observations. Report coverage jointly with acquisition, evaluation, execution and maintenance resources, reliability and applicability boundaries. Do not collapse these into a universal cultivation score.

## Multiplicative coverage

An n-bit unsigned adder has 4^n ordered input pairs. A fixed full-adder relation, connected across n positions with a carry dependency, resolves each pair using n stages. Potential coverage is exponential in n; sequential execution work per addition remains linear in stage count. A width-n lookup table would require 4^n entries for complete direct coverage.

This is conditional on the relation, the wiring, the bit representation and available resources. Composition may multiply admissible configuration coverage when combinations are valid and distinguishable. Coupling, equivalent outcomes, resource constraints and accumulated error can prevent such growth. Never confuse potential coverage with simultaneous execution throughput or actual tested observations.

See [the arithmetic investigation](arithmetic.md) for a bounded, executable illustration that separates observed local behavior, supplied architectural knowledge and justified generalization.

## Research program

1. Relationship identification: vary prior knowledge, available observations and interventions; compare memorization, learned models, symbolic identification and supplied principles on matched task classes.
2. Factorization discovery: hide intermediate states or interfaces, investigate propagation and competing decompositions, report ambiguity and unresolved obligations.
3. Physical adaptation: vary measurable parameters and mechanisms (camera projection, actuator response, friction); compare recalibration, residual learning, end-to-end retraining and mechanism replacement on unseen configurations.
4. Developmental architecture: evaluate successive capability integration, retention and migration under changing conditions.
5. Discovery methods: assess how acquired principles constrain new investigations and whether acquisition and integration can keep pace with changing requirements.

Compare equivalent accepted outcomes when calculating net savings. Charge acquisition, search, validation, migration, execution and maintenance in consistent resource units; report unmeasured costs separately. Include negative results and lost coverage. Introduce supporting infrastructure only when an observed resolution or development bottleneck requires it.
