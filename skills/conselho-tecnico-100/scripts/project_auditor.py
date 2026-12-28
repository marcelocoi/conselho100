#!/usr/bin/env python3
"""
conselho100 — Deterministic Project File Auditor (PDF, DXF, DWG, IFC).

Zero-dependency pure-Python baseline with optional acceleration if pypdf,
ezdxf, or ifcopenshell are installed. Never fabricates geometry, dimensions,
or quantities; reports exact extracted metadata and explicit limitations.
"""

from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any

DWG_VERSIONS: dict[str, str] = {
    "AC1015": "AutoCAD 2000/2000i/2002",
    "AC1018": "AutoCAD 2004/2005/2006",
    "AC1021": "AutoCAD 2007/2008/2009",
    "AC1024": "AutoCAD 2010/2011/2012",
    "AC1027": "AutoCAD 2013/2014/2015/2016/2017",
    "AC1032": "AutoCAD 2018/2019/2020/2021/2022/2023/2024+",
}

KEY_IFC_ENTITIES = (
    "IFCPROJECT",
    "IFCSITE",
    "IFCBUILDING",
    "IFCBUILDINGSTOREY",
    "IFCWALL",
    "IFCWALLSTANDARDCASE",
    "IFCSLAB",
    "IFCBEAM",
    "IFCCOLUMN",
    "IFCFOOTING",
    "IFCPILE",
    "IFCDOOR",
    "IFCWINDOW",
    "IFCSTAIR",
    "IFCROOF",
    "IFCPIPESEGMENT",
    "IFCDUCTSEGMENT",
    "IFCCABLESEGMENT",
    "IFCFLOWTERMINAL",
    "IFCREINFORCINGBAR",
)


def audit_dxf(path: Path) -> dict[str, Any]:
    raw_text = path.read_text(encoding="utf-8", errors="replace")
    lines = [ln.strip() for ln in raw_text.splitlines()]

    entity_counts: Counter[str] = Counter()
    layers: set[str] = set()
    texts: list[str] = []
    in_entities = False

    i = 0
    n = len(lines)
    while i + 1 < n:
        code = lines[i]
        val = lines[i + 1]
        if code == "2" and val.upper() == "ENTITIES":
            in_entities = True
        elif code == "0" and val.upper() == "ENDSEC" and in_entities:
            in_entities = False
        elif in_entities:
            if code == "0" and val.upper() not in ("SECTION", "ENDSEC", "EOF"):
                entity_counts[val.upper()] += 1
            elif code == "8" and val:
                layers.add(val)
            elif code in ("1", "3") and val and len(texts) < 100:
                texts.append(val)
        i += 2

    alerts: list[str] = []
    if not entity_counts:
        alerts.append("Nenhuma entidade encontrada na seção ENTITIES (verifique se o DXF é ASCII válido).")
    if not layers:
        alerts.append("Nenhum layer identificado na seção ENTITIES.")

    return {
        "format": "DXF",
        "file": str(path),
        "size_bytes": path.stat().st_size,
        "parser": "pure_python_dxf_ascii",
        "layers_count": len(layers),
        "layers": sorted(layers)[:100],
        "entities_total": sum(entity_counts.values()),
        "entity_counts": dict(sorted(entity_counts.items())),
        "sample_texts": texts[:30],
        "alerts": alerts,
    }


def audit_dwg(path: Path) -> dict[str, Any]:
    header = path.read_bytes()[:6].decode("ascii", errors="replace")
    version_name = DWG_VERSIONS.get(header, "Desconhecida / não padrão")
    return {
        "format": "DWG",
        "file": str(path),
        "size_bytes": path.stat().st_size,
        "parser": "dwg_header_inspector",
        "dwg_signature": header,
        "dwg_version": version_name,
        "requires_conversion_or_cad_tool": True,
        "alerts": [
            "DWG é formato binário proprietário. Para auditoria determinística de layers, cotas e textos, "
            "exporte para DXF (ASCII) ou utilize ferramenta CAD conectada (ex.: plugin CAD and Simulation)."
        ],
    }


