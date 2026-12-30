import unittest
from spaceguard.satellite import Satellite

class SatelliteTests(unittest.TestCase):
    def test_eclipse(self):
        s = Satellite()
        self.assertTrue(s.measure(0).sunlight)
        self.assertFalse(s.measure(59).sunlight)
        self.assertEqual(s.measure(60).solar_power_w, 0)
    def test_energy(self):
        s = Satellite()
        self.assertAlmostEqual(s.measure(0).battery_soc_pct, 70)
        self.assertAlmostEqual(s.measure(36).battery_soc_pct, 100)
        self.assertAlmostEqual(s.measure(94.999).battery_soc_pct, 70, places=2)
    def test_reproducibility(self):
        self.assertEqual(Satellite(1).measure(10), Satellite(1).measure(10))
