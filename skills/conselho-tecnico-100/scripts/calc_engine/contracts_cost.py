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
    net = max(0.0, gross - mit)
    return {
        "method": "Prolongamento Preliminar (SCL Delay & Disruption Protocol)",
        "gross_cost": round(gross, 2),
        "mitigation_credit": round(mit, 2),
        "net_quantum": round(net, 2),
    }
