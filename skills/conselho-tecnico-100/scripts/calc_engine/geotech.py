"""
Módulo Geotecnia, Fundações e Contenções (ABNT NBR 6122:2022 e ABNT NBR 11682:2009).
Rotinas preliminares determinísticas para verificação independente (#98).
"""

from __future__ import annotations

import math
from typing import Any


def _fin(val: Any, name: str) -> float:
    if isinstance(val, bool) or not isinstance(val, (int, float)):
        raise TypeError(f"'{name}' deve ser numérico, recebido: {type(val).__name__}")
    out = float(val)
    if not math.isfinite(out):
        raise ValueError(f"'{name}' deve ser finito: {val}")
    return out


def rankine_earth_pressure(phi_deg: float) -> dict[str, Any]:
    """Coeficientes de empuxo ativo (Ka) e passivo (Kp) de Rankine (terreno horizontal)."""
    phi = _fin(phi_deg, "phi_deg")
    if not (0.0 < phi < 60.0):
        raise ValueError(f"Ângulo de atrito 'phi_deg' fora do domínio físico (0, 60): {phi}")
    rad = math.radians(phi)
    ka = math.tan(math.radians(45.0) - rad / 2.0) ** 2
    kp = math.tan(math.radians(45.0) + rad / 2.0) ** 2
    return {"method": "Rankine (terreno horizontal)", "Ka": round(ka, 4), "Kp": round(kp, 4)}


def retaining_wall_stability(
    w_kn_m: float,
    x_w_m: float,
    pa_h_kn_m: float,
    y_pa_m: float,
    base_b_m: float,
    mu: float,
    q_adm_kpa: float,
    fs_slide_min: float = 1.5,
    fs_overturn_min: float = 2.0,
) -> dict[str, Any]:
    """
    Verificação de estabilidade externa de muro de arrimo por gravidade/flexão:
    deslizamento, tombamento, excentricidade no terço médio (e <= B/6) e tensão na base.
    """
    w = _fin(w_kn_m, "w_kn_m")
    xw = _fin(x_w_m, "x_w_m")
    pah = _fin(pa_h_kn_m, "pa_h_kn_m")
    ypa = _fin(y_pa_m, "y_pa_m")
    b = _fin(base_b_m, "base_b_m")
    m = _fin(mu, "mu")
    qadm = _fin(q_adm_kpa, "q_adm_kpa")

    if w <= 0.0 or xw <= 0.0 or pah <= 0.0 or ypa <= 0.0 or b <= 0.0 or m <= 0.0 or qadm <= 0.0:
        raise ValueError("Todos os parâmetros físicos do muro devem ser > 0.")

    fs_slide = (w * m) / pah
    m_res = w * xw
    m_act = pah * ypa
    fs_overturn = m_res / m_act
    x_r = (m_res - m_act) / w
    ecc = abs(b / 2.0 - x_r)
    middle_third_ok = ecc <= (b / 6.0)
    sigma_max = (w / b) * (1.0 + 6.0 * ecc / b)
    sigma_min = (w / b) * (1.0 - 6.0 * ecc / b)

    return {
        "method": "Estabilidade Externa de Muro de Arrimo (ABNT NBR 11682 / NBR 6122)",
        "FS_sliding": round(fs_slide, 3),
        "sliding_ok": fs_slide >= fs_slide_min,
        "FS_overturning": round(fs_overturn, 3),
        "overturning_ok": fs_overturn >= fs_overturn_min,
        "eccentricity_m": round(ecc, 4),
        "middle_third_ok": middle_third_ok,
        "sigma_max_kPa": round(sigma_max, 2),
        "sigma_min_kPa": round(sigma_min, 2),
        "bearing_ok": sigma_max <= qadm and sigma_min >= 0.0,
    }


def shallow_foundation_terzaghi(
    c_kpa: float,
    gamma_kn_m3: float,
    d_f_m: float,
    b_m: float,
    nc: float,
    nq: float,
    n_gamma: float,
    fs: float = 3.0,
    shape: str = "strip",
) -> dict[str, Any]:
    """Capacidade de carga de fundação rasa pelo método de Terzaghi (strip ou square)."""
    c = _fin(c_kpa, "c_kpa")
    gam = _fin(gamma_kn_m3, "gamma_kn_m3")
    df = _fin(d_f_m, "d_f_m")
    b = _fin(b_m, "b_m")
    nc_v = _fin(nc, "nc")
    nq_v = _fin(nq, "nq")
    ng_v = _fin(n_gamma, "n_gamma")
    fs_v = _fin(fs, "fs")

    if c < 0.0 or gam <= 0.0 or df < 0.0 or b <= 0.0 or nc_v < 0.0 or nq_v < 0.0 or ng_v < 0.0 or fs_v <= 1.0:
        raise ValueError("Parâmetros geotécnicos ou FS inválidos.")
    if shape == "strip":
        sc, sg = 1.0, 0.5
    elif shape == "square":
        sc, sg = 1.3, 0.4
    else:
        raise ValueError("shape deve ser 'strip' ou 'square'.")

    q_ult = sc * c * nc_v + gam * df * nq_v + sg * gam * b * ng_v
    q_adm = q_ult / fs_v
    return {
        "method": f"Terzaghi ({shape}) — referência preliminar (ABNT NBR 6122:2022)",
        "q_ult_kPa": round(q_ult, 2),
        "q_adm_kPa": round(q_adm, 2),
        "FS": fs_v,
    }


def infinite_slope_fs(
    c_eff_kpa: float, phi_eff_deg: float, gamma_kn_m3: float, z_m: float, beta_deg: float, ru: float = 0.0
) -> dict[str, Any]:
    """Fator de segurança de talude infinito em tensões efetivas (ABNT NBR 11682:2009)."""
    c = _fin(c_eff_kpa, "c_eff_kpa")
    phi = _fin(phi_eff_deg, "phi_eff_deg")
    gam = _fin(gamma_kn_m3, "gamma_kn_m3")
    z = _fin(z_m, "z_m")
    beta = _fin(beta_deg, "beta_deg")
    ru_v = _fin(ru, "ru")

    if c < 0.0 or not (0.0 < phi < 60.0) or gam <= 0.0 or z <= 0.0 or not (0.0 < beta < 85.0) or not (0.0 <= ru_v < 1.0):
        raise ValueError("Parâmetros de talude infinito fora do domínio físico.")

    b_rad = math.radians(beta)
    p_rad = math.radians(phi)
    term_c = c / (gam * z * math.sin(b_rad) * math.cos(b_rad))
    term_phi = (1.0 - ru_v / (math.cos(b_rad) ** 2)) * (math.tan(p_rad) / math.tan(b_rad))
    fs = term_c + term_phi
    return {"method": "Talude Infinito (tensões efetivas — ABNT NBR 11682:2009)", "FS": round(fs, 3)}
