# Matriz Comparativa — Top 30 Normas ABNT NBR da Construção Civil (`conselho100`)

**Data da auditoria:** 2026-12-27 | **Branch:** `feat/v2.2-abnt-nr-contracts-ux` | **Fase:** Fase 1  
**Escopo:** Comparação entre as 30 normas ABNT NBR mais utilizadas na construção civil brasileira e a cobertura atual do `conselho100` (`docs/normative-register.csv`, módulos `M01`–`M30`, `router.py` e `calc_engine/`).

> **Nota de direitos autorais:** As normas ABNT NBR são protegidas por direitos autorais. Este documento registra exclusivamente identificadores públicos, escopos técnicos, mapeamento de módulos e estado de cobertura, **sem reproduzir texto normativo integral**.

---

## Resumo Executivo do Gap Analysis

| Indicador | Antes da Fase 1 | Após a Fase 1 |
|---|---|---|
| Normas da lista Top 30 no `normative-register.csv` | 22/30 (sendo 2 agrupadas) | **30/30 (todas individualizadas)** |
| Normas totalmente ausentes adicionadas | 8 ausentes | **0 ausentes (8 adicionadas)** |
| Cobertura de roteamento determinístico (`router.py`) | Parcial para reformas, revestimentos, controle de concreto e desempenho térmico | **100% roteadas com testes automatizados** |

---

## Matriz Comparativa Completa (Top 30 ABNT NBR)

