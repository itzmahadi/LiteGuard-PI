import unittest

from scripts.evaluate import evaluate


class EvaluationTests(unittest.TestCase):
    def test_dataset_is_loaded_and_metrics_are_bounded(self):
        result = evaluate()
        self.assertGreater(result["dataset_size"], 0)
        for metric in result["metrics"].values():
            self.assertGreaterEqual(metric, 0.0)
            self.assertLessEqual(metric, 1.0)
        self.assertEqual(
            result["dataset_size"],
            sum(result["confusion_matrix"].values()),
        )

    def test_report_includes_limitations(self):
        self.assertIn("Synthetic smoke-test", evaluate()["warning"])


if __name__ == "__main__":
    unittest.main()
