#!/usr/bin/env python3
"""
conselho100 — Offline Interactive HTML Dashboard Exporter.

Generates a self-contained, zero-CDN, 100% offline interactive HTML dashboard
for engineering audits, Q&A matrices, project diffs, procurement BOMs, and
measurement reports. Supports live search, severity filters, print-to-PDF,
and one-click Brazilian Excel CSV export.
"""

from __future__ import annotations

import html
import json
import sys
import webbrowser
from pathlib import Path
from typing import Any

DEMO_PAYLOAD: dict[str, Any] = {
    "title": "Painel Executivo de Auditoria — Conselho Técnico 100 (Demo)",
    "subtitle": "Cenário sintético demonstrativo · Nível 3 · Normas ABNT, NRs, Projetos e Compras",
    "rows": [
        {
            "ID": "01",
            "Disciplina": "Fundações",
            "Item": "Troca de estaca escavada Ø40 para hélice contínua Ø50 (R00 → R01)",
            "Resposta": "Mudança crítica detectada no diff do projeto. Exigir laudo geotécnico SPT, recálculo de blocos e nova ART.",
            "Classificacao": "FATO DOCUMENTADO",
            "Norma": "ABNT NBR 6122:2022 / NBR 6484:2020",
            "Status": "CRÍTICO",
        },
        {
            "ID": "02",
            "Disciplina": "SST (NRs)",
            "Item": "Escavação de 1,80 m sem escoramento e sem PGR atualizado",
            "Resposta": "Trava legal obrigatória. Paralisar frente de escavação até implantação de escoramento e PGR assinado.",
            "Classificacao": "OBRIGAÇÃO LEGAL",
            "Norma": "NR-18 / NR-01 (MTE)",
            "Status": "CRÍTICO",
        },
        {
            "ID": "03",
            "Disciplina": "Compras (BOM)",
            "Item": "Concreto usinado fck 30 MPa para pilares e vigas",
            "Resposta": "Elementos identificados no modelo IFC, mas volume total pendente de confirmação na prancha executiva.",
            "Classificacao": "PENDÊNCIA DE VALIDAÇÃO",
            "Norma": "ABNT NBR 12655:2022 / NBR 7212:2021",
            "Status": "PENDENTE",
        },
        {
            "ID": "04",
            "Disciplina": "Contratos & Medição",
            "Item": "Conferência de Boletim de Medição #03 e garantia contratual",
            "Resposta": "Critério de medição por preço unitário aderente ao RDO; validar prazo de garantia de 5 anos (CC art. 618).",
            "Classificacao": "CÁLCULO VERIFICADO",
            "Norma": "Código Civil art. 618 / Acórdão TCU 2622/2013",
            "Status": "APROVADO",
        },
    ],
}


def _status_bucket(status: str) -> str:
    s = (status or "").upper()
    if any(k in s for k in ("CRITIC", "CRÍTIC", "ALTO", "BLOQUE")):
        return "CRITICO"
    if any(k in s for k in ("APROV", "PASS", "OK", "CONFIRM")):
        return "APROVADO"
    return "PENDENTE"


def export_dashboard_html(
    output_path: str | Path,
    title: str,
    rows: list[dict[str, Any]],
    subtitle: str = "Relatório Interativo Offline — Conselho Técnico 100",
) -> dict[str, Any]:
    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)

    counts = {"total": len(rows), "CRITICO": 0, "PENDENTE": 0, "APROVADO": 0}
    disciplines: set[str] = set()
    cards_html: list[str] = []

    for r in rows:
        bucket = _status_bucket(str(r.get("Status", "")))
        counts[bucket] += 1
        disc = str(r.get("Disciplina", "Geral"))
        disciplines.add(disc)
        badge_cls = {"CRITICO": "b-crit", "PENDENTE": "b-warn", "APROVADO": "b-ok"}[bucket]
        cards_html.append(
            f'<tr class="data-row" data-bucket="{bucket}" data-disc="{html.escape(disc)}">'
            f"<td><strong>{html.escape(str(r.get('ID', '')))}</strong></td>"
            f"<td>{html.escape(disc)}</td>"
            f"<td><strong>{html.escape(str(r.get('Item', r.get('Pergunta_ou_Item', ''))))}</strong></td>"
            f"<td>{html.escape(str(r.get('Resposta', r.get('Resposta_Tecnica', ''))))}</td>"
            f"<td><code>{html.escape(str(r.get('Norma', r.get('Norma_ou_Fonte', ''))))}</code></td>"
            f'<td><span class="badge {badge_cls}">{html.escape(str(r.get("Status", bucket)))}</span></td>'
            f"</tr>"
        )

    disc_options = "".join(
        f'<option value="{html.escape(d)}">{html.escape(d)}</option>' for d in sorted(disciplines)
    )
    safe_json = json.dumps(rows, ensure_ascii=False).replace("</", "<\\/")

    doc = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{html.escape(title)}</title>