def audit_ifc(path: Path) -> dict[str, Any]:
    raw_text = path.read_text(encoding="utf-8", errors="replace")
    schema_match = re.search(r"FILE_SCHEMA\s*\(\s*\(\s*'([^']+)'", raw_text, re.IGNORECASE)
    schema = schema_match.group(1) if schema_match else "DESCONHECIDO"

    entity_pattern = re.compile(r"^\s*#\d+\s*=\s*([A-Z0-9_]+)\s*\(", re.MULTILINE | re.IGNORECASE)
    all_counts: Counter[str] = Counter(m.group(1).upper() for m in entity_pattern.finditer(raw_text))
    key_counts = {k: all_counts[k] for k in KEY_IFC_ENTITIES if all_counts.get(k, 0) > 0}

    storey_names = re.findall(
        r"IFCBUILDINGSTOREY\s*\([^,]*,[^,]*,\s*'([^']*)'", raw_text, re.IGNORECASE
    )

    alerts: list[str] = []
    if schema == "DESCONHECIDO":
        alerts.append("FILE_SCHEMA não localizado — confirme se o arquivo é IFC STEP (.ifc) válido.")
    if all_counts.get("IFCBUILDINGSTOREY", 0) == 0:
        alerts.append("Nenhum IfcBuildingStorey identificado (verificar hierarquia espacial do modelo BIM).")

    return {
        "format": "IFC",
        "file": str(path),
        "size_bytes": path.stat().st_size,
        "parser": "pure_python_ifc_step",
        "ifc_schema": schema,
        "total_step_entities": sum(all_counts.values()),
        "key_entities": key_counts,
        "building_storeys": storey_names[:50],
        "alerts": alerts,
    }


def audit_pdf(path: Path) -> dict[str, Any]:
    raw_bytes = path.read_bytes()
    is_pdf = raw_bytes.startswith(b"%PDF-")
    version = raw_bytes[:8].decode("ascii", errors="replace") if is_pdf else "INVÁLIDO"
    page_count_est: int | None = None
    extracted_chars = 0
    parser_used = "pure_python_pdf_header"
    alerts: list[str] = []

    if not is_pdf:
        alerts.append("Assinatura %PDF- ausente — arquivo não parece ser um PDF válido.")
    else:
        try:
            import pypdf  # type: ignore

            reader = pypdf.PdfReader(str(path))
            page_count_est = len(reader.pages)
            extracted_chars = sum(len((p.extract_text() or "")) for p in reader.pages)
            parser_used = "pypdf"
        except Exception:
            page_count_est = len(re.findall(rb"/Type\s*/Page\b", raw_bytes))
            alerts.append(
                "Biblioteca pypdf não instalada; contagem de páginas estimada por estrutura bruta. "
                "Para leitura visual de pranchas/cotas, usar inspeção visual de PDF."
            )

    return {
        "format": "PDF",
        "file": str(path),
        "size_bytes": len(raw_bytes),
        "parser": parser_used,
        "pdf_header": version,
        "page_count": page_count_est,
        "extracted_text_chars": extracted_chars,
        "alerts": alerts,
    }


def audit_project_file(file_path: str | Path) -> dict[str, Any]:
    path = Path(file_path)
    if not path.exists() or not path.is_file():
        raise FileNotFoundError(f"Arquivo não encontrado: {path}")
    ext = path.suffix.lower()
    if ext == ".dxf":
        return audit_dxf(path)
    if ext == ".dwg":
        return audit_dwg(path)
    if ext == ".ifc":
        return audit_ifc(path)
    if ext == ".pdf":
        return audit_pdf(path)
    raise ValueError(f"Extensão não suportada: {ext} (suportados: .pdf, .dxf, .dwg, .ifc)")


FOUNDATION_TERMS = (
    "estaca helice continua",
    "estaca raiz",
    "estaca escavada",
    "estaca pre-moldada",
    "estaca franki",
    "estaca strauss",
    "radier",
    "sapata corrida",
    "sapata isolada",
    "sapata associada",
    "sapata",
    "bloco sobre estacas",
    "tubulao",
)


def _extract_engineering_signals(text: str) -> dict[str, list[str]]:
    import unicodedata

    norm = "".join(
        ch for ch in unicodedata.normalize("NFKD", text.lower()) if not unicodedata.combining(ch)
    )
    diameters = sorted(
        set(re.findall(r"(?:(?:ø|Ø|dn|d=|diam(?:etro)?\.?\s*[:=]?\s*)\s*\d+(?:[.,]\d+)?\s*(?:mm|cm|m)?)", text, re.IGNORECASE))
    )
    cotas = sorted(
        set(re.findall(r"(?:(?:cota|nivel|arrasamento|el\.?|elev\.?)\s*[:=]?\s*[+-]?\d+(?:[.,]\d+)?\s*(?:m|cm|mm)?)", norm, re.IGNORECASE))
    )
    fcks = sorted(set(re.findall(r"fck\s*[:=]?\s*\d+(?:[.,]\d+)?\s*(?:mpa)?", norm, re.IGNORECASE)))
    foundations = sorted({term for term in FOUNDATION_TERMS if term in norm})
    return {
        "diameters": diameters[:50],
        "cotas_niveis": cotas[:50],
        "fck": fcks[:20],
        "foundation_types": foundations,
    }


