"""Modèle pédagogique EPS/TCS/ADCS inspiré de la séance 4."""
from dataclasses import dataclass, asdict
import math
import random

@dataclass(frozen=True)
class Telemetry:
    temperature_c: float
    battery_soc_pct: float
    battery_voltage_v: float
    solar_power_w: float
    pointing_error_deg: float
    mode: str
    sunlight: bool

    def to_dict(self):
        return asdict(self)

class Satellite:
    def __init__(self, seed=42):
        self.rng = random.Random(seed)

    def measure(self, minute: float) -> Telemetry:
        """Orbite 95 min, soleil 59 min, éclipse 36 min; modèle simplifié."""
        phase = minute % 95
        sunlight = phase < 59
        # 16 Wh; excédent solaire 8 W, charge 8 W; rendements supposés idéaux.
        soc = min(100, 70 + 100 * 8 * phase / (60 * 16)) if sunlight else max(0, 100 - 100 * 8 * (phase - 59) / (60 * 16))
        temp = 24 + 4 * math.sin(2 * math.pi * (phase - 5) / 95) + self.rng.uniform(-0.2, 0.2)
        voltage = 6.6 + 1.6 * soc / 100  # relation illustrative, non modèle Li-ion réel
        pointing = max(0, 0.3 + self.rng.uniform(-0.1, 0.1))
        return Telemetry(round(temp, 3), round(soc, 3), round(voltage, 3),
                         16.0 if sunlight else 0.0, round(pointing, 3), "NOMINAL", sunlight)
