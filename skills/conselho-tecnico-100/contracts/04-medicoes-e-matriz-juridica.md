# 04 — Protocolo de Medições de Obra (BM) e Matriz Jurídica Vinculada

> **Limite profissional obrigatório:** Este protocolo estrutura a análise técnico-contratual e a triagem jurídico-normativa preliminar de obras. **Não constitui parecer jurídico formal e não substitui advogado habilitado (OAB)**, procuradoria jurídica ou responsável técnico (ART/RRT).

---

## 1. Protocolo Auditável de Boletim de Medição (BM)

Toda auditoria ou conferência de medição no `conselho100` deve percorrer a cadeia completa, sem confundir quantidade física com valor faturado:

1. **Lastro documental (`#92`):** contrato vigente + aditivos aprovados + planilha orçamentária + cronograma físico-financeiro + RDOs do período + levantamentos topográficos/as-built + ensaios de qualidade aprovados.
2. **Critério de medição por regime:**
   - **Preço Unitário:** medir exclusivamente quantidades efetivamente executadas e comprovadas em campo, conforme critério da composição (ex.: volume geométrico vs. empolado; área efetiva descontando vãos).
   - **Preço Global / Etapas:** medir somente marcos/etapas concluídos segundo o critério de aceitação contratual (vedado antecipar pagamento sem cláusula e garantia).
   - **Administração / Custo + Taxa:** exigir notas fiscais, folha/encargos, comprovantes de entrega e teto de taxa de administração.
3. **Glosas, Retenções e Reajustamento:**
   - Separar **glosa técnica** (serviço não executado, fora de especificação ou sem ensaio) de **retenção contratual** (caução/garantia, retenções tributárias INSS/ISS/IRRF).
   - Conferir **reajustamento** (data-base, periodicidade anual, índice pactuado — INCC/IPCA/IGP-M/índices DNIT — e ausência de reajuste sobre parcela em atraso imputável à contratada).
   - Auditar risco de **jogo de planilha** (desconto em itens suprimidos e sobrepreço em itens acrescidos) e **duplicidade** entre itens da planilha e BDI.
4. **Reequilíbrio Econômico-Financeiro:**
   - Exigir demonstração de fato superveniente imprevisível (ou previsível de consequências incalculáveis), nexo causal, impacto real sobre a equação econômico-financeira original e ausência de culpa da requerente.

---

## 2. Matriz Jurídica Brasileira Vinculada ao Conselho (`#99` + `#91`)

| Diploma Legal | Escopo Aplicável em Obras | Pontos de Verificação Obrigatória no Conselho |
|---|---|---|
| **Lei 14.133/2021** | Licitações e Contratos Administrativos (Obras Públicas) | Matriz de riscos, regimes de execução, limites legais de acréscimo/supressão (**art. 125**: até **25%** para obras/serviços/compras e até **50%** para **reforma de edifício ou equipamento**; extrapolação consensual apenas excepcional e sem transfiguração do objeto conforme TCU), reajuste, reequilíbrio, recebimento provisório/definitivo e sanções. |
| **Código Civil (Lei 10.406/2002)** | Contratos Privados de Empreitada (`arts. 610–626`) | Empreitada de lavor vs. mista; **art. 618** — distinguir os 3 prazos (STJ): **5 anos** de *garantia irredutível* pela solidez e segurança (*caput*), **180 dias** de *decadência* contados do aparecimento do vício (*parágrafo único*) e **10 anos** de *prescrição* para ação indenizatória por perdas e danos (*art. 205 CC*, superando a antiga Súmula 194 STJ); recebimento e recusa de obra defeituosa. |
| **CDC (Lei 8.078/1990)** | Relações de Consumo (incorporação, reforma residencial, prestação de serviços) | Responsabilidade objetiva por vício de qualidade/quantidade, vício oculto, dever de informação clara, orçamento prévio vinculante e garantia legal. |
| **Lei 5.194/1966 e Lei 6.496/1977** | Exercício Profissional (CONFEA/CREA) e ART (e Lei 12.378/2010 — CAU/RRT) | Exigência obrigatória de profissional habilitado e emissão de ART/RRT antes do início de projeto, execução, reforma ou fiscalização. |
| **Jurisprudência / Acórdãos TCU** | Referencial de Auditoria de Custos e Contratos (ex.: Acórdão 2622/2013) | Faixas referenciais de BDI, vedação a jogo de planilha, sobrepreço/superfaturamento, administração local proporcional à execução física. |

---

## 3. Checklist Rápido de Contraditório Contratual-Jurídico (`#91`)

- [ ] A obrigação alegada consta em **cláusula expressa do contrato vigente** ou é apenas prática informal/verbal?
- [ ] Existe **prova contemporânea** (RDO, notificação formal, ata, ensaio, medição anterior)?
- [ ] Há distinção clara entre **alteração de escopo**, **erro/omissão de projeto**, **ineficiência da executante** e **evento de força maior**?
- [ ] O cálculo financeiro (`#98` via `calc_engine/contracts_cost.py`) foi conferido de forma independente, sem duplicidade de BDI ou encargos?
- [ ] Foi sinalizada a necessidade de **validação jurídica formal (OAB)** antes de assinatura de termo aditivo, notificação extrajudicial ou rescisão?
