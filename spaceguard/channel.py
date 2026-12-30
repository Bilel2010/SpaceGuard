"""Injection déterministe de défauts uniquement sur les messages du simulateur local."""
from .protocol import canonical, decode
import copy
from dataclasses import dataclass

SCENARIOS = ("normal", "loss", "duplicate", "replay", "corruption", "outage")
FAULTS = {"normal": None, "loss": "GAP", "duplicate": "DUPLICATE",
          "replay": "OLD_SEQUENCE", "corruption": "BAD_HMAC", "outage": "TIMEOUT"}

@dataclass(frozen=True)
class Delivery:
    raw: bytes
    delay_s: float = 0.008

def inject(scenario, seq, raw, history):
    if scenario not in SCENARIOS:
        raise ValueError("Scénario inconnu")
    if scenario == "loss" and seq == 3:
        return []
    if scenario == "outage" and 3 <= seq <= 6:
        return []
    if scenario == "duplicate" and seq == 3:
        return [Delivery(raw), Delivery(raw, 0.012)]
    if scenario == "replay" and seq == 5:
        return [Delivery(raw), Delivery(history[1], 0.012)]
    if scenario == "corruption" and seq == 3:
        altered = copy.deepcopy(decode(raw))
        altered["body"]["payload"]["temperature_c"] = 86.0
        return [Delivery(canonical(altered))]
    return [Delivery(raw)]
