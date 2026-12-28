#!/usr/bin/env python3
"""
conselho100 — Isolated Per-Project Memory Vault (.conselho100/memoria_obra.json).

Stores project-specific decisions, open RFIs, and revision history strictly
inside the authorized project folder — NEVER in global skill directories.
"""

from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

VAULT_REL = Path(".conselho100") / "memoria_obra.json"


def _now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _vault_path(project_dir: str | Path) -> Path:
    return Path(project_dir).resolve() / VAULT_REL


def init_vault(project_dir: str | Path, project_label: str) -> dict[str, Any]:
    vp = _vault_path(project_dir)
    vp.parent.mkdir(parents=True, exist_ok=True)
    if vp.exists():
        return json.loads(vp.read_text(encoding="utf-8"))
    data: dict[str, Any] = {
        "schema_version": "1.0",
        "project_label": project_label,
        "created_at": _now_iso(),
        "updated_at": _now_iso(),
        "decisions": [],
        "open_rfis": [],
        "revision_events": [],
    }
    vp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return data


def record_entry(project_dir: str | Path, category: str, summary: str, ref: str = "") -> dict[str, Any]:
    if category not in ("decisions", "open_rfis", "revision_events"):
        raise ValueError(f"Categoria inválida: {category}")
    vp = _vault_path(project_dir)
    if not vp.exists():
        raise FileNotFoundError(f"Cofre da obra não inicializado em {vp}")
    data = json.loads(vp.read_text(encoding="utf-8"))
    entry = {"timestamp": _now_iso(), "summary": summary, "ref": ref}
    data[category].append(entry)
    data["updated_at"] = _now_iso()
    vp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return data


def main(argv: list[str]) -> int:
    if len(argv) < 3:
        print(
            "Uso:\n"
            "  python project_memory.py init <pasta_obra> <nome_obra>\n"
            "  python project_memory.py add <pasta_obra> <decisions|open_rfis|revision_events> <resumo> [ref]",
            file=sys.stderr,
        )
        return 2
    cmd = argv[1]
    if cmd == "init":
        label = argv[3] if len(argv) >= 4 else Path(argv[2]).name
        print(json.dumps(init_vault(argv[2], label), ensure_ascii=False, indent=2))
        return 0
    if cmd == "add" and len(argv) >= 5:
        ref = argv[5] if len(argv) >= 6 else ""
        print(json.dumps(record_entry(argv[2], argv[3], argv[4], ref), ensure_ascii=False, indent=2))
        return 0
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
