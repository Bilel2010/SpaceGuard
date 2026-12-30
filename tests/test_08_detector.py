import unittest
from spaceguard.channel import FAULTS
from spaceguard.simulation import run
from spaceguard.detector import GroundStation
from spaceguard.protocol import frame, canonical, decode
from spaceguard.security import sign, DEMO_KEY

class DetectorTests(unittest.TestCase):
    def test_all_scenarios(self):
        for scenario, expected in FAULTS.items():
            with self.subTest(scenario=scenario):
                codes = [e["code"] for e in run(scenario)["events"] if e["severity"]=="ALERT"]
                if expected is None:
                    self.assertEqual(codes, [])
                else:
                    self.assertIn(expected, codes)
    def test_timeout_recovery(self):
        codes = [e["code"] for e in run("outage")["events"]]
        self.assertEqual(codes.count("TIMEOUT"), 1)
        self.assertIn("RECOVERY", codes)
    def test_rejected_does_not_advance_state(self):
        station = GroundStation(DEMO_KEY)
        p = decode(sign(frame(99, {}), DEMO_KEY))
        p["body"]["sequence"] = 100
        self.assertFalse(station.receive(canonical(p), 1))
        self.assertEqual(station.highest, 0)
        self.assertTrue(station.receive(sign(frame(1, {}), DEMO_KEY), 2))
    def test_unexpected_session(self):
        station = GroundStation(DEMO_KEY)
        self.assertFalse(station.receive(sign(frame(1, {}, session_id="OLD"), DEMO_KEY), 1))
        self.assertEqual(station.events[-1].code, "UNEXPECTED_SESSION")
    def test_expected_no_contact(self):
        station = GroundStation(DEMO_KEY)
        for t in range(10):
            station.tick(float(t), expected_contact=False)
        self.assertFalse(station.events)
        station.tick(10.0, expected_contact=True)
        self.assertFalse(station.events)
    def test_udp_campaign(self):
        self.assertIn("BAD_HMAC", [e["code"] for e in run("corruption", udp=True)["events"]])
