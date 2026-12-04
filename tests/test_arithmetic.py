import unittest

from cultivation.arithmetic import LOCAL, certified, evaluate, fit, observe, resolve, run


class ArithmeticTests(unittest.TestCase):
    def setUp(self):
        self.table = fit((key, observe(*key)) for key in LOCAL)

    def test_local_obligations(self):
        self.assertTrue(certified(self.table))
        self.assertFalse(certified({}))
        bad = dict(self.table)
        bad[(1, 1, 1)] = (0, 0)
        self.assertFalse(certified(bad))

    def test_exhaustive_widths(self):
        for width in range(1, 7):
            row = evaluate(self.table, width)
            self.assertEqual(row["correct"], 4**width)
            self.assertEqual(row["checked"], 4**width)
            self.assertEqual(row["local_transition_attempts"], width * 4**width)

    def test_unresolved_is_not_guessed(self):
        self.assertEqual(resolve({}, 0, 0, 1), (None, 1))
        row = evaluate({}, 4)
        self.assertEqual(row["unresolved"], row["domain_pairs"])
        self.assertIsNone(row["certified_coverage"])

    def test_inconsistent_data(self):
        with self.assertRaises(ValueError):
            fit([((0, 0, 0), (0, 0)), ((0, 0, 0), (1, 0))])

    def test_overflow_and_bounds(self):
        self.assertEqual(resolve(self.table, 255, 255, 8), (510, 8))
        with self.assertRaises(ValueError):
            resolve(self.table, 256, 0, 8)

    def test_large_domain_and_reproducibility(self):
        result = run()
        self.assertEqual(result, run())
        row = result["widths"][-1]
        self.assertEqual(row["certified_coverage"], 4**32)
        self.assertEqual(row["checked"], 1024)
        self.assertFalse(row["exhaustive"])
        self.assertEqual(row["incorrect"], 0)


if __name__ == "__main__":
    unittest.main()
