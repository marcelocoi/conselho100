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


class TestRegressionV122(unittest.TestCase):
    """TDD reproduction of REG-01 through REG-06 + positive/overflow/convergence tests."""

    def test_reg01_manning_velocity_limit_requires_non_empty_source(self) -> None:
        with self.assertRaises(ValueError):
            verify_calc.manning_trapezoidal(1, 1, 0.65, 0.005, 0.015, v_min=0.75)
        with self.assertRaises(ValueError):
            verify_calc.manning_trapezoidal(1, 1, 0.65, 0.005, 0.015, v_min=0.75, criteria_source="   ")

    def test_reg02_manning_rejects_inverted_near_critical_band(self) -> None:
        with self.assertRaises(ValueError):
            verify_calc.manning_trapezoidal(1, 1, 0.65, 0.005, 0.015, near_critical_band=(2, 1))
        with self.assertRaises(ValueError):
            verify_calc.manning_trapezoidal(1, 1, 0.65, 0.005, 0.015, near_critical_band=(-0.5, 1.1))

    def test_reg03_normal_depth_rejects_non_positive_tolerance(self) -> None:
        with self.assertRaises(ValueError):
            verify_calc.solve_normal_depth_trapezoidal(2.6, 1, 1, 0.005, 0.015, -1)
        with self.assertRaises(ValueError):
            verify_calc.solve_normal_depth_trapezoidal(2.6, 1, 1, 0.005, 0.015, 0.0)

    def test_reg04_normal_depth_tiny_flow_convergence_and_diagnostics(self) -> None:
        diag = verify_calc.solve_normal_depth_trapezoidal_detailed(1e-15, 1, 1, 0.005, 0.015)
        self.assertTrue(diag["converged"])
        self.assertLessEqual(diag["residual_rel"], 1e-6)
        self.assertGreater(diag["iterations"], 0)
        y_n = verify_calc.solve_normal_depth_trapezoidal(1e-15, 1, 1, 0.005, 0.015)
        self.assertAlmostEqual(y_n, diag["y_n_m"], places=12)

    def test_reg05_rational_overflow_rejected(self) -> None:
        with self.assertRaises(ValueError):
            verify_calc.rational_method(1, 1e308, 1e308)

    def test_reg06_delta_cost_negative_base_credit_returns_undefined_pct(self) -> None:
        res = verify_calc.delta_cost(-100, 50)
        self.assertEqual(res["delta_C"], 150.0)
        self.assertIsNone(res["delta_pct"])
        self.assertEqual(res["delta_pct_status"], "INDEFINIDO_BASE_NEGATIVA_CREDITO")

    def test_positive_independent_checks_all_functions(self) -> None:
        self.assertAlmostEqual(verify_calc.rational_method(0.5, 100.0, 18.0)["Q_m3_s_raw"], 2.5, places=6)
        self.assertAlmostEqual(verify_calc.earthwork_cubage(10.0, 20.0, 20.0, 20.0)["V_prismoidal_m3_raw"], 200.0, places=6)
        self.assertAlmostEqual(verify_calc.dry_mass_balance(100.0, 1.5, 1.5, 0.0)["V_fill_compacted_m3_raw"], 100.0, places=6)
        self.assertAlmostEqual(verify_calc.weighted_dmt([50.0, 50.0], [1.0, 3.0])["DMT_km_raw"], 2.0, places=6)
        self.assertEqual(verify_calc.delta_cost(200.0, 150.0)["delta_pct"], -25.0)


if __name__ == "__main__":
    unittest.main()
