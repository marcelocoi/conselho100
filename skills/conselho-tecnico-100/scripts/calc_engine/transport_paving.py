"""
Módulo Transportes, Pavimentação e Obras de Arte Especiais (DNIT IPR-719, ABNT NBR 7188).
8 rotinas determinísticas preliminares (#98).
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


def traffic_esal_n_number(vdm_comercial: float, years: float, fv: float, fr: float = 1.0, lane_factor: float = 0.5) -> dict[str, Any]:
    """Número N equivalente de eixos padrão (DNIT IPR-719, tráfego constante)."""
    vdm, y, fvv, frv, lf = _fin(vdm_comercial, "vdm"), _fin(years, "years"), _fin(fv, "fv"), _fin(fr, "fr"), _fin(lane_factor, "lane_factor")
    if vdm <= 0 or y <= 0 or fvv <= 0 or frv <= 0 or not (0.0 < lf <= 1.0):
        raise ValueError("Parâmetros inválidos em traffic_esal_n_number.")
    n_val = 365.0 * y * vdm * lf * fvv * frv
    return {"method": "Número N (DNIT IPR-719)", "N_esal": round(n_val, 0)}


def cbr_pavement_thickness_dnit(n_esal: float, cbr_pct: float) -> dict[str, Any]:
    """Espessura total equivalente H_m [cm] pelo método empírico DNIT IPR-719: H = 77.67 * N^0.0482 * CBR^-0.598."""
    nv, cv = _fin(n_esal, "n_esal"), _fin(cbr_pct, "cbr_pct")
    if nv <= 0 or cv <= 0:
        raise ValueError("n_esal e cbr_pct devem ser > 0.")
    h_cm = 77.67 * (nv ** 0.0482) * (cv ** -0.598)
    return {"method": "Espessura Total Equivalente (DNIT IPR-719)", "H_total_cm": round(h_cm, 2)}


def asphalt_mass_tonnage(area_m2: float, thickness_m: float, density_t_m3: float = 2.40) -> dict[str, Any]:
    """Massa de mistura asfáltica compactada [t]."""
    a, e, d = _fin(area_m2, "area_m2"), _fin(thickness_m, "thickness_m"), _fin(density_t_m3, "density_t_m3")
    if a <= 0 or e <= 0 or d <= 0:
        raise ValueError("Parâmetros inválidos em asphalt_mass_tonnage.")
    return {"method": "Massa Asfáltica Compactada", "mass_t": round(a * e * d, 3)}


def vertical_curve_k_value(length_m: float, delta_grade_pct: float) -> dict[str, Any]:
    """Parâmetro K de curva vertical parabólica: K = L / |i2 - i1|."""
    lv, dg = _fin(length_m, "length_m"), _fin(delta_grade_pct, "delta_grade_pct")
    if lv <= 0 or dg == 0:
        raise ValueError("length_m > 0 e delta_grade_pct != 0 obrigatórios.")
    return {"method": "Curva Vertical Parabólica", "K_m_per_pct": round(lv / abs(dg), 3)}


def horizontal_curve_min_radius(v_km_h: float, e_max: float, f_transv: float) -> dict[str, Any]:
    """Raio mínimo de curva horizontal: R_min = V^2 / (127 * (e + f))."""
    vv, ev, fv = _fin(v_km_h, "v_km_h"), _fin(e_max, "e_max"), _fin(f_transv, "f_transv")
    if vv <= 0 or ev < 0 or fv <= 0:
        raise ValueError("Parâmetros inválidos em horizontal_curve_min_radius.")
    r_min = (vv * vv) / (127.0 * (ev + fv))
    return {"method": "Raio Mínimo Horizontal (DNIT)", "R_min_m": round(r_min, 2)}


def stopping_sight_distance(v_km_h: float, t_react_s: float = 2.5, decel_m_s2: float = 3.4, grade: float = 0.0) -> dict[str, Any]:
    """Distância de visibilidade de parada (DVP) [m]."""
    vv, tr, dec, gr = _fin(v_km_h, "v_km_h"), _fin(t_react_s, "t_react_s"), _fin(decel_m_s2, "decel_m_s2"), _fin(grade, "grade")
    if vv <= 0 or tr <= 0 or dec <= 0:
        raise ValueError("Parâmetros inválidos em stopping_sight_distance.")
    v_ms = vv / 3.6
    denom = 2.0 * (dec + 9.80665 * gr)
    if denom <= 0:
        raise ValueError("Declividade incompatível com desaceleração.")
    dvp = v_ms * tr + (v_ms * v_ms) / denom
    return {"method": "Distância de Visibilidade de Parada", "DVP_m": round(dvp, 2)}


def bridge_impact_factor_nbr7188(span_m: float) -> dict[str, Any]:
    """Coeficiente de impacto vertical CIV (ABNT NBR 7188, vão L em metros)."""
    lv = _fin(span_m, "span_m")
    if lv <= 0:
        raise ValueError("span_m deve ser > 0.")
    civ = 1.35 if lv < 10.0 else max(1.0, 1.0 + 1.06 * (20.0 / (lv + 50.0)))
    return {"method": "CIV Preliminar (ABNT NBR 7188)", "CIV": round(civ, 4)}


def earthwork_swell_shrinkage(v_insitu_m3: float, swell_factor: float) -> dict[str, Any]:
    """Conversão de volume in situ para volume solto (somente com fator ensaiado)."""
    vi, sf = _fin(v_insitu_m3, "v_insitu_m3"), _fin(swell_factor, "swell_factor")
    if vi < 0 or sf <= 0:
        raise ValueError("v_insitu_m3 >= 0 e swell_factor > 0 obrigatórios.")
    return {"method": "Conversão Volumétrica de Terraplenagem", "V_loose_m3": round(vi * sf, 2)}
