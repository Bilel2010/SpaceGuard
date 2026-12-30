"""Démonstrations progressives (chaque jalon réutilise les modules précédents)."""
import argparse
import json
import sys
from pathlib import Path

def show(obj):
    print(json.dumps(obj, indent=2, ensure_ascii=False))

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("jalon", type=int, choices=range(1, 13))
    args = parser.parse_args()
    n = args.jalon
    print(f"=== SPACEGUARD | JALON {n:02d} ===", flush=True)
    if n == 1:
        print("Lire jalons/01_conception.md et docs/CAHIER_DES_CHARGES.md")
    elif n == 2:
        print(f"Python {sys.version.split()[0]} | {Path.cwd()}")
        print("Dépendances standard OK")
    elif n == 3:
        from .satellite import Satellite
        s = Satellite()
        for minute in (0, 36, 59, 80, 94.99):
            show({"minute": minute, **s.measure(minute).to_dict()})
    elif n == 4:
        from .satellite import Satellite
        from .protocol import frame, canonical
        body = frame(1, Satellite().measure(0).to_dict())
        print(canonical(body).decode())
    elif n == 5:
        from .protocol import frame, decode, canonical
        from .security import DEMO_KEY, sign, verify, AuthenticationError
        raw = sign(frame(1, {"temperature_c": 26}), DEMO_KEY)
        print("Enveloppe:", raw.decode())
        print("Verifie:", verify(raw, DEMO_KEY)["payload"])
        obj = decode(raw)
        obj["body"]["payload"]["temperature_c"] = 86
        try:
            verify(canonical(obj), DEMO_KEY)
        except AuthenticationError:
            print("PASS : altération détectée")
    elif n == 6:
        from .transport import LocalUDP
        from .security import sign, verify, DEMO_KEY
        from .protocol import frame
        with LocalUDP() as udp:
            raw = sign(frame(1, {"temperature_c": 26}), DEMO_KEY)
            print("UDP local:", verify(udp.exchange(raw), DEMO_KEY))
    elif n in (7, 8):
        from .channel import SCENARIOS
        from .simulation import run
        for scenario in SCENARIOS:
            r = run(scenario)
            show({"scenario": scenario, "sent": r["sent"], "received": r["received"],
                  "accepted": r["accepted"], "events": r["events"] if n == 8 else []})
    elif n == 9:
        from .evaluation import campaign, export
        report = campaign()
        export(report)
        show({k:v for k,v in report.items() if k != "rows"})
    elif n == 10:
        from .learning import analyse
        show(analyse())
    elif n == 11:
        print("Lancer : python -m streamlit run dashboard/app.py")
    elif n == 12:
        print("Lire jalons/12_livraison.md et docs/VALIDATION.md. Relancer tous les tests.")
    print(f"=== FIN JALON {n:02d} ===", flush=True)

if __name__ == "__main__":
    main()
