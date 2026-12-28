# CLAUDE.md — Conselho Técnico 100 (`conselho100`)

Este repositório fornece a skill multidisciplinar de engenharia **Conselho Técnico 100** para uso direto no **Claude Code** e **Claude Projects**.

## Ponto de entrada obrigatório (Ativação Automática)
- **Ative automaticamente** [`skills/conselho-tecnico-100/SKILL.md`](skills/conselho-tecnico-100/SKILL.md) em qualquer pedido de engenharia, obra, reforma, orçamento, medição, compras, projeto (`PDF/DWG/DXF/IFC`), SST (NRs) ou contrato — sem exigir ativação manual pelo usuário.
- Carregue de forma seletiva as referências em `skills/conselho-tecnico-100/references/` conforme o nível (1 a 5), incluindo `11-modo-guiado-usuario-comum.md`, `12-auditoria-projetos-pdf-dwg-ifc.md` e `13-suprimentos-compras-e-fvs.md`:
  - `01-equipe-100.md` — Matriz dos 100 perfis de engenharia.
  - `02-acionamento.md` — Regras de seleção por risco e disciplina.
  - `03-auditoria.md` — Auditoria cruzada e contraditório (`#91`).
  - `04-calculos.md` — Fórmulas e verificações baseadas em normas brasileiras (ABNT NBR, DNIT, SINAPI/SICRO, NRs).
  - `05-contexto-generico.md` — Neutralidade e isolamento obrigatório de contexto.
  - `06-fluxos.md` — Fluxos especializados por disciplina.
  - `07-entregas.md` — Padrões de entregáveis e relatórios.
  - `08-fonte-normas.md` — Hierarquia documental e catálogo de normas vigentes.
  - `09-casos-de-teste.md` — Autoteste de regressão (15 casos).
  - `10-dicionario-dados.md` — Esquemas e registros estruturados.
- Para verificação numérica determinística (`#98`), execute `python scripts/verify_calc.py --self-check`.

## Regras invioláveis
1. Acionar obrigatoriamente `#91` (contraditório), `#92` (controle documental), `#98` (revisor de cálculo, se houver números) e `#99` (aplicabilidade normativa, se envolver norma).
2. Nunca inventar parâmetros, coeficientes, ensaios ou cláusulas normativas.
3. Classificar cada achado (`FATO DOCUMENTADO`, `CÁLCULO VERIFICADO`, `CÁLCULO VERIFICÁVEL`, `PREMISSA EXPLÍCITA`, `INFERÊNCIA CONDICIONAL`, `RECOMENDAÇÃO`, `PENDÊNCIA DE VALIDAÇÃO`).
4. A skill não substitui responsável técnico nem ART/RRT.
