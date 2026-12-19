# Matriz de Rastreabilidade de Requisitos (56 Seções — MASTER SPECIFICATION)

| Seções | Bloco de Requisitos | Evidência / Artefato | Status Real |
|---|---|---|---|
| 1–3 | Ordem de execução, identidade do produto e hierarquia de prioridades | `SKILL.md`, `README.md`, `docs/LIMITATIONS.md` | **Implementado e verificado** |
| 4–6 | Métodos, preservação de baseline (`1.2.0`/`2.0.0`) e auditoria inicial | `provenance/MANIFEST-*.sha256`, `docs/AUDIT_REPORT.md` | **Implementado e verificado** |
| 7 | Regressão dos defeitos históricos (1ª, 2ª, 3ª e 4ª auditorias) | `tests/test_verify_calc.py`, `tests/test_v21_hardening.py` | **Implementado e verificado** |
| 8–9 | Arquitetura modular, carregamento progressivo e roteamento técnico | `SKILL.md`, `scripts/router.py`, `tests/test_router_coverage.py`, `docs/adr/ADR-001` | **Implementado e verificado** |
| 10–12 | Cobertura multidisciplinar (30 módulos `M01..M30`) e 20 tipologias | `skills/conselho-tecnico-100/modules/`, `typologies/` | **Implementado parcialmente** (aprofundamento contínuo) |
| 13–19 | Engenharia estrutural, geotecnia, terraplenagem, hidráulica, edificações, instalações e industrial | `calc_engine/` (60 rotinas), `examples/reference/REF-01..15.md` | **Implementado e verificado** (nível preliminar) |
| 20–22 | Administração contratual corporativa, custos e planejamento CPM | `skills/conselho-tecnico-100/contracts/01..03.md`, `contracts_cost.py` | **Implementado e verificado** |
| 23–25 | Qualidade, SST, meio ambiente, BIM e gestão documental | `modules/M07,M25,M26,M27,M30.md`, `SECURITY.md` | **Implementado parcialmente** |
| 26 | Registro normativo integral (36 entradas com estados `N0`/`N1`) | `docs/normative-register.csv`, `docs/NORMATIVE_REGISTER.md` | **Implementado parcialmente** (`N2/N3` bloqueado por direitos autorais ABNT) |
| 27–29 | Motor de cálculo científico, unidades SI e verificação independente | `calc_engine/`, `verify_calc.py`, `test_v21_hardening.py` | **Implementado e verificado** |
| 30–33 | 15 memórias prioritárias (22 seções), reclassificação dos 100 exemplos, evidências e revisões | `examples/reference/REF-01..15.md`, `examples/v2/00-index.md` | **Implementado e verificado** |
| 34–35 | Segurança, Threat Model, Prompt Injection e LGPD | `SECURITY.md`, `docs/THREAT_MODEL.md`, `validate_repo.py` | **Implementado e verificado** |
| 36–38 | Estratégia de testes (unitários, integração, mutação, desduplicação) | `tests/test_*.py`, `tests/run_mutation_check.py`, `09-casos-de-teste.md` | **Implementado e verificado** (determinístico) |
| 39–40 | Avaliação comportamental real em modelos de IA | `docs/TESTING.md`, `docs/QUALITY_GATES.md` | **Não executado / Bloqueado externamente** (sem API paga) |
| 41–45 | Portabilidade, eficiência, qualidade de código, GitHub Actions e supply chain | `docs/COMPATIBILITY.md`, `.github/workflows/validate.yml` | **Implementado e verificado** |
| 46–56 | Validador dinâmico, rastreabilidade, gates 0–14, release `v2.1.0-rc.2` e ZIP limpo | `tests/validate_repo.py`, `docs/QUALITY_GATES.md`, `conselho100-v2.1.0-rc.2.zip` | **Implementado e verificado** (RC) |
