#!/usr/bin/env python3
"""
conselho100 (v1.2.1) — Comprehensive Repository, Security, Portability & Regression Validator.
"""

from __future__ import annotations

import csv
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXPECTED_VERSION = "1.2.1"

SECRET_PATTERNS = [
    (re.compile(r"gho_[A-Za-z0-9]{20,}"), "GitHub OAuth token"),
    (re.compile(r"ghp_[A-Za-z0-9]{20,}"), "GitHub PAT"),
    (re.compile(r"sk-[A-Za-z0-9]{20,}"), "API secret key"),
    (re.compile(r"AIza[0-9A-Za-z\-_]{30,}"), "Google API key"),
    (re.compile(r"-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----"), "Private key block"),
]


def check_required_files() -> list[str]:
    required = [
        "README.md",
        "CLAUDE.md",
        "AGENTS.md",
        "LICENSE",
        "SECURITY.md",
        "CHANGELOG.md",
        "CONTRIBUTING.md",
        "INSTRUCOES_PROJETO_CHATGPT.md",
        "MATRIZ_EQUIPE_100.csv",
        "docs/normative-register.csv",
        "docs/NORMATIVE_REGISTER.md",
        "docs/ARCHITECTURE.md",
        "docs/INSTALLATION.md",
        "docs/COMPATIBILITY.md",
        "docs/TESTING.md",
        "docs/LIMITATIONS.md",
        "docs/AUDIT_REPORT.md",
        "docs/assets/banner.jpg",
        "docs/assets/exemplo-auditoria.jpg",
        "provenance/MANIFEST-1.2.0.sha256",
        "provenance/MIGRATION.md",
        "examples/01-memoria-drenagem-racional-manning.md",
        "examples/02-memoria-terraplenagem-cubagem-dmt.md",
        "examples/03-auditoria-reengenharia-fundacao.md",
        "scripts/verify_calc.py",
        "tests/test_verify_calc.py",
        ".github/workflows/validate.yml",
    ]
    return [f"Missing required file: {rel}" for rel in required if not (ROOT / rel).exists()]


def check_self_contained_skill() -> list[str]:
    skill_root = ROOT / "skills" / "conselho-tecnico-100"
    errors: list[str] = []
    expected = [
        "SKILL.md",
        "agents/openai.yaml",
        "assets/MATRIZ_EQUIPE_100.csv",
        "scripts/verify_calc.py",
        "references/01-equipe-100.md",
        "references/02-acionamento.md",
        "references/03-auditoria.md",
        "references/04-calculos.md",
        "references/05-contexto-generico.md",
        "references/06-fluxos.md",
        "references/07-entregas.md",
        "references/08-fonte-normas.md",
        "references/09-casos-de-teste.md",
        "references/10-dicionario-dados.md",
    ]
    for rel in expected:
        if not (skill_root / rel).exists():
            errors.append(f"Self-contained skill missing: skills/conselho-tecnico-100/{rel}")
    return errors


def check_json_manifests() -> list[str]:
    errors: list[str] = []
    manifests = [
        ROOT / "plugin.json",
        ROOT / ".codex-plugin" / "plugin.json",
        ROOT / ".claude-plugin" / "plugin.json",
    ]
    for path in manifests:
        if not path.exists():
            errors.append(f"Missing manifest: {path.relative_to(ROOT)}")
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        if data.get("version") != EXPECTED_VERSION:
            errors.append(f"{path.relative_to(ROOT)} version={data.get('version')} != {EXPECTED_VERSION}")
        if data.get("name") != "conselho100":
            errors.append(f"{path.relative_to(ROOT)} name={data.get('name')} != conselho100")
    return errors


