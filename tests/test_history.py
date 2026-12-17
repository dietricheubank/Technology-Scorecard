import unittest
from history import Snapshot,analyze_trend
class TrendTests(unittest.TestCase):
    def test_higher_better(self):
        r=analyze_trend([Snapshot("2026-09",95),Snapshot("2026-10",97)],96,"up")
        self.assertEqual(r["trend"],"improving")
        self.assertTrue(r["on_target"])
    def test_lower_better(self):
        r=analyze_trend([Snapshot("2026-09",4),Snapshot("2026-10",3)],2,"down")
        self.assertEqual(r["trend"],"improving")
        self.assertFalse(r["on_target"])
    def test_duplicates(self):
        with self.assertRaises(ValueError):
            analyze_trend([Snapshot("x",1),Snapshot("x",2)],1,"up")
    def test_equal_target_and_flat_trend(self):
        for direction in ("up", "down"):
            with self.subTest(direction=direction):
                result = analyze_trend([Snapshot("a", 5), Snapshot("b", 5)], 5, direction)
                self.assertTrue(result["on_target"])
                self.assertEqual(result["trend"], "flat")
                self.assertEqual(result["change"], 0)

    def test_declining_trends(self):
        for direction, values in (("up", (5, 3)), ("down", (3, 5))):
            with self.subTest(direction=direction):
                result = analyze_trend([Snapshot("a", values[0]), Snapshot("b", values[1])], 4, direction)
                self.assertFalse(result["on_target"])
                self.assertEqual(result["trend"], "declining")

    def test_invalid_snapshots(self):
        for snapshots in ([], [Snapshot("", 1)], [Snapshot("a", float("nan"))],
                          [Snapshot("a", float("inf"))], [Snapshot("a", float("-inf"))]):
            with self.subTest(snapshots=snapshots):
                with self.assertRaises(ValueError):
                    analyze_trend(snapshots, 1, "up")

    def test_nonfinite_targets(self):
        for direction in ("up", "down"):
            for target in (float("nan"), float("inf"), float("-inf")):
                with self.subTest(direction=direction, target=target):
                    with self.assertRaisesRegex(ValueError, "finite target required"):
                        analyze_trend([Snapshot("a", 5)], target, direction)

if __name__=="__main__": unittest.main()
