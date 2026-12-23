import unittest

from scripts.evaluate_external import evaluate, load_cases


class ExternalEvaluationTests(unittest.TestCase):
    def test_external_holdout_has_expected_size_and_labels(self):
        cases = load_cases()
        self.assertEqual(len(cases), 1229)
        self.assertEqual(
            sum(case["label"] == "suspicious" for case in cases),
            811,
        )
        self.assertEqual(
            sum(case["label"] == "benign" for case in cases),
            418,
        )

    def test_metrics_are_bounded_and_confusion_matrix_is_complete(self):
        result = evaluate()
        matrix = result["confusion_matrix"]
        self.assertEqual(result["dataset_size"], sum(matrix.values()))
        for value in result["metrics"].values():
            self.assertGreaterEqual(value, 0.0)
            self.assertLessEqual(value, 1.0)

    def test_category_counts_sum_to_dataset_size(self):
        result = evaluate()
        self.assertEqual(
            result["dataset_size"],
            sum(item["count"] for item in result["by_category"].values()),
        )

    def test_report_warns_about_holdout_limitations(self):
        limitations = " ".join(evaluate()["limitations"])
        self.assertIn("not independently audited", limitations)
        self.assertIn("invalidate its status", limitations)


if __name__ == "__main__":
    unittest.main()
