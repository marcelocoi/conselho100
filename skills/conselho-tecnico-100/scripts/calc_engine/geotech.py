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

    fs_s_min = _fin(fs_slide_min, "fs_slide_min")
    fs_o_min = _fin(fs_overturn_min, "fs_overturn_min")

    if w <= 0.0 or xw <= 0.0 or pah <= 0.0 or ypa <= 0.0 or b <= 0.0 or m <= 0.0 or qadm <= 0.0:
        raise ValueError("Todos os parâmetros físicos do muro devem ser > 0.")
    if xw > b:
        raise ValueError(f"Geometria incompatível: braço do peso x_w_m ({xw}) > base_b_m ({b}).")
    if fs_s_min <= 1.0 or fs_o_min <= 1.0:
        raise ValueError("Fatores de segurança mínimos (fs_slide_min, fs_overturn_min) devem ser > 1.0.")

    fs_slide = _fin((w * m) / pah, "FS_sliding")
    m_res = _fin(w * xw, "M_res")
    m_act = _fin(pah * ypa, "M_act")
    fs_overturn = _fin(m_res / m_act, "FS_overturning")
    x_r = _fin((m_res - m_act) / w, "x_r")
    ecc = _fin(abs(b / 2.0 - x_r), "eccentricity_m")
    middle_third_ok = ecc <= (b / 6.0)
    sigma_max = _fin((w / b) * (1.0 + 6.0 * ecc / b), "sigma_max_kPa")
    sigma_min = _fin((w / b) * (1.0 - 6.0 * ecc / b), "sigma_min_kPa")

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


def elastic_settlement_shallow(q_kpa: float, b_m: float, e_s_kpa: float, nu: float, i_s: float = 1.0) -> dict[str, Any]:
    """Recalque elástico imediato em fundação rasa: s = q * B * (1 - nu^2) * I_s / E_s [mm]."""
    q, b, es, n, isv = _fin(q_kpa, "q"), _fin(b_m, "b"), _fin(e_s_kpa, "e_s"), _fin(nu, "nu"), _fin(i_s, "i_s")
    if q < 0 or b <= 0 or es <= 0 or not (0.0 <= n < 0.5) or isv <= 0:
        raise ValueError("Parâmetros inválidos em elastic_settlement_shallow.")
    s_m = q * b * (1.0 - n * n) * isv / es
    return {"method": "Recalque Elástico Imediato", "settlement_mm": round(s_m * 1000.0, 2)}


def consolidation_settlement_1d(h0_m: float, e0: float, cc: float, sigma0_kpa: float, delta_sigma_kpa: float) -> dict[str, Any]:
    """Recalque por adensamento primário 1D (argila normalmente adensada): s = (H0/(1+e0)) * Cc * log10((σ0+Δσ)/σ0) [mm]."""
    h0, e, c, s0, ds = _fin(h0_m, "h0"), _fin(e0, "e0"), _fin(cc, "cc"), _fin(sigma0_kpa, "s0"), _fin(delta_sigma_kpa, "ds")
    if h0 <= 0 or e <= 0 or c <= 0 or s0 <= 0 or ds < 0:
        raise ValueError("Parâmetros inválidos em consolidation_settlement_1d.")
    s_m = (h0 / (1.0 + e)) * c * math.log10((s0 + ds) / s0)
    return {"method": "Adensamento Primário 1D (Terzaghi)", "settlement_mm": round(s_m * 1000.0, 2)}


def pile_capacity_static_alpha(diam_m: float, length_m: float, q_p_kpa: float, f_s_kpa: float, fs: float = 2.0) -> dict[str, Any]:
    """Capacidade de carga estática preliminar de estaca (ponta + atrito lateral — ABNT NBR 6122:2022)."""
    d, l, qp, fs_l, fsv = _fin(diam_m, "d"), _fin(length_m, "l"), _fin(q_p_kpa, "qp"), _fin(f_s_kpa, "fs_l"), _fin(fs, "fs")
    if d <= 0 or l <= 0 or qp < 0 or fs_l < 0 or fsv <= 1.0:
        raise ValueError("Parâmetros inválidos em pile_capacity_static_alpha.")
    ap = math.pi * d * d / 4.0
    al = math.pi * d * l
    r_ult = qp * ap + fs_l * al
    return {"method": "Capacidade Estática Estaca (ABNT NBR 6122:2022)", "R_ult_kN": round(r_ult, 2), "R_adm_kN": round(r_ult / fsv, 2)}


def anchored_wall_tieback_force(t_h_kn: float, angle_deg: float) -> dict[str, Any]:
    """Força axial em tirante inclinado a partir da componente horizontal: T = T_h / cos(alpha) (ABNT NBR 5629)."""
    th, ang = _fin(t_h_kn, "t_h_kn"), _fin(angle_deg, "angle_deg")
    if th <= 0 or not (0.0 <= ang < 75.0):
        raise ValueError("Parâmetros inválidos em anchored_wall_tieback_force.")
    t_ax = th / math.cos(math.radians(ang))
    return {"method": "Força Axial em Tirante (ABNT NBR 5629)", "T_axial_kN": round(t_ax, 2)}


def soil_nailing_pullout_capacity(diam_m: float, length_bond_m: float, q_s_kpa: float, fs: float = 2.0) -> dict[str, Any]:
    """Resistência ao arrancamento de grampo em solo grampeado."""
    d, lb, qs, fsv = _fin(diam_m, "d"), _fin(length_bond_m, "lb"), _fin(q_s_kpa, "qs"), _fin(fs, "fs")
    if d <= 0 or lb <= 0 or qs <= 0 or fsv <= 1.0:
        raise ValueError("Parâmetros inválidos em soil_nailing_pullout_capacity.")
    t_ult = math.pi * d * lb * qs
    return {"method": "Arrancamento Solo Grampeado", "T_ult_kN": round(t_ult, 2), "T_adm_kN": round(t_ult / fsv, 2)}


def darcy_seepage_flow(k_m_s: float, hydraulic_gradient: float, area_m2: float) -> dict[str, Any]:
    """Vazão de percolação pela Lei de Darcy: Q = k * i * A [m³/s] (meio poroso saturado laminar)."""
    kv, iv, av = _fin(k_m_s, "k"), _fin(hydraulic_gradient, "i"), _fin(area_m2, "A")
    if kv <= 0 or iv < 0 or av <= 0:
        raise ValueError("Parâmetros inválidos em darcy_seepage_flow.")
    return {"method": "Lei de Darcy (fluxo laminar saturado)", "Q_m3_s": round(kv * iv * av, 8)}
