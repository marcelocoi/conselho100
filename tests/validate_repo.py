#!/usr/bin/env python3
"""
conselho100 — Repository Integrity & Regression Validator
Validates: JSON manifests, 100 unique IDs in MATRIZ_EQUIPE_100.csv,
SKILL.md frontmatter, required files, and deterministic calculation self-check.
"""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import verify_calc  # noqa: E402


def check_json_manifests() -> list[str]:
    errors: list[str] = []
    manifests = [
        ROOT / "plugin.json",
        ROOT / ".codex-plugin" / "plugin.json",
        ROOT / ".claude-plugin" / "plugin.json",
    ]
    versions = set()
    names = set()
    for path in manifests:
        if not path.exists():
            errors.append(f"Missing manifest: {path.relative_to(ROOT)}")
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        versions.add(data.get("version"))
        names.add(data.get("name"))
    if len(versions) != 1:
        errors.append(f"Manifest version mismatch: {versions}")
    if len(names) != 1 or "conselho100" not in names:
        errors.append(f"Manifest name mismatch: {names}")
    return errors


def check_csv_100_profiles() -> list[str]:
    errors: list[str] = []
    csv_path = ROOT / "MATRIZ_EQUIPE_100.csv"
    if not csv_path.exists():
        return ["Missing MATRIZ_EQUIPE_100.csv"]
    with csv_path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f, delimiter=";")
        ids = [row["ID"].strip() for row in reader if row.get("ID")]
    if len(ids) != 100 or len(set(ids)) != 100:
        errors.append(f"Expected 100 unique IDs in MATRIZ_EQUIPE_100.csv, got {len(ids)} ({len(set(ids))} unique)")
    return errors


def check_skill_frontmatter() -> list[str]:
    errors: list[str] = []
    skill_path = ROOT / "skills" / "conselho-tecnico-100" / "SKILL.md"
    text = skill_path.read_text(encoding="utf-8")
    for field in ("name: conselho-tecnico-100", "version:", "license:", "description:"):
        if field not in text[:800]:
            errors.append(f"Missing frontmatter field '{field}' in SKILL.md")
    return errors


def check_required_files() -> list[str]:
    required = [
        "README.md",
        "CLAUDE.md",
        "AGENTS.md",
        "LICENSE",
        "CHANGELOG.md",
        "CONTRIBUTING.md",
        "INSTRUCOES_PROJETO_CHATGPT.md",
        "docs/assets/banner.jpg",
        "docs/assets/exemplo-auditoria.jpg",
        "examples/01-memoria-drenagem-racional-manning.md",
        "examples/02-memoria-terraplenagem-cubagem-dmt.md",
        "examples/03-auditoria-reengenharia-fundacao.md",
    ]
    return [f"Missing required file: {rel}" for rel in required if not (ROOT / rel).exists()]


def check_calculations() -> list[str]:
    errors: list[str] = []
    res = verify_calc.run_examples_self_check()
    if res["example_01_rational"]["Q_m3_s"] != 2.6:
        errors.append(f"Ex01 Q mismatch: {res['example_01_rational']}")
    if res["example_01_channel_initial"]["froude"] != 1.152:
        errors.append(f"Ex01 Froude mismatch: {res['example_01_channel_initial']}")
    if res["example_02_cubage"]["V_prismoidal_m3"] != 973.33:
        errors.append(f"Ex02 Prismoidal mismatch: {res['example_02_cubage']}")
    if res["example_03_delta_cost"]["delta_C"] != -70000.0:
        errors.append(f"Ex03 delta_C mismatch: {res['example_03_delta_cost']}")
    return errors


def main() -> int:
    all_errors = (
        check_required_files()
        + check_json_manifests()
        + check_csv_100_profiles()
        + check_skill_frontmatter()
        + check_calculations()
    )
    if all_errors:
        print("VALIDATION FAILED:")
        for err in all_errors:
            print(f"  - {err}")
        return 1
    print("VALIDATION PASSED: all manifests, 100 profiles, frontmatter, required files, and calculations verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
