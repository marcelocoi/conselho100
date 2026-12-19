#!/usr/bin/env python3
"""
Complete Unit Test Suite for conselho100 v2.0 Modular Calculation Engine (60 routines).
Covers positive results, domain boundaries, and invalid input rejection.
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "skills" / "conselho-tecnico-100" / "scripts"))
from calc_engine import (  # noqa: E402
    contracts_cost,
    electrical_hvac,
    geotech,
    hydraulics_sanitation,
    structural,
    transport_paving,
)


class TestAllSixtyRoutines(unittest.TestCase):
    def test_structural_12_routines(self) -> None:
        self.assertAlmostEqual(structural.elu_normal_combination(100, 50)["F_d"], 210.0)
        self.assertTrue(structural.rc_beam_flexure_rect(120, 0.20, 0.45, 30)["ductility_ok_le_045"])
        self.assertTrue(structural.rc_beam_shear_model1(110, 0.20, 0.45, 30)["strut_ok"])
        self.assertAlmostEqual(structural.rc_column_slenderness(3.0, 0.25)["lambda"], 41.57, places=2)
        self.assertGreater(structural.rc_punching_shear_stress(450, 2.8, 0.18)["tau_Sd_MPa"], 0.8)
        self.assertGreater(structural.rc_slab_deflection_immediate(12, 5.0, 30672, 0.0005)["deflection_mm"], 0.0)
        self.assertGreater(structural.rc_anchorage_length_basic(16, 434.78, 3.1)["l_b_mm"], 500.0)
        self.assertAlmostEqual(structural.rc_min_reinforcement_beam(0.20, 0.50, 0.15)["A_s_min_cm2"], 1.5)
        self.assertGreater(structural.steel_tension_yield_rupture(25, 20, 250, 400)["Nt_Rd_kN"], 500.0)
        self.assertGreater(structural.steel_compression_euler(200000, 4500, 4.5)["N_e_kN"], 4000.0)
        self.assertGreater(structural.wind_dynamic_pressure_nbr6123(40, 1.0, 0.98, 1.0)["q_Pa"], 900.0)
        self.assertAlmostEqual(structural.prestress_loss_elastic_shortening(6.0, 8.5)["delta_sigma_p_MPa"], 51.0)
        with self.assertRaises(ValueError):
            structural.rc_beam_flexure_rect(120, 0.20, 0.45, 60.0)

    def test_geotech_10_routines(self) -> None:
        self.assertAlmostEqual(geotech.rankine_earth_pressure(30)["Ka"], 0.3333, places=3)
        self.assertTrue(geotech.retaining_wall_stability(220, 1.4, 60, 1.33, 2.6, 0.55, 200)["sliding_ok"])
        self.assertAlmostEqual(geotech.shallow_foundation_terzaghi(15, 18, 1.5, 2.0, 30.14, 18.4, 15.1, 3.0, "square")["q_adm_kPa"], 433.99, places=1)
        self.assertGreater(geotech.infinite_slope_fs(10, 30, 18, 2.0, 25.0, 0.0)["FS"], 1.5)
        self.assertGreater(geotech.elastic_settlement_shallow(180, 2.0, 25000, 0.30, 0.88)["settlement_mm"], 10.0)
        self.assertGreater(geotech.consolidation_settlement_1d(4.0, 1.2, 0.35, 60, 45)["settlement_mm"], 100.0)
        self.assertGreater(geotech.pile_capacity_static_alpha(0.5, 14, 1800, 45, 2.0)["R_adm_kN"], 600.0)
        self.assertGreater(geotech.anchored_wall_tieback_force(250, 15)["T_axial_kN"], 250.0)
        self.assertGreater(geotech.soil_nailing_pullout_capacity(0.10, 6.0, 85, 2.0)["T_adm_kN"], 75.0)
        self.assertAlmostEqual(geotech.darcy_seepage_flow(1e-4, 0.25, 12.0)["Q_m3_s"], 0.0003, places=5)
        with self.assertRaises(ValueError):
            geotech.rankine_earth_pressure(0.0)

    def test_hydraulics_sanitation_10_routines(self) -> None:
        self.assertGreater(hydraulics_sanitation.darcy_weisbach_headloss(0.02, 500, 0.20, 1.5)["hf_m"], 5.0)
        self.assertGreater(hydraulics_sanitation.hazen_williams_headloss(0.025, 800, 0.15, 130)["hf_m"], 10.0)
        self.assertAlmostEqual(hydraulics_sanitation.pump_power_kw(0.04, 35, 0.72)["power_kW"], 19.068, places=2)
        self.assertEqual(hydraulics_sanitation.water_reservoir_volume(300, 200, 1.5)["volume_m3"], 90.0)
        self.assertEqual(hydraulics_sanitation.stormwater_detention_volume(1.8, 0.6, 30)["volume_m3"], 2160.0)
        self.assertGreater(hydraulics_sanitation.pipe_velocity_continuity(0.12, 0.30)["velocity_m_s"], 1.5)
        self.assertGreater(hydraulics_sanitation.froude_rectangular(1.8, 1.2)["froude"], 0.5)
        self.assertGreater(hydraulics_sanitation.specific_energy_open_channel(1.0, 2.2)["E_m"], 1.2)
        self.assertGreater(hydraulics_sanitation.sewage_flow_nbr9649(1200, 180)["Q_L_s"], 3.0)
        self.assertGreater(hydraulics_sanitation.rainwater_harvest_nbr15527(120, 2000)["volume_m3"], 150.0)

    def test_transport_paving_8_routines(self) -> None:
        self.assertGreater(transport_paving.traffic_esal_n_number(1200, 10, 2.5)["N_esal"], 5e6)
        self.assertGreater(transport_paving.cbr_pavement_thickness_dnit(1e7, 8.0)["H_total_cm"], 40.0)
        self.assertAlmostEqual(transport_paving.asphalt_mass_tonnage(10000, 0.05, 2.42)["mass_t"], 1210.0)
        self.assertAlmostEqual(transport_paving.vertical_curve_k_value(180, 6.0)["K_m_per_pct"], 30.0)
        self.assertGreater(transport_paving.horizontal_curve_min_radius(80, 0.08, 0.14)["R_min_m"], 200.0)
        self.assertGreater(transport_paving.stopping_sight_distance(80)["DVP_m"], 120.0)
        self.assertGreater(transport_paving.bridge_impact_factor_nbr7188(25)["CIV"], 1.2)
        self.assertEqual(transport_paving.earthwork_swell_shrinkage(5000, 1.25)["V_loose_m3"], 6250.0)

    def test_electrical_hvac_10_routines(self) -> None:
        self.assertAlmostEqual(electrical_hvac.three_phase_current(75, 380, 0.92)["I_A"], 123.859, places=2)
        self.assertAlmostEqual(electrical_hvac.voltage_drop_three_phase_pct(120, 80, 0.387, 0.08, 380, 0.92)["delta_V_pct"], 1.694, places=2)
        self.assertGreater(electrical_hvac.power_factor_capacitor_kvar(200, 0.78, 0.92)["Q_c_kVAr"], 70.0)
        self.assertAlmostEqual(electrical_hvac.transformer_loading_pct(385, 500)["loading_pct"], 77.0)
        self.assertGreater(electrical_hvac.short_circuit_symmetrical_ka(750, 380, 5.0)["I_cc_kA"], 20.0)
        self.assertGreater(electrical_hvac.thermal_load_sensible_kw(3.5, 1.005, 8.0)["Q_kW"], 25.0)
        self.assertEqual(electrical_hvac.air_change_rate_flow_m3_h(180, 12)["Q_m3_h"], 2160.0)
        self.assertAlmostEqual(electrical_hvac.duct_velocity_m_s(5400, 0.25)["velocity_m_s"], 6.0)
        self.assertAlmostEqual(electrical_hvac.chiller_cop_eer(350, 70)["COP"], 5.0)
        self.assertGreaterEqual(electrical_hvac.illumination_lumen_method(300, 1500, 18000)["fixtures_ceil"], 45)

    def test_contracts_cost_10_routines(self) -> None:
        self.assertAlmostEqual(contracts_cost.evm_metrics(1000000, 500000, 450000, 500000)["CPI"], 0.9)
        self.assertAlmostEqual(contracts_cost.bdi_tcu_2622(0.04, 0.008, 0.0127, 0.005, 0.0123, 0.074, 0.0865)["BDI_pct"], 26.86, places=1)
        self.assertEqual(contracts_cost.price_adjustment_index(100000, 200, 215)["R_value"], 7500.0)
        self.assertEqual(contracts_cost.prolongation_cost(3500, 20, 10000)["net_quantum"], 60000.0)
        self.assertGreater(contracts_cost.npv_cashflow(0.12, [-1000000, 350000, 450000, 550000])["NPV"], 50000.0)
        self.assertAlmostEqual(contracts_cost.payback_simple_years(450000, 112500)["years"], 4.0)
        self.assertEqual(contracts_cost.working_capital_need(900000, 45, 20)["NCG"], 750000.0)
        self.assertGreater(contracts_cost.measured_mile_productivity_loss(12.0, 8.5, 2040.0)["loss_hours"], 60.0)
        self.assertTrue(contracts_cost.cpm_activity_float(10, 25, 10, 25)["is_critical"])
        self.assertLess(contracts_cost.learning_curve_wright(400.0, 10, 0.88)["T_n_hours"], 300.0)


if __name__ == "__main__":
    unittest.main()
