#!/usr/bin/env python3
"""Unit tests for skills/conselho-tecnico-100/scripts/export_spreadsheet.py."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "skills" / "conselho-tecnico-100" / "scripts"))
import export_spreadsheet  # noqa: E402


class TestExportSpreadsheet(unittest.TestCase):
    def test_export_report_spreadsheet_creates_valid_file(self) -> None:
        rows = [
            {
                "ID": "01",
                "Disciplina": "Fundações",
                "Pergunta_ou_Item": "Sondagem SPT obrigatória?",
                "Resposta_Tecnica": "Sim, conforme ABNT NBR 6122 e NBR 6484.",
                "Classificacao": "FATO DOCUMENTADO",
                "Norma_ou_Fonte": "ABNT NBR 6122:2022",
                "Risco_Impacto": "ALTO",
                "Acao_Recomendada": "Contratar campanha SPT antes do projeto executivo.",
                "Status": "PENDENTE_DADO_PROJETO",
            }
        ]
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "respostas_conselho.xlsx"
            res = export_spreadsheet.export_report_spreadsheet(
                output_path=out,
                title="Matriz de Respostas — Teste",
                rows=rows,
                metadata={"Obra": "Cenário Fictício"},
            )
            self.assertEqual(res["status"], "OK")
            self.assertEqual(res["rows_written"], 1)
            self.assertTrue(Path(res["file"]).exists())
            self.assertGreater(Path(res["file"]).stat().st_size, 0)


if __name__ == "__main__":
    unittest.main()
