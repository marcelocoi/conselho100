# ADR-001 — Arquitetura Modular com Carregamento Progressivo (*Progressive Disclosure*)

- **Status:** Aceita (`v2.1.0-rc.1`)
- **Contexto:** Com 30 módulos corporativos, 20 tipologias, 100 perfis e 66 rotinas numéricas, carregar toda a biblioteca no prompt inicial desperdiça contexto e degrada a precisão.
- **Decisão:** Manter `SKILL.md` enxuto como orquestrador e utilizar `scripts/router.py` para selecionar sob demanda apenas os módulos (`modules/`), tipologias (`typologies/`), referências (`references/`) e submódulos de cálculo (`scripts/calc_engine/`) pertinentes à solicitação.
- **Consequências:** Menor consumo de tokens, isolamento de contexto e rastreabilidade explícita das fontes carregadas.
