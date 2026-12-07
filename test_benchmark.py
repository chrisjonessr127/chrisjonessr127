import json
import unittest

from benchmark import DATA, cutoff, pairs, summarize


class RankingTests(unittest.TestCase):
    def test_replay(self):
        data = json.loads(DATA.read_text(encoding="utf-8"))
        for name, expected in [("baseline", (96, 136, 11, 10, 18.3, 24.2)),
                               ("candidate", (98, 136, 13, 12, 39.1, 43.8))]:
            with self.subTest(name=name):
                result = summarize(data["postings"], data[name])
                self.assertEqual(tuple(round(x, 1) for x in result), expected)

    def test_same_label_or_different_group_excluded(self):
        rows = [(0, 1, 1, "weak"), (0, 2, 2, "weak"), (1, 3, 3, "strong")]
        self.assertEqual(pairs(rows, [None] * 3), (0, 0))

    def test_missing_fit_is_neutral_and_tie_earns_half(self):
        rows = [(1, 20, 1, "strong"), (1, 32, 1, "weak")]
        self.assertEqual(pairs(rows, [None, "weak"]), (0.5, 1))

    def test_date_breaks_tie(self):
        rows = [(1, 10, 1, "strong"), (1, 10, 2, "weak")]
        self.assertEqual(pairs(rows, [None, None]), (0, 1))

    def test_incomplete_predictions_rejected(self):
        with self.assertRaises(ValueError):
            pairs([(1, 10, 1, "weak")], [])

    def test_latency_budget(self):
        self.assertEqual(cutoff(18), 36)
        self.assertEqual(cutoff(30), 45)


if __name__ == "__main__":
    unittest.main()
