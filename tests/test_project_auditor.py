#!/usr/bin/env python3
"""Unit tests for skills/conselho-tecnico-100/scripts/project_auditor.py."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "skills" / "conselho-tecnico-100" / "scripts"))
import project_auditor  # noqa: E402


class TestProjectAuditor(unittest.TestCase):
    def test_audit_dxf_ascii(self) -> None:
        dxf_content = "\n".join(
            [
                "0", "SECTION", "2", "ENTITIES",
                "0", "LINE", "8", "ESTRUTURA_VIGAS",
                "0", "LWPOLYLINE", "8", "ARQ_PAREDES",
                "0", "TEXT", "8", "CARIMBO", "1", "PRANCHA EST-01 REV R02",
                "0", "ENDSEC", "0", "EOF",
            ]
        )
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "planta.dxf"
            p.write_text(dxf_content, encoding="utf-8")
            res = project_auditor.audit_project_file(p)
            self.assertEqual(res["format"], "DXF")
            self.assertEqual(res["layers_count"], 3)
            self.assertEqual(res["entities_total"], 3)
            self.assertEqual(res["entity_counts"]["LINE"], 1)
            self.assertIn("PRANCHA EST-01 REV R02", res["sample_texts"])
            self.assertEqual(res["alerts"], [])

    def test_audit_dwg_header(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "projeto.dwg"
            p.write_bytes(b"AC1032\x00\x00\x00\x00")
            res = project_auditor.audit_project_file(p)
            self.assertEqual(res["format"], "DWG")
            self.assertEqual(res["dwg_signature"], "AC1032")
            self.assertTrue(res["requires_conversion_or_cad_tool"])
            self.assertGreaterEqual(len(res["alerts"]), 1)

    def test_audit_ifc_step(self) -> None:
        ifc_content = "\n".join(
            [
                "ISO-10303-21;",
                "HEADER;",
                "FILE_SCHEMA(('IFC4'));",
                "ENDSEC;",
                "DATA;",
                "#1=IFCPROJECT('001',#2,'Edificio Teste',$,$,$,$,$,$);",
                "#10=IFCBUILDINGSTOREY('010',#2,'Pavimento Terreo',$,$,$,$,$,.ELEMENT.,0.0);",
                "#20=IFCBEAM('020',#2,'V101',$,$,$,$,$);",
                "#21=IFCCOLUMN('021',#2,'P101',$,$,$,$,$);",
                "#22=IFCWALL('022',#2,'W101',$,$,$,$,$);",
                "ENDSEC;",
                "END-ISO-10303-21;",
            ]
        )
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "modelo.ifc"
            p.write_text(ifc_content, encoding="utf-8")
            res = project_auditor.audit_project_file(p)
            self.assertEqual(res["format"], "IFC")
            self.assertEqual(res["ifc_schema"], "IFC4")
            self.assertEqual(res["key_entities"]["IFCBEAM"], 1)
            self.assertEqual(res["key_entities"]["IFCCOLUMN"], 1)
            self.assertEqual(res["building_storeys"], ["Pavimento Terreo"])
            self.assertEqual(res["alerts"], [])

    def test_audit_pdf_header(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "prancha.pdf"
            p.write_bytes(b"%PDF-1.7\n1 0 obj << /Type /Page >> endobj\n%%EOF\n")
            res = project_auditor.audit_project_file(p)
            self.assertEqual(res["format"], "PDF")
            self.assertEqual(res["pdf_header"], "%PDF-1.7")
            self.assertGreaterEqual(res["page_count"], 1)

    def test_unsupported_extension_raises(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "nota.txt"
            p.write_text("oi", encoding="utf-8")
            with self.assertRaises(ValueError):
                project_auditor.audit_project_file(p)

    def test_diff_dxf_detects_foundation_diameter_and_cota_changes(self) -> None:
        dxf_r00 = "\n".join(
            [
                "0", "SECTION", "2", "ENTITIES",
                "0", "TEXT", "8", "FUNDACAO", "1", "ESTACA ESCAVADA Ø40cm COTA=-1.50m fck=25MPa",
                "0", "ENDSEC", "0", "EOF",
            ]
        )
        dxf_r01 = "\n".join(
            [
                "0", "SECTION", "2", "ENTITIES",
                "0", "TEXT", "8", "FUNDACAO", "1", "ESTACA HELICE CONTINUA Ø50cm COTA=-2.10m fck=30MPa",
                "0", "ENDSEC", "0", "EOF",
            ]
        )
        with tempfile.TemporaryDirectory() as tmp:
            p0 = Path(tmp) / "EST-01_R00.dxf"
            p1 = Path(tmp) / "EST-01_R01.dxf"
            p0.write_text(dxf_r00, encoding="utf-8")
            p1.write_text(dxf_r01, encoding="utf-8")
            diff = project_auditor.diff_project_files(p0, p1)
            self.assertEqual(diff["impact_level"], "CRÍTICO")
            self.assertIn("foundation_types", diff["signal_diffs"])
            self.assertIn("diameters", diff["signal_diffs"])
            self.assertIn("cotas_niveis", diff["signal_diffs"])
            self.assertIn("fck", diff["signal_diffs"])

            scan = project_auditor.scan_project_folder(tmp)
            self.assertEqual(scan["revision_groups_with_diffs"], 1)
            self.assertEqual(len(scan["obsolete_revisions_detected"]), 1)

    def test_diff_ifc_detects_foundation_entity_change(self) -> None:
        ifc_r00 = "ISO-10303-21;\nHEADER;\nFILE_SCHEMA(('IFC4'));\nENDSEC;\nDATA;\n#1=IFCPILE('1',#2,'E1',$,$,$,$,$);\nENDSEC;\n"
        ifc_r01 = "ISO-10303-21;\nHEADER;\nFILE_SCHEMA(('IFC4'));\nENDSEC;\nDATA;\n#1=IFCFOOTING('1',#2,'R1',$,$,$,$,$);\nENDSEC;\n"
        with tempfile.TemporaryDirectory() as tmp:
            p0 = Path(tmp) / "MOD_R00.ifc"
            p1 = Path(tmp) / "MOD_R01.ifc"
            p0.write_text(ifc_r00, encoding="utf-8")
            p1.write_text(ifc_r01, encoding="utf-8")
            diff = project_auditor.diff_project_files(p0, p1)
            self.assertEqual(diff["impact_level"], "CRÍTICO")
            self.assertIn("IFCPILE", diff["structural_diff"]["ifc_entity_changes"])
            self.assertIn("IFCFOOTING", diff["structural_diff"]["ifc_entity_changes"])

    def test_generate_procurement_bom_is_anti_hallucination(self) -> None:
        ifc_content = (
            "ISO-10303-21;\nHEADER;\nFILE_SCHEMA(('IFC4'));\nENDSEC;\nDATA;\n"
            "#1=IFCBUILDINGSTOREY('1',#2,'Terreo',$,$,$,$,$,.ELEMENT.,0.0);\n"
            "#2=IFCCOLUMN('2',#2,'P1',$,$,$,$,$);\n"
            "#3=IFCBEAM('3',#2,'V1',$,$,$,$,$);\n"
            "#4=IFCPIPESEGMENT('4',#2,'T1',$,$,$,$,$);\nENDSEC;\n"
        )
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "obra.ifc"
            p.write_text(ifc_content, encoding="utf-8")
            bom = project_auditor.generate_procurement_bom(p)
            self.assertEqual(bom["mode"], "PROCUREMENT_BOM")
            self.assertEqual(len(bom["procurement_items"]), 3)
            for item in bom["procurement_items"]:
                self.assertIsNone(item["purchase_quantity"])
                self.assertEqual(item["status"], "PENDENTE_DADO_PROJETO")


if __name__ == "__main__":
    unittest.main()
