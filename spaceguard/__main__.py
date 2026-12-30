import argparse
import json
from .simulation import run
from .evaluation import campaign, export
from .channel import SCENARIOS

def main():
    parser = argparse.ArgumentParser(description="SpaceGuard - simulation locale")
    sub = parser.add_subparsers(dest="command", required=True)
    sim = sub.add_parser("simulate")
    sim.add_argument("--scenario", default="normal", choices=SCENARIOS)
    sim.add_argument("--udp", action="store_true")
    sim.add_argument("--seed", type=int, default=42)
    evaluate = sub.add_parser("evaluate")
    evaluate.add_argument("--udp", action="store_true")
    evaluate.add_argument("--repeats", type=int, default=5)
    sub.add_parser("ml")
    args = parser.parse_args()
    if args.command == "simulate":
        result = run(args.scenario, seed=args.seed, udp=args.udp)
        print(json.dumps({k:v for k,v in result.items() if k not in ("telemetry", "timeline")}, indent=2))
    elif args.command == "evaluate":
        if args.repeats < 1:
            parser.error("--repeats doit être supérieur à zéro")
        report = campaign(args.repeats, args.udp)
        export(report)
        print(json.dumps({k:v for k,v in report.items() if k != "rows"}, indent=2))
        print("Rapports: reports/campaign.json et reports/campaign.csv")
    else:
        from .learning import analyse
        print(json.dumps(analyse(), indent=2))

if __name__ == "__main__":
    main()