| # | Norma ABNT | Tema / Escopo Principal | Status Anterior | Ação na Fase 1 | Módulos `conselho100` | Motor de Cálculo (`calc_engine`) |
|---|---|---|---|---|---|---|
| 01 | **NBR 6118:2023 (+Em.1/2026)** | Projeto de estruturas de concreto | Coberta (N1) | Mantida | `M13`, `M25`, `M26` | `structural.py` |
| 02 | **NBR 8681:2025** | Ações e segurança nas estruturas (ELU/ELS) | Coberta (N1) | Mantida | `M13`, `M14`, `M22` | `structural.py` |
| 03 | **NBR 6120:2019** | Ações para cálculo de estruturas de edificações | Coberta (N1) | Mantida | `M13`, `M15` | `structural.py` |
| 04 | **NBR 6122:2022** | Projeto e execução de fundações | Coberta (N1) | Mantida | `M08`, `M13`, `M25` | `geotech.py` |
| 05 | **NBR 6123:2023** | Forças devidas ao vento em edificações | Parcial (N0) | Mantida e vinculada | `M13`, `M14` | `structural.py` |
| 06 | **NBR 6484:2020** | Solo — Sondagem de simples reconhecimento (SPT) | Coberta (N0) | Mantida | `M08`, `M25` | `geotech.py` |
| 07 | **NBR 7182:2016** | Solo — Ensaio de compactação | Coberta (N0) | Mantida | `M10`, `M25` | `verify_calc.py` |
| 08 | **NBR 11682:2009** | Estabilidade de encostas | Coberta (N0) | Mantida | `M09`, `M08` | `geotech.py` |
| 09 | **NBR 8800:2024** | Projeto de estruturas de aço e mistas | Parcial (N0) | Mantida | `M14`, `M13` | `structural.py` |
| 10 | **NBR 9062:2017** | Estruturas de concreto pré-moldado | Parcial (N0) | Mantida | `M14`, `M13` | `structural.py` |
| 11 | **NBR 16868-1/2/3:2020** | Alvenaria estrutural (projeto, execução e ensaios) | **Ausente** | **Adicionada ao registro + `router.py`** | `M13`, `M15`, `M25` | Verificação preliminar (`M13`) |
| 12 | **NBR 12655:2022** | Concreto — Preparo, controle, recebimento e aceitação | **Ausente** | **Adicionada ao registro + `router.py`** | `M13`, `M25` | Controle tecnológico (`M25`) |
| 13 | **NBR 14931:2023** | Execução de estruturas de concreto | **Ausente** | **Adicionada ao registro + `router.py`** | `M13`, `M25`, `M26` | Execução/cobrimento/cura (`M25`) |
| 14 | **NBR 7212:2021 (Em. 2024/2025)** | Concreto dosado em central (usinado) | **Ausente** | **Adicionada ao registro + `router.py`** | `M13`, `M25` | Recebimento/slump (`M25`) |
| 15 | **NBR 15575:2021** | Edificações habitacionais — Desempenho (Partes 1–6) | Parcial (N0) | Reforçada no `router.py` | `M15`, `M16`, `M25` | Desempenho/VUP (`M15`) |
| 16 | **NBR 9050:2020** | Acessibilidade a edificações | Parcial (N0) | Mantida | `M15` | Rampas/dimensões (`M15`) |
| 17 | **NBR 9575:2010** | Impermeabilização — Seleção e projeto | Parcial (N0) | Mantida | `M16`, `M15` | Detalhamento (`M16`) |
| 18 | **NBR 9574:2008** | Execução de impermeabilização | **Ausente** | **Adicionada ao registro + `router.py`** | `M16`, `M25` | Teste estanqueidade (`M16`/`M25`) |
| 19 | **NBR 5626:2020** | Sistemas prediais de água fria e água quente | Parcial (N0) | Mantida | `M17`, `M15` | `hydraulics_sanitation.py` |
| 20 | **NBR 8160:1999** | Sistemas prediais de esgoto sanitário | Parcial (N0) | Mantida | `M17`, `M15` | `hydraulics_sanitation.py` |
| 21 | **NBR 10844:1989** | Instalações prediais de águas pluviais | Coberta (N0) | Mantida | `M11`, `M17` | `hydraulics_sanitation.py` |
| 22 | **NBR 5410:2004** | Instalações elétricas de baixa tensão | Parcial (N0) | Mantida | `M18`, `M26` | `electrical_hvac.py` |
| 23 | **NBR 5419:2015** | Proteção contra descargas atmosféricas (SPDA) | Parcial (N0) | Mantida | `M18`, `M19` | `electrical_hvac.py` |
| 24 | **NBR 9077:2001** | Saídas de emergência em edifícios | Parcial (N0) | Mantida | `M19`, `M15` | Rotas de fuga (`M19`) |
| 25 | **NBR 16280:2024** | Reforma em edificações — Sistema de gestão | Parcial (agrupada) | **Individualizada + `router.py` + Preset UX** | `M28`, `M15`, `M25` | Checklist de reforma (`M28`) |
| 26 | **NBR 16747:2020** | Inspeção predial — Diretrizes e procedimento | Parcial (agrupada) | **Individualizada + `router.py`** | `M28`, `M25` | Patologia/inspeção (`M28`) |
| 27 | **NBR 13753 / 13755** | Revestimentos cerâmicos (pisos e fachadas) | **Ausente** | **Adicionada ao registro + `router.py`** | `M16`, `M15`, `M25` | Ensaio aderência (`M16`/`M25`) |
| 28 | **NBR 15220:2022/2024** | Desempenho térmico de edificações (Partes 1–3) | **Ausente** | **Adicionada ao registro + `router.py`** | `M15`, `M16`, `M20` | Transmitância/zona bioclimática |
| 29 | **NBR 16636-1/2:2017** | Elaboração de projetos arquitetônicos/urbanísticos | **Ausente** | **Adicionada ao registro + `router.py`** | `M15`, `M07` | Etapas de projeto (`M07`/`M15`) |
| 30 | **NBR 12721:2006** | Avaliação de custos unitários de construção (CUB) | Parcial (N0) | Mantida | `M05`, `M02` | `contracts_cost.py` |

---

## Próximos Passos Planejados
- **Fase 2:** Aplicar o mesmo processo de mapeamento, gap analysis e testes às **Normas Regulamentadoras (NRs) de Segurança do Trabalho**.
- **Fase 3:** Expandir **Contratos, Medições de Obra (BM) e Camada Jurídica**.
