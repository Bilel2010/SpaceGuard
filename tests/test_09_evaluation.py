import unittest
import tempfile
from pathlib import Path
from spaceguard.evaluation import campaign, metrics, export

class EvalTests(unittest.TestCase):
    def test_report(self):
        r = campaign(3)
        self.assertEqual(r["trials"], 18)
        self.assertEqual(r["metrics"]["tp"], 15)
        self.assertEqual(r["metrics"]["tn"], 3)
        self.assertEqual(r["metrics"]["fp"], 0)
        self.assertEqual(r["metrics"]["fn"], 0)
        self.assertEqual(r["primary_match_rate"], 1.0)
    def test_not_always_perfect(self):
        m = metrics([{"actual": False,"predicted": True}, {"actual": True,"predicted": False}])
        self.assertEqual(m["false_positive_rate"], 1)
        self.assertEqual(m["recall"], 0)
    def test_export(self):
        with tempfile.TemporaryDirectory() as tmp:
            export(campaign(1), tmp)
            self.assertTrue((Path(tmp)/"campaign.csv").stat().st_size)
            self.assertTrue((Path(tmp)/"campaign.json").stat().st_size)