def _read_text_for_signals(path: Path) -> str:
    ext = path.suffix.lower()
    if ext in (".dxf", ".ifc", ".txt", ".md"):
        return path.read_text(encoding="utf-8", errors="replace")
    if ext == ".pdf":
        try:
            import pypdf  # type: ignore

            reader = pypdf.PdfReader(str(path))
            return "\n".join((p.extract_text() or "") for p in reader.pages)
        except Exception:
            return path.read_bytes().decode("latin-1", errors="ignore")
    return ""


def diff_project_files(old_path: str | Path, new_path: str | Path) -> dict[str, Any]:
    p_old, p_new = Path(old_path), Path(new_path)
    a_old = audit_project_file(p_old)
    a_new = audit_project_file(p_new)

    sig_old = _extract_engineering_signals(_read_text_for_signals(p_old))
    sig_new = _extract_engineering_signals(_read_text_for_signals(p_new))

    signal_diffs: dict[str, dict[str, list[str]]] = {}
    critical_alerts: list[str] = []

    for key in ("foundation_types", "diameters", "cotas_niveis", "fck"):
        old_set, new_set = set(sig_old[key]), set(sig_new[key])
        added = sorted(new_set - old_set)
        removed = sorted(old_set - new_set)
        if added or removed:
            signal_diffs[key] = {"added": added, "removed": removed}
            if key == "foundation_types":
                critical_alerts.append(
                    f"MUDANÇA CRÍTICA DE FUNDAÇÃO: removido={removed}, adicionado={added} — exigir laudo geotécnico, novo cálculo e ART."
                )
            elif key == "diameters":
                critical_alerts.append(
                    f"MUDANÇA DE DIÂMETRO/BITOLA: removido={removed}, adicionado={added} — revisar capacidade estrutural/hidráulica e quantitativo."
                )
            elif key == "cotas_niveis":
                critical_alerts.append(
                    f"MUDANÇA DE COTA/NÍVEL: removido={removed}, adicionado={added} — checar compatibilização arquitetura × estrutura × fundação."
                )
            elif key == "fck":
                critical_alerts.append(
                    f"MUDANÇA DE RESISTÊNCIA (fck): removido={removed}, adicionado={added} — revisar NBR 6118 / NBR 12655 e orçamento."
                )

    structural_diff: dict[str, Any] = {}
    if a_old["format"] == "DXF" and a_new["format"] == "DXF":
        structural_diff["layers_added"] = sorted(set(a_new["layers"]) - set(a_old["layers"]))
        structural_diff["layers_removed"] = sorted(set(a_old["layers"]) - set(a_new["layers"]))
        structural_diff["entities_delta"] = a_new["entities_total"] - a_old["entities_total"]
    elif a_old["format"] == "IFC" and a_new["format"] == "IFC":
        old_ent = a_old["key_entities"]
        new_ent = a_new["key_entities"]
        ent_changes = {}
        for k in sorted(set(old_ent) | set(new_ent)):
            if old_ent.get(k, 0) != new_ent.get(k, 0):
                ent_changes[k] = {"old": old_ent.get(k, 0), "new": new_ent.get(k, 0)}
        structural_diff["ifc_entity_changes"] = ent_changes
        if "IFCPILE" in ent_changes or "IFCFOOTING" in ent_changes:
            critical_alerts.append(
                "ALTERAÇÃO EM ELEMENTOS DE FUNDAÇÃO BIM (IfcPile/IfcFooting) — validar compatibilização e boletim geotécnico."
            )

    return {
        "mode": "DIFF",
        "old_file": str(p_old),
        "new_file": str(p_new),
        "formats": [a_old["format"], a_new["format"]],
        "signal_diffs": signal_diffs,
        "structural_diff": structural_diff,
        "critical_alerts": critical_alerts,
        "cascade_impacts": _compute_cascade_impacts(signal_diffs, structural_diff),
        "impact_level": "CRÍTICO" if critical_alerts else "BAIXO_OU_SEM_DIFERENCA_TEXTUAL",
    }


