#!/usr/bin/env python3
"""
conselho100 — Deterministic Engineering Calculation Verifier (Perfil #98)
Standard library only (Python 3.10+). No external dependencies.
Supports: Rational Method, Manning + Froude, Prismoidal vs Average-End-Area,
Dry-Mass Earthwork Balance, Weighted DMT, and Delta Cost (ΔC).
"""

from __future__ import annotations

import argparse
import json
import math
from typing import Any

G = 9.80665  # m/s^2


def rational_method(c: float, intensity_mm_h: float, area_ha: float) -> dict[str, Any]:
    """DNIT IPR-724: Q = C * i * A / 360 [m^3/s]."""
    q_m3_s = (c * intensity_mm_h * area_ha) / 360.0
    area_km2 = area_ha / 100.0
    return {
        "method": "Rational (DNIT IPR-724)",
        "Q_m3_s": round(q_m3_s, 4),
        "area_km2": round(area_km2, 4),
        "applicable_small_basin_le_2km2": area_km2 <= 2.0,
    }


def manning_trapezoidal(
    b_m: float, z: float, y_m: float, slope: float, n: float, v_min: float = 0.75, v_max: float = 4.50
) -> dict[str, Any]:
    """Manning open-channel flow + Froude number check (DNIT IPR-724)."""
    area = (b_m + z * y_m) * y_m
    perimeter = b_m + 2.0 * y_m * math.sqrt(1.0 + z * z)
    rh = area / perimeter
    top_width = b_m + 2.0 * z * y_m
    hydraulic_depth = area / top_width
    velocity = (1.0 / n) * (rh ** (2.0 / 3.0)) * math.sqrt(slope)
    q_cap = area * velocity
    froude = velocity / math.sqrt(G * hydraulic_depth)

    if froude < 0.85:
        regime = "subcritico_estavel"
    elif froude <= 1.15:
        regime = "zona_critica_instavel"
    else:
        regime = "supercritico"

    return {
        "method": "Manning Trapezoidal + Froude (DNIT IPR-724)",
        "area_m2": round(area, 4),
        "perimeter_m": round(perimeter, 4),
        "hydraulic_radius_m": round(rh, 4),
        "top_width_m": round(top_width, 4),
        "hydraulic_depth_m": round(hydraulic_depth, 4),
        "velocity_m_s": round(velocity, 4),
        "Q_cap_m3_s": round(q_cap, 4),
        "froude": round(froude, 3),
        "regime": regime,
        "velocity_ok": v_min <= velocity <= v_max,
    }


def earthwork_cubage(length_m: float, a1_m2: float, am_m2: float, a2_m2: float) -> dict[str, Any]:
    """Average-end-area vs Prismoidal volume comparison."""
    v_avg = length_m * (a1_m2 + a2_m2) / 2.0
    v_prism = (length_m / 6.0) * (a1_m2 + 4.0 * am_m2 + a2_m2)
    diff_m3 = v_avg - v_prism
    diff_pct = (diff_m3 / v_prism) * 100.0 if v_prism else 0.0
    return {
        "V_average_end_area_m3": round(v_avg, 2),
        "V_prismoidal_m3": round(v_prism, 2),
        "diff_m3": round(diff_m3, 2),
        "diff_pct": round(diff_pct, 2),
    }


def dry_mass_balance(
    v_cut_m3: float, rho_d_cut: float, rho_d_fill: float, loss_fraction: float = 0.0
) -> dict[str, Any]:
    """Conservation of dry mass (ABNT NBR 7182:2016)."""
    v_fill = v_cut_m3 * (rho_d_cut / rho_d_fill) * (1.0 - loss_fraction)
    fh = v_cut_m3 / v_fill if v_fill else 0.0
    return {
        "V_fill_compacted_m3": round(v_fill, 2),
        "homogenization_factor_fh": round(fh, 4),
    }


def weighted_dmt(volumes: list[float], distances_km: list[float]) -> dict[str, Any]:
    """Volume-weighted average haul distance (DMT)."""
    if len(volumes) != len(distances_km) or not volumes:
        raise ValueError("volumes and distances_km must be non-empty lists of equal length")
    total_v = sum(volumes)
    dmt = sum(v * d for v, d in zip(volumes, distances_km)) / total_v
    return {"total_volume_m3": round(total_v, 2), "DMT_km": round(dmt, 4)}


def delta_cost(
    base_direct: float, new_direct: float, new_aux: float = 0.0, avoided_aux: float = 0.0
) -> dict[str, Any]:
    """Comparable cost difference ΔC."""
    total_base = base_direct + avoided_aux
    total_new = new_direct + new_aux
    dc = total_new - total_base
    pct = (dc / total_base) * 100.0 if total_base else 0.0
    return {
        "total_base": round(total_base, 2),
        "total_new": round(total_new, 2),
        "delta_C": round(dc, 2),
        "delta_pct": round(pct, 2),
    }


def run_examples_self_check() -> dict[str, Any]:
    """Recompute all 3 repository worked examples deterministically."""
    ex1_q = rational_method(c=0.65, intensity_mm_h=120.0, area_ha=12.0)
    ex1_ch = manning_trapezoidal(b_m=1.00, z=1.0, y_m=0.65, slope=0.005, n=0.015)
    ex1_alt = manning_trapezoidal(b_m=1.20, z=1.0, y_m=0.72, slope=0.0025, n=0.015)
    ex2_cub = earthwork_cubage(length_m=20.0, a1_m2=42.0, am_m2=48.0, a2_m2=58.0)
    ex2_mass = dry_mass_balance(v_cut_m3=973.33, rho_d_cut=1.62, rho_d_fill=1.80, loss_fraction=0.03)
    ex2_dmt = weighted_dmt(volumes=[600.0, 373.33], distances_km=[1.20, 2.80])
    ex3_dc = delta_cost(base_direct=480000.0, new_direct=365000.0, new_aux=45000.0)
    return {
        "example_01_rational": ex1_q,
        "example_01_channel_initial": ex1_ch,
        "example_01_channel_recommended_subcritical": ex1_alt,
        "example_02_cubage": ex2_cub,
        "example_02_dry_mass": ex2_mass,
        "example_02_dmt": ex2_dmt,
        "example_03_delta_cost": ex3_dc,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="conselho100 deterministic calculation verifier (#98)")
    parser.add_argument("--self-check", action="store_true", help="Run all 3 repository example calculations")
    args = parser.parse_args()
    if args.self_check:
        print(json.dumps(run_examples_self_check(), indent=2, ensure_ascii=False))
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
