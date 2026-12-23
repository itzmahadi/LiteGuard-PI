import unittest

from scripts.evaluate import DATASETS, evaluate


class EvaluationTests(unittest.TestCase):
    def test_all_datasets_are_loaded_and_metrics_are_bounded(self):
        result = evaluate()
        self.assertEqual(set(result["datasets"]), set(DATASETS))
        for dataset in result["datasets"].values():
            self.assertGreater(dataset["dataset_size"], 0)
            for metric in dataset["metrics"].values():
                self.assertGreaterEqual(metric, 0.0)
                self.assertLessEqual(metric, 1.0)
            self.assertEqual(
                dataset["dataset_size"],
                sum(dataset["confusion_matrix"].values()),
            )

    def test_challenge_corpus_contains_both_labels(self):
        challenge = result = evaluate()["datasets"]["challenge_diagnostic"]
        matrix = challenge["confusion_matrix"]
        self.assertGreater(matrix["tp"] + matrix["fn"], 0)
        self.assertGreater(matrix["tn"] + matrix["fp"], 0)

    def test_report_includes_limitations(self):
        self.assertIn("not an independent benchmark", evaluate()["warning"])


if __name__ == "__main__":
    unittest.main()
