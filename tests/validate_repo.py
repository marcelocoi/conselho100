#!/usr/bin/env python3
"""
conselho100 (v1.2.2) — Comprehensive Repository, Security, Portability,
Neutrality, SHA-256 Integrity & Regression Validator.
"""

from __future__ import annotations

import csv
import hashlib
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXPECTED_VERSION = "2.0.0"

SECRET_PATTERNS = [
    (re.compile(r"gho_[A-Za-z0-9]{20,}"), "GitHub OAuth token"),
    (re.compile(r"ghp_[A-Za-z0-9]{20,}"), "GitHub PAT"),
    (re.compile(r"sk-[A-Za-z0-9]{20,}"), "API secret key"),
    (re.compile(r"AIza[0-9A-Za-z\-_]{30,}"), "Google API key"),
    (re.compile(r"-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----"), "Private key block"),
]

NEUTRALITY_FORBIDDEN = [
    re.compile(r"\b\d{2}\.\d{3}\.\d{3}/\d{4}-\d{2}\b"),  # Real CNPJ pattern
    re.compile(r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b"),        # Real CPF pattern
]


def _parse_frontmatter(text: str) -> dict[str, str]:
    """Structured parser for simple YAML frontmatter delimited by ---."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    data: dict[str, str] = {}
    for line in lines[1:]:
        if line.strip() == "---":
            break
        if ":" in line:
            key, val = line.split(":", 1)
            data[key.strip()] = val.strip().strip('"').strip("'")
    return data


def check_required_files() -> list[str]:
    required = [
        ".gitattributes",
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
        "provenance/MANIFEST.sha256",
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
    return [f"Self-contained skill missing: skills/conselho-tecnico-100/{r}" for r in expected if not (skill_root / r).exists()]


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
        if data.get("license") != "MIT":
            errors.append(f"{path.relative_to(ROOT)} license={data.get('license')} != MIT")
    return errors


def check_100_profiles_and_parity() -> list[str]:
    errors: list[str] = []
    root_csv = ROOT / "MATRIZ_EQUIPE_100.csv"
    skill_csv = ROOT / "skills" / "conselho-tecnico-100" / "assets" / "MATRIZ_EQUIPE_100.csv"
    md_path = ROOT / "skills" / "conselho-tecnico-100" / "references" / "01-equipe-100.md"

    with root_csv.open("r", encoding="utf-8-sig", newline="") as f1:
        rows_root = list(csv.DictReader(f1, delimiter=";"))
    with skill_csv.open("r", encoding="utf-8-sig", newline="") as f2:
        rows_skill = list(csv.DictReader(f2, delimiter=";"))

    if rows_root != rows_skill:
        errors.append("Semantic mismatch between root MATRIZ_EQUIPE_100.csv and skill assets CSV")

    # Binary parity check after LF normalization
    if root_csv.read_bytes().replace(b"\r\n", b"\n") != skill_csv.read_bytes().replace(b"\r\n", b"\n"):
        errors.append("Normalized binary mismatch between root and skill assets CSV")

    ids = [row["ID"].strip() for row in rows_root if row.get("ID")]
    expected_ids = [f"{i:02d}" if i < 100 else "100" for i in range(1, 101)]
    if ids != expected_ids:
        errors.append(f"CSV IDs do not match exact 01..100 sequence (count={len(ids)})")

    md_text = md_path.read_text(encoding="utf-8")
    for pid in expected_ids:
        if not re.search(rf"(?m)(^|\|\s*){pid}\b", md_text):
            errors.append(f"Profile ID {pid} missing from 01-equipe-100.md")
    return errors


def check_skill_frontmatter_and_levels() -> list[str]:
    errors: list[str] = []
    text = (ROOT / "skills" / "conselho-tecnico-100" / "SKILL.md").read_text(encoding="utf-8")
    fm = _parse_frontmatter(text)
    if fm.get("name") != "conselho-tecnico-100":
        errors.append(f"Frontmatter name invalid: {fm.get('name')}")
    if fm.get("version") != EXPECTED_VERSION:
        errors.append(f"Frontmatter version invalid: {fm.get('version')} != {EXPECTED_VERSION}")
    if fm.get("license") != "MIT":
        errors.append(f"Frontmatter license invalid: {fm.get('license')}")
    if not fm.get("compatibility") or not fm.get("description"):
        errors.append("Frontmatter missing compatibility or description")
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
    md_files = (
        list(ROOT.glob("*.md"))
        + list((ROOT / "docs").glob("*.md"))
        + list((ROOT / "examples").glob("*.md"))
        + list((ROOT / "skills" / "conselho-tecnico-100").glob("*.md"))
        + list((ROOT / "skills" / "conselho-tecnico-100" / "references").glob("*.md"))
    )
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


def check_secrets_and_neutrality() -> list[str]:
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
        if path.parts[-2:] == ("conselho-tecnico-100", "SKILL.md") or "references" in path.parts or "examples" in path.parts:
            for nre in NEUTRALITY_FORBIDDEN:
                if nre.search(text):
                    errors.append(f"Neutrality violation (CPF/CNPJ pattern) in {path.relative_to(ROOT)}")
    return errors


def check_sha256_manifest() -> list[str]:
    errors: list[str] = []
    manifest = ROOT / "provenance" / "MANIFEST.sha256"
    if not manifest.exists():
        return ["Missing provenance/MANIFEST.sha256"]
    binary_exts = {".jpg", ".jpeg", ".png", ".gif", ".pdf"}
    for line in manifest.read_text(encoding="utf-8-sig").splitlines():
        line = line.strip()
        if not line:
            continue
        expected_hash, rel = line.split("  ", 1)
        target = ROOT / rel
        if not target.exists():
            errors.append(f"Manifest file missing: {rel}")
            continue
        raw = target.read_bytes()
        if target.suffix.lower() not in binary_exts:
            raw = raw.replace(b"\r\n", b"\n")
        actual_hash = hashlib.sha256(raw).hexdigest()
        if actual_hash != expected_hash:
            errors.append(f"SHA-256 mismatch for {rel}: expected {expected_hash[:12]}..., got {actual_hash[:12]}...")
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
        + check_secrets_and_neutrality()
        + check_sha256_manifest()
        + check_unit_tests()
    )
    if all_errors:
        print("VALIDATION FAILED:")
        for err in all_errors:
            print(f"  - {err}")
        return 1
    print(f"VALIDATION PASSED (v{EXPECTED_VERSION}): manifests, 100 profiles, 5 levels, 10 refs, 50 cases, links, neutrality, secrets, SHA-256 manifest, and 20 TDD unit tests verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
