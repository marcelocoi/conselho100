#!/usr/bin/env python3
"""
conselho100 — Deterministic Multidisciplinary Technical Router.
Uses normalized text + word-boundary regex (\b...\b) for short acronyms
(eta, ete, cpi, spi, bdi, cpm, bim, ifc, sst, spt, dmt, cbr, rnc) to prevent
false substring matches (e.g., 'eta' inside 'detalhamento').
"""

from __future__ import annotations

import json
import re
import sys
import unicodedata
from typing import Any


def _norm(text: str) -> str:
    nfkd = unicodedata.normalize("NFKD", (text or "").lower())
    return "".join(ch for ch in nfkd if not unicodedata.combining(ch))


# Tuple of (exact_word_terms, substring_terms, target)
ROUTE_RULES: list[tuple[tuple[str, ...], tuple[str, ...], dict[str, Any]]] = [
    (
        ("spt", "cptu"),
        ("fundac", "estaca", "radier", "sapata", "bloco sobre", "sondagem", "recalque", "tubulao", "geotecn"),
        {
            "modules": ["M08", "M13", "M25", "M26"],
            "typology_file": "typologies/01-edificacoes-institucionais.md",
            "calc_modules": ["geotech", "structural"],
        },
    ),
    (
        (),
        ("muro de arrimo", "contenc", "talude", "encosta", "tirante", "solo grampeado", "cortina", "gabiao", "estaca-prancha", "escavac"),
        {
            "modules": ["M08", "M09", "M11", "M13", "M25", "M26"],
            "typology_file": "typologies/03-infraestrutura-obras-especiais.md",
            "calc_modules": ["geotech", "structural"],
        },
    ),
    (
        (),
        ("viga", "pilar", "laje", "concreto", "puncao", "protens", "estrutur", "vento", "estabilidade global", "alvenaria", "armadura", "nbr 16868", "nbr 12655", "nbr 14931", "nbr 7212", "controle tecnologico", "concreto usinado"),
        {
            "modules": ["M13", "M08", "M25", "M26"],
            "typology_file": "typologies/01-edificacoes-institucionais.md",
            "calc_modules": ["structural"],
        },
    ),
    (
        ("aco",),
        ("metalic", "galpao", "pre-moldad", "madeira", "flambagem", "solda", "ligacao parafusada"),
        {
            "modules": ["M14", "M13", "M25", "M26"],
            "typology_file": "typologies/02-industrial-energia.md",
            "calc_modules": ["structural"],
        },
    ),
    (
        (),
        ("edific", "andar", "pavimento", "predio", "torre", "residenc", "condominio", "hospital", "escola", "universidade", "acessibilidade", "fachada", "impermeabiliz", "esquadria", "pintura", "acustica", "elevador", "revestimento", "ceramica", "desempenho termico", "nbr 15575", "nbr 15220", "nbr 9574", "nbr 13753", "nbr 13755", "nbr 16636"),
        {
            "modules": ["M15", "M16", "M13", "M08"],
            "typology_file": "typologies/01-edificacoes-institucionais.md",
            "calc_modules": ["structural", "geotech"],
        },
    ),
    (
        ("eta", "ete"),
        ("drenagem", "manning", "racional", "froude", "bacia", "esgoto", "adutora", "bomba", "saneamento", "agua fria", "agua quente", "agua pluvial", "reservatorio", "barragem", "gas combustivel", "instalacao de gas"),
        {
            "modules": ["M11", "M17", "M24", "M25"],
            "typology_file": "typologies/04-saneamento-hidricas.md",
            "calc_modules": ["hydraulics_sanitation"],
        },
    ),
    (
        ("dmt", "cbr", "cbuq"),
        ("paviment", "rodovia", "asfalto", "terraplenagem", "cubagem", "ponte", "viaduto", "passarela", "ferrovia", "metro", "aeroporto", "porto", "tunel"),
        {
            "modules": ["M10", "M12", "M22", "M23", "M25"],
            "typology_file": "typologies/03-infraestrutura-obras-especiais.md",
            "calc_modules": ["transport_paving"],
        },
    ),
    (
        ("hvac", "spda"),
        ("eletric", "subestac", "curto-circuito", "chiller", "ar condicionado", "aterramento", "transformador", "iluminac", "incendio", "sprinkler", "hidrante"),
        {
            "modules": ["M18", "M19", "M20", "M26", "M29"],
            "typology_file": "typologies/02-industrial-energia.md",
            "calc_modules": ["electrical_hvac"],
        },
    ),
    (
        ("hazop",),
        ("industrial", "planta", "tubulac", "nr-13", "caldeira", "vaso de pressao", "comissionamento", "retrofit", "patologia", "recuperacao", "reforma", "nbr 16280", "inspecao predial", "nbr 16747"),
        {
            "modules": ["M21", "M28", "M29", "M26"],
            "typology_file": "typologies/02-industrial-energia.md",
            "calc_modules": ["structural", "electrical_hvac"],
        },
    ),
    (
        ("bdi", "evm", "cpi", "spi", "cpm", "fidic", "nec", "incc", "ipca", "cdc", "tcu", "cub", "rfq", "fvs"),
        ("pleito", "atraso", "reajuste", "reequilibrio", "contrato", "aditivo", "prolongamento", "measured mile", "sinapi", "sicro", "orcamento", "medicao", "boletim de medicao", "glosa", "retencao", "cronograma", "lei 14.133", "codigo civil", "empreitada", "art 618", "vicio oculto", "juridico", "pericia", "jogo de planilha", "sobrepreco", "nbr 12721", "lista de materiais", "bill of materials", "compras", "suprimentos", "cotacao", "insumos", "lead time", "recebimento de material", "manual do proprietario", "nbr 14037"),
        {
            "modules": ["M02", "M03", "M04", "M05"],
            "typology_file": None,
            "calc_modules": ["contracts_cost"],
        },
    ),
    (
        ("sst", "bim", "ifc", "rnc", "pgr", "gro", "epi", "pcmso", "aso", "dwg", "dxf", "bcf"),
        ("nr-01", "nr-06", "nr-07", "nr-09", "nr-10", "nr-11", "nr-12", "nr-15", "nr-16", "nr-18", "nr-23", "nr-24", "nr-26", "nr-33", "nr-35", "seguranca do trabalho", "espaco confinado", "trabalho em altura", "andaime", "linha de vida", "insalubridade", "periculosidade", "meio ambiente", "licenciamento", "topografia", "qualidade", "ensaio", "prancha", "planta baixa", "carimbo", "clash", "compatibilizacao", "leitura de projeto", "pdf de projeto", "comparar versoes", "diferenca de revisao", "nuvem de revisao", "as-built"),
        {
            "modules": ["M07", "M25", "M26", "M27", "M30"],
            "typology_file": None,
            "calc_modules": [],
        },
    ),
]


