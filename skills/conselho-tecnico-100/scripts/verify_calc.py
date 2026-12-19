#!/usr/bin/env python3
"""
conselho100 (v1.2.1) — Deterministic Engineering Calculation Verifier (Perfil #98)
Standard library only (Python 3.10+). No external dependencies.

Canonical location: skills/conselho-tecnico-100/scripts/verify_calc.py
Preserves full internal floating-point precision (*_raw fields) and rounds only
for presentation. Enforces strict type, finiteness, and physical domain checks.
"""

from __future__ import annotations

import argparse
import json
import math
from typing import Any

G = 9.80665  # m/s^2 (standard gravity)


def _require_finite_number(value: Any, name: str) -> float:
    """Validate that value is an int or float (excluding bool) and finite."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"'{name}' deve ser numérico (int/float), recebido: {type(value).__name__}")
    val = float(value)
    if not math.isfinite(val):
        raise ValueError(f"'{name}' deve ser finito (NaN/Inf rejeitados), recebido: {value}")
    return val


def _require_finite_output(value: float, name: str) -> float:
    """Validate that an intermediate or final computed result is finite (blocks overflow/NaN)."""
    if not math.isfinite(value):
        raise ValueError(f"Overflow ou resultado não finito em '{name}': {value}")
    return value


def rational_method(c: float, intensity_mm_h: float, area_ha: float) -> dict[str, Any]:
    """
    Método Racional: Q = C * i * A / 360 [m^3/s].

    Hipóteses e limites:
    - 0 < C <= 1.0 (coeficiente de escoamento adimensional no domínio físico).
    - i > 0 [mm/h] (intensidade pluviométrica positiva).
    - A > 0 [ha] (área da bacia positiva; aplicabilidade usual <= 2.0 km^2 / 200 ha,
      devendo ser confirmada pelo manual/órgão aplicável).
    """
    c_val = _require_finite_number(c, "c")
    i_val = _require_finite_number(intensity_mm_h, "intensity_mm_h")
    a_val = _require_finite_number(area_ha, "area_ha")

    if not (0.0 < c_val <= 1.0):
        raise ValueError(f"Coeficiente de escoamento 'c' fora do intervalo físico (0, 1]: {c_val}")
    if i_val <= 0.0:
        raise ValueError(f"Intensidade pluviométrica 'intensity_mm_h' deve ser > 0: {i_val}")
    if a_val <= 0.0:
        raise ValueError(f"Área 'area_ha' deve ser > 0: {a_val}")

    q_raw = _require_finite_output((c_val * i_val * a_val) / 360.0, "Q_m3_s_raw")
    area_km2_raw = _require_finite_output(a_val / 100.0, "area_km2")
    return {
        "method": "Rational (DNIT IPR-724)",
        "Q_m3_s_raw": q_raw,
        "Q_m3_s": round(q_raw, 4),
        "area_km2": round(area_km2_raw, 4),
        "applicable_small_basin_le_2km2": area_km2_raw <= 2.0,
    }


def manning_trapezoidal(
    b_m: float,
    z: float,
    y_m: float,
    slope: float,
    n: float,
    v_min: float | None = None,
    v_max: float | None = None,
    criteria_source: str | None = None,
    near_critical_band: tuple[float, float] = (0.85, 1.15),
) -> dict[str, Any]:
    """
    Fórmula de Manning para canal trapezoidal em escoamento uniforme + Número de Froude.

    Hipóteses e limites:
    - b_m >= 0 [m], z >= 0 [m/m], com (b_m > 0 ou z > 0) para seção válida.
    - y_m > 0 [m] (lâmina d'água positiva).
    - 0 < slope <= 0.10 [m/m]: hipótese metodológica de pequena declividade para validade da
      aproximação de escoamento uniforme de Manning (sin(θ) ≈ tan(θ), cos(θ) >= 0.995; não é
      limite normativo universal).
    - n > 0 [s/m^(1/3)] (coeficiente de rugosidade positivo).
    - Não aplica limites universais de velocidade sem fonte: quando `v_min` ou `v_max` for
      informado, `criteria_source` não vazio é obrigatório (REG-01).
    - `near_critical_band`: exige tupla/lista de 2 números finitos com 0 < low < high (REG-02).
    - Separa regime físico (`subcritico`, `critico`, `supercritico`) da faixa de alerta
      configurável `near_critical_band`. Estabilidade hidráulica completa exige análise de
      curva de remanso, condições de jusante e dissipação de energia.
    """
    b_val = _require_finite_number(b_m, "b_m")
    z_val = _require_finite_number(z, "z")
    y_val = _require_finite_number(y_m, "y_m")
    s_val = _require_finite_number(slope, "slope")
    n_val = _require_finite_number(n, "n")

    if b_val < 0.0:
        raise ValueError(f"Base 'b_m' não pode ser negativa: {b_val}")
    if z_val < 0.0:
        raise ValueError(f"Talude 'z' não pode ser negativo: {z_val}")
    if b_val == 0.0 and z_val == 0.0:
        raise ValueError("Geometria inválida: 'b_m' e 'z' não podem ser ambos nulos.")
    if y_val <= 0.0:
        raise ValueError(f"Profundidade 'y_m' deve ser > 0: {y_val}")
    if not (0.0 < s_val <= 0.10):
        raise ValueError(f"Declividade 'slope' fora do domínio usual de Manning (0, 0.10]: {s_val}")
    if n_val <= 0.0:
        raise ValueError(f"Rugosidade de Manning 'n' deve ser > 0: {n_val}")

    if not isinstance(near_critical_band, (tuple, list)) or len(near_critical_band) != 2:
        raise ValueError("near_critical_band deve ser tupla/lista de 2 valores numéricos (low, high).")
    low_fr = _require_finite_number(near_critical_band[0], "near_critical_band[0]")
    high_fr = _require_finite_number(near_critical_band[1], "near_critical_band[1]")
    if low_fr <= 0.0 or low_fr >= high_fr:
        raise ValueError(f"near_critical_band inválida (exige 0 < low < high): ({low_fr}, {high_fr})")

    area_raw = _require_finite_output((b_val + z_val * y_val) * y_val, "area_m2_raw")
    perimeter_raw = _require_finite_output(b_val + 2.0 * y_val * math.sqrt(1.0 + z_val * z_val), "perimeter_m")
    rh_raw = _require_finite_output(area_raw / perimeter_raw, "hydraulic_radius_m")
    top_width_raw = _require_finite_output(b_val + 2.0 * z_val * y_val, "top_width_m")
    hydraulic_depth_raw = _require_finite_output(area_raw / top_width_raw, "hydraulic_depth_m")
    velocity_raw = _require_finite_output((1.0 / n_val) * (rh_raw ** (2.0 / 3.0)) * math.sqrt(s_val), "velocity_m_s_raw")
    q_cap_raw = _require_finite_output(area_raw * velocity_raw, "Q_cap_m3_s_raw")
    froude_raw = _require_finite_output(velocity_raw / math.sqrt(G * hydraulic_depth_raw), "froude_raw")

    if math.isclose(froude_raw, 1.0, rel_tol=1e-3, abs_tol=1e-3):
        physical_regime = "critico"
    elif froude_raw < 1.0:
        physical_regime = "subcritico"
    else:
        physical_regime = "supercritico"

    near_critical_alert = low_fr <= froude_raw <= high_fr

    velocity_ok: bool | None = None
    if v_min is not None or v_max is not None:
        if not isinstance(criteria_source, str) or not criteria_source.strip():
            raise ValueError("criteria_source não vazio é obrigatório quando v_min ou v_max for informado (REG-01).")
        v_min_val = _require_finite_number(v_min, "v_min") if v_min is not None else 0.0
        v_max_val = _require_finite_number(v_max, "v_max") if v_max is not None else float("inf")
        if v_min_val < 0.0 or v_max_val <= 0.0 or v_min_val > v_max_val:
            raise ValueError("Critérios de velocidade inválidos (v_min/v_max).")
        velocity_ok = v_min_val <= velocity_raw <= v_max_val

    return {
        "method": "Manning Trapezoidal + Froude",
        "area_m2_raw": area_raw,
        "area_m2": round(area_raw, 4),
        "perimeter_m": round(perimeter_raw, 4),
        "hydraulic_radius_m": round(rh_raw, 4),
        "top_width_m": round(top_width_raw, 4),
        "hydraulic_depth_m": round(hydraulic_depth_raw, 4),
        "velocity_m_s_raw": velocity_raw,
        "velocity_m_s": round(velocity_raw, 4),
        "Q_cap_m3_s_raw": q_cap_raw,
        "Q_cap_m3_s": round(q_cap_raw, 4),
        "froude_raw": froude_raw,
        "froude": round(froude_raw, 3),
        "physical_regime": physical_regime,
        "near_critical_alert": near_critical_alert,
        "near_critical_band": [low_fr, high_fr],
        "velocity_ok": velocity_ok,
        "criteria_source": criteria_source,
        "stability_note": "Estabilidade hidráulica completa requer análise de remanso, jusante e dissipação.",
    }


def solve_normal_depth_trapezoidal_detailed(
    q_m3_s: float,
    b_m: float,
    z: float,
    slope: float,
    n: float,
    tol: float = 1e-6,
    max_iter: int = 200,
) -> dict[str, Any]:
    """
    Resolve a profundidade normal y_n [m] por bisseção para canal trapezoidal,
    retornando diagnóstico de convergência, iterações e erro residual relativo (REG-03/REG-04).
    """
    q_target = _require_finite_number(q_m3_s, "q_m3_s")
    tol_val = _require_finite_number(tol, "tol")
    if q_target <= 0.0:
        raise ValueError(f"Vazão 'q_m3_s' deve ser > 0: {q_target}")
    if tol_val <= 0.0:
        raise ValueError(f"Tolerância 'tol' deve ser > 0 (REG-03): {tol_val}")
    if not isinstance(max_iter, int) or isinstance(max_iter, bool) or max_iter <= 0:
        raise ValueError("max_iter deve ser inteiro positivo.")

    # Validate geometry/slope/n
    manning_trapezoidal(b_m=b_m, z=z, y_m=0.1, slope=slope, n=n)

    lo, hi = 1e-6, 100.0
    while manning_trapezoidal(b_m=b_m, z=z, y_m=lo, slope=slope, n=n)["Q_cap_m3_s_raw"] > q_target:
        lo *= 0.1
        if lo < 1e-18:
            raise ValueError("Vazão abaixo do limite inferior numérico de convergência.")

    while manning_trapezoidal(b_m=b_m, z=z, y_m=hi, slope=slope, n=n)["Q_cap_m3_s_raw"] < q_target:
        hi *= 2.0
        if hi > 1e5:
            raise ValueError("Não foi possível enquadrar a profundidade normal no limite superior.")

    residual_rel = float("inf")
    mid = 0.5 * (lo + hi)
    for it in range(1, max_iter + 1):
        mid = 0.5 * (lo + hi)
        q_mid = manning_trapezoidal(b_m=b_m, z=z, y_m=mid, slope=slope, n=n)["Q_cap_m3_s_raw"]
        residual_rel = abs(q_mid - q_target) / q_target
        if residual_rel <= tol_val:
            return {
                "y_n_m": mid,
                "converged": True,
                "iterations": it,
                "residual_rel": residual_rel,
            }
        if q_mid < q_target:
            lo = mid
        else:
            hi = mid

    raise ValueError(
        f"Profundidade normal não convergiu em {max_iter} iterações (residual_rel={residual_rel:.3e} > tol={tol_val})."
    )


def solve_normal_depth_trapezoidal(
    q_m3_s: float, b_m: float, z: float, slope: float, n: float, tol: float = 1e-6
) -> float:
    """Resolve a profundidade normal y_n [m] (interface compatível; levanta ValueError se não convergir)."""
    return solve_normal_depth_trapezoidal_detailed(
        q_m3_s=q_m3_s, b_m=b_m, z=z, slope=slope, n=n, tol=tol
    )["y_n_m"]


def earthwork_cubage(length_m: float, a1_m2: float, am_m2: float, a2_m2: float) -> dict[str, Any]:
    """
    Cubagem de terraplenagem: Seções Médias vs. Método Prismoidal.

    Hipóteses e limites:
    - length_m > 0 [m]; a1_m2, am_m2, a2_m2 >= 0 [m^2].
    """
    l_val = _require_finite_number(length_m, "length_m")
    a1_val = _require_finite_number(a1_m2, "a1_m2")
    am_val = _require_finite_number(am_m2, "am_m2")
    a2_val = _require_finite_number(a2_m2, "a2_m2")

    if l_val <= 0.0:
        raise ValueError(f"Comprimento 'length_m' deve ser > 0: {l_val}")
    if a1_val < 0.0 or am_val < 0.0 or a2_val < 0.0:
        raise ValueError("Áreas transversais (a1_m2, am_m2, a2_m2) não podem ser negativas.")

    v_avg_raw = l_val * (a1_val + a2_val) / 2.0
    v_prism_raw = (l_val / 6.0) * (a1_val + 4.0 * am_val + a2_val)
    diff_raw = v_avg_raw - v_prism_raw
    diff_pct_raw = (diff_raw / v_prism_raw) * 100.0 if v_prism_raw > 0.0 else None

    return {
        "V_average_end_area_m3_raw": v_avg_raw,
        "V_average_end_area_m3": round(v_avg_raw, 2),
        "V_prismoidal_m3_raw": v_prism_raw,
        "V_prismoidal_m3": round(v_prism_raw, 2),
        "diff_m3": round(diff_raw, 2),
        "diff_pct": round(diff_pct_raw, 2) if diff_pct_raw is not None else None,
    }


def dry_mass_balance(
    v_cut_m3: float, rho_d_cut: float, rho_d_fill: float, loss_fraction: float = 0.0
) -> dict[str, Any]:
    """
    Balanço de massa seca (ABNT NBR 7182:2016).

    Hipóteses e limites:
    - v_cut_m3 >= 0 [m^3]; rho_d_cut > 0 e rho_d_fill > 0 [t/m^3 ou g/cm^3, mesma unidade].
    - 0 <= loss_fraction < 1.0 (perdas fisicamente admissíveis).
    """
    vc_val = _require_finite_number(v_cut_m3, "v_cut_m3")
    rc_val = _require_finite_number(rho_d_cut, "rho_d_cut")
    rf_val = _require_finite_number(rho_d_fill, "rho_d_fill")
    loss_val = _require_finite_number(loss_fraction, "loss_fraction")

    if vc_val < 0.0:
        raise ValueError(f"Volume de corte 'v_cut_m3' não pode ser negativo: {vc_val}")
    if rc_val <= 0.0 or rf_val <= 0.0:
        raise ValueError("Massas específicas secas (rho_d_cut, rho_d_fill) devem ser > 0.")
    if not (0.0 <= loss_val < 1.0):
        raise ValueError(f"Fração de perdas 'loss_fraction' fora do domínio físico [0, 1): {loss_val}")

    v_fill_raw = vc_val * (rc_val / rf_val) * (1.0 - loss_val)
    fh_raw = (vc_val / v_fill_raw) if v_fill_raw > 0.0 else None

    return {
        "V_fill_compacted_m3_raw": v_fill_raw,
        "V_fill_compacted_m3": round(v_fill_raw, 2),
        "homogenization_factor_fh": round(fh_raw, 4) if fh_raw is not None else None,
    }


def weighted_dmt(volumes: list[float], distances_km: list[float]) -> dict[str, Any]:
    """
    Distância Média de Transporte (DMT) ponderada por volume.

    Hipóteses e limites:
    - Listas não vazias de mesmo comprimento, todos os volumes >= 0, distâncias >= 0,
      e soma dos volumes > 0 (denominador não nulo).
    """
    if not isinstance(volumes, list) or not isinstance(distances_km, list):
        raise TypeError("volumes e distances_km devem ser listas.")
    if len(volumes) != len(distances_km) or not volumes:
        raise ValueError("volumes e distances_km devem ser listas não vazias de mesmo comprimento.")

    v_clean = [_require_finite_number(v, f"volumes[{i}]") for i, v in enumerate(volumes)]
    d_clean = [_require_finite_number(d, f"distances_km[{i}]") for i, d in enumerate(distances_km)]

    if any(v < 0.0 for v in v_clean):
        raise ValueError("Volumes não podem ser negativos.")
    if any(d < 0.0 for d in d_clean):
        raise ValueError("Distâncias não podem ser negativas.")

    total_v = sum(v_clean)
    if total_v <= 0.0:
        raise ValueError("Soma dos volumes (denominador da DMT) deve ser > 0.")

    dmt_raw = sum(v * d for v, d in zip(v_clean, d_clean)) / total_v
    return {
        "total_volume_m3_raw": total_v,
        "total_volume_m3": round(total_v, 2),
        "DMT_km_raw": dmt_raw,
        "DMT_km": round(dmt_raw, 4),
    }


def delta_cost(
    base_direct: float, new_direct: float, new_aux: float = 0.0, avoided_aux: float = 0.0
) -> dict[str, Any]:
    """
    Diferença de custo comparável ΔC = (new_direct + new_aux) - (base_direct + avoided_aux).
    Retorna `delta_pct = None` e `delta_pct_status = 'INDEFINIDO_BASE_NULA'` quando a base for zero.
    """
    bd = _require_finite_number(base_direct, "base_direct")
    nd = _require_finite_number(new_direct, "new_direct")
    na = _require_finite_number(new_aux, "new_aux")
    aa = _require_finite_number(avoided_aux, "avoided_aux")

    total_base = _require_finite_output(bd + aa, "total_base")
    total_new = _require_finite_output(nd + na, "total_new")
    dc_raw = _require_finite_output(total_new - total_base, "delta_C_raw")

    if total_base == 0.0:
        pct = None
        pct_status = "INDEFINIDO_BASE_NULA"
    elif total_base < 0.0:
        # Custos negativos representam créditos/receitas líquidas; variação percentual sobre base
        # negativa inverte o sinal e induz erro contábil/contratual (REG-06).
        pct = None
        pct_status = "INDEFINIDO_BASE_NEGATIVA_CREDITO"
    else:
        pct = round(_require_finite_output((dc_raw / total_base) * 100.0, "delta_pct"), 2)
        pct_status = "DEFINIDO"

    return {
        "total_base": round(total_base, 2),
        "total_new": round(total_new, 2),
        "delta_C_raw": dc_raw,
        "delta_C": round(dc_raw, 2),
        "delta_pct": pct,
        "delta_pct_status": pct_status,
    }


def run_examples_self_check() -> dict[str, Any]:
    """Recompute all 3 repository worked examples deterministically."""
    ex1_q = rational_method(c=0.65, intensity_mm_h=120.0, area_ha=12.0)
    ex1_ch = manning_trapezoidal(
        b_m=1.00, z=1.0, y_m=0.65, slope=0.005, n=0.015,
        v_min=0.75, v_max=4.50, criteria_source="DNIT IPR-724 (concreto — referência sintética)"
    )
    ex1_yn_orig = solve_normal_depth_trapezoidal(q_m3_s=2.60, b_m=1.00, z=1.0, slope=0.005, n=0.015)
    ex1_alt_b120 = manning_trapezoidal(
        b_m=1.20, z=1.0, y_m=0.72, slope=0.0025, n=0.015,
        v_min=0.75, v_max=4.50, criteria_source="DNIT IPR-724 (concreto — referência sintética)"
    )
    ex1_robust = manning_trapezoidal(
        b_m=1.40, z=1.0, y_m=0.75, slope=0.0025, n=0.015,
        v_min=0.75, v_max=4.50, criteria_source="DNIT IPR-724 (concreto — referência sintética)"
    )
    ex2_cub = earthwork_cubage(length_m=20.0, a1_m2=42.0, am_m2=48.0, a2_m2=58.0)
    ex2_mass = dry_mass_balance(v_cut_m3=973.33, rho_d_cut=1.62, rho_d_fill=1.80, loss_fraction=0.03)
    ex2_dmt = weighted_dmt(volumes=[600.0, 373.33], distances_km=[1.20, 2.80])
    ex3_dc = delta_cost(base_direct=480000.0, new_direct=365000.0, new_aux=45000.0)
    return {
        "example_01_rational": ex1_q,
        "example_01_channel_initial": ex1_ch,
        "example_01_normal_depth_initial_m": round(ex1_yn_orig, 4),
        "example_01_alt_b120_low_margin": ex1_alt_b120,
        "example_01_alt_robust_b140": ex1_robust,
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
        print(json.dumps(run_examples_self_check(), indent=2, ensure_ascii=False, allow_nan=False))
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
