import unittest
from triage import summarize,enrich

class TriageTests(unittest.TestCase):
    def test_priority(self):
        self.assertEqual(summarize([{"type":"failed_login"}]*5)["priority"],"high")
    def test_empty(self):
        self.assertEqual(summarize([])["risk_score"],0)
    def test_enrichment(self):
        result=enrich(summarize([]),lambda data:"Check host context.")
        self.assertTrue(result["human_review_required"])
        self.assertIn("unverified_model_note",result)
    def test_empty_response(self):
        with self.assertRaises(ValueError): enrich(summarize([]),lambda data:"")
