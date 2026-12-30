"""Format JSON canonique, inspiré par la structure d'une trame CCSDS, non conforme."""
import json
from datetime import datetime, timezone

VERSION = 1
MAX_FRAME_BYTES = 4096
FIELDS = {"version", "satellite_id", "session_id", "sequence", "timestamp", "payload"}

class ProtocolError(ValueError):
    pass

def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False,
                      allow_nan=False).encode("utf-8")

def frame(sequence, payload, session_id="DEMO-001", satellite_id="CUBESAT-01", timestamp=None):
    obj = {"version": VERSION, "satellite_id": satellite_id, "session_id": session_id,
           "sequence": sequence, "timestamp": timestamp or datetime.now(timezone.utc).isoformat(),
           "payload": payload}
    validate_body(obj)
    return obj

def validate_body(body):
    if not isinstance(body, dict) or set(body) != FIELDS:
        raise ProtocolError("Champs de trame incorrects")
    if type(body["version"]) is not int or body["version"] != VERSION:
        raise ProtocolError("Version incorrecte")
    if type(body["sequence"]) is not int or not 1 <= body["sequence"] <= 2**32 - 1:
        raise ProtocolError("Séquence incorrecte")
    for name in ("satellite_id", "session_id"):
        if not isinstance(body[name], str) or not 1 <= len(body[name]) <= 64:
            raise ProtocolError("Identifiant incorrect")
    try:
        ts = datetime.fromisoformat(body["timestamp"])
        if ts.tzinfo is None:
            raise ValueError("Timezone requise")
    except (TypeError, ValueError) as exc:
        raise ProtocolError("Horodatage invalide") from exc
    if not isinstance(body["payload"], dict):
        raise ProtocolError("Payload incorrect")
    try:
        canonical(body)
    except (ValueError, TypeError) as exc:
        raise ProtocolError("Payload JSON invalide") from exc

def _unique(pairs):
    result = {}
    for k, v in pairs:
        if k in result:
            raise ProtocolError("Clé JSON dupliquée")
        result[k] = v
    return result

def decode(raw):
    if not isinstance(raw, bytes) or len(raw) > MAX_FRAME_BYTES:
        raise ProtocolError("Taille de trame invalide")
    try:
        obj = json.loads(raw.decode("utf-8"), object_pairs_hook=_unique)
    except (UnicodeError, ValueError, RecursionError) as exc:
        raise ProtocolError("JSON invalide") from exc
    if not isinstance(obj, dict) or set(obj) != {"body", "hmac"}:
        raise ProtocolError("Enveloppe invalide")
    validate_body(obj["body"])
    tag = obj["hmac"]
    if not isinstance(tag, str) or len(tag) != 64 or any(c not in "0123456789abcdef" for c in tag):
        raise ProtocolError("Tag HMAC invalide")
    return obj
