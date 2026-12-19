"""
Módulo Elétrica, Energia e HVAC/Mecânica (ABNT NBR 5410, 14039, 16401, NR-10).
10 rotinas determinísticas preliminares (#98).
"""

from __future__ import annotations

import math
from typing import Any


def _fin(val: Any, name: str) -> float:
    if isinstance(val, bool) or not isinstance(val, (int, float)):
        raise TypeError(f"'{name}' deve ser numérico.")
    out = float(val)
    if not math.isfinite(out):
        raise ValueError(f"'{name}' deve ser finito.")
    return out


def three_phase_current(p_kw: float, v_line_v: float, pf: float = 0.92) -> dict[str, Any]:
    """Corrente de linha trifásica: I = (P * 1000) / (sqrt(3) * V * FP) [A]."""
    pv, vv, pfv = _fin(p_kw, "p_kw"), _fin(v_line_v, "v_line_v"), _fin(pf, "pf")
    if pv < 0 or vv <= 0 or not (0.0 < pfv <= 1.0):
        raise ValueError("Parâmetros inválidos em three_phase_current.")
    i_a = (pv * 1000.0) / (math.sqrt(3.0) * vv * pfv)
    return {"method": "Corrente Trifásica (ABNT NBR 5410)", "I_A": round(i_a, 3)}


def voltage_drop_three_phase_pct(i_a: float, length_m: float, r_ohm_km: float, x_ohm_km: float, v_line_v: float, pf: float = 0.92) -> dict[str, Any]:
    """Queda de tensão percentual trifásica: ΔV% = 100 * sqrt(3) * I * (L/1000) * (R*cosφ + X*sinφ) / V."""
    iv, lv, rv, xv, vv, pfv = _fin(i_a, "i_a"), _fin(length_m, "length_m"), _fin(r_ohm_km, "r"), _fin(x_ohm_km, "x"), _fin(v_line_v, "v"), _fin(pf, "pf")
    if iv < 0 or lv < 0 or rv < 0 or xv < 0 or vv <= 0 or not (0.0 < pfv <= 1.0):
        raise ValueError("Parâmetros inválidos em voltage_drop_three_phase_pct.")
    sin_phi = math.sqrt(max(0.0, 1.0 - pfv * pfv))
    dv = math.sqrt(3.0) * iv * (lv / 1000.0) * (rv * pfv + xv * sin_phi)
    return {"method": "Queda de Tensão Trifásica (ABNT NBR 5410)", "delta_V_V": round(dv, 3), "delta_V_pct": round((dv / vv) * 100.0, 3)}


def power_factor_capacitor_kvar(p_kw: float, pf_initial: float, pf_target: float = 0.92) -> dict[str, Any]:
    """Banco de capacitores para correção de fator de potência [kVAr]."""
    pv, p1, p2 = _fin(p_kw, "p_kw"), _fin(pf_initial, "pf_initial"), _fin(pf_target, "pf_target")
    if pv <= 0 or not (0.0 < p1 < 1.0) or not (0.0 < p2 <= 1.0) or p2 < p1:
        raise ValueError("Parâmetros inválidos em power_factor_capacitor_kvar.")
    q_c = pv * (math.tan(math.acos(p1)) - math.tan(math.acos(p2)))
    return {"method": "Correção de Fator de Potência", "Q_c_kVAr": round(q_c, 2)}


def transformer_loading_pct(s_load_kva: float, s_nom_kva: float) -> dict[str, Any]:
    """Carregamento percentual de transformador."""
    sl, sn = _fin(s_load_kva, "s_load_kva"), _fin(s_nom_kva, "s_nom_kva")
    if sl < 0 or sn <= 0:
        raise ValueError("Parâmetros inválidos em transformer_loading_pct.")
    return {"method": "Carregamento de Transformador", "loading_pct": round((sl / sn) * 100.0, 2)}


