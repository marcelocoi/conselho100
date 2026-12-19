"""
Módulo Hidráulica, Saneamento e Drenagem (ABNT NBR 5626, 8160, 9649, 10844, 15527, DNIT IPR-724).
10 rotinas determinísticas preliminares (#98).
"""

from __future__ import annotations

import math
from typing import Any

G = 9.80665


def _fin(val: Any, name: str) -> float:
    if isinstance(val, bool) or not isinstance(val, (int, float)):
        raise TypeError(f"'{name}' deve ser numérico.")
    out = float(val)
    if not math.isfinite(out):
        raise ValueError(f"'{name}' deve ser finito.")
    return out


def darcy_weisbach_headloss(f: float, length_m: float, diam_m: float, velocity_m_s: float) -> dict[str, Any]:
    """Perda de carga distribuída Darcy-Weisbach: hf = f * (L/D) * (v^2 / 2g)."""
    fv, lv, dv, vv = _fin(f, "f"), _fin(length_m, "length_m"), _fin(diam_m, "diam_m"), _fin(velocity_m_s, "velocity_m_s")
    if fv <= 0 or lv < 0 or dv <= 0 or vv < 0:
        raise ValueError("Parâmetros inválidos em darcy_weisbach_headloss.")
    hf = fv * (lv / dv) * (vv * vv / (2.0 * G))
    return {"method": "Darcy-Weisbach", "hf_m": round(hf, 4)}


def hazen_williams_headloss(q_m3_s: float, length_m: float, diam_m: float, c_hw: float) -> dict[str, Any]:
    """Perda de carga Hazen-Williams (SI): hf = 10.67 * L * Q^1.852 / (C^1.852 * D^4.8704)."""
    qv, lv, dv, cv = _fin(q_m3_s, "q_m3_s"), _fin(length_m, "length_m"), _fin(diam_m, "diam_m"), _fin(c_hw, "c_hw")
    if qv < 0 or lv < 0 or dv <= 0 or cv <= 0:
        raise ValueError("Parâmetros inválidos em hazen_williams_headloss.")
    hf = 10.67 * lv * (qv ** 1.852) / ((cv ** 1.852) * (dv ** 4.8704))
    return {"method": "Hazen-Williams (SI)", "hf_m": round(hf, 4)}


def pump_power_kw(q_m3_s: float, h_man_m: float, eta: float, rho_kg_m3: float = 1000.0) -> dict[str, Any]:
    """Potência de conjunto motor-bomba: P = rho * g * Q * H / (1000 * eta) [kW]."""
    qv, hv, ev, rv = _fin(q_m3_s, "q_m3_s"), _fin(h_man_m, "h_man_m"), _fin(eta, "eta"), _fin(rho_kg_m3, "rho_kg_m3")
    if qv <= 0 or hv <= 0 or not (0.0 < ev <= 1.0) or rv <= 0:
        raise ValueError("Parâmetros inválidos em pump_power_kw.")
    p_kw = (rv * G * qv * hv) / (1000.0 * ev)
    return {"method": "Potência Hidráulica de Bombeamento", "power_kW": round(p_kw, 3)}


def water_reservoir_volume(pop: float, per_capita_l_day: float, days_reserve: float = 1.0) -> dict[str, Any]:
    """Volume preliminar de reservação de água potável [m³] (ABNT NBR 5626)."""
    pv, ldv, dv = _fin(pop, "pop"), _fin(per_capita_l_day, "per_capita_l_day"), _fin(days_reserve, "days_reserve")
    if pv <= 0 or ldv <= 0 or dv <= 0:
        raise ValueError("Parâmetros inválidos em water_reservoir_volume.")
    vol_m3 = (pv * ldv * dv) / 1000.0
    return {"method": "Reservação Preliminar (ABNT NBR 5626)", "volume_m3": round(vol_m3, 2)}


