"""Pipeline intégré : temps virtuel reproductible, transport UDP facultatif."""
from datetime import datetime, timedelta, timezone
from contextlib import nullcontext
from .satellite import Satellite
from .protocol import frame
from .security import sign, DEMO_KEY
from .channel import inject, FAULTS
from .detector import GroundStation
from .transport import LocalUDP

def run(scenario="normal", count=10, seed=42, udp=False, key=DEMO_KEY):
    if count < 8:
        raise ValueError("Au moins 8 trames pour couvrir tous les scénarios")
    sat = Satellite(seed)
    gs = GroundStation(key)
    history = {}
    timeline = []
    sent = received = 0
    epoch = datetime(2026, 1, 1, tzinfo=timezone.utc)
    with (LocalUDP() if udp else nullcontext(None)) as transport:
        for seq in range(1, count+1):
            t = float(seq - 1)
            gs.tick(t)
            body = frame(seq, sat.measure(t * 10).to_dict(), timestamp=(epoch + timedelta(seconds=t)).isoformat())
            raw = sign(body, key)
            history[seq] = raw
            sent += 1
            deliveries = inject(scenario, seq, raw, history)
            before = len(gs.accepted)
            for d in deliveries:
                received += 1
                msg = transport.exchange(d.raw) if transport else d.raw
                gs.receive(msg, t + d.delay_s)
            timeline.append({"sequence": seq, "time_s": t, "emitted": 1,
                             "received": len(deliveries), "accepted": len(gs.accepted)-before})
        gs.tick(float(count))
    alerts = [e.to_dict() for e in gs.events]
    return {
        "scenario": scenario, "primary_expected": FAULTS[scenario],
        "sent": sent, "received": received, "accepted": len(gs.accepted),
        "accepted_ratio": len(gs.accepted)/sent, "events": alerts,
        "telemetry": gs.accepted, "timeline": timeline,
        "transport": "UDP loopback" if udp else "virtual"
    }
