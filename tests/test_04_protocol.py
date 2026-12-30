import unittest
from spaceguard.protocol import canonical, frame, validate_body, ProtocolError, decode

class ProtocolTests(unittest.TestCase):
    def test_canonical_order(self):
        self.assertEqual(canonical({"b": 2, "a": 1}), canonical({"a": 1, "b": 2}))
    def test_sequence(self):
        for invalid in (0, -1, True, 1.5):
            with self.assertRaises(ProtocolError):
                frame(invalid, {})
    def test_bad_payload(self):
        with self.assertRaises(ProtocolError):
            frame(1, ["bad"])
    def test_bad_timestamp(self):
        with self.assertRaises(ProtocolError):
            frame(1, {}, timestamp="2026-01-01")
    def test_duplicate_key(self):
        with self.assertRaises(ProtocolError):
            decode(b'{"body":{},"body":{},"hmac":"x"}')
    def test_invalid_json(self):
        with self.assertRaises(ProtocolError):
            decode(b"not-json")
