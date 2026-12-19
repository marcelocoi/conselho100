"""
conselho100 v2.0 (Stage 1) — Modular Deterministic Calculation Engine.
Standard library only (Python 3.10+). Preserves verify_calc.py 100% backward-compatible.
"""

from . import contracts_cost, geotech, structural

__all__ = ["structural", "geotech", "contracts_cost"]
