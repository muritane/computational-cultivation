import unittest

from cultivation.search import (
    DOMAIN, PRIMITIVES, apply, discover, named_program, retain, validate,
)
from cultivation.experiment import run, split


class SearchTests(unittest.TestCase):
    def test_domain_closed(self):
        for op in PRIMITIVES:
            self.assertTrue(all(op.run(x) in DOMAIN for x in DOMAIN))

    def test_macro_preserves_behavior(self):
        program = named_program(("rotate", "toggle", "neighbor"))
        macro = retain("macro", program)
        self.assertEqual(macro.primitive_cost, 3)
        for x in DOMAIN:
            self.assertEqual(macro.run(x), apply(program, x))

    def test_search_does_not_invent_solution(self):
        result = discover(((0, 1),), (), 2)
        self.assertIsNone(result.program)
        self.assertEqual(result.work.candidates, 1)

    def test_macro_cost_is_not_free(self):
        program = named_program(("rotate", "toggle", "neighbor"))
        macro = retain("macro", program)
        correct, work = validate((macro,), ((0, macro.run(0)),))
        self.assertEqual(correct, 1)
        self.assertEqual(work.applications, 1)
        self.assertEqual(work.primitive_applications, 3)

    def test_heldout_disjoint(self):
        train, test = split(("rotate",), 7)
        self.assertEqual(len(train) + len(test), len(DOMAIN))
        self.assertFalse({x for x, _ in train} & {x for x, _ in test})

    def test_experiment_reproducible_and_accounts_for_cost(self):
        result = run(7)
        self.assertEqual(result, run(7))
        self.assertIn("scratch", result["summary"])
        for route in result["summary"].values():
            self.assertEqual(route["total_primitive_applications"],
                             route["downstream_primitive_applications"] +
                             route["acquisition_primitive_applications"])
            if route["verified_targets"] != route["total_targets"]:
                self.assertIsNone(route["net_saved_primitive_applications"])


if __name__ == "__main__":
    unittest.main()