CASCADE_IMPACT_GRAPH: dict[str, dict[str, Any]] = {
    "foundation_types": {
        "affected_modules": ["M08", "M13", "M05", "M04", "M02", "M26"],
        "affected_disciplines": ["Geotecnia", "Estrutura", "Orçamento/Compras", "Cronograma", "Contratos/ART", "SST (NR-18)"],
        "mandatory_checks": ["Validar SPT/laudo geotécnico", "Recalcular blocos/pilares", "Revisar lista de compras e aditivo/ART"],
    },
    "diameters": {
        "affected_modules": ["M13", "M17", "M05", "M25"],
        "affected_disciplines": ["Estrutura/MEP", "Orçamento/Compras", "Qualidade/FVS"],
        "mandatory_checks": ["Conferir capacidade estrutural ou vazão hidráulica", "Atualizar lista de compras (aço/tubos)"],
    },
    "cotas_niveis": {
        "affected_modules": ["M15", "M13", "M08", "M10", "M25"],
        "affected_disciplines": ["Arquitetura", "Estrutura", "Fundações", "Terraplenagem", "Topografia"],
        "mandatory_checks": ["Compatibilizar nível zero × cota de arrasamento × acessibilidade (NBR 9050)"],
    },
    "fck": {
        "affected_modules": ["M13", "M25", "M05"],
        "affected_disciplines": ["Estrutura (NBR 6118)", "Controle Tecnológico (NBR 12655/7212)", "Orçamento/Compras"],
        "mandatory_checks": ["Atualizar pedido de concreto usinado e plano de moldagem de CPs"],
    },
}


def _compute_cascade_impacts(signal_diffs: dict[str, Any], structural_diff: dict[str, Any]) -> list[dict[str, Any]]:
    impacts: list[dict[str, Any]] = []
    triggered = set(signal_diffs.keys())
    ifc_changes = structural_diff.get("ifc_entity_changes", {})
    if "IFCPILE" in ifc_changes or "IFCFOOTING" in ifc_changes:
        triggered.add("foundation_types")
    for key in sorted(triggered):
        if key in CASCADE_IMPACT_GRAPH:
            impacts.append({"trigger": key, **CASCADE_IMPACT_GRAPH[key]})
    return impacts


REV_PATTERN = re.compile(r"^(?P<base>.+?)[_\-\s]*(?:rev|r|v)(?P<rev>\d+)$", re.IGNORECASE)


def scan_project_folder(folder_path: str | Path) -> dict[str, Any]:
    folder = Path(folder_path)
    if not folder.exists() or not folder.is_dir():
        raise FileNotFoundError(f"Pasta não encontrada: {folder}")

    supported = {".pdf", ".dxf", ".dwg", ".ifc"}
    files = sorted(p for p in folder.rglob("*") if p.is_file() and p.suffix.lower() in supported)

    groups: dict[tuple[str, str], list[tuple[int, Path]]] = {}
    for p in files:
        m = REV_PATTERN.match(p.stem)
        if m:
            base = m.group("base").lower()
            rev_num = int(m.group("rev"))
        else:
            base = p.stem.lower()
            rev_num = -1
        groups.setdefault((base, p.suffix.lower()), []).append((rev_num, p))

    comparisons: list[dict[str, Any]] = []
    obsolete_files: list[str] = []
    for (base, ext), items in sorted(groups.items()):
        items.sort(key=lambda t: (t[0], t[1].name))
        if len(items) >= 2:
            for idx in range(len(items) - 1):
                old_p, new_p = items[idx][1], items[idx + 1][1]
                obsolete_files.append(str(old_p))
                comparisons.append(diff_project_files(old_p, new_p))

    return {
        "mode": "FOLDER_SCAN",
        "folder": str(folder),
        "total_project_files": len(files),
        "revision_groups_with_diffs": len(comparisons),
        "obsolete_revisions_detected": obsolete_files,
        "comparisons": comparisons,
    }


