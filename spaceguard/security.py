"""Authentification HMAC-SHA256 ; pas de chiffrement."""
import hashlib
import hmac
from .protocol import canonical, decode, validate_body, MAX_FRAME_BYTES, ProtocolError

# Clé publique de démonstration UNIQUEMENT. Pas pour une mission ou un réseau réel.
DEMO_KEY = b"spaceguard-local-educational-example"

class AuthenticationError(ValueError):
    pass

def sign(body, key):
    validate_body(body)
    tag = hmac.new(key, canonical(body), hashlib.sha256).hexdigest()
    raw = canonical({"body": body, "hmac": tag})
    if len(raw) > MAX_FRAME_BYTES:
        raise ProtocolError("Trame trop grande")
    return raw

def verify(raw, key):
    obj = decode(raw)
    expected = hmac.new(key, canonical(obj["body"]), hashlib.sha256).hexdigest()
    if not hmac.compare_digest(obj["hmac"], expected):
        raise AuthenticationError("HMAC invalide")
    return obj["body"]
