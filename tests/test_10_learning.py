import importlib.util
import unittest

@unittest.skipUnless(importlib.util.find_spec("sklearn"), "Installer requirements-ml.txt pour le jalon IA")
class LearningTests(unittest.TestCase):
    def test_independent_test(self):
        from spaceguard.learning import analyse
        r = analyse()
        for key in ("isolation_forest", "threshold_baseline"):
            m = r[key]
            self.assertEqual(m["tp"]+m["tn"]+m["fp"]+m["fn"], 240)
            self.assertTrue(0 <= m["recall"] <= 1)
            self.assertTrue(0 <= m["false_positive_rate"] <= 1)
    def test_deterministic_dataset(self):
        from spaceguard.learning import samples
        self.assertEqual(samples(3, 10, 5), samples(3, 10, 5))
        self.assertNotEqual(samples(3, 10, 5), samples(4, 10, 5))
