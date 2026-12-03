"""Evidence-based routes with equal expanded program-length bounds."""
from collections import deque

from .search import Discovery, PRIMITIVES, Work


def advance(signature, operator, work):
    work.candidates += 1
    return tuple(work.evaluate((operator,), x) for x in signature)


def search_cached(examples, operators, max_cost, work=None):
    """Breadth-first by invocation count, with training-signature dominance.

    A cheaper expanded prefix dominates an equal training signature already
    reached at no greater invocation depth. This is safe for fitting the
    observed examples, not necessarily for generalizing to unseen inputs.
    """
    work = Work() if work is None else work
    start = tuple(x for x, _ in examples)
    goal = tuple(y for _, y in examples)
    if start == goal:
        return Discovery((), work)
    queue = deque([(start, (), 0)])
    best = {start: 0}
    while queue:
        signature, program, cost = queue.popleft()
        for op in operators:
            new_cost = cost + op.primitive_cost
            if new_cost > max_cost:
                continue
            next_signature = advance(signature, op, work)
            candidate = program + (op,)
            if next_signature == goal:
                return Discovery(candidate, work)
            if new_cost < best.get(next_signature, max_cost + 1):
                best[next_signature] = new_cost
                queue.append((next_signature, candidate, new_cost))
    return Discovery(None, work)


def search_selected(examples, seeds, max_cost):
    """Probe each retained seed and one primitive suffix on training data.

    Reuse the successful probe rather than pay for a second search. If no
    probe matches, fall back to the same cached primitive search. A match
    is not a guarantee of held-out success.
    """
    work = Work()
    start = tuple(x for x, _ in examples)
    goal = tuple(y for _, y in examples)
    if start == goal:
        return Discovery((), work), "identity"
    for seed in seeds:
        if seed.primitive_cost > max_cost:
            continue
        signature = advance(start, seed, work)
        if signature == goal:
            return Discovery((seed,), work), seed.name
        if seed.primitive_cost == max_cost:
            continue
        for op in PRIMITIVES:
            if advance(signature, op, work) == goal:
                return Discovery((seed, op), work), seed.name
    return search_cached(examples, PRIMITIVES, max_cost, work), "scratch_fallback"