def _matches(q: str, exact_words: tuple[str, ...], substrings: tuple[str, ...]) -> bool:
    for w in exact_words:
        if re.search(rf"\b{re.escape(w)}\b", q):
            return True
    return any(s in q for s in substrings)


def route_request(query: str) -> dict[str, Any]:
    """Select modules, typology file, and calc_engine submodules for a request."""
    q = _norm(query)
    modules: list[str] = []
    typologies: list[str] = []
    calcs: list[str] = []

    for exact_words, substrings, target in ROUTE_RULES:
        if _matches(q, exact_words, substrings):
            for m in target["modules"]:
                if m not in modules:
                    modules.append(m)
            if target["typology_file"] and target["typology_file"] not in typologies:
                typologies.append(target["typology_file"])
            for c in target["calc_modules"]:
                if c not in calcs:
                    calcs.append(c)

    ambiguous = len(modules) == 0
    if ambiguous:
        modules = ["M01", "M30"]

    return {
        "ambiguous_fallback": ambiguous,
        "mandatory_profiles": ["#91", "#92", "#98", "#99"],
        "selected_modules": modules,
        "selected_typology_files": typologies,
        "selected_calc_modules": calcs,
    }


if __name__ == "__main__":
    text = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else ""
    print(json.dumps(route_request(text), indent=2, ensure_ascii=False))
