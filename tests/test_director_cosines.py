import csv
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from director_cosines import classify_lateral_dominance, process_csv


class DirectorCosinesTests(unittest.TestCase):
    def test_classification_thresholds(self):
        self.assertEqual(classify_lateral_dominance(None), "UNKNOWN")
        self.assertEqual(classify_lateral_dominance(0.49), "NORMAL")
        self.assertEqual(classify_lateral_dominance(0.50), "WARNING")
        self.assertEqual(classify_lateral_dominance(0.79), "WARNING")
        self.assertEqual(classify_lateral_dominance(0.80), "CRITICAL_CANDIDATE")

    def test_process_example_csv(self):
        input_path = ROOT / "data" / "example.csv"
        output_path = ROOT / "outputs" / "test_features.csv"
        output_path.unlink(missing_ok=True)
        count = process_csv(input_path, output_path)

        self.assertEqual(count, 6)
        with output_path.open("r", newline="", encoding="utf-8") as handle:
            rows = list(csv.DictReader(handle))
        output_path.unlink(missing_ok=True)

        self.assertEqual(rows[0]["candidate_regime"], "NORMAL")
        self.assertEqual(rows[3]["candidate_regime"], "CRITICAL_CANDIDATE")
        self.assertEqual(rows[5]["candidate_regime"], "UNKNOWN")
        self.assertEqual(rows[5]["warning"], "zero_magnitude")


if __name__ == "__main__":
    unittest.main()
