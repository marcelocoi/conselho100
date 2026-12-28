#!/usr/bin/env python3
"""Unit tests for doctor.py, project_memory.py, and cascade impact graph."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "skills" / "conselho-tecnico-100" / "scripts"))
import doctor  # noqa: E402
import project_auditor  # noqa: E402
import project_memory  # noqa: E402


class TestV23Capabilities(unittest.TestCase):
    def test_doctor_is_healthy_and_read_only(self) -> None:
        rep = doctor.run_doctor()
        self.assertEqual(rep["status"], "HEALTHY")
        self.assertTrue(rep["read_only"])
        self.assertEqual(rep["missing_core_files"], [])

    def test_project_memory_isolated_vault(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            data = project_memory.init_vault(tmp, "Obra Ficticia 01")
            self.assertEqual(data["project_label"], "Obra Ficticia 01")
            updated = project_memory.record_entry(tmp, "decisions", "Aprovada troca para radier com laudo SPT", "RFI-01")
            self.assertEqual(len(updated["decisions"]), 1)
            self.assertTrue((Path(tmp) / ".conselho100" / "memoria_obra.json").exists())

    def test_cascade_impact_graph_on_foundation_change(self) -> None:
        ifc0 = "ISO-10303-21;\nHEADER;\nFILE_SCHEMA(('IFC4'));\nENDSEC;\nDATA;\n#1=IFCPILE('1',#2,'E1',$,$,$,$,$);\nENDSEC;\n"
        ifc1 = "ISO-10303-21;\nHEADER;\nFILE_SCHEMA(('IFC4'));\nENDSEC;\nDATA;\n#1=IFCFOOTING('1',#2,'R1',$,$,$,$,$);\nENDSEC;\n"
        with tempfile.TemporaryDirectory() as tmp:
            p0, p1 = Path(tmp) / "A_R00.ifc", Path(tmp) / "A_R01.ifc"
            p0.write_text(ifc0, encoding="utf-8")
            p1.write_text(ifc1, encoding="utf-8")
            diff = project_auditor.diff_project_files(p0, p1)
            self.assertTrue(any(c["trigger"] == "foundation_types" for c in diff["cascade_impacts"]))


if __name__ == "__main__":
    unittest.main()
