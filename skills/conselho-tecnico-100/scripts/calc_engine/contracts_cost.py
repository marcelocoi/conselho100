"""
Módulo Contratos, Custos, EVM e Reequilíbrio (Lei 14.133/2021, TCU 2622/2013, PMI/AACE).
Rotinas determinísticas para verificação independente (#98).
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


def evm_metrics(bac: float, pv: float, ev: float, ac: float) -> dict[str, Any]:
    """Earned Value Management (CPI, SPI, CV, SV, EAC, ETC, VAC — PMI / ISO 21502)."""
    bac_v = _fin(bac, "bac")
    pv_v = _fin(pv, "pv")
    ev_v = _fin(ev, "ev")
    ac_v = _fin(ac, "ac")
    if bac_v <= 0.0 or pv_v < 0.0 or ev_v < 0.0 or ac_v < 0.0:
        raise ValueError("bac > 0 e pv, ev, ac >= 0 são obrigatórios.")

    cpi = (ev_v / ac_v) if ac_v > 0.0 else None
    spi = (ev_v / pv_v) if pv_v > 0.0 else None
    eac = (bac_v / cpi) if (cpi is not None and cpi > 0.0) else None
    etc = (eac - ac_v) if eac is not None else None
    vac = (bac_v - eac) if eac is not None else None
    return {
        "method": "EVM (PMI / ISO 21502)",
        "CV": round(ev_v - ac_v, 2),
        "SV": round(ev_v - pv_v, 2),
        "CPI": round(cpi, 4) if cpi is not None else None,
        "SPI": round(spi, 4) if spi is not None else None,
        "EAC": round(eac, 2) if eac is not None else None,
        "ETC": round(etc, 2) if etc is not None else None,
        "VAC": round(vac, 2) if vac is not None else None,
    }


def bdi_tcu_2622(ac: float, s: float, r: float, g: float, df: float, l: float, t: float) -> dict[str, Any]:
    """
    Fórmula do BDI conforme Acórdão TCU 2622/2013 (entradas em fração decimal, ex.: 0.04 = 4%).
    BDI = [ ((1 + AC + S + R + G) * (1 + DF) * (1 + L)) / (1 - T) ] - 1
    """
    vals = [_fin(v, n) for v, n in zip((ac, s, r, g, df, l, t), ("ac", "s", "r", "g", "df", "l", "t"))]
    if any(v < 0.0 for v in vals) or vals[-1] >= 1.0:
        raise ValueError("Parcelas do BDI devem ser >= 0 e tributos T < 1.0.")
    ac_v, s_v, r_v, g_v, df_v, l_v, t_v = vals
    bdi = (((1.0 + ac_v + s_v + r_v + g_v) * (1.0 + df_v) * (1.0 + l_v)) / (1.0 - t_v)) - 1.0
    return {"method": "BDI (Acórdão TCU 2622/2013)", "BDI_fraction": round(bdi, 6), "BDI_pct": round(bdi * 100.0, 2)}


def price_adjustment_index(p0: float, i0: float, i1: float) -> dict[str, Any]:
    """Reajustamento por índice setorial: R = P0 * (I1 - I0) / I0 (Lei 14.133/2021)."""
    p0_v = _fin(p0, "p0")
    i0_v = _fin(i0, "i0")
    i1_v = _fin(i1, "i1")
    if p0_v < 0.0 or i0_v <= 0.0 or i1_v <= 0.0:
        raise ValueError("p0 >= 0 e índices i0, i1 > 0 são obrigatórios.")
    factor = (i1_v - i0_v) / i0_v
    reajuste = p0_v * factor
    return {
        "method": "Reajuste Paramétrico (Lei 14.133/2021)",
        "factor": round(factor, 6),
        "adjustment_pct": round(factor * 100.0, 4),
        "R_value": round(reajuste, 2),
        "P1_value": round(p0_v + reajuste, 2),
    }


def prolongation_cost(
    daily_indirect_cost: float, excusable_compensable_days: float, mitigation_credit: float = 0.0
) -> dict[str, Any]:
    """Quantificação preliminar de custo de prolongamento (separando mitigação — SCL Protocol)."""
    daily = _fin(daily_indirect_cost, "daily_indirect_cost")
    days = _fin(excusable_compensable_days, "excusable_compensable_days")
    mit = _fin(mitigation_credit, "mitigation_credit")
    if daily < 0.0 or days < 0.0 or mit < 0.0:
        raise ValueError("daily_indirect_cost, excusable_compensable_days e mitigation_credit devem ser >= 0.")
    gross = daily * days
    if not math.isfinite(gross):
        raise ValueError("Overflow em prolongation_cost (gross_cost não finito).")
    net = max(0.0, gross - mit)
    if not math.isfinite(net):
        raise ValueError("Overflow em prolongation_cost (net_quantum não finito).")
    return {
        "method": "Prolongamento Preliminar (SCL Delay & Disruption Protocol)",
        "gross_cost": round(gross, 2),
        "mitigation_credit": round(mit, 2),
        "net_quantum": round(net, 2),
    }


def npv_cashflow(rate: float, cashflows: list[float]) -> dict[str, Any]:
    """Valor Presente Líquido (VPL/NPV) para fluxos periódicos [CF0, CF1, ..., CFn]."""
    r = _fin(rate, "rate")
    if r <= -1.0 or not isinstance(cashflows, list) or not cashflows:
        raise ValueError("rate > -1.0 e lista não vazia de cashflows obrigatórios.")
    cfs = [_fin(c, f"cf[{i}]") for i, c in enumerate(cashflows)]
    npv = sum(c / ((1.0 + r) ** t) for t, c in enumerate(cfs))
    return {"method": "VPL / NPV", "NPV": round(npv, 2)}


def payback_simple_years(initial_investment: float, annual_net_cashflow: float) -> dict[str, Any]:
    """Payback simples em anos."""
    inv, ann = _fin(initial_investment, "initial_investment"), _fin(annual_net_cashflow, "annual_net_cashflow")
    if inv <= 0 or ann <= 0:
        raise ValueError("initial_investment e annual_net_cashflow devem ser > 0.")
    return {"method": "Payback Simples", "years": round(inv / ann, 2)}


def working_capital_need(monthly_cost: float, billing_cycle_days: float, supplier_days: float) -> dict[str, Any]:
    """Necessidade preliminar de capital de giro por descasamento de caixa."""
    mc, bc, sd = _fin(monthly_cost, "monthly_cost"), _fin(billing_cycle_days, "billing_cycle_days"), _fin(supplier_days, "supplier_days")
    if mc < 0 or bc < 0 or sd < 0:
        raise ValueError("Parâmetros inválidos em working_capital_need.")
    gap_days = max(0.0, bc - sd)
    ncg = (mc / 30.0) * gap_days
    return {"method": "Necessidade de Capital de Giro (NCG)", "cash_gap_days": round(gap_days, 1), "NCG": round(ncg, 2)}


def measured_mile_productivity_loss(unimpacted_rate: float, impacted_rate: float, impacted_quantity: float) -> dict[str, Any]:
    """Perda de produtividade pelo método Measured Mile (AACE RP 25R-03): horas extras por queda de taxa."""
    u, imp, qty = _fin(unimpacted_rate, "unimpacted_rate"), _fin(impacted_rate, "impacted_rate"), _fin(impacted_quantity, "impacted_quantity")
    if u <= 0 or imp <= 0 or qty < 0:
        raise ValueError("Parâmetros inválidos em measured_mile_productivity_loss.")
    expected_hrs = qty / u
    actual_hrs = qty / imp
    loss_hrs = max(0.0, actual_hrs - expected_hrs)
    return {"method": "Measured Mile (AACE RP 25R-03)", "expected_hours": round(expected_hrs, 2), "actual_hours": round(actual_hrs, 2), "loss_hours": round(loss_hrs, 2)}


def cpm_activity_float(es: float, ef: float, ls: float, lf: float) -> dict[str, Any]:
    """Folga total e indicação de criticidade CPM (PMI / ISO 21502)."""
    esv, efv, lsv, lfv = _fin(es, "es"), _fin(ef, "ef"), _fin(ls, "ls"), _fin(lf, "lf")
    if efv < esv or lfv < lsv:
        raise ValueError("Datas CPM incoerentes (EF < ES ou LF < LS).")
    dur_early = efv - esv
    dur_late = lfv - lsv
    if not math.isclose(dur_early, dur_late, rel_tol=1e-6, abs_tol=1e-6):
        raise ValueError(f"Durações cedo ({dur_early}) e tarde ({dur_late}) incompatíveis em cpm_activity_float.")
    tf = lsv - esv
    if tf < -1e-9:
        status = "folga_negativa_atraso"
        is_crit = True
    elif abs(tf) <= 1e-9:
        status = "critico_folga_zero"
        is_crit = True
    else:
        status = "com_folga_positiva"
        is_crit = False
    return {"method": "CPM Total Float", "total_float": round(tf, 2), "float_status": status, "is_critical": is_crit}


def learning_curve_wright(t1_hours: float, unit_n: int, learning_rate: float = 0.85) -> dict[str, Any]:
    """Curva de aprendizagem de Wright: T_n = T_1 * n^(log2(r))."""
    t1, r = _fin(t1_hours, "t1_hours"), _fin(learning_rate, "learning_rate")
    if t1 <= 0 or not isinstance(unit_n, int) or isinstance(unit_n, bool) or unit_n < 1 or not (0.5 <= r <= 1.0):
        raise ValueError("Parâmetros inválidos em learning_curve_wright.")
    b = math.log(r, 2)
    tn = t1 * (unit_n ** b)
    return {"method": "Curva de Aprendizagem (Wright)", "T_n_hours": round(tn, 3)}
