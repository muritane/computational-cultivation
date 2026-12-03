"""Finite, deterministic transformation discovery and inheritance.

The world is a 3x3 binary grid encoded as an integer, bit 0 at top left.
A task exposes examples, not its generating program, to the search.
This is program search, not neural network training.
"""
from dataclasses import dataclass
from itertools import product
from typing import Callable

DOMAIN = tuple(range(512))
MASK = 511


def permute(x: int, indices: tuple[int, ...]) -> int:
    return sum(((x >> i) & 1) << j for j, i in enumerate(indices))


def rotate(x: int) -> int:
    return permute(x, (6, 3, 0, 7, 4, 1, 8, 5, 2))


def reflect(x: int) -> int:
    return permute(x, (2, 1, 0, 5, 4, 3, 8, 7, 6))


def shift(x: int) -> int:
    return ((x << 1) & MASK) | (x >> 8)


def toggle(x: int) -> int:
    return x ^ 0b001011001


def neighbor(x: int) -> int:
    return x ^ ((x << 1) & MASK)


@dataclass(frozen=True)
class Operator:
    name: str
    run: Callable[[int], int]
    primitive_cost: int = 1

    def __post_init__(self):
        if self.primitive_cost < 1:
            raise ValueError("primitive cost must be positive")


PRIMITIVES = (
    Operator("rotate", rotate),
    Operator("reflect", reflect),
    Operator("shift", shift),
    Operator("toggle", toggle),
    Operator("neighbor", neighbor),
)


def apply(program: tuple[Operator, ...], x: int) -> int:
    for op in program:
        x = op.run(x)
    return x


def named_program(names: tuple[str, ...]) -> tuple[Operator, ...]:
    registry = {op.name: op for op in PRIMITIVES}
    return tuple(registry[name] for name in names)


@dataclass
class Work:
    candidates: int = 0
    applications: int = 0
    primitive_applications: int = 0

    def evaluate(self, program: tuple[Operator, ...], x: int) -> int:
        for op in program:
            self.applications += 1
            self.primitive_applications += op.primitive_cost
            x = op.run(x)
        return x


@dataclass
class Discovery:
    program: tuple[Operator, ...] | None
    work: Work


def discover(examples: tuple[tuple[int, int], ...],
             operators: tuple[Operator, ...],
             max_depth: int = 4) -> Discovery:
    """Enumerate programs by length, counting even unsuccessful work.

    Only training examples participate in selection. Stop at first match.
    No pruning, cached evaluation, or access to held-out inputs/outputs.
    """
    if not examples or max_depth < 0:
        raise ValueError("nonempty examples and nonnegative depth required")
    if len({op.name for op in operators}) != len(operators):
        raise ValueError("duplicate operator names")
    work = Work()
    for depth in range(max_depth + 1):
        for program in product(operators, repeat=depth):
            work.candidates += 1
            if all(work.evaluate(program, x) == y for x, y in examples):
                return Discovery(program, work)
    return Discovery(None, work)


def validate(program: tuple[Operator, ...] | None,
             examples: tuple[tuple[int, int], ...]) -> tuple[int, Work]:
    """Evaluate every example, without changing the discovered program."""
    work = Work()
    if program is None:
        return 0, work
    return sum(work.evaluate(program, x) == y for x, y in examples), work


def retain(name: str, program: tuple[Operator, ...]) -> Operator:
    """Expose a discovered sequence as a reusable operator.

    The implementation still executes all underlying primitives. Its
    invocation count is not a claim of lower physical execution cost.
    """
    if not program:
        raise ValueError("cannot retain empty program")
    return Operator(name, lambda x: apply(program, x),
                    sum(op.primitive_cost for op in program))
