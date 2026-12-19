"""
Módulo Estrutural — Concreto Armado (ABNT NBR 8681:2025 e ABNT NBR 6118:2023 + Emenda 1/2026).
Rotinas preliminares determinísticas para verificação independente (#98).
Não substitui software certificado, projeto executivo ou ART.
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


def elu_normal_combination(
    g_k: float, q_k: float, gamma_g: float = 1.4, gamma_q: float = 1.4
) -> dict[str, Any]:
    """Combinação normal ELU simplificada (F_d = gamma_g * G_k + gamma_q * Q_k — NBR 8681:2025)."""
    g = _fin(g_k, "g_k")
    q = _fin(q_k, "q_k")
    gg = _fin(gamma_g, "gamma_g")
    gq = _fin(gamma_q, "gamma_q")
    if gg <= 0.0 or gq <= 0.0:
        raise ValueError("Coeficientes gamma_g e gamma_q devem ser > 0.")
    fd = gg * g + gq * q
    if not math.isfinite(fd):
        raise ValueError("Overflow em F_d.")
    return {"method": "ELU Normal (ABNT NBR 8681:2025)", "F_d_raw": fd, "F_d": round(fd, 4)}


def rc_beam_flexure_rect(
    m_d_knm: float,
    b_m: float,
    d_m: float,
    f_ck_mpa: float,
    f_yk_mpa: float = 500.0,
    gamma_c: float = 1.4,
    gamma_s: float = 1.15,
) -> dict[str, Any]:
    """
    Flexão simples em viga retangular de concreto armado (f_ck <= 50 MPa — ABNT NBR 6118:2023).
    Hipóteses: diagrama retangular simplificado (alpha_c=0.85, lambda=0.8), armadura simples,
    verificação de ductilidade x/d <= 0.45.
    """
    md = _fin(m_d_knm, "m_d_knm")
    b = _fin(b_m, "b_m")
    d = _fin(d_m, "d_m")
    fck = _fin(f_ck_mpa, "f_ck_mpa")
    fyk = _fin(f_yk_mpa, "f_yk_mpa")
    gc = _fin(gamma_c, "gamma_c")
    gs = _fin(gamma_s, "gamma_s")

    if md <= 0.0 or b <= 0.0 or d <= 0.0:
        raise ValueError("m_d_knm, b_m e d_m devem ser > 0.")
    if not (20.0 <= fck <= 50.0):
        raise ValueError("Rotina restrita a concreto Grupo I (20 <= f_ck <= 50 MPa — NBR 6118:2023).")
    if fyk <= 0.0 or gc < 1.0 or gs < 1.0:
        raise ValueError("f_yk_mpa > 0 e coeficientes parciais gamma_c >= 1.0, gamma_s >= 1.0 são obrigatórios.")

    fcd_kpa = _fin((fck / gc) * 1000.0, "fcd_kpa")
    fyd_kpa = _fin((fyk / gs) * 1000.0, "fyd_kpa")
    denom = _fin(b * d * d * fcd_kpa, "b*d^2*fcd")
    if denom <= 0.0:
        raise ValueError("Underflow numérico no denominador b * d^2 * fcd; geometria fora do domínio.")
    k_md = _fin(md / denom, "K_md")
    disc = _fin(1.0 - 2.0 * k_md / 0.85, "disc")
    if disc < 0.0:
        raise ValueError(f"Seção subdimensionada à flexão simples (K_md={k_md:.4f}); requer armadura dupla ou maior altura.")

    x_over_d = _fin((1.0 - math.sqrt(disc)) / 0.8, "x_over_d")
    x_m = _fin(x_over_d * d, "x_m")
    z_m = _fin(d * (1.0 - 0.4 * x_over_d), "z_m")
    if z_m <= 0.0:
        raise ValueError("Braço de alavanca z_m inválido (<= 0).")
    as_cm2 = _fin((md / (fyd_kpa * z_m)) * 1e4, "A_s_cm2")

    return {
        "method": "Flexão Simples Viga Retangular (ABNT NBR 6118:2023, Grupo I)",
        "K_md": round(k_md, 4),
        "x_m": round(x_m, 4),
        "x_over_d": round(x_over_d, 4),
        "ductility_ok_le_045": x_over_d <= 0.45,
        "z_m": round(z_m, 4),
        "A_s_cm2_raw": as_cm2,
        "A_s_cm2": round(as_cm2, 2),
    }


def rc_beam_shear_model1(
    v_sd_kn: float,
    b_w_m: float,
    d_m: float,
    f_ck_mpa: float,
    f_ywk_mpa: float = 500.0,
    gamma_c: float = 1.4,
    gamma_s: float = 1.15,
) -> dict[str, Any]:
    """
    Cisalhamento em viga de concreto armado — Modelo de Cálculo I (theta=45°, ABNT NBR 6118:2023).
    Restrito a f_ck <= 50 MPa e estribos a 90°.
    """
    vsd = _fin(v_sd_kn, "v_sd_kn")
    bw = _fin(b_w_m, "b_w_m")
    d = _fin(d_m, "d_m")
    fck = _fin(f_ck_mpa, "f_ck_mpa")
    fywk = _fin(f_ywk_mpa, "f_ywk_mpa")
    gc = _fin(gamma_c, "gamma_c")
    gs = _fin(gamma_s, "gamma_s")

    if vsd < 0.0 or bw <= 0.0 or d <= 0.0:
        raise ValueError("v_sd_kn >= 0, b_w_m > 0 e d_m > 0 são obrigatórios.")
    if not (20.0 <= fck <= 50.0):
        raise ValueError("Rotina restrita a 20 <= f_ck <= 50 MPa.")
    if fywk <= 0.0 or gc <= 0.0 or gs <= 0.0:
        raise ValueError("f_ywk_mpa, gamma_c e gamma_s devem ser > 0.")

    alpha_v2 = 1.0 - fck / 250.0
    fcd_kpa = (fck / gc) * 1000.0
    v_rd2 = 0.27 * alpha_v2 * fcd_kpa * bw * d
    fctm_mpa = 0.3 * (fck ** (2.0 / 3.0))
    fctd_kpa = (0.7 * fctm_mpa / gc) * 1000.0
    v_c0 = 0.6 * fctd_kpa * bw * d
    v_sw = max(0.0, vsd - v_c0)
    fywd_kpa = min(fywk / gs, 435.0) * 1000.0
    asw_calc_cm2_m = (v_sw / (0.9 * d * fywd_kpa)) * 1e4
    # Armadura transversal mínima (ABNT NBR 6118:2023): rho_sw,min = 0.2 * fctm / fywk
    rho_sw_min = 0.2 * (fctm_mpa / fywk)
    asw_min_cm2_m = rho_sw_min * bw * 1e4
    asw_adopted = max(asw_calc_cm2_m, asw_min_cm2_m)

    return {
        "method": "Cisalhamento Modelo I (ABNT NBR 6118:2023)",
        "V_Rd2_kN": round(v_rd2, 2),
        "strut_ok": vsd <= v_rd2,
        "V_c0_kN": round(v_c0, 2),
        "V_sw_kN": round(v_sw, 2),
        "A_sw_calc_over_s_cm2_m": round(asw_calc_cm2_m, 2),
        "A_sw_min_over_s_cm2_m": round(asw_min_cm2_m, 2),
        "A_sw_adopted_over_s_cm2_m": round(asw_adopted, 2),
        "A_sw_over_s_cm2_m": round(asw_adopted, 2),
    }


def rc_column_slenderness(l_e_m: float, h_m: float) -> dict[str, Any]:
    """Índice de esbeltez de pilar retangular: lambda = sqrt(12) * l_e / h (ABNT NBR 6118:2023)."""
    le = _fin(l_e_m, "l_e_m")
    h = _fin(h_m, "h_m")
    if le <= 0.0 or h <= 0.0:
        raise ValueError("l_e_m e h_m devem ser > 0.")
    lam = math.sqrt(12.0) * le / h
    if lam <= 35.0:
        cls = "pilar_curto_verificar_lambda1"
    elif lam <= 90.0:
        cls = "pilar_medianamente_esbelto_2a_ordem_obrigatoria"
    elif lam <= 200.0:
        cls = "pilar_esbelto_analise_nao_linear_obrigatoria"
    else:
        cls = "acima_limite_nbr6118_lambda_200"
    return {"method": "Esbeltez Pilar Retangular (ABNT NBR 6118:2023)", "lambda": round(lam, 2), "classification": cls}


def rc_punching_shear_stress(f_sd_kn: float, u_crit_m: float, d_m: float) -> dict[str, Any]:
    """Tensão de cisalhamento por punção no contorno crítico C' (ABNT NBR 6118:2023)."""
    fsd, u, d = _fin(f_sd_kn, "f_sd_kn"), _fin(u_crit_m, "u_crit_m"), _fin(d_m, "d_m")
    if fsd <= 0 or u <= 0 or d <= 0:
        raise ValueError("f_sd_kn, u_crit_m e d_m devem ser > 0.")
    tau_sd_mpa = (fsd / (u * d)) / 1000.0
    return {"method": "Punção Contorno Crítico (ABNT NBR 6118:2023)", "tau_Sd_MPa": round(tau_sd_mpa, 4)}


