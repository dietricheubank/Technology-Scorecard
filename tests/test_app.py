import unittest
from app import Metric, summarize, render, SAMPLE

class ScorecardTests(unittest.TestCase):
    def test_target_direction(self):
        self.assertTrue(Metric("availability", 99.9, 99.5).on_target)
        self.assertFalse(Metric("time", 3, 2, direction="down").on_target)
    def test_summary(self):
        result = summarize(SAMPLE)
        self.assertEqual(result["total"], 3)
        self.assertEqual(result["on_target"], 1)
    def test_invalid(self):
        with self.assertRaises(ValueError):
            Metric("bad", 1, 2, "sideways")
    def test_report(self):
        self.assertIn("TECHNOLOGY SCORECARD", render(SAMPLE))
    def test_units_are_spaced_only_when_they_are_words(self):
        report = render([Metric("Restore", 3.2, 2, "down", "hours"), Metric("Avail", 99.9, 99.5, unit="%")])
        self.assertIn("Restore: 3.2 hours / 2 hours [AT RISK]", report)
        self.assertIn("Avail: 99.9% / 99.5% [ON TARGET]", report)

if __name__ == "__main__":
    unittest.main()
