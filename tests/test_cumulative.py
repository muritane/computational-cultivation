import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from cultivation.cumulative import ROUTES, MAX_COST, run, schedule
from cultivation.experiment import split
from cultivation.library import Library, Seed, behavior_digest, load
from cultivation.search import DOMAIN, PRIMITIVES, apply, named_program
from cultivation.selection import search_cached, search_selected


class CumulativeTests(unittest.TestCase):
    def test_roundtrip_lineage(self):
        with TemporaryDirectory() as tmp:
            directory = Path(tmp)
            lib = Library()
            names = ("rotate", "toggle")
            train, test = split(names, 1)
            parent, work = lib.retain_verified(named_program(names), train + test, "source", directory)
            self.assertIsNotNone(parent)
            self.assertEqual(work.primitive_applications, 2 * 512 * 2)
            names += ("neighbor",)
            train, test = split(names, 2)
            child, _ = lib.retain_verified((parent.operator(), PRIMITIVES[-1]),
                                           train + test, "target", directory)
            self.assertEqual(child.parents, (parent.identity,))
            self.assertEqual(child.program, names)
            restored, work = Library.restore(directory)
            self.assertEqual(restored.seeds, lib.seeds)
            self.assertEqual(work.primitive_applications, 512 * 5)

    def test_tampering_and_missing_parent(self):
        with TemporaryDirectory() as tmp:
            directory = Path(tmp)
            names = ("rotate", "toggle")
            behavior = behavior_digest(apply(named_program(names), x) for x in DOMAIN)
            seed = Seed.create(names, behavior, ("missing",), "source")
            path = seed.save(directory)
            with self.assertRaises(ValueError):
                Library.restore(directory)
            raw = json.loads(path.read_text())
            raw["program"] = ["reflect"]
            path.write_text(json.dumps(raw))
            with self.assertRaises(ValueError):
                load(path)

    def test_behavior_mismatch_rejected(self):
        with TemporaryDirectory() as tmp:
            seed = Seed.create(("rotate",), "wrong", (), "source")
            with self.assertRaisesRegex(ValueError, "behavior mismatch"):
                load(seed.save(Path(tmp)))

    def test_retention_rejects_bad_candidate(self):
        with TemporaryDirectory() as tmp:
            library = Library()
            train, test = split(("rotate",), 7)
            seed, _ = library.retain_verified(named_program(("toggle",)), train + test,
                                               "bad", Path(tmp))
            self.assertIsNone(seed)
            self.assertFalse(library.seeds)

    def test_selection_counts_failed_probes_and_respects_budget(self):
        from cultivation.search import retain
        macro = retain("unrelated", named_program(("rotate", "toggle")))
        train, _ = split(("neighbor",), 7)
        baseline = search_cached(train, PRIMITIVES, 3)
        chosen, route = search_selected(train, (macro,), 3)
        self.assertEqual(route, "scratch_fallback")
        self.assertGreater(chosen.work.primitive_applications, baseline.work.primitive_applications)
        self.assertLessEqual(sum(op.primitive_cost for op in chosen.program), 3)
        chosen, route = search_selected(train, (macro,), 1)
        self.assertEqual(route, "scratch_fallback")
        self.assertEqual(chosen.work.primitive_applications, search_cached(train, PRIMITIVES, 1).work.primitive_applications)

    def test_schedule_distinct_behaviors(self):
        sources, targets = schedule(7)
        programs = sources + tuple(names for _, _, names in targets)
        signatures = {behavior_digest(apply(named_program(p), x) for x in DOMAIN) for p in programs}
        self.assertEqual(len(signatures), len(programs))
        self.assertTrue(all(len(p) <= MAX_COST for p in programs))

    def test_independent_run_and_accounting(self):
        with TemporaryDirectory() as a, TemporaryDirectory() as b:
            result = run(7, Path(a))
            self.assertEqual(result, run(7, Path(b)))
            self.assertEqual(set(result["summary"]), set(ROUTES))
            for route, row in result["summary"].items():
                self.assertEqual(row["total"], row["initial_acquisition"] + row["downstream"] + row["restart_validation"])
                self.assertEqual(row["total_targets"], 9)
                self.assertLessEqual(row["verified_targets"], 9)
                for trial in result["trials"]:
                    if trial["route"] == route and trial["expanded_length"] is not None:
                        self.assertLessEqual(trial["expanded_length"], MAX_COST)
            with self.assertRaises(ValueError):
                run(7, Path(a))


if __name__ == "__main__":
    unittest.main()