def rc_slab_deflection_immediate(q_kn_m: float, span_m: float, e_ci_mpa: float, i_m4: float, coef: float = 5.0 / 384.0) -> dict[str, Any]:
    """Flecha elástica imediata de viga/faixa de laje: f = coef * q * L^4 / (E * I) [mm]."""
    q, l, e, i, c = _fin(q_kn_m, "q"), _fin(span_m, "L"), _fin(e_ci_mpa, "E"), _fin(i_m4, "I"), _fin(coef, "coef")
    if q < 0 or l <= 0 or e <= 0 or i <= 0 or c <= 0:
        raise ValueError("Parâmetros inválidos em rc_slab_deflection_immediate.")
    f_m = c * q * (l ** 4) / (e * 1000.0 * i)
    return {"method": "Flecha Elástica Imediata (ELS)", "deflection_mm": round(f_m * 1000.0, 3), "L_over_f": round(l / f_m, 1) if f_m > 0 else None}


def rc_anchorage_length_basic(phi_mm: float, f_yd_mpa: float, f_bd_mpa: float) -> dict[str, Any]:
    """Comprimento básico de ancoragem: lb = (phi / 4) * (f_yd / f_bd) [mm] (ABNT NBR 6118:2023)."""
    ph, fyd, fbd = _fin(phi_mm, "phi_mm"), _fin(f_yd_mpa, "f_yd_mpa"), _fin(f_bd_mpa, "f_bd_mpa")
    if ph <= 0 or fyd <= 0 or fbd <= 0:
        raise ValueError("Parâmetros inválidos em rc_anchorage_length_basic.")
    lb = (ph / 4.0) * (fyd / fbd)
    return {"method": "Ancoragem Básica (ABNT NBR 6118:2023)", "l_b_mm": round(lb, 1)}


