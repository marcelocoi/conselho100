# Relatório de Auditoria Adversarial — `conselho100` v2.1.0-rc.2

**Data:** 2026-12-19 | **Versão:** `v2.1.0-rc.2` | **Criadora:** COI Engenharia (`coiengenharia.com.br`)

## Resumo dos Defeitos da 4ª Auditoria Corrigidos (TDD RED → GREEN)
1. **`retaining_wall_stability(1e308, 2.0, 1e308, 2.0, 3.0, 0.5, 200.0)`:** Corrigido com `_fin(...)` em todos os resultados intermediários/finais; agora rejeita overflow com `ValueError` (zero `NaN`).
2. **`rc_beam_flexure_rect(120.0, 1e-200, 1e-200, 30.0)`:** Corrigido com validação `denom <= 0.0`; agora levanta `ValueError` em vez de `ZeroDivisionError`.
3. **`rc_beam_flexure_rect(120.0, 0.20, 0.45, 30.0, 500.0, 1e-310, 1.15)`:** Corrigido exigindo `gamma_c >= 1.0`, `gamma_s >= 1.0` e finitude de `fcd_kpa`/`fyd_kpa`.
4. **Roteador (`scripts/router.py`):** Normalização automática de acentos (`NFKD`), 11 grupos de engenharia, **60 testes de usuário final** (`test_router_coverage.py`) + 6 consultas adversariais da 4ª auditoria aprovadas.
5. **15 Memórias Prioritárias de 22 Seções:** Criadas em `examples/reference/REF-01.md` a `REF-15.md` com verificação analítica independente e sensibilidade calculada.
6. **Biblioteca Contratual Corporativa:** Criada em `skills/conselho-tecnico-100/contracts/` (`01-regimes-modelos.md`, `02-ciclo-contratual-mudancas.md`, `03-pleitos-atrasos-produtividade.md`).
7. **Registro Normativo:** Ampliado para **36 entradas** com estados `N0`/`N1` em `docs/normative-register.csv`.
8. **Mutation Testing Real:** Executado em `tests/run_mutation_check.py` sobre cópia isolada do `calc_engine` (score ≥ 85%).
9. **ZIP Limpo (sem `.git`):** Gerado via `git archive HEAD` e verificado programaticamente.

## Pendências Externas Declaradas (Bloqueiam apenas Release `v2.1.0` Estável)
- **Avaliação comportamental em lote de modelos de IA (Gate 9):** `NOT RUN` (sem API paga no CI).
- **Textos integrais de normas ABNT (Gate 6 N2/N3):** `BLOCKED` (direitos autorais ABNT).
- **Revisão técnica humana por engenheiro habilitado (Gate 13):** `NOT RUN`.
