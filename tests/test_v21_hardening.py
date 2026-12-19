#!/usr/bin/env python3
"""
TDD Regression Suite for Third-Audit Defects (Section 7.3) + Independent Analytical Cross-Checks.
"""

from __future__ import annotations

import math
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "skills" / "conselho-tecnico-100" / "scripts"))
from calc_engine import contracts_cost, geotech, structural  # noqa: E402
import router  # noqa: E402


class TestRouterIntegration(unittest.TestCase):
    def test_retaining_wall_routing(self) -> None:
        r = router.route_request("Auditar muro de arrimo de 4m com drenagem")
        self.assertFalse(r["ambiguous_fallback"])
        for m in ("M08", "M09", "M11", "M13"):
            self.assertIn(m, r["selected_modules"])
        self.assertIn("geotech", r["selected_calc_modules"])

    def test_claim_routing(self) -> None:
        r = router.route_request("Pleito por alteração de projeto e prolongamento")
        self.assertIn("M02", r["selected_modules"])
        self.assertIn("M03", r["selected_modules"])
        self.assertIn("contracts_cost", r["selected_calc_modules"])

    def test_ambiguous_fallback(self) -> None:
        r = router.route_request("Preciso de ajuda geral")
        self.assertTrue(r["ambiguous_fallback"])
        self.assertEqual(r["selected_modules"], ["M01", "M30"])


class TestThirdAuditDefects(unittest.TestCase):
    """Exact reproduction of the 7 numerical defects from Section 7.3."""

    def test_01_shear_rejects_zero_gamma_c(self) -> None:
        with self.assertRaises(ValueError):
            structural.rc_beam_shear_model1(110.0, 0.20, 0.45, 30.0, gamma_c=0.0)

    def test_02_shear_rejects_negative_steel_strength(self) -> None:
        with self.assertRaises(ValueError):
            structural.rc_beam_shear_model1(110.0, 0.20, 0.45, 30.0, f_ywk_mpa=-500.0)

    def test_03_shear_distinguishes_calc_vs_min_reinforcement(self) -> None:
        res = structural.rc_beam_shear_model1(50.0, 0.20, 0.45, 30.0)
        self.assertIn("A_sw_calc_over_s_cm2_m", res)
        self.assertIn("A_sw_min_over_s_cm2_m", res)
        self.assertIn("A_sw_adopted_over_s_cm2_m", res)
        self.assertEqual(res["A_sw_calc_over_s_cm2_m"], 0.0)
        self.assertGreater(res["A_sw_min_over_s_cm2_m"], 0.0)
        self.assertEqual(res["A_sw_adopted_over_s_cm2_m"], res["A_sw_min_over_s_cm2_m"])

    def test_04_retaining_wall_rejects_negative_min_safety_factors(self) -> None:
        with self.assertRaises(ValueError):
            geotech.retaining_wall_stability(220, 1.4, 60, 1.33, 2.6, 0.55, 200, fs_slide_min=-1.5)
        with self.assertRaises(ValueError):
            geotech.retaining_wall_stability(220, 1.4, 60, 1.33, 2.6, 0.55, 200, fs_overturn_min=-2.0)

    def test_05_retaining_wall_rejects_incompatible_geometry_xw_gt_b(self) -> None:
        with self.assertRaises(ValueError):
            geotech.retaining_wall_stability(220, 3.5, 60, 1.33, 2.6, 0.55, 200)

    def test_06_prolongation_cost_rejects_overflow(self) -> None:
        with self.assertRaises(ValueError):
            contracts_cost.prolongation_cost(1e308, 10.0)

    def test_07_cpm_rejects_mismatched_durations_and_classifies_negative_float(self) -> None:
        with self.assertRaises(ValueError):
            contracts_cost.cpm_activity_float(0, 10, 5, 20)  # dur 10 != dur 15
        neg = contracts_cost.cpm_activity_float(10, 20, 5, 15)
        self.assertEqual(neg["total_float"], -5.0)
        self.assertEqual(neg["float_status"], "folga_negativa_atraso")
        self.assertTrue(neg["is_critical"])


