#!/usr/bin/env python3
"""
Real Mutation Testing Runner for conselho100 calc_engine (Section 36/37).
Applies controlled engineering mutations in a temporary isolated copy of the
repository and runs unittest to measure the real killed-mutant score.
"""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

MUTANTS: list[tuple[str, str, str, str]] = [
    ("M01_flexure_sign", "skills/conselho-tecnico-100/scripts/calc_engine/structural.py", "1.0 - 2.0 * k_md / 0.85", "1.0 + 2.0 * k_md / 0.85"),
    ("M02_flexure_ductility", "skills/conselho-tecnico-100/scripts/calc_engine/structural.py", "x_over_d <= 0.45", "x_over_d <= 0.90"),
    ("M03_shear_gamma_check", "skills/conselho-tecnico-100/scripts/calc_engine/structural.py", "if fywk <= 0.0 or gc <= 0.0 or gs <= 0.0:", "if False:"),
    ("M04_shear_min_reinf", "skills/conselho-tecnico-100/scripts/calc_engine/structural.py", "asw_adopted = max(asw_calc_cm2_m, asw_min_cm2_m)", "asw_adopted = asw_calc_cm2_m"),
    ("M05_rankine_ka", "skills/conselho-tecnico-100/scripts/calc_engine/geotech.py", "math.radians(45.0) - rad / 2.0", "math.radians(45.0) + rad / 2.0"),
    ("M06_wall_xw_check", "skills/conselho-tecnico-100/scripts/calc_engine/geotech.py", "if xw > b:", "if False:"),
    ("M07_wall_fs_min_check", "skills/conselho-tecnico-100/scripts/calc_engine/geotech.py", "if fs_s_min <= 1.0 or fs_o_min <= 1.0:", "if False:"),
    ("M08_cpm_dur_check", "skills/conselho-tecnico-100/scripts/calc_engine/contracts_cost.py", "if not math.isclose(dur_early, dur_late, rel_tol=1e-6, abs_tol=1e-6):", "if False:"),
    ("M09_prolongation_mit", "skills/conselho-tecnico-100/scripts/calc_engine/contracts_cost.py", "net = max(0.0, gross - mit)", "net = max(0.0, gross + mit)"),
    ("M10_bdi_denom", "skills/conselho-tecnico-100/scripts/calc_engine/contracts_cost.py", "(1.0 - t_v)", "(1.0 + t_v)"),
]


def main() -> int:
    killed = 0
    survived: list[str] = []
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td) / "repo"
        shutil.copytree(ROOT / "skills", tmp / "skills")
        shutil.copytree(ROOT / "tests", tmp / "tests")
        shutil.copytree(ROOT / "scripts", tmp / "scripts")

        for mid, rel, old, new in MUTANTS:
            target = tmp / rel
            orig = target.read_text(encoding="utf-8")
            assert old in orig, f"Pattern not found for {mid} in {rel}"
            target.write_text(orig.replace(old, new, 1), encoding="utf-8")
            proc = subprocess.run(
                [sys.executable, "-m", "unittest", "discover", "-s", str(tmp / "tests"), "-p", "test_*.py"],
                capture_output=True,
                text=True,
                cwd=str(tmp),
            )
            target.write_text(orig, encoding="utf-8")
            if proc.returncode != 0:
                killed += 1
            else:
                survived.append(mid)

    score = (killed / len(MUTANTS)) * 100.0
    print(f"MUTATION TESTING RESULT: {killed}/{len(MUTANTS)} mutants killed (score = {score:.1f}%).")
    if survived:
        print(f"Survived mutants: {survived}")
    return 0 if score >= 85.0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
