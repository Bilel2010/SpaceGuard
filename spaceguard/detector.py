"""Station au sol: authentifier avant de modifier l'état du récepteur."""
from dataclasses import dataclass, asdict
from .security import verify, AuthenticationError
from .protocol import ProtocolError

@dataclass(frozen=True)
class Event:
    time_s: float
    code: str
    sequence: int | None
    detail: str
    severity: str = "ALERT"

    def to_dict(self):
        return asdict(self)

class GroundStation:
    def __init__(self, key, session_id="DEMO-001", satellite_id="CUBESAT-01", timeout_s=2.5):
        self.key = key
        self.session_id = session_id
        self.satellite_id = satellite_id
        self.timeout_s = timeout_s
        self.highest = 0
        self.last_valid = 0.0
        self.in_outage = False
        self.events = []
        self.accepted = []

    def log(self, t, code, seq, detail, severity="ALERT"):
        self.events.append(Event(round(t, 4), code, seq, detail, severity))

    def tick(self, t, expected_contact=True):
        if not expected_contact:
            self.last_valid = t
            self.in_outage = False
            return
        if t - self.last_valid >= self.timeout_s and not self.in_outage:
            self.log(t, "TIMEOUT", None, "Aucune nouvelle trame valide dans le délai")
            self.in_outage = True

    def receive(self, raw, t):
        try:
            body = verify(raw, self.key)
        except AuthenticationError:
            self.log(t, "BAD_HMAC", None, "Intégrité/authenticité non vérifiée")
            return False
        except ProtocolError:
            self.log(t, "MALFORMED", None, "Format invalide")
            return False
        seq = body["sequence"]
        if body["session_id"] != self.session_id or body["satellite_id"] != self.satellite_id:
            self.log(t, "UNEXPECTED_SESSION", seq, "Identité ou session non attendue")
            return False
        if seq == self.highest:
            self.log(t, "DUPLICATE", seq, "Dernière séquence déjà acceptée")
            return False
        if seq < self.highest:
            self.log(t, "OLD_SEQUENCE", seq, "Ancienne séquence : rejeu ou réordonnancement")
            return False
        if seq > self.highest + 1:
            self.log(t, "GAP", seq, f"Séquences absentes: {self.highest+1} à {seq-1}")
        if self.in_outage:
            self.log(t, "RECOVERY", seq, "Nouvelle trame valide", "INFO")
            self.in_outage = False
        self.highest = seq
        self.last_valid = t
        self.accepted.append({"time_s": round(t, 4), **body})
        return True
