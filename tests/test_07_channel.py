import unittest
from spaceguard.simulation import run

class ChannelTests(unittest.TestCase):
    def test_counts(self):
        counts = {"normal":10, "loss":9, "duplicate":11, "replay":11, "corruption":10, "outage":6}
        for scenario, n in counts.items():
            with self.subTest(scenario=scenario):
                self.assertEqual(run(scenario)["received"], n)
    def test_same_seed(self):
        self.assertEqual(run("normal", seed=10), run("normal", seed=10))
