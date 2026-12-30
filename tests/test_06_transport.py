import unittest
from spaceguard.transport import LocalUDP
from spaceguard.protocol import frame
from spaceguard.security import verify, sign, DEMO_KEY

class UDPTests(unittest.TestCase):
    def test_exchange(self):
        original = frame(1, {"temperature_c": 26})
        with LocalUDP() as transport:
            self.assertEqual(verify(transport.exchange(sign(original, DEMO_KEY)), DEMO_KEY), original)
