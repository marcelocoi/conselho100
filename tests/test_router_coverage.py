#!/usr/bin/env python3
"""
60 End-User Routing Tests for conselho100 router.py.
Prevents false ambiguous fallbacks across all 30 modules and 20 typologies,
with and without Portuguese accents.
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "skills" / "conselho-tecnico-100" / "scripts"))
import router  # noqa: E402

ROUTING_CASES: list[tuple[str, str]] = [
    # Foundations & Geotech (10)
    ("Fundação de edificação de 100 andares com estacas profundas", "M08"),
    ("Fundacao de edificacao de 100 andares sem acento", "M08"),
    ("Troca de estacas por radier em prédio residencial", "M08"),
    ("Dimensionamento preliminar de sapata quadrada", "M08"),
    ("Análise de sondagem SPT e nível d'água", "M08"),
    ("Recalque diferencial em bloco sobre estacas", "M08"),
    ("Muro de arrimo de 4m com drenagem", "M09"),
    ("Cortina atirantada e solo grampeado em encosta", "M09"),
    ("Estabilidade de talude em escavação profunda", "M09"),
    ("Contenção em gabião na margem de córrego", "M09"),
    # Structures & Buildings (10)
    ("Viga de concreto armado 20x50 à flexão e cisalhamento", "M13"),
    ("Pilar esbelto de concreto com análise de segunda ordem", "M13"),
    ("Punção em laje lisa protendida", "M13"),
    ("Pressão dinâmica de vento em torre alta", "M13"),
    ("Galpão industrial em estrutura metálica NBR 8800", "M14"),
    ("Montagem de estrutura pré-moldada de concreto", "M14"),
    ("Ligação parafusada e solda em treliça de aço", "M14"),
    ("Projeto hospitalar com acessibilidade e fachada", "M15"),
    ("Impermeabilização de laje de cobertura em condomínio", "M16"),
    ("Edifício comercial de múltiplos pavimentos", "M15"),
    # Hydraulics & Sanitation (8)
    ("Drenagem pluvial pelo Método Racional e Manning", "M11"),
    ("Verificação de Froude em canal de concreto", "M11"),
    ("Rede de esgoto sanitário para loteamento", "M17"),
    ("Dimensionamento de adutora e conjunto motor-bomba", "M17"),
    ("Estação de tratamento de água ETA e reservatório", "M17"),
    ("Estação de tratamento de esgoto ETE", "M17"),
    ("Aproveitamento de água pluvial em escola", "M11"),
    ("Auditoria de segurança de barragem", "M24"),
    # Transport, Paving & Special Works (8)
    ("Terraplenagem cubagem prismoidal e DMT ponderada", "M10"),
    ("Dimensionamento de pavimento flexível CBR e Número N", "M12"),
    ("Massa de CBUQ e asfalto para rodovia", "M12"),
    ("Ponte rodoviária em concreto com coeficiente de impacto", "M22"),
    ("Inspeção de viaduto e passarela urbana", "M22"),
    ("Via permanente de ferrovia e metrô", "M23"),
    ("Pista de aeroporto e cais de porto", "M23"),
    ("Escavação de túnel rodoviário", "M23"),
    # Electrical, HVAC, Fire & Industrial (8)
    ("Queda de tensão em alimentador elétrico trifásico", "M18"),
    ("Curto-circuito em transformador de subestação", "M18"),
    ("Sistema de SPDA e aterramento elétrico", "M18"),
    ("Sistema de combate a incêndio com sprinklers e hidrantes", "M19"),
    ("Carga térmica HVAC e eficiência de chiller", "M20"),
    ("Renovação de ar condicionado em sala hospitalar", "M20"),
    ("Planta industrial com HAZOP e vaso de pressão NR-13", "M21"),
    ("Retrofit e recuperação estrutural de patologia", "M28"),
    # Contracts, Costs & Planning (10)
    ("Pleito por alteração de projeto e prolongamento", "M03"),
    ("Reajuste anual de contrato pela Lei 14.133", "M02"),
    ("Reequilíbrio econômico-financeiro de aditivo", "M02"),
    ("Cálculo de BDI e orçamento SINAPI SICRO", "M05"),
    ("Indicadores EVM CPI e SPI de obra", "M05"),
    ("Análise de cronograma CPM e caminho crítico", "M04"),
    ("Perda de produtividade pelo método Measured Mile", "M03"),
    ("Auditoria de medição de obra pública", "M05"),
    ("Administração de contrato FIDIC EPC", "M02"),
    ("Atraso concorrente em cronograma contratual", "M03"),
    # Cross-cutting: SST, Environment, BIM, Quality (6)
    ("Escavação acima de 1,25m sem escoramento NR-18", "M26"),
    ("Trabalho em altura NR-35 e segurança do trabalho", "M26"),
    ("Licenciamento ambiental de bota-fora", "M27"),
    ("Compatibilização BIM em modelo IFC", "M07"),
    ("Levantamento topográfico e controle de qualidade RNC", "M25"),
    ("Plano de ensaios laboratoriais e rastreabilidade", "M25"),
]


class TestRouter60EndUserCases(unittest.TestCase):
    def test_count_is_at_least_50(self) -> None:
        self.assertGreaterEqual(len(ROUTING_CASES), 60)

    def test_all_60_end_user_queries_route_without_ambiguous_fallback(self) -> None:
        for query, expected_module in ROUTING_CASES:
            with self.subTest(query=query):
                res = router.route_request(query)
                self.assertFalse(res["ambiguous_fallback"], f"Unexpected fallback for: {query}")
                self.assertIn(expected_module, res["selected_modules"], f"Missing {expected_module} for: {query}")

    def test_truly_ambiguous_queries_use_fallback(self) -> None:
        for query in ("", "Preciso de ajuda geral", "Bom dia"):
            res = router.route_request(query)
            self.assertTrue(res["ambiguous_fallback"])
            self.assertEqual(res["selected_modules"], ["M01", "M30"])

    def test_fifth_audit_short_acronym_and_new_disciplines(self) -> None:
        # "Detalhamento de esquadrias" MUST route to M15/M16 (NOT hydraulics via 'eta')
        esq = router.route_request("Detalhamento de esquadrias")
        self.assertFalse(esq["ambiguous_fallback"])
        self.assertIn("M15", esq["selected_modules"])
        self.assertNotIn("M17", esq["selected_modules"])

        for q, exp in (
            ("Projeto de gás combustível", "M17"),
            ("Análise de acústica", "M15"),
            ("Elevadores", "M15"),
            ("Fiscalização de pintura", "M15"),
            ("Projeto de água quente", "M17"),
            ("Alvenaria estrutural NBR 16868", "M13"),
            ("Controle tecnológico de concreto usinado NBR 12655", "M13"),
            ("Reforma de apartamento NBR 16280", "M28"),
            ("Inspeção predial NBR 16747", "M28"),
            ("Revestimento cerâmico de fachada NBR 13755", "M16"),
            ("Desempenho térmico NBR 15220 e NBR 15575", "M15"),
            ("Elaboração de PGR e GRO NR-01 na obra", "M26"),
            ("Controle de EPI com CA válido NR-06", "M26"),
            ("Trabalho em espaço confinado NR-33 com PET", "M26"),
            ("Laudo de insalubridade NR-15 e periculosidade NR-16", "M26"),
            ("Condições sanitárias de canteiro de obra NR-24", "M26"),
            ("Conferência de boletim de medição com glosa e retenção", "M05"),
            ("Garantia de 5 anos em empreitada pelo Código Civil art 618", "M02"),
            ("Reclamação de vício oculto pelo CDC em reforma", "M02"),
            ("Auditoria de jogo de planilha e sobrepreço TCU", "M05"),
            ("Avaliação de custos unitários CUB NBR 12721", "M05"),
            ("Auditoria de prancha em DWG e DXF com carimbo", "M07"),
            ("Leitura de projeto e clash detection em modelo IFC", "M07"),
            ("Gerar lista de materiais para setor de compras e suprimentos", "M05"),
            ("Checklist FVS e manual do proprietário NBR 14037", "M05"),
        ):
            with self.subTest(query=q):
                r = router.route_request(q)
                self.assertFalse(r["ambiguous_fallback"], f"Fallback on: {q}")
                self.assertIn(exp, r["selected_modules"])


if __name__ == "__main__":
    unittest.main()
