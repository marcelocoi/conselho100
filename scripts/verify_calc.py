#!/usr/bin/env python3
"""
Thin wrapper delegating to the canonical self-contained skill script:
skills/conselho-tecnico-100/scripts/verify_calc.py
"""

from __future__ import annotations

import importlib.util
from pathlib import Path

_CANONICAL_PATH = (
    Path(__file__).resolve().parent.parent
    / "skills"
    / "conselho-tecnico-100"
    / "scripts"
    / "verify_calc.py"
)
_SPEC = importlib.util.spec_from_file_location("_conselho100_canonical_verify_calc", _CANONICAL_PATH)
assert _SPEC is not None and _SPEC.loader is not None
_MOD = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_MOD)

for _name in dir(_MOD):
    if not _name.startswith("_"):
        globals()[_name] = getattr(_MOD, _name)

if __name__ == "__main__":
    _MOD.main()
