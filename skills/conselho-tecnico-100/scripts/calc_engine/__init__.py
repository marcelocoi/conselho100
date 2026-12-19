"""
conselho100 v2.0 (Stage 1) — Modular Deterministic Calculation Engine.
Standard library only (Python 3.10+). Preserves verify_calc.py 100% backward-compatible.
"""

from . import contracts_cost, electrical_hvac, geotech, hydraulics_sanitation, structural, transport_paving

__all__ = [
    "structural",
    "geotech",
    "contracts_cost",
    "hydraulics_sanitation",
    "transport_paving",
    "electrical_hvac",
]