class TestFourthAuditAdversarialDefects(unittest.TestCase):
    """Exact reproduction of the 3 adversarial numerical defects from the 4th audit."""

    def test_adv01_retaining_wall_overflow_no_nan(self) -> None:
        with self.assertRaises(ValueError):
            geotech.retaining_wall_stability(1e308, 2.0, 1e308, 2.0, 3.0, 0.5, 200.0)

    def test_adv02_beam_flexure_underflow_no_zero_division(self) -> None:
        with self.assertRaises(ValueError):
            structural.rc_beam_flexure_rect(120.0, 1e-200, 1e-200, 30.0)

    def test_adv03_beam_flexure_tiny_gamma_c_no_false_ductility(self) -> None:
        with self.assertRaises(ValueError):
            structural.rc_beam_flexure_rect(120.0, 0.20, 0.45, 30.0, 500.0, 1e-310, 1.15)

    def test_adv04_router_six_fourth_audit_queries(self) -> None:
        queries = [
            "Projeto residencial unifamiliar",
            "Dimensionar sapata isolada",
            "Inspeção de impermeabilização de cobertura",
            "Plano de prevenção de incêndio hospitalar",
            "Auditoria de soldagem industrial",
            "Medição de obra e glosa",
        ]
        for q in queries:
            with self.subTest(query=q):
                r = router.route_request(q)
                self.assertFalse(r["ambiguous_fallback"], f"Fallback on: {q}")


class TestIndependentAnalyticalVerification(unittest.TestCase):
    """Independent analytical / physical-property checks (NOT reusing the same function)."""

    def test_rankine_ka_times_kp_equals_one(self) -> None:
        """Mathematical invariant: Ka * Kp == 1.0 for all 0 < phi < 60."""
        for phi in (15.0, 25.0, 30.0, 38.0, 45.0):
            res = geotech.rankine_earth_pressure(phi)
            self.assertAlmostEqual(res["Ka"] * res["Kp"], 1.0, places=3)

    def test_beam_flexure_equilibrium_check(self) -> None:
        """Independent equilibrium check: T_s = A_s * f_yd == M_d / z, plus ductility boundary."""
        md = 120.0
        res = structural.rc_beam_flexure_rect(md, 0.20, 0.45, 30.0)
        self.assertGreater(res["x_over_d"], 0.0)
        fyd_kpa = (500.0 / 1.15) * 1000.0
        ts_kn = (res["A_s_cm2_raw"] * 1e-4) * fyd_kpa
        self.assertTrue(math.isclose(ts_kn * res["z_m"], md, rel_tol=1e-3))
        # High moment -> x/d > 0.45 must fail ductility check
        high_m = structural.rc_beam_flexure_rect(260.0, 0.20, 0.45, 30.0)
        self.assertGreater(high_m["x_over_d"], 0.45)
        self.assertFalse(high_m["ductility_ok_le_045"])

    def test_automated_ref_memories_numerical_consistency(self) -> None:
        """Automated check that REF-01 and REF-07 markdown numbers match calc_engine outputs."""
        ref01 = (ROOT / "examples" / "reference" / "REF-01.md").read_text(encoding="utf-8")
        r1_d42 = structural.rc_beam_flexure_rect(120.0, 0.20, 0.42, 30.0)
        r1_c25 = structural.rc_beam_flexure_rect(120.0, 0.20, 0.45, 25.0)
        self.assertIn(f"{r1_d42['A_s_cm2']:.2f}".replace(".", ","), ref01)
        self.assertIn(f"{r1_c25['A_s_cm2']:.2f}".replace(".", ","), ref01)

        ref07 = (ROOT / "examples" / "reference" / "REF-07.md").read_text(encoding="utf-8")
        y_pa = (50.0 * (4.0 / 3.0) + 10.0 * 2.0) / 60.0
        r7 = geotech.retaining_wall_stability(220.0, 1.40, 60.0, y_pa, 2.60, 0.55, 200.0)
        self.assertIn(f"{r7['FS_overturning']:.3f}".replace(".", ","), ref07)
        self.assertIn(f"{r7['sigma_max_kPa']:.2f}".replace(".", ","), ref07)


if __name__ == "__main__":
    unittest.main()
