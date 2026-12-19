#!/usr/bin/env python3
"""
Unit tests for conselho100 v2.0 Stage 1 Modular Calculation Engine
(structural.py, geotech.py, contracts_cost.py).
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "skills" / "conselho-tecnico-100" / "scripts"))
from calc_engine import contracts_cost, geotech, structural  # noqa: E402


class TestStructuralEngine(unittest.TestCase):
    def test_elu_normal_combination(self) -> None:
        res = structural.elu_normal_combination(100.0, 50.0)
        self.assertAlmostEqual(res["F_d"], 210.0, places=4)
        with self.assertRaises(ValueError):
            structural.elu_normal_combination(100.0, 50.0, gamma_g=-1.4)

    def test_rc_beam_flexure_rect(self) -> None:
        res = structural.rc_beam_flexure_rect(m_d_knm=120.0, b_m=0.20, d_m=0.45, f_ck_mpa=30.0)
        self.assertTrue(res["ductility_ok_le_045"])
        self.assertGreater(res["A_s_cm2"], 6.0)
        with self.assertRaises(ValueError):
            structural.rc_beam_flexure_rect(120.0, 0.20, 0.45, f_ck_mpa=60.0)  # outside Group I

    def test_rc_beam_shear_model1(self) -> None:
        res = structural.rc_beam_shear_model1(v_sd_kn=110.0, b_w_m=0.20, d_m=0.45, f_ck_mpa=30.0)
        self.assertTrue(res["strut_ok"])
        self.assertGreater(res["V_Rd2_kN"], 110.0)

    def test_rc_column_slenderness(self) -> None:
        res = structural.rc_column_slenderness(l_e_m=3.0, h_m=0.25)
        self.assertAlmostEqual(res["lambda"], 41.57, places=2)
        self.assertEqual(res["classification"], "pilar_medianamente_esbelto_2a_ordem_obrigatoria")


class TestGeotechEngine(unittest.TestCase):
    def test_rankine_earth_pressure(self) -> None:
        res = geotech.rankine_earth_pressure(30.0)
        self.assertAlmostEqual(res["Ka"], 0.3333, places=3)
        self.assertAlmostEqual(res["Kp"], 3.0, places=3)
        with self.assertRaises(ValueError):
            geotech.rankine_earth_pressure(0.0)

    def test_retaining_wall_stability(self) -> None:
        res = geotech.retaining_wall_stability(
            w_kn_m=220.0, x_w_m=1.40, pa_h_kn_m=60.0, y_pa_m=1.33, base_b_m=2.60, mu=0.55, q_adm_kpa=200.0
        )
        self.assertTrue(res["sliding_ok"])
        self.assertTrue(res["overturning_ok"])
        self.assertTrue(res["middle_third_ok"])
        self.assertTrue(res["bearing_ok"])

    def test_shallow_foundation_terzaghi(self) -> None:
        res = geotech.shallow_foundation_terzaghi(
            c_kpa=15.0, gamma_kn_m3=18.0, d_f_m=1.5, b_m=2.0, nc=30.14, nq=18.4, n_gamma=15.1, fs=3.0, shape="square"
        )
        self.assertGreater(res["q_adm_kPa"], 300.0)

    def test_infinite_slope_fs(self) -> None:
        res = geotech.infinite_slope_fs(c_eff_kpa=10.0, phi_eff_deg=30.0, gamma_kn_m3=18.0, z_m=2.0, beta_deg=25.0, ru=0.0)
        self.assertGreater(res["FS"], 1.5)


class TestContractsCostEngine(unittest.TestCase):
    def test_evm_metrics(self) -> None:
        res = contracts_cost.evm_metrics(bac=1000000.0, pv=500000.0, ev=450000.0, ac=500000.0)
        self.assertAlmostEqual(res["CPI"], 0.9, places=4)
        self.assertAlmostEqual(res["SPI"], 0.9, places=4)
        self.assertAlmostEqual(res["EAC"], 1111111.11, places=2)

    def test_bdi_tcu_2622(self) -> None:
        res = contracts_cost.bdi_tcu_2622(ac=0.04, s=0.008, r=0.0127, g=0.005, df=0.0123, l=0.074, t=0.0865)
        self.assertAlmostEqual(res["BDI_pct"], 26.86, places=1)

    def test_price_adjustment_index(self) -> None:
        res = contracts_cost.price_adjustment_index(p0=100000.0, i0=200.0, i1=215.0)
        self.assertEqual(res["R_value"], 7500.0)
        self.assertEqual(res["P1_value"], 107500.0)

    def test_prolongation_cost(self) -> None:
        res = contracts_cost.prolongation_cost(daily_indirect_cost=3500.0, excusable_compensable_days=20, mitigation_credit=10000.0)
        self.assertEqual(res["net_quantum"], 60000.0)


if __name__ == "__main__":
    unittest.main()
