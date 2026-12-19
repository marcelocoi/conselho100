#!/usr/bin/env python3
"""
conselho100 (v2.1.0-rc.1) — Dynamic Structural, Numerical, Security & Integrity Validator.
Zero hardcoded counts in output; separates structural/numerical validation from
normative/behavioral/human-review gates.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import sys
import unittest
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
EXPECTED_VERSION = "2.1.0-rc.1"

SECRET_PATTERNS = [
    (re.compile(r"gho_[A-Za-z0-9]{20,}"), "GitHub OAuth token"),
    (re.compile(r"ghp_[A-Za-z0-9]{20,}"), "GitHub PAT"),
    (re.compile(r"sk-[A-Za-z0-9]{20,}"), "API secret key"),
    (re.compile(r"AIza[0-9A-Za-z\-_]{30,}"), "Google API key"),
    (re.compile(r"-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----"), "Private key block"),
]

NEUTRALITY_FORBIDDEN = [
    re.compile(r"\b\d{2}\.\d{3}\.\d{3}/\d{4}-\d{2}\b"),
    re.compile(r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b"),
]


def _parse_frontmatter(text: str) -> dict[str, str]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    data: dict[str, str] = {}
    for line in lines[1:]:
        if line.strip() == "---":
            break
        if ":" in line:
            k, v = line.split(":", 1)
            data[k.strip()] = v.strip().strip('"').strip("'")
    return data


def discover_inventory() -> dict[str, int]:
    skill_root = ROOT / "skills" / "conselho-tecnico-100"
    refs = list((skill_root / "references").glob("*.md"))
    modules = list((skill_root / "modules").glob("M*.md"))
    typology_files = [p for p in (skill_root / "typologies").glob("*.md") if p.name != "00-index.md"]
    comp_examples = list((ROOT / "examples" / "v2").glob("MEM-V2-*.md"))
    calc_funcs = 0
    for py in list((skill_root / "scripts" / "calc_engine").glob("*.py")) + [skill_root / "scripts" / "verify_calc.py"]:
        if py.name == "__init__.py":
            continue
        calc_funcs += len(re.findall(r"(?m)^def [a-z][a-z0-9_]*\(", py.read_text(encoding="utf-8")))
    with (ROOT / "MATRIZ_EQUIPE_100.csv").open("r", encoding="utf-8-sig", newline="") as f:
        profiles = len([r for r in csv.DictReader(f, delimiter=";") if r.get("ID")])
    reg_text = (skill_root / "references" / "09-casos-de-teste.md").read_text(encoding="utf-8")
    case_ids = re.findall(r"(?m)^\|\s*(\d{2,3})\s*\|", reg_text)
    return {
        "profiles": profiles,
        "levels": 5,
        "references": len(refs),
        "modules": len(modules),
        "typology_files": len(typology_files),
        "calc_functions_discovered": calc_funcs,
        "computational_examples_v2": len(comp_examples),
        "regression_cases_total": len(case_ids),
        "regression_cases_unique": len(set(case_ids)),
    }


def run_validation() -> dict[str, Any]:
    errors: list[str] = []
    skill_root = ROOT / "skills" / "conselho-tecnico-100"

    # 1. Manifests & frontmatter
    for mp in [ROOT / "plugin.json", ROOT / ".codex-plugin" / "plugin.json", ROOT / ".claude-plugin" / "plugin.json"]:
        if not mp.exists():
            errors.append(f"Missing manifest: {mp.relative_to(ROOT)}")
            continue
        d = json.loads(mp.read_text(encoding="utf-8"))
        if d.get("version") != EXPECTED_VERSION:
            errors.append(f"{mp.relative_to(ROOT)} version={d.get('version')} != {EXPECTED_VERSION}")
        if d.get("license") != "MIT":
            errors.append(f"{mp.relative_to(ROOT)} license={d.get('license')} != MIT")

    fm = _parse_frontmatter((skill_root / "SKILL.md").read_text(encoding="utf-8"))
    if fm.get("version") != EXPECTED_VERSION or fm.get("name") != "conselho-tecnico-100":
        errors.append(f"SKILL.md frontmatter mismatch: {fm}")

    # 2. CSV parity (semantic + normalized LF binary)
    root_csv = ROOT / "MATRIZ_EQUIPE_100.csv"
    skill_csv = skill_root / "assets" / "MATRIZ_EQUIPE_100.csv"
    if root_csv.read_bytes().replace(b"\r\n", b"\n") != skill_csv.read_bytes().replace(b"\r\n", b"\n"):
        errors.append("CSV mismatch between root and skill assets")

    # 3. Duplicate regression case check
    reg_lines = (skill_root / "references" / "09-casos-de-teste.md").read_text(encoding="utf-8").splitlines()
    seen_desc: set[str] = set()
    for ln in reg_lines:
        if re.match(r"^\|\s*\d{2,3}\s*\|", ln):
            parts = [p.strip() for p in ln.strip("|").split("|")]
            desc = " | ".join(parts[1:])
            if desc in seen_desc:
                errors.append(f"Duplicate regression case detected: {parts[0]}")
            seen_desc.add(desc)

    # 4. Secrets & neutrality scan
    for path in ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts or path.suffix.lower() in {".jpg", ".png", ".pyc"} or path.name == "validate_repo.py":
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for regex, label in SECRET_PATTERNS:
            if regex.search(text):
                errors.append(f"Potential secret ({label}) in {path.relative_to(ROOT)}")
        if "references" in path.parts or "examples" in path.parts:
            for nre in NEUTRALITY_FORBIDDEN:
                if nre.search(text):
                    errors.append(f"Neutrality violation in {path.relative_to(ROOT)}")

    # 5. SHA-256 manifest
    manifest = ROOT / "provenance" / "MANIFEST.sha256"
    manifest_checked = 0
    if not manifest.exists():
        errors.append("Missing provenance/MANIFEST.sha256")
    else:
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
            if hashlib.sha256(raw).hexdigest() != expected_hash:
                errors.append(f"SHA-256 mismatch: {rel}")
            manifest_checked += 1

    # 6. Unit & regression tests
    suite = unittest.defaultTestLoader.discover(str(ROOT / "tests"), pattern="test_*.py")
    res = unittest.TextTestRunner(verbosity=0).run(suite)
    if not res.wasSuccessful():
        errors.append(f"Unit tests failed: {len(res.failures)} failures, {len(res.errors)} errors")

    inv = discover_inventory()
    inv["sha256_files_verified"] = manifest_checked
    inv["unit_tests_run"] = res.testsRun
    inv["unit_tests_passed"] = res.testsRun - len(res.failures) - len(res.errors)

    return {
        "version": EXPECTED_VERSION,
        "inventory": inv,
        "gates": {
            "VALIDACAO_ESTRUTURAL": "PASS" if not errors else "FAIL",
            "VALIDACAO_NUMERICA": "PASS" if res.wasSuccessful() else "FAIL",
            "VERIFICACAO_NORMATIVA": "PARTIAL_N1_CATALOG_ONLY",
            "AVALIACAO_COMPORTAMENTAL": "NOT_RUN",
            "REVISAO_TECNICA_HUMANA": "NOT_RUN",
        },
        "errors": errors,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", action="store_true", help="Emit machine-readable JSON report")
    args = parser.parse_args()
    report = run_validation()
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        inv = report["inventory"]
        g = report["gates"]
        if report["errors"]:
            print("VALIDATION FAILED:")
            for e in report["errors"]:
                print(f"  - {e}")
            return 1
        print(
            f"VALIDATION SUMMARY (v{report['version']}): "
            f"profiles={inv['profiles']}, modules={inv['modules']}, typologies={inv['typology_files']} files, "
            f"calc_funcs={inv['calc_functions_discovered']}, comp_examples={inv['computational_examples_v2']}, "
            f"distinct_cases={inv['regression_cases_unique']}, sha256_verified={inv['sha256_files_verified']}, "
            f"unit_tests={inv['unit_tests_passed']}/{inv['unit_tests_run']} PASS."
        )
        print(
            f"GATES: ESTRUTURAL={g['VALIDACAO_ESTRUTURAL']} | NUMERICA={g['VALIDACAO_NUMERICA']} | "
            f"NORMATIVA={g['VERIFICACAO_NORMATIVA']} | COMPORTAMENTAL={g['AVALIACAO_COMPORTAMENTAL']} | "
            f"REVISAO_HUMANA={g['REVISAO_TECNICA_HUMANA']}"
        )
    return 0 if not report["errors"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
