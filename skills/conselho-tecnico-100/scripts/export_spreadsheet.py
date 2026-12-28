#!/usr/bin/env python3
"""
conselho100 — Portable Executive Spreadsheet Exporter (.xlsx / .csv).

Generates professionally styled spreadsheets for audit findings, Q&A matrices,
procurement BOMs, and measurement sheets directly inside whatever runtime
executes conselho100. Uses openpyxl when available, with a zero-dependency
UTF-8-BOM semicolon-delimited CSV fallback compatible with Brazilian Excel.
"""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path
from typing import Any

DEFAULT_COLUMNS = [
    "ID",
    "Disciplina",
    "Pergunta_ou_Item",
    "Resposta_Tecnica",
    "Classificacao",
    "Norma_ou_Fonte",
    "Risco_Impacto",
    "Acao_Recomendada",
    "Status",
]


def _write_csv_fallback(output_path: Path, columns: list[str], rows: list[dict[str, Any]]) -> Path:
    csv_path = output_path.with_suffix(".csv")
    with csv_path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=columns, delimiter=";", extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow({c: row.get(c, "") for c in columns})
    return csv_path


def export_report_spreadsheet(
    output_path: str | Path,
    title: str,
    rows: list[dict[str, Any]],
    columns: list[str] | None = None,
    metadata: dict[str, str] | None = None,
) -> dict[str, Any]:
    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    cols = columns or DEFAULT_COLUMNS
    meta = metadata or {}

    try:
        import openpyxl  # type: ignore
        from openpyxl.styles import Alignment, Border, Font, PatternFill, Side  # type: ignore
        from openpyxl.utils import get_column_letter  # type: ignore

        wb = openpyxl.Workbook()
        ws_sum = wb.active
        ws_sum.title = "Resumo_Executivo"

        header_fill = PatternFill("solid", fgColor="0F172A")
        accent_fill = PatternFill("solid", fgColor="E2E8F0")
        zebra_fill = PatternFill("solid", fgColor="F8FAFC")
        crit_fill = PatternFill("solid", fgColor="FEE2E2")
        ok_fill = PatternFill("solid", fgColor="DCFCE7")
        warn_fill = PatternFill("solid", fgColor="FEF3C7")

        thin = Side(style="thin", color="CBD5E1")
        border = Border(left=thin, right=thin, top=thin, bottom=thin)

        # Executive Summary Sheet
        ws_sum["A1"] = title
        ws_sum["A1"].font = Font(name="Calibri", size=14, bold=True, color="FFFFFF")
        ws_sum["A1"].fill = header_fill
        ws_sum.merge_cells("A1:D1")
        ws_sum.row_dimensions[1].height = 28

        summary_items = [
            ("Protocolo", "Conselho Técnico 100 (conselho100)"),
            ("Total de Itens", str(len(rows))),
            ("Limite Profissional", "Apoio técnico preliminar — não substitui ART/RRT nem parecer jurídico (OAB)."),
            *[(k, str(v)) for k, v in meta.items()],
        ]
        for idx, (k, v) in enumerate(summary_items, start=3):
            ws_sum.cell(row=idx, column=1, value=k).font = Font(bold=True)
            ws_sum.cell(row=idx, column=1).fill = accent_fill
            ws_sum.cell(row=idx, column=2, value=v)
            ws_sum.cell(row=idx, column=1).border = border
            ws_sum.cell(row=idx, column=2).border = border
        ws_sum.column_dimensions["A"].width = 24
        ws_sum.column_dimensions["B"].width = 72

        # Main Data Sheet
        ws = wb.create_sheet("Respostas_Auditoria")
        ws.freeze_panes = "A2"
        ws.auto_filter.ref = f"A1:{get_column_letter(len(cols))}{max(len(rows) + 1, 2)}"

        for c_idx, col_name in enumerate(cols, start=1):
            cell = ws.cell(row=1, column=c_idx, value=col_name)
            cell.font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
            cell.fill = header_fill
            cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
            cell.border = border
        ws.row_dimensions[1].height = 26

        for r_idx, row in enumerate(rows, start=2):
            for c_idx, col_name in enumerate(cols, start=1):
                val = row.get(col_name, "")
                cell = ws.cell(row=r_idx, column=c_idx, value=val)
                cell.font = Font(name="Calibri", size=10)
                cell.alignment = Alignment(vertical="top", wrap_text=True)
                cell.border = border
                if r_idx % 2 == 1:
                    cell.fill = zebra_fill
                upper_val = str(val).upper()
                if col_name in ("Status", "Risco_Impacto"):
                    if any(t in upper_val for t in ("CRITIC", "CRÍTIC", "ALTO", "BLOQUE")):
                        cell.fill = crit_fill
                    elif any(t in upper_val for t in ("PASS", "CONFIRM", "OK", "APROV")):
                        cell.fill = ok_fill
                    elif any(t in upper_val for t in ("PENDENT", "MEDIO", "MÉDIO", "ALERT")):
                        cell.fill = warn_fill

        for c_idx, col_name in enumerate(cols, start=1):
            max_len = max([len(str(col_name))] + [len(str(r.get(col_name, ""))) for r in rows])
            ws.column_dimensions[get_column_letter(c_idx)].width = min(max(max_len + 4, 14), 48)

        xlsx_path = out.with_suffix(".xlsx")
        wb.save(xlsx_path)
        return {
            "status": "OK",
            "format": "XLSX",
            "engine": "openpyxl",
            "file": str(xlsx_path),
            "rows_written": len(rows),
        }
    except ImportError:
        csv_path = _write_csv_fallback(out, cols, rows)
        return {
            "status": "OK",
            "format": "CSV_UTF8_BOM",
            "engine": "stdlib_csv_fallback",
            "file": str(csv_path),
            "rows_written": len(rows),
            "note": "openpyxl não instalado; gerado CSV UTF-8-BOM (;) pronto para Excel.",
        }


def main(argv: list[str]) -> int:
    if len(argv) < 3:
        print("Uso: python export_spreadsheet.py <entrada.json> <saida.xlsx>", file=sys.stderr)
        return 2
    payload = json.loads(Path(argv[1]).read_text(encoding="utf-8"))
    res = export_report_spreadsheet(
        output_path=argv[2],
        title=payload.get("title", "Relatório Técnico — Conselho 100"),
        rows=payload.get("rows", []),
        columns=payload.get("columns"),
        metadata=payload.get("metadata"),
    )
    print(json.dumps(res, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