def stormwater_detention_volume(q_in_m3_s: float, q_out_m3_s: float, duration_min: float) -> dict[str, Any]:
    """Volume preliminar de reservatório de detenção (balanço simplificado)."""
    qi, qo, dur = _fin(q_in_m3_s, "q_in_m3_s"), _fin(q_out_m3_s, "q_out_m3_s"), _fin(duration_min, "duration_min")
    if qi < 0 or qo < 0 or dur <= 0:
        raise ValueError("Parâmetros inválidos em stormwater_detention_volume.")
    vol = max(0.0, (qi - qo) * dur * 60.0)
    return {"method": "Detenção Pluvial Simplificada", "volume_m3": round(vol, 2)}


def pipe_velocity_continuity(q_m3_s: float, diam_m: float) -> dict[str, Any]:
    """Velocidade média em conduto circular pleno: v = 4Q / (pi * D^2)."""
    qv, dv = _fin(q_m3_s, "q_m3_s"), _fin(diam_m, "diam_m")
    if qv < 0 or dv <= 0:
        raise ValueError("Parâmetros inválidos em pipe_velocity_continuity.")
    area = math.pi * dv * dv / 4.0
    return {"method": "Continuidade Conduto Pleno", "area_m2": round(area, 5), "velocity_m_s": round(qv / area, 4)}


def froude_rectangular(velocity_m_s: float, depth_m: float) -> dict[str, Any]:
    """Número de Froude em canal retangular: Fr = v / sqrt(g * y)."""
    vv, yv = _fin(velocity_m_s, "velocity_m_s"), _fin(depth_m, "depth_m")
    if vv < 0 or yv <= 0:
        raise ValueError("Parâmetros inválidos em froude_rectangular.")
    fr = vv / math.sqrt(G * yv)
    return {"method": "Froude Retangular", "froude": round(fr, 4)}


def specific_energy_open_channel(depth_m: float, velocity_m_s: float) -> dict[str, Any]:
    """Energia específica em canal aberto: E = y + v^2 / (2g)."""
    yv, vv = _fin(depth_m, "depth_m"), _fin(velocity_m_s, "velocity_m_s")
    if yv <= 0 or vv < 0:
        raise ValueError("Parâmetros inválidos em specific_energy_open_channel.")
    e = yv + (vv * vv) / (2.0 * G)
    return {"method": "Energia Específica", "E_m": round(e, 4)}


def sewage_flow_nbr9649(pop: float, q_per_capita_l_day: float, c_return: float = 0.8, k1: float = 1.2, k2: float = 1.5) -> dict[str, Any]:
    """Vazão máxima de esgoto doméstico [L/s] (ABNT NBR 9649)."""
    pv, qpc, cr, k1v, k2v = _fin(pop, "pop"), _fin(q_per_capita_l_day, "q_per_capita_l_day"), _fin(c_return, "c_return"), _fin(k1, "k1"), _fin(k2, "k2")
    if pv <= 0 or qpc <= 0 or not (0.0 < cr <= 1.0) or k1v <= 0 or k2v <= 0:
        raise ValueError("Parâmetros inválidos em sewage_flow_nbr9649.")
    q_ls = (pv * qpc * cr * k1v * k2v) / 86400.0
    return {"method": "Vazão de Esgoto (ABNT NBR 9649)", "Q_L_s": round(q_ls, 4)}


def rainwater_harvest_nbr15527(precip_mm: float, roof_area_m2: float, c_runoff: float = 0.8, eta_filter: float = 0.9) -> dict[str, Any]:
    """Volume aproveitável de água de chuva [m³] (ABNT NBR 15527:2019)."""
    pm, ar, cr, ef = _fin(precip_mm, "precip_mm"), _fin(roof_area_m2, "roof_area_m2"), _fin(c_runoff, "c_runoff"), _fin(eta_filter, "eta_filter")
    if pm < 0 or ar <= 0 or not (0.0 < cr <= 1.0) or not (0.0 < ef <= 1.0):
        raise ValueError("Parâmetros inválidos em rainwater_harvest_nbr15527.")
    vol_m3 = (pm * ar * cr * ef) / 1000.0
    return {"method": "Aproveitamento de Chuva (ABNT NBR 15527:2019)", "volume_m3": round(vol_m3, 3)}
