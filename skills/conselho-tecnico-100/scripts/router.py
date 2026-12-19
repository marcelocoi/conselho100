#!/usr/bin/env python3
"""
conselho100 (v2.1.0-rc.1) — Deterministic Multidisciplinary Technical Router.
Routes requests to modules (M01..M30), typologies, and calc_engine submodules
using progressive disclosure without loading the entire library.
"""

from __future__ import annotations

import json
import sys
from typing import Any

ROUTE_RULES: list[tuple[tuple[str, ...], dict[str, Any]]] = [
    (
        ("muro de arrimo", "contenc", "contenç", "talude", "encosta", "tirante", "solo grampeado"),
        {
            "modules": ["M08", "M09", "M11", "M13", "M25", "M26"],
            "typology_file": "typologies/03-infraestrutura-obras-especiais.md",
            "calc_modules": ["geotech", "structural"],
        },
    ),
    (
        ("pleito", "atraso", "reajuste", "reequilibrio", "reequilíbrio", "contrato", "aditivo", "prolongamento", "measured mile"),
        {
            "modules": ["M02", "M03", "M04", "M05"],
            "typology_file": None,
            "calc_modules": ["contracts_cost"],
        },
    ),
    (
        ("viga", "pilar", "laje", "concreto", "puncao", "punção", "protens", "estrutura"),
        {
            "modules": ["M13", "M08", "M25", "M26"],
            "typology_file": "typologies/01-edificacoes-institucionais.md",
            "calc_modules": ["structural"],
        },
    ),
    (
        ("drenagem", "manning", "racional", "froude", "bacia", "esgoto", "adutora", "bomba", "saneamento"),
        {
            "modules": ["M11", "M17", "M25"],
            "typology_file": "typologies/04-saneamento-hidricas.md",
            "calc_modules": ["hydraulics_sanitation"],
        },
    ),
    (
        ("paviment", "rodovia", "cbuq", "asfalto", "terraplenagem", "dmt", "ponte", "viaduto"),
        {
            "modules": ["M10", "M12", "M22", "M25"],
            "typology_file": "typologies/03-infraestrutura-obras-especiais.md",
            "calc_modules": ["transport_paving"],
        },
    ),
    (
        ("eletrica", "elétrica", "subestacao", "subestação", "curto-circuito", "hvac", "chiller", "ar condicionado"),
        {
            "modules": ["M18", "M20", "M26", "M29"],
            "typology_file": "typologies/02-industrial-energia.md",
            "calc_modules": ["electrical_hvac"],
        },
    ),
]


def route_request(query: str) -> dict[str, Any]:
    """Select modules, typology file, and calc_engine submodules for a request."""
    q = (query or "").lower()
    modules: list[str] = []
    typologies: list[str] = []
    calcs: list[str] = []

    for keywords, target in ROUTE_RULES:
        if any(k in q for k in keywords):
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
