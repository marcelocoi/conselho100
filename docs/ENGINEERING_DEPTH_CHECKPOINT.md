# Checkpoint Persistente — Profundidade de Engenharia (`conselho100`)

**Última atualização:** 2026-12-19 | **Base:** `v2.1.0-rc.2` (sem emissão de nova tag RC)

## Concluído no Lote 1 (Evidências Verificadas)
- [x] **Roteador (`scripts/router.py`):** Corrigido bug de substring (`\b...\b` para siglas curtas `eta`, `ete`, `cpi`, `spi`, `bdi`, `cpm`, `dmt`, `cbr`, etc.) + adicionadas coberturas para gás combustível, acústica, elevadores, pintura, esquadrias e água quente (`test_router_coverage.py` 100% PASS).
- [x] **Contratos (`contracts/03` + `CASO-01`):** Corrigida generalização de atrasos concorrentes (Código Civil / Lei 14.133 vs. prática internacional SCL) e criado estudo de caso completo `CASO-01-pleito-atraso-mudanca-escopo.md`.
- [x] **Memórias Prioritárias Reconstruídas em Profundidade (equações explícitas + substituições + equilíbrio independente):** `REF-01` (Viga Concreto Armado — ELU flexão/cisalhamento/estribo mínimo/ancoragem + ELS flecha) e `REF-07` (Muro de Arrimo — Rankine/deslizamento/tombamento/excentricidade/tensões + sensibilidade hidrostática).
- [x] **Mutation Testing Ampliado:** `tests/run_mutation_check.py` expandido de 10 para **20 mutantes** cobrindo todos os 6 módulos do `calc_engine`.

## Fila Persistente dos Próximos Lotes (Retomar daqui)
- [ ] **Lote 2 (Estruturas & Fundações):** Reconstruir em profundidade `REF-02` (Pilar), `REF-03` (Laje), `REF-04` (Sapata), `REF-05` (Bloco sobre estacas), `REF-06` (Radier) e aprofundar `M08.md`, `M09.md`, `M13.md`, `M14.md`.
- [ ] **Lote 3 (Infraestrutura, Hidráulica & Instalações):** Reconstruir `REF-08` a `REF-13` e aprofundar `M10.md` a `M24.md`.
- [ ] **Lote 4 (Contratos, Planejamento, Qualidade & SST):** Reconstruir `REF-14` e `REF-15`, adicionar `CASO-02` (Measured Mile) e aprofundar `M01.md` a `M07.md` e `M25.md` a `M30.md`.
