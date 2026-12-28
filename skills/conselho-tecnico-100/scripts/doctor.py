#!/usr/bin/env python3
"""
conselho100 — Read-Only Environment Doctor.

Transparently verifies Python runtime, core skill files, and optional libraries
without modifying any global user settings or executing external install scripts.
"""

from __future__ import annotations

import importlib
import json
import platform
import sys
from pathlib import Path
from typing import Any

SKILL_DIR = Path(__file__).resolve().parent.parent

REQUIRED_PATHS = [
    "SKILL.md",
    "assets/MATRIZ_EQUIPE_100.csv",
    "references/11-modo-guiado-usuario-comum.md",
    "references/12-auditoria-projetos-pdf-dwg-ifc.md",
    "references/13-suprimentos-compras-e-fvs.md",
    "references/14-orquestracao-multiagente-e-memoria.md",
    "contracts/04-medicoes-e-matriz-juridica.md",
    "scripts/router.py",
    "scripts/verify_calc.py",
    "scripts/project_auditor.py",
    "scripts/export_spreadsheet.py",
    "scripts/project_memory.py",
]

OPTIONAL_LIBS = {
    "pypdf": "Extração de texto em PDFs (fallback nativo ativo sem ela)",
    "openpyxl": "Exportação .xlsx executiva (fallback CSV UTF-8-BOM ativo sem ela)",
    "ezdxf": "Leitura avançada de DXF (fallback ASCII nativo ativo sem ela)",
    "ifcopenshell": "Leitura avançada de IFC BIM (fallback STEP nativo ativo sem ela)",
}


def run_doctor() -> dict[str, Any]:
    missing_files = [p for p in REQUIRED_PATHS if not (SKILL_DIR / p).exists()]
    optional_status: dict[str, dict[str, Any]] = {}
    for mod, purpose in OPTIONAL_LIBS.items():
        try:
            importlib.import_module(mod)
            installed = True
        except ImportError:
            installed = False
        optional_status[mod] = {"installed": installed, "purpose": purpose}

    return {
        "status": "HEALTHY" if not missing_files else "MISSING_CORE_FILES",
        "read_only": True,
        "python_version": platform.python_version(),
        "platform": platform.system(),
        "skill_dir": str(SKILL_DIR),
        "core_files_checked": len(REQUIRED_PATHS),
        "missing_core_files": missing_files,
        "optional_libraries": optional_status,
    }


def main() -> int:
    report = run_doctor()
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["status"] == "HEALTHY" else 1


if __name__ == "__main__":
    raise SystemExit(main())
