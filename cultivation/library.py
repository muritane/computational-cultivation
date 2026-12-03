"""Portable, declarative seeds with content identity and behavioral checks.

No pickle or executable code is loaded from a seed. Programs are sequences
of named, locally implemented primitives. Digests detect corruption, not
authorship or truth of historical provenance.
"""
from dataclasses import dataclass
import hashlib
import json
from pathlib import Path

from .search import DOMAIN, PRIMITIVES, Operator, Work, named_program, retain

ABI = "binary-grid-3x3-primitives-v1"


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def behavior_digest(outputs):
    return digest(list(outputs))


@dataclass(frozen=True)
class Seed:
    identity: str
    program: tuple[str, ...]
    behavior: str
    parents: tuple[str, ...]
    provenance: str

    def payload(self):
        return {"abi": ABI, "program": list(self.program),
                "behavior": self.behavior, "parents": list(self.parents),
                "provenance": self.provenance}

    @property
    def name(self):
        return "seed:" + self.identity

    def operator(self) -> Operator:
        return retain(self.name, named_program(self.program))

    @classmethod
    def create(cls, program, behavior, parents, provenance):
        seed = cls("", tuple(program), behavior, tuple(sorted(set(parents))), provenance)
        return cls(digest(seed.payload()), seed.program, seed.behavior,
                   seed.parents, seed.provenance)

    def save(self, directory: Path):
        directory.mkdir(parents=True, exist_ok=True)
        path = directory / (self.identity + ".json")
        path.write_text(json.dumps({"id": self.identity, **self.payload()},
                                   indent=2) + "\n", encoding="utf-8")
        return path


def load(path: Path):
    """Return seed and measured behavioral revalidation work.

    The check covers the entire finite domain and the local primitive ABI.
    It cannot authenticate the recorded history.
    """
    raw = json.loads(path.read_text(encoding="utf-8"))
    if raw["abi"] != ABI:
        raise ValueError("incompatible primitive ABI")
    seed = Seed.create(raw["program"], raw["behavior"], raw["parents"], raw["provenance"])
    if seed.identity != raw["id"] or path.stem != seed.identity:
        raise ValueError("seed identity mismatch")
    if not seed.program or not all(isinstance(n, str) for n in seed.program):
        raise ValueError("invalid seed program")
    program = named_program(seed.program)
    work = Work()
    actual = behavior_digest(work.evaluate(program, x) for x in DOMAIN)
    if actual != seed.behavior:
        raise ValueError("behavior mismatch")
    return seed, work


class Library:
    def __init__(self):
        self.seeds: dict[str, Seed] = {}

    def add(self, seed):
        if any(parent not in self.seeds for parent in seed.parents):
            raise ValueError("unavailable lineage parent")
        if any(s.behavior == seed.behavior for s in self.seeds.values()):
            return False
        self.seeds[seed.identity] = seed
        return True

    def operators(self):
        return tuple(s.operator() for s in self.seeds.values())

    def flatten(self, program):
        primitives = {p.name for p in PRIMITIVES}
        names, parents = [], []
        for op in program:
            if op.name in primitives:
                names.append(op.name)
            else:
                seed = self.seeds[op.name.removeprefix("seed:")]
                names.extend(seed.program)
                parents.append(seed.identity)
        return tuple(names), tuple(sorted(set(parents)))

    def retain_verified(self, program, examples, provenance, directory):
        """Admit only after independently checking complete domain coverage.

        This additional verification and reload are explicitly charged.
        """
        work = Work()
        if program is None:
            return None, work
        if sorted(x for x, _ in examples) != list(DOMAIN):
            raise ValueError("full domain required for retention")
        ordered = sorted(examples)
        outputs = [work.evaluate(program, x) for x, _ in ordered]
        if outputs != [y for _, y in ordered]:
            return None, work
        names, parents = self.flatten(program)
        behavior = behavior_digest(outputs)
        if len(names) < 2 or any(s.behavior == behavior for s in self.seeds.values()):
            return None, work
        seed = Seed.create(names, behavior, parents, provenance)
        loaded, check = load(seed.save(directory))
        work.applications += check.applications
        work.primitive_applications += check.primitive_applications
        self.add(loaded)
        return loaded, work

    @classmethod
    def restore(cls, directory):
        """Restore a collection in dependency order; fail on missing parents."""
        library, work = cls(), Work()
        pending = []
        for path in sorted(directory.glob("*.json")):
            seed, check = load(path)
            pending.append(seed)
            work.applications += check.applications
            work.primitive_applications += check.primitive_applications
        while pending:
            ready = [s for s in pending if all(p in library.seeds for p in s.parents)]
            if not ready:
                raise ValueError("missing or cyclic lineage")
            for seed in ready:
                if not library.add(seed):
                    raise ValueError("duplicate seed behavior")
                pending.remove(seed)
        return library, work
