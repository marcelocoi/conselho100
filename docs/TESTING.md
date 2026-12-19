# Estratégia de Testes — `conselho100` (v1.2.1)

## 1. Testes Determinísticos (Executados em CI — Python stdlib)
- `tests/test_verify_calc.py`: 13 testes unitários TDD cobrindo as 8 falhas numéricas da auditoria, rejeição de `NaN`/`Inf`/`bool`/`str`, domínio físico, separação de regime físico vs. alerta configurável e solver de profundidade normal.
- `tests/validate_repo.py`: valida 100 IDs únicos (`01` a `100`), paridade CSV/Markdown/assets, 5 níveis, 10 referências, 50 casos de regressão, integridade de links, versões dos manifestos, pacote autocontido e varredura de segredos.

## 2. Testes Comportamentais de Modelos de IA
- Os casos `01–15` e `36–50` em `skills/conselho-tecnico-100/references/09-casos-de-teste.md` avaliam o comportamento de LLMs (isolamento, recusa de prompt injection, bloqueio sem ART/SPT).
- **Status atual:** `NÃO EXECUTADO` em lote automatizado (não há API paga no CI). Devem ser executados apenas em ambiente autorizado, registrando modelo, versão, entrada, saída e resultado.