def rc_min_reinforcement_beam(b_w_m: float, h_m: float, rho_min_pct: float = 0.15) -> dict[str, Any]:
    """Armadura longitudinal mínima de viga: A_s,min = (rho_min/100) * b_w * h [cm²]."""
    bw, h, rm = _fin(b_w_m, "b_w_m"), _fin(h_m, "h_m"), _fin(rho_min_pct, "rho_min_pct")
    if bw <= 0 or h <= 0 or rm <= 0:
        raise ValueError("Parâmetros inválidos em rc_min_reinforcement_beam.")
    return {"method": "Armadura Mínima Viga (ABNT NBR 6118:2023)", "A_s_min_cm2": round((rm / 100.0) * bw * h * 1e4, 2)}


def steel_tension_yield_rupture(a_g_cm2: float, a_e_cm2: float, f_y_mpa: float, f_u_mpa: float, gamma_a1: float = 1.10, gamma_a2: float = 1.35) -> dict[str, Any]:
    """Tração em barra de aço: escoamento da seção bruta e ruptura da seção líquida efetiva (ABNT NBR 8800)."""
    ag, ae, fy, fu, g1, g2 = _fin(a_g_cm2, "a_g"), _fin(a_e_cm2, "a_e"), _fin(f_y_mpa, "f_y"), _fin(f_u_mpa, "f_u"), _fin(gamma_a1, "g1"), _fin(gamma_a2, "g2")
    if ag <= 0 or ae <= 0 or fy <= 0 or fu <= 0 or g1 <= 0 or g2 <= 0:
        raise ValueError("Parâmetros inválidos em steel_tension_yield_rupture.")
    nt_rd1 = (ag * 1e-4 * fy * 1000.0) / g1
    nt_rd2 = (ae * 1e-4 * fu * 1000.0) / g2
    return {"method": "Tração Aço (ABNT NBR 8800)", "Nt_Rd_yield_kN": round(nt_rd1, 2), "Nt_Rd_rupture_kN": round(nt_rd2, 2), "Nt_Rd_kN": round(min(nt_rd1, nt_rd2), 2)}