<style>
  :root {{ --bg:#0b1220; --card:#111b2e; --border:#24324d; --text:#f8fafc; --muted:#94a3b8; --accent:#0ea5e9; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; font-family:"Segoe UI",system-ui,sans-serif; background:var(--bg); color:var(--text); padding:24px; }}
  .wrap {{ max-width:1280px; margin:0 auto; }}
  .hero {{ background:linear-gradient(135deg,#0f172a,#1e3a5f); border:1px solid var(--border); border-radius:14px; padding:22px 26px; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:14px; }}
  .hero h1 {{ margin:0 0 4px 0; font-size:20px; }}
  .hero p {{ margin:0; color:#cbd5e1; font-size:13px; }}
  .actions button {{ background:var(--accent); color:#fff; border:none; border-radius:8px; padding:9px 14px; font-weight:600; cursor:pointer; margin-left:8px; }}
  .actions button.sec {{ background:#1e293b; border:1px solid var(--border); }}
  .kpis {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(180px,1fr)); gap:12px; margin:18px 0; }}
  .kpi {{ background:var(--card); border:1px solid var(--border); border-radius:12px; padding:14px 16px; }}
  .kpi .lbl {{ font-size:11px; text-transform:uppercase; color:var(--muted); font-weight:700; }}
  .kpi .val {{ font-size:28px; font-weight:800; margin-top:4px; }}
  .controls {{ display:flex; gap:10px; flex-wrap:wrap; margin-bottom:14px; }}
  .controls input, .controls select {{ background:var(--card); color:var(--text); border:1px solid var(--border); border-radius:8px; padding:8px 12px; font-size:13px; }}
  .controls input {{ flex:1; min-width:220px; }}
  .fbtn {{ background:var(--card); color:var(--text); border:1px solid var(--border); border-radius:8px; padding:8px 12px; cursor:pointer; font-size:12px; font-weight:600; }}
  .fbtn.active {{ background:var(--accent); border-color:var(--accent); }}
  table {{ width:100%; border-collapse:collapse; background:var(--card); border:1px solid var(--border); border-radius:12px; overflow:hidden; font-size:13px; }}
  th, td {{ padding:11px 12px; border-bottom:1px solid var(--border); text-align:left; vertical-align:top; }}
  th {{ background:#0f172a; color:#cbd5e1; font-size:12px; text-transform:uppercase; }}
  code {{ background:#0f172a; padding:2px 5px; border-radius:4px; font-size:11.5px; color:#7dd3fc; }}
  .badge {{ display:inline-block; padding:3px 8px; border-radius:6px; font-size:11px; font-weight:700; }}
  .b-crit {{ background:#7f1d1d; color:#fecaca; }}
  .b-warn {{ background:#78350f; color:#fde68a; }}
  .b-ok {{ background:#14532d; color:#bbf7d0; }}
  .foot {{ margin-top:16px; font-size:12px; color:var(--muted); text-align:center; }}
  @media print {{ body {{ background:#fff; color:#000; }} .controls, .actions {{ display:none; }} table, .kpi {{ border-color:#ccc; background:#fff; color:#000; }} }}
</style>
</head>
<body>
<div class="wrap">
  <div class="hero">
    <div>
      <h1>{html.escape(title)}</h1>
      <p>{html.escape(subtitle)}</p>
    </div>
    <div class="actions">
      <button class="sec" onclick="downloadCSV()">Baixar CSV (Excel)</button>
      <button onclick="window.print()">Imprimir / PDF</button>
    </div>
  </div>
  <div class="kpis">
    <div class="kpi"><div class="lbl">Total de Itens</div><div class="val">{counts['total']}</div></div>
    <div class="kpi"><div class="lbl">Críticos</div><div class="val" style="color:#f87171">{counts['CRITICO']}</div></div>
    <div class="kpi"><div class="lbl">Pendentes / Alertas</div><div class="val" style="color:#fbbf24">{counts['PENDENTE']}</div></div>
    <div class="kpi"><div class="lbl">Aprovados / OK</div><div class="val" style="color:#4ade80">{counts['APROVADO']}</div></div>
  </div>
  <div class="controls">
    <input id="q" type="text" placeholder="Buscar por norma, disciplina, item ou texto..." oninput="applyFilters()" />
    <select id="disc" onchange="applyFilters()"><option value="">Todas as disciplinas</option>{disc_options}</select>
    <button class="fbtn active" onclick="setBucket('ALL', this)">Todos</button>
    <button class="fbtn" onclick="setBucket('CRITICO', this)">Críticos</button>
    <button class="fbtn" onclick="setBucket('PENDENTE', this)">Pendentes</button>
    <button class="fbtn" onclick="setBucket('APROVADO', this)">Aprovados</button>
  </div>
  <table>
    <thead><tr><th>ID</th><th>Disciplina</th><th>Item / Pergunta</th><th>Análise Técnica</th><th>Norma / Fonte</th><th>Status</th></tr></thead>
    <tbody id="tbody">{''.join(cards_html)}</tbody>
  </table>
  <div class="foot">Conselho Técnico 100 · Painel 100% offline · Apoio técnico preliminar — não substitui responsável técnico (ART/RRT) nem advogado (OAB).</div>
</div>
<script>
const ROWS = {safe_json};
let activeBucket = 'ALL';
function setBucket(b, el) {{
  activeBucket = b;
  document.querySelectorAll('.fbtn').forEach(x => x.classList.remove('active'));
  el.classList.add('active');
  applyFilters();
}}
function applyFilters() {{
  const q = document.getElementById('q').value.toLowerCase();
  const d = document.getElementById('disc').value;
  document.querySelectorAll('.data-row').forEach(tr => {{
    const okB = activeBucket === 'ALL' || tr.dataset.bucket === activeBucket;
    const okD = !d || tr.dataset.disc === d;
    const okQ = !q || tr.innerText.toLowerCase().includes(q);
    tr.style.display = (okB && okD && okQ) ? '' : 'none';
  }});
}}
function downloadCSV() {{
  const cols = ['ID','Disciplina','Item','Resposta','Norma','Status'];
  const esc = v => '"' + String(v ?? '').replace(/"/g, '""') + '"';
  const lines = [cols.join(';')].concat(ROWS.map(r => [r.ID,r.Disciplina,r.Item||r.Pergunta_ou_Item,r.Resposta||r.Resposta_Tecnica,r.Norma||r.Norma_ou_Fonte,r.Status].map(esc).join(';')));
  const blob = new Blob(['\\uFEFF' + lines.join('\\n')], {{type:'text/csv;charset=utf-8;'}});
  const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = 'conselho100_relatorio.csv'; a.click();
}}
</script>
</body>
</html>"""

    out.write_text(doc, encoding="utf-8")
    return {"status": "OK", "format": "HTML_OFFLINE_DASHBOARD", "file": str(out), "counts": counts}


def main(argv: list[str]) -> int:
    open_browser = "--open" in argv
    args = [a for a in argv[1:] if a != "--open"]
    if "--demo" in args:
        out_path = Path("conselho100_dashboard_demo.html").resolve()
        res = export_dashboard_html(out_path, DEMO_PAYLOAD["title"], DEMO_PAYLOAD["rows"], DEMO_PAYLOAD["subtitle"])
    elif len(args) >= 2:
        payload = json.loads(Path(args[0]).read_text(encoding="utf-8"))
        res = export_dashboard_html(
            args[1],
            payload.get("title", "Painel Executivo — Conselho Técnico 100"),
            payload.get("rows", []),
            payload.get("subtitle", "Relatório Interativo Offline — Conselho Técnico 100"),
        )
    else:
        print(
            "Uso:\n"
            "  python export_dashboard.py --demo [--open]\n"
            "  python export_dashboard.py <entrada.json> <saida.html> [--open]",
            file=sys.stderr,
        )
        return 2

    if open_browser:
        webbrowser.open(Path(res["file"]).as_uri())
    print(json.dumps(res, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
