import json, sys
from . import plan_aliquots, serial_dilution

def main() -> None:
    args = sys.argv[1:]
    if len(args) < 3 or "--help" in args:
        print("Usage: vial-aliquot-planner <mass_mg> <diluent_ml> <aliquot_ul> [dead_ul]")
        return
    res = serial_dilution(float(args[1]), float(args[2]), float(args[3]), int(args[4])) if args[0] == "--serial" else plan_aliquots(float(args[0]), float(args[1]), float(args[2]), float(args[3]) if len(args) > 3 else 50.0)
    print(json.dumps(res, indent=2))
