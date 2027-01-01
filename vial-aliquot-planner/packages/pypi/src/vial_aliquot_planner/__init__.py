"""Offline laboratory vial reconstitution, aliquot splitting, and serial dilution planner.

For laboratory research use only. Not medical advice.
"""
import math
from typing import Dict, List


def _r4(val: float) -> float:
    return round(val, 4)


def calculate_stock(mass_mg: float, diluent_ml: float) -> Dict[str, float]:
    if mass_mg <= 0 or diluent_ml <= 0:
        raise ValueError("mass_mg and diluent_ml must be positive")
    mg_ml = mass_mg / diluent_ml
    return {
        "mass_mg": _r4(mass_mg),
        "diluent_ml": _r4(diluent_ml),
        "concentration_mg_per_ml": _r4(mg_ml),
        "concentration_ug_per_ml": _r4(mg_ml * 1000.0),
    }


def plan_aliquots(mass_mg: float, diluent_ml: float, aliquot_volume_ul: float, dead_volume_ul: float = 50.0) -> Dict[str, float]:
    stock = calculate_stock(mass_mg, diluent_ml)
    if aliquot_volume_ul <= 0 or dead_volume_ul < 0:
        raise ValueError("aliquot_volume_ul must be > 0 and dead_volume_ul >= 0")
    usable_ul = diluent_ml * 1000.0 - dead_volume_ul
    if usable_ul < aliquot_volume_ul:
        raise ValueError("usable volume is smaller than one aliquot")
    count = math.floor(usable_ul / aliquot_volume_ul)
    return {
        **stock,
        "aliquot_count": count,
        "aliquot_volume_ul": _r4(aliquot_volume_ul),
        "mass_per_tube_ug": _r4(stock["concentration_ug_per_ml"] * (aliquot_volume_ul / 1000.0)),
        "usable_volume_ul": _r4(usable_ul),
        "dead_volume_ul": _r4(dead_volume_ul),
        "residual_ul": _r4(usable_ul - count * aliquot_volume_ul),
    }


def serial_dilution(initial_ug_per_ml: float, factor: float, final_volume_ul: float, steps: int) -> List[Dict[str, float]]:
    if initial_ug_per_ml <= 0 or factor <= 1 or final_volume_ul <= 0 or steps < 1 or steps > 24:
        raise ValueError("invalid serial dilution parameters")
    transfer_ul = final_volume_ul / factor
    diluent_ul = final_volume_ul - transfer_ul
    out, cum = [], 1.0
    for idx in range(1, steps + 1):
        cum *= factor
        out.append({
            "step": idx,
            "cumulative_factor": _r4(cum),
            "transfer_ul": _r4(transfer_ul),
            "diluent_ul": _r4(diluent_ul),
            "concentration_ug_per_ml": _r4(initial_ug_per_ml / cum),
        })
    return out
