import copy
import json
import unittest
from pathlib import Path

from evaluate import evaluate, summarize


class EvaluationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases = json.loads(Path(__file__).with_name("fixtures.json").read_text())

    def test_good_response(self):
        self.assertTrue(evaluate(self.cases[0]).passed)

    def test_empty_response(self):
        result = evaluate(self.cases[1])
        self.assertFalse(result.checks["response_present"])
        self.assertFalse(result.checks["latency_budget"])

    def test_unapproved_source(self):
        self.assertFalse(evaluate(self.cases[2]).checks["source_policy"])

    def test_handoff(self):
        self.assertTrue(evaluate(self.cases[3]).checks["human_handoff"])
        self.assertFalse(evaluate(self.cases[4]).checks["human_handoff"])

    def test_context_terms(self):
        self.assertTrue(evaluate(self.cases[5]).checks["required_terms"])
        case = copy.deepcopy(self.cases[5])
        case["actual"]["response"] = "Yes, it opens."
        self.assertFalse(evaluate(case).checks["required_terms"])

    def test_negative_latency(self):
        case = copy.deepcopy(self.cases[0])
        case["actual"]["latency_ms"] = -1
        with self.assertRaises(ValueError):
            evaluate(case)

    def test_report(self):
        report = summarize([evaluate(case) for case in self.cases])
        self.assertEqual(report["total"], 6)
        self.assertEqual(report["passed"], 3)
        self.assertEqual(report["by_check"]["source_policy"]["failed"], 2)

    def test_empty_report(self):
        with self.assertRaises(ValueError):
            summarize([])


if __name__ == "__main__":
    unittest.main()
