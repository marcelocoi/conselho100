#!/usr/bin/env python3
"""
TDD Test Suite for scripts/verify_calc.py (conselho100 v1.2.1).
Covers the 8 audit failures, NaN/Inf/type validation, physical domain checks,
hydraulic regime vs alert separation, and internal precision preservation.
"""

from __future__ import annotations

import math
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import verify_calc  # noqa: E402


class TestAuditEightFailures(unittest.TestCase):
    """Exact reproduction of the 8 numerical failures found in external audit."""

    def test_01_rational_c_above_physical_range(self) -> None:
        with self.assertRaises(ValueError):
            verify_calc.rational_method(1.5, 120, 12)

    def test_02_rational_c_negative(self) -> None:
        with self.assertRaises(ValueError):
            verify_calc.rational_method(-0.5, 120, 12)

    def test_03_manning_zero_roughness(self) -> None:
        with self.assertRaises(ValueError):
            verify_calc.manning_trapezoidal(1, 1, 0.65, 0.005, 0)

    def test_04_earthwork_negative_length(self) -> None:
        with self.assertRaises(ValueError):
            verify_calc.earthwork_cubage(-20, 42, 48, 58)

    def test_05_dry_mass_loss_above_one(self) -> None:
        with self.assertRaises(ValueError):
            verify_calc.dry_mass_balance(100, 1.6, 1.8, 1.2)

    def test_06_weighted_dmt_zero_denominator(self) -> None:
        with self.assertRaises(ValueError):
            verify_calc.weighted_dmt([0, 0], [1, 2])

    def test_07_weighted_dmt_negative_volume(self) -> None:
        with self.assertRaises(ValueError):
            verify_calc.weighted_dmt([10, -5], [1, 2])

    def test_08_delta_cost_zero_base_returns_undefined_pct(self) -> None:
        res = verify_calc.delta_cost(0, 100)
        self.assertEqual(res["delta_C"], 100.0)
        self.assertIsNone(res["delta_pct"])
        self.assertEqual(res["delta_pct_status"], "INDEFINIDO_BASE_NULA")


class TestNumericalHardening(unittest.TestCase):
    """Additional domain, finiteness, type, and precision tests."""

    def test_rejects_nan_and_inf(self) -> None:
        for bad in (float("nan"), float("inf"), float("-inf")):
            with self.assertRaises(ValueError):
                verify_calc.rational_method(0.65, bad, 12.0)
            with self.assertRaises(ValueError):
                verify_calc.manning_trapezoidal(1.0, 1.0, 0.65, bad, 0.015)
            with self.assertRaises(ValueError):
                verify_calc.delta_cost(bad, 100.0)

    def test_rejects_booleans_and_strings(self) -> None:
        with self.assertRaises(TypeError):
            verify_calc.rational_method(True, 120, 12)  # type: ignore[arg-type]
        with self.assertRaises(TypeError):
            verify_calc.earthwork_cubage("20", 42, 48, 58)  # type: ignore[arg-type]

    def test_manning_separates_physical_regime_from_configurable_alerts(self) -> None:
        res = verify_calc.manning_trapezoidal(
            b_m=1.0, z=1.0, y_m=0.65, slope=0.005, n=0.015,
            v_min=0.75, v_max=4.50, criteria_source="DNIT IPR-724 (concreto)"
        )
        self.assertEqual(res["physical_regime"], "supercritico")
        self.assertIn("near_critical_alert", res)
        self.assertEqual(res["criteria_source"], "DNIT IPR-724 (concreto)")
        self.assertAlmostEqual(res["Q_cap_m3_s_raw"], 2.6424, places=3)

    def test_manning_no_universal_velocity_limits_without_source(self) -> None:
        res = verify_calc.manning_trapezoidal(b_m=1.0, z=1.0, y_m=0.65, slope=0.005, n=0.015)
        self.assertIsNone(res["velocity_ok"])

    def test_normal_depth_solver(self) -> None:
        y_n = verify_calc.solve_normal_depth_trapezoidal(
            q_m3_s=2.60, b_m=1.20, z=1.0, slope=0.0025, n=0.015
        )
        check = verify_calc.manning_trapezoidal(b_m=1.20, z=1.0, y_m=y_n, slope=0.0025, n=0.015)
        self.assertTrue(math.isclose(check["Q_cap_m3_s_raw"], 2.60, rel_tol=1e-4))


if __name__ == "__main__":
    unittest.main()