def steel_compression_euler(e_mpa: float, i_cm4: float, k_l_m: float) -> dict[str, Any]:
    """Carga crítica de flambagem elástica de Euler: N_e = pi^2 * E * I / (K*L)^2 [kN]."""
    e, i, kl = _fin(e_mpa, "e_mpa"), _fin(i_cm4, "i_cm4"), _fin(k_l_m, "k_l_m")
    if e <= 0 or i <= 0 or kl <= 0:
        raise ValueError("Parâmetros inválidos em steel_compression_euler.")
    ne_kn = (math.pi ** 2) * (e * 1000.0) * (i * 1e-8) / (kl * kl)
    return {"method": "Flambagem Elástica de Euler", "N_e_kN": round(ne_kn, 2)}


def wind_dynamic_pressure_nbr6123(v_0_m_s: float, s1: float, s2: float, s3: float) -> dict[str, Any]:
    """Velocidade característica Vk e pressão dinâmica do vento q = 0.613 * Vk^2 [N/m²] (ABNT NBR 6123)."""
    v0, a1, a2, a3 = _fin(v_0_m_s, "v_0"), _fin(s1, "s1"), _fin(s2, "s2"), _fin(s3, "s3")
    if v0 <= 0 or a1 <= 0 or a2 <= 0 or a3 <= 0:
        raise ValueError("Parâmetros inválidos em wind_dynamic_pressure_nbr6123.")
    vk = v0 * a1 * a2 * a3
    q_pa = 0.613 * vk * vk
    return {"method": "Pressão Dinâmica do Vento (ABNT NBR 6123)", "V_k_m_s": round(vk, 3), "q_Pa": round(q_pa, 2), "q_kPa": round(q_pa / 1000.0, 4)}


def prestress_loss_elastic_shortening(alpha_p: float, sigma_cp_mpa: float) -> dict[str, Any]:
    """Perda imediata de protensão por encurtamento elástico do concreto: Δσ_p = alpha_p * sigma_cp [MPa]."""
    ap, sc = _fin(alpha_p, "alpha_p"), _fin(sigma_cp_mpa, "sigma_cp_mpa")
    if ap <= 0 or sc < 0:
        raise ValueError("Parâmetros inválidos em prestress_loss_elastic_shortening.")
    return {"method": "Perda de Protensão Encurtamento Elástico (ABNT NBR 6118)", "delta_sigma_p_MPa": round(ap * sc, 3)}