IFC_PROCUREMENT_MAP: dict[str, tuple[str, str, str]] = {
    "IFCFOOTING": ("Fundações", "Concreto estrutural, aço e formas para sapatas/radier", "NBR 6122 / NBR 12655"),
    "IFCPILE": ("Fundações", "Estacas (serviço + concreto/aço conforme tipo)", "NBR 6122"),
    "IFCCOLUMN": ("Estrutura", "Concreto usinado, aço CA-50/60 e formas para pilares", "NBR 6118 / NBR 14931"),
    "IFCBEAM": ("Estrutura", "Concreto usinado, aço CA-50/60 e formas para vigas", "NBR 6118 / NBR 14931"),
    "IFCSLAB": ("Estrutura", "Concreto usinado, aço/tela soldada e escoramento de lajes", "NBR 6118 / NBR 14931"),
    "IFCREINFORCINGBAR": ("Estrutura", "Armadura de aço cortado e dobrado (CA-50/CA-60)", "NBR 6118 / NBR 7480"),
    "IFCWALL": ("Vedação/Alvenaria", "Blocos/tijolos, argamassa de assentamento e revestimento", "NBR 16868 / NBR 15575"),
    "IFCWALLSTANDARDCASE": ("Vedação/Alvenaria", "Blocos/tijolos, argamassa de assentamento e revestimento", "NBR 16868 / NBR 15575"),
    "IFCDOOR": ("Esquadrias", "Portas, batentes, ferragens e fechaduras", "NBR 15575 / NBR 9050"),
    "IFCWINDOW": ("Esquadrias", "Janelas, vidros, perfis e vedação", "NBR 15575"),
    "IFCPIPESEGMENT": ("Hidráulica/MEP", "Tubos, conexões, registros e suportes", "NBR 5626 / NBR 8160"),
    "IFCDUCTSEGMENT": ("HVAC/MEP", "Dutos, isolamento térmico e suportes", "NBR 16401"),
    "IFCCABLESEGMENT": ("Elétrica/MEP", "Cabos, eletrodutos, caixas e proteções", "NBR 5410"),
}


def generate_procurement_bom(file_path: str | Path) -> dict[str, Any]:
    """Generate an anti-hallucination procurement checklist from a project file."""
    path = Path(file_path)
    audit = audit_project_file(path)
    signals = _extract_engineering_signals(_read_text_for_signals(path))

    items: list[dict[str, Any]] = []
    if audit["format"] == "IFC":
        for ent, count in sorted(audit["key_entities"].items()):
            if ent in IFC_PROCUREMENT_MAP:
                disc, desc, norm = IFC_PROCUREMENT_MAP[ent]
                items.append(
                    {
                        "source_entity": ent,
                        "discipline": disc,
                        "procurement_group": desc,
                        "normative_ref": norm,
                        "element_count_detected": count,
                        "purchase_quantity": None,
                        "status": "PENDENTE_DADO_PROJETO",
                        "action_required": "Extrair volumes/áreas/bitolas das pranchas ou Qto/Pset antes de emitir pedido de compra.",
                    }
                )
    elif audit["format"] == "DXF":
        for layer in audit["layers"]:
            items.append(
                {
                    "source_layer": layer,
                    "procurement_group": f"Insumos associados ao layer '{layer}'",
                    "purchase_quantity": None,
                    "status": "PENDENTE_DADO_PROJETO",
                    "action_required": "Confirmar quantitativos na planilha/memorial e quadro de materiais do projeto.",
                }
            )

    return {
        "mode": "PROCUREMENT_BOM",
        "file": str(path),
        "format": audit["format"],
        "detected_specs": signals,
        "procurement_items": items,
        "anti_hallucination_rule": (
            "Quantidades de compra não foram estimadas automaticamente onde faltam volumes/áreas/bitolas. "
            "Liberar ordem de compra somente para itens com status CONFIRMADO_PROJETO."
        ),
    }


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print(
            "Uso:\n"
            "  python project_auditor.py <arquivo.(pdf|dxf|dwg|ifc)>\n"
            "  python project_auditor.py --diff <rev_antiga> <rev_nova>\n"
            "  python project_auditor.py --scan-folder <pasta>\n"
            "  python project_auditor.py --bom <arquivo.(dxf|ifc|pdf)>",
            file=sys.stderr,
        )
        return 2
    try:
        if argv[1] == "--diff" and len(argv) >= 4:
            result = diff_project_files(argv[2], argv[3])
        elif argv[1] == "--scan-folder" and len(argv) >= 3:
            result = scan_project_folder(argv[2])
        elif argv[1] == "--bom" and len(argv) >= 3:
            result = generate_procurement_bom(argv[2])
        else:
            result = audit_project_file(argv[1])
    except Exception as exc:
        print(json.dumps({"error": str(exc)}, ensure_ascii=False, indent=2), file=sys.stderr)
        return 1
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
