# Histórico de Migração e Proveniência — `conselho100`

| Versão | Escopo e Origem | Principais Mudanças |
|---|---|---|
| **1.1.0** | Pacote original (`COI_Engenharia`) | 100 perfis, 5 níveis, 10 referências, 15 casos sintéticos, `plugin.json` e `.codex-plugin/plugin.json`. |
| **1.2.0** | Estruturação GitHub inicial | Integração de normas brasileiras (ABNT/DNIT/NRs), 3 exemplos de memórias de cálculo, `README.md` com banner/imagens, `CLAUDE.md`, `AGENTS.md`, `scripts/verify_calc.py`, `tests/validate_repo.py`, `LICENSE` (MIT). Preservada no commit `37fcfa0` (`provenance/MANIFEST-1.2.0.sha256`). |
| **1.2.1** | Hardening e Auditoria Final | Correção TDD das 8 falhas numéricas em `verify_calc.py`, revisão técnica dos 3 exemplos (profundidade normal, sensibilidade, enquadramento contratual), `docs/normative-register.csv`, pacote autocontido em `skills/conselho-tecnico-100/`, 50 casos de regressão, `SECURITY.md`, remoção de `.rar`/`__pycache__`, CI com SHAs fixados e matriz Python 3.10–3.12, documentação completa e `provenance/MANIFEST.sha256`. |
