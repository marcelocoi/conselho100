# Análise de Lacunas e Roadmap — Conselho de Engenharia Corporativo 2.0

**Branch:** `feature/corporate-engineering-v2` (baseado em `main` / `v1.2.2` preservado integralmente)  
**Criadora:** COI Engenharia (`coiengenharia.com.br`)  
**Status:** **Em desenvolvimento por etapas (Etapa 1 concluída — NÃO publicar tag `v2.0.0` até fechamento das lacunas abaixo).**

---

## 1. Status Geral das Metas 2.0 (Honestidade Técnica)

| Dimensão | Base `v1.2.2` | Meta `v2.0` | Entregue na Etapa 1 | Lacuna Remanescente (Etapas 2–4) |
|---|---|---|---|---|
| **Perfis & Níveis** | 100 perfis, 5 níveis, 10 refs | Preservar 100% | **100% preservado** | 0 |
| **Módulos Corporativos (`M01..M30`)** | 0 | 30 módulos integrados e aprofundados | **30 integrados** em `modules/`; **5 aprofundados** (M02/M03 Contratos, M08 Geotecnia, M09 Contenções, M13 Estruturas, M15 Edificações) | Aprofundar 25 módulos restantes nas Etapas 2–4 |
| **Tipologias de Empreendimentos** | Genérico | 20 tipologias | **4 cobertas com procedimentos** (Residências, Condomínios, Edifícios Multi-pavimentos, Contenções/Encostas) | 16 tipologias restantes (Hospitais, Rodovias, Pontes, Saneamento, Ferrovias, Aeroportos, Portos, Túneis, Barragens, Energia, etc.) |
| **Motor de Cálculo Modular** | 6 rotinas (`verify_calc.py`) | +60 rotinas novas validadas | **+12 rotinas novas** (`calc_engine/structural.py`, `geotech.py`, `contracts_cost.py`) + testes TDD | +48 rotinas condicionadas à validação independente |
| **Biblioteca de Memórias (15 seções)** | 3 memórias | ≥ 100 memórias | **+4 memórias completas de 15 seções** (`examples/v2/01..04`) = 7 total | +93 memórias nas Etapas 2–4 |
| **Casos de Regressão** | 50 casos | 300 casos | 50 preservados + 24 novos testes unitários TDD (`test_calc_engine_v2.py`) | +250 casos comportamentais/regressão |

---

## 2. Mapeamento dos Módulos Prioritários da Etapa 1 aos Perfis Originais

| Módulo | Núcleo | Perfis Originais Mapeados (`MATRIZ_EQUIPE_100.csv`) | Motor Determinístico (`calc_engine`) |
|---|---|---|---|
| **M13** | Concreto armado e protendido | Estruturas, Patologia, Qualidade, `#91`, `#92`, `#98`, `#99` | `structural.py` (ELU, flexão viga, cisalhamento Modelo I, esbeltez pilar) |
| **M08** | Geotecnia e fundações | Geotecnia, Fundações, Topografia, `#91`, `#92`, `#98`, `#99` | `geotech.py` (Terzaghi capacidade de carga) |
| **M09** | Contenções e taludes | Geotecnia, Contenções, Drenagem, SST, `#91`, `#92`, `#98`, `#99` | `geotech.py` (Rankine $K_a/K_p$, estabilidade muro de arrimo, talude infinito) |
| **M15** | Edificações e arquitetura | Arquitetura, Edificações, Desempenho, Acessibilidade, `#91`, `#92`, `#99` | Interfaces com `structural.py` e `contracts_cost.py` |
| **M02 / M03** | Contratos e pleitos | Contratos, Orçamento, Planejamento, Pleitos, `#91`, `#92`, `#98`, `#99` | `contracts_cost.py` (EVM, BDI TCU 2622, reajuste Lei 14.133, prolongamento) |

---

## 3. Roadmap das Próximas Etapas
- **Etapa 2:** Infraestrutura linear e obras especiais (`M10`, `M11`, `M12`, `M14`, `M22`, `M23`, `M24`) + rotinas de pavimentação/hidráulica/aço + 30 memórias.
- **Etapa 3:** Sistemas prediais, industriais, energia e saneamento (`M16`–`M21`) + rotinas elétricas/hidrossanitárias/HVAC + 30 memórias.
- **Etapa 4:** Governança, qualidade, SST, meio ambiente, patologia/retrofit, comissionamento (`M01`, `M04`–`M07`, `M25`–`M30`), expansão para 300 casos de regressão e auditoria final pré-release `v2.0.0`.
