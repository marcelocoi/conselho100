# Changelog

Todas as mudanças relevantes deste projeto são documentadas neste arquivo.

## [1.2.0] - 2026-12-19

### Adicionado
- Embasamento normativo brasileiro atualizado em `references/04-calculos.md` e `references/08-fonte-normas.md`:
  - ABNT NBR 8681:2025, NBR 6118:2023 (Emenda 1/2026), NBR 6120:2019, NBR 6122:2022, NBR 6484:2020, NBR 7182:2016, NBR 11682:2009, NBR 10844:1989, NBR 15527:2019 e NBR 12721:2006.
  - Manuais DNIT IPR-724 (Drenagem) e IPR-719 (Pavimentação), SINAPI, SICRO, Acórdão TCU 2622/2013 e NRs (NR-18, NR-35, NR-12).
- Pasta `examples/` com 3 memórias de cálculo completas e auditáveis (drenagem, terraplenagem/DMT e reengenharia de fundação).
- Recursos visuais em `docs/assets/` (`banner.jpg` e `exemplo-auditoria.jpg`).
- Suporte nativo para Claude Code via `CLAUDE.md` e instruções detalhadas para Claude Projects, ChatGPT Projects, Codex e Antigravity.
- Documentação padrão de repositório GitHub (`README.md` completo, `LICENSE` MIT, `.gitignore`, `CONTRIBUTING.md`).

### Alterado
- Metadados de `plugin.json` e `.codex-plugin/plugin.json` atualizados para `conselho100` v1.2.0 com `keywords` e URL oficial do repositório.

## [1.1.0] - Versão inicial do pacote
- Protocolo base com 100 perfis, 5 níveis de profundidade, 10 arquivos de referência e 15 casos sintéticos de regressão.
