#!/usr/bin/env python3
"""Unit tests for skills/conselho-tecnico-100/scripts/export_dashboard.py."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "skills" / "conselho-tecnico-100" / "scripts"))
import export_dashboard  # noqa: E402


class TestExportDashboard(unittest.TestCase):
    def test_export_dashboard_offline_and_escapes_html(self) -> None:
        rows = [
            {
                "ID": "01",
                "Disciplina": "Fundações",
                "Item": "Teste <script>alert(1)</script>",
                "Resposta": "OK",
                "Norma": "NBR 6122",
                "Status": "CRÍTICO",
            }
        ]
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "painel.html"
            res = export_dashboard.export_dashboard_html(out, "Painel Teste", rows)
            self.assertEqual(res["status"], "OK")
            self.assertEqual(res["counts"]["CRITICO"], 1)
            html_text = out.read_text(encoding="utf-8")
            self.assertNotIn("https://cdn", html_text)
            self.assertNotIn("<script>alert(1)</script>", html_text)
            self.assertIn("&lt;script&gt;alert(1)&lt;/script&gt;", html_text)


if __name__ == "__main__":
    unittest.main()