def short_circuit_symmetrical_ka(s_nom_kva: float, v_line_v: float, z_pct: float) -> dict[str, Any]:
    """Corrente de curto-circuito simétrica trifásica aproximada no secundário [kA]."""
    sn, vv, zp = _fin(s_nom_kva, "s_nom_kva"), _fin(v_line_v, "v_line_v"), _fin(z_pct, "z_pct")
    if sn <= 0 or vv <= 0 or zp <= 0:
        raise ValueError("Parâmetros inválidos em short_circuit_symmetrical_ka.")
    i_n = (sn * 1000.0) / (math.sqrt(3.0) * vv)
    icc_ka = (i_n / (zp / 100.0)) / 1000.0
    return {"method": "Curto-Circuito Simétrico Aproximado", "I_cc_kA": round(icc_ka, 3)}


def thermal_load_sensible_kw(mass_flow_kg_s: float, cp_kj_kg_k: float, delta_t_k: float) -> dict[str, Any]:
    """Carga térmica sensível: Q = m_dot * cp * ΔT [kW]."""
    mf, cp, dt = _fin(mass_flow_kg_s, "mass_flow_kg_s"), _fin(cp_kj_kg_k, "cp_kj_kg_k"), _fin(delta_t_k, "delta_t_k")
    if mf < 0 or cp <= 0 or dt < 0:
        raise ValueError("Parâmetros inválidos em thermal_load_sensible_kw.")
    return {"method": "Carga Térmica Sensível (ABNT NBR 16401)", "Q_kW": round(mf * cp * dt, 3)}


def air_change_rate_flow_m3_h(room_volume_m3: float, ach: float) -> dict[str, Any]:
    """Vazão de renovação de ar [m³/h]."""
    vol, a = _fin(room_volume_m3, "room_volume_m3"), _fin(ach, "ach")
    if vol <= 0 or a <= 0:
        raise ValueError("Parâmetros inválidos em air_change_rate_flow_m3_h.")
    return {"method": "Renovação de Ar (ABNT NBR 16401)", "Q_m3_h": round(vol * a, 2)}


def duct_velocity_m_s(q_m3_h: float, area_m2: float) -> dict[str, Any]:
    """Velocidade do ar em duto [m/s]."""
    qv, av = _fin(q_m3_h, "q_m3_h"), _fin(area_m2, "area_m2")
    if qv < 0 or av <= 0:
        raise ValueError("Parâmetros inválidos em duct_velocity_m_s.")
    return {"method": "Velocidade em Duto HVAC", "velocity_m_s": round((qv / 3600.0) / av, 3)}


def chiller_cop_eer(q_cooling_kw: float, p_electric_kw: float) -> dict[str, Any]:
    """Eficiência energética COP e EER de chiller/condicionador."""
    qc, pe = _fin(q_cooling_kw, "q_cooling_kw"), _fin(p_electric_kw, "p_electric_kw")
    if qc <= 0 or pe <= 0:
        raise ValueError("Parâmetros inválidos em chiller_cop_eer.")
    cop = qc / pe
    return {"method": "Eficiência Chiller (COP/EER)", "COP": round(cop, 3), "EER_BTU_Wh": round(cop * 3.41214, 3)}


def illumination_lumen_method(illuminance_lux: float, area_m2: float, lumens_per_fixture: float, uf: float = 0.65, mf: float = 0.80) -> dict[str, Any]:
    """Número preliminar de luminárias pelo método dos lúmens."""
    ev, av, lm, ufv, mfv = _fin(illuminance_lux, "lux"), _fin(area_m2, "area"), _fin(lumens_per_fixture, "lm"), _fin(uf, "uf"), _fin(mf, "mf")
    if ev <= 0 or av <= 0 or lm <= 0 or not (0.0 < ufv <= 1.0) or not (0.0 < mfv <= 1.0):
        raise ValueError("Parâmetros inválidos em illumination_lumen_method.")
    n_exact = (ev * av) / (lm * ufv * mfv)
    return {"method": "Método dos Lúmens", "fixtures_exact": round(n_exact, 2), "fixtures_ceil": math.ceil(n_exact)}