def check_100_profiles_and_parity() -> list[str]:
    errors: list[str] = []
    root_csv = ROOT / "MATRIZ_EQUIPE_100.csv"
    skill_csv = ROOT / "skills" / "conselho-tecnico-100" / "assets" / "MATRIZ_EQUIPE_100.csv"
    md_path = ROOT / "skills" / "conselho-tecnico-100" / "references" / "01-equipe-100.md"

    if root_csv.read_bytes() != skill_csv.read_bytes():
        errors.append("MATRIZ_EQUIPE_100.csv diverges from skills/conselho-tecnico-100/assets/MATRIZ_EQUIPE_100.csv")

    with root_csv.open("r", encoding="utf-8-sig", newline="") as f:
        ids = [row["ID"].strip() for row in csv.DictReader(f, delimiter=";") if row.get("ID")]

    expected_ids = [f"{i:02d}" if i < 100 else "100" for i in range(1, 101)]
    if ids != expected_ids:
        errors.append(f"CSV IDs do not match exact 01..100 sequence (count={len(ids)})")

    md_text = md_path.read_text(encoding="utf-8")
    for pid in expected_ids:
        if f"| {pid} |" not in md_text and f"|{pid}|" not in md_text and f"**{pid}**" not in md_text and f" {pid} " not in md_text:
            # Fallback check for line starting with ID
            if not re.search(rf"(?m)(^|\|\s*){pid}\b", md_text):
                errors.append(f"Profile ID {pid} missing from 01-equipe-100.md")
    return errors


def check_skill_frontmatter_and_levels() -> list[str]:
    errors: list[str] = []
    text = (ROOT / "skills" / "conselho-tecnico-100" / "SKILL.md").read_text(encoding="utf-8")
    for field in ("name: conselho-tecnico-100", f'version: "{EXPECTED_VERSION}"', "license: MIT", "compatibility:", "description:"):
        if field not in text[:800]:
            errors.append(f"Missing frontmatter field '{field}' in SKILL.md")
    for lvl in range(1, 6):
        if f"Nível {lvl}" not in text:
            errors.append(f"Missing 'Nível {lvl}' in SKILL.md")
    return errors


def check_50_regression_cases() -> list[str]:
    text = (ROOT / "skills" / "conselho-tecnico-100" / "references" / "09-casos-de-teste.md").read_text(encoding="utf-8")
    cases = re.findall(r"(?m)^\|\s*(\d{2})\s*\|", text)
    if len(set(cases)) < 50:
        return [f"Expected >= 50 regression cases in 09-casos-de-teste.md, found {len(set(cases))}"]
    return []


def check_internal_markdown_links() -> list[str]:
    errors: list[str] = []
    md_files = list(ROOT.glob("*.md")) + list((ROOT / "docs").glob("*.md"))
    link_re = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
    for md in md_files:
        content = md.read_text(encoding="utf-8")
        for target in link_re.findall(content):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            clean = target.split("#")[0]
            if not clean:
                continue
            resolved = (md.parent / clean).resolve()
            if not resolved.exists():
                errors.append(f"Broken link in {md.relative_to(ROOT)}: {target}")
    return errors


def check_secrets_scan() -> list[str]:
    errors: list[str] = []
    for path in ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts or path.suffix.lower() in {".jpg", ".png", ".pyc"}:
            continue
        if path.name == "validate_repo.py":
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for regex, label in SECRET_PATTERNS:
            if regex.search(text):
                errors.append(f"Potential secret ({label}) detected in {path.relative_to(ROOT)}")
    return errors


def check_unit_tests() -> list[str]:
    suite = unittest.defaultTestLoader.discover(str(ROOT / "tests"), pattern="test_*.py")
    result = unittest.TextTestRunner(verbosity=0).run(suite)
    if not result.wasSuccessful():
        return [f"Unit tests failed: {len(result.failures)} failures, {len(result.errors)} errors"]
    return []


def main() -> int:
    all_errors = (
        check_required_files()
        + check_self_contained_skill()
        + check_json_manifests()
        + check_100_profiles_and_parity()
        + check_skill_frontmatter_and_levels()
        + check_50_regression_cases()
        + check_internal_markdown_links()
        + check_secrets_scan()
        + check_unit_tests()
    )
    if all_errors:
        print("VALIDATION FAILED:")
        for err in all_errors:
            print(f"  - {err}")
        return 1
    print(f"VALIDATION PASSED (v{EXPECTED_VERSION}): manifests, 100 profiles, 5 levels, 10 refs, 50 cases, links, secrets, self-contained skill, and TDD unit tests verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
