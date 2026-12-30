import unittest
from spaceguard.protocol import frame, canonical, decode, ProtocolError
from spaceguard.security import sign, verify, DEMO_KEY, AuthenticationError

class SecurityTests(unittest.TestCase):
    def setUp(self):
        self.body = frame(1, {"temperature_c": 26})
        self.packet = sign(self.body, DEMO_KEY)
    def test_round_trip(self):
        self.assertEqual(verify(self.packet, DEMO_KEY), self.body)
        self.assertEqual(len(bytes.fromhex(decode(self.packet)["hmac"])), 32)
    def test_wrong_key(self):
        with self.assertRaises(AuthenticationError):
            verify(self.packet, b"other-demo-key")
    def test_change_data(self):
        obj = decode(self.packet)
        obj["body"]["payload"]["temperature_c"] = 86
        with self.assertRaises(AuthenticationError):
            verify(canonical(obj), DEMO_KEY)
    def test_change_counter(self):
        obj = decode(self.packet)
        obj["body"]["sequence"] = 2
        with self.assertRaises(AuthenticationError):
            verify(canonical(obj), DEMO_KEY)
    def test_change_id(self):
        obj = decode(self.packet)
        obj["body"]["satellite_id"] = "OTHER"
        with self.assertRaises(AuthenticationError):
            verify(canonical(obj), DEMO_KEY)
