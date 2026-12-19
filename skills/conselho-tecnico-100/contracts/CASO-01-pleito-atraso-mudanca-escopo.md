# Exemplo Preliminar de Análise de Impacto de Prazo — `CASO-01`: Pleito por Alteração de Projeto

> **Classificação honesta:** **Exemplo preliminar de análise de impacto de prazo** (cenário 100% sintético, sem rede CPM integral nem *fragnet* executável anexada). **Não substitui cronograma auditado nem assessoria jurídica.**

## 1. Identificação do Contrato Sintético
- **Instrumento:** Contrato Privado de Empreitada por Preço Global (`CT-SINT-2026-01`), regido pelo Código Civil Brasileiro.
- **Objeto:** Execução de edifício corporativo de 12 pavimentos.
- **Prazo contratual (Baseline Rev. 00):** 360 dias corridos (Dia 01 a Dia 360).
- **Custo indireto diário de administração local comprovado em proposta (data-base jan/2026):** $\text{R\$ } 3.500,00/\text{dia}$ (sem BDI duplicado).

## 2. Cláusulas Contratuais Sintéticas Relevantes
- **Cláusula 8.2 (Mudanças de Escopo):** Alterações de projeto solicitadas pelo Contratante após a aprovação do projeto executivo geram direito à avaliação de impacto em prazo e custo, condicionada à notificação formal em até **10 dias úteis** do conhecimento do evento.
- **Cláusula 11.4 (Atrasos Concorrentes):** Na hipótese de atraso concorrente no caminho crítico imputável a ambas as partes, a Contratada fará jus à extensão de prazo (*EOT*) para elidir multa moratória nos dias concorrentes, sem reembolso de administração local nesse período concorrente.

## 3. Cronologia Documentada (Evidências Primárias)
| Dia | Evento | Documento Primário | Responsabilidade |
|---|---|---|---|
| Dia 100 | Projeto executivo de estruturas Rev. 02 aprovado para execução | `RFI-014` / Ata #12 | Baseline |
| Dia 120 | Contratante solicita alteração arquitetônica na laje de transição (aumento de sobrecarga) | `OS-MOD-003` | Contratante |
| Dia 125 | Contratada emite notificação tempestiva (5 dias úteis $\le 10$ dias) | `NOTIF-009` | Contratada (cumprida) |
| Dia 120–145 | Paralisação da frente crítica de forma/armação da transição aguardando Rev. 03 (25 dias) | `RDO-120` a `RDO-145` | Contratante |
| Dia 135–140 | Atraso próprio da Contratada na entrega de aço CA-50 para pilares periféricos críticos (5 dias dentro da janela 120–145) | `RDO-135` a `RDO-140` | Contratada (concorrente) |
| Dia 145 | Emissão do projeto executivo Rev. 03 liberado para obra | `PRJ-EST-R03` | Contratante |

## 4. Análise de Causalidade e Prazo (TIA — *Time Impact Analysis*)
1. **Inserção da *fragnet* da Rev. 03** na atualização de cronograma vigente no Dia 119: impacto bruto no caminho crítico = **25 dias corridos**.
2. **Desconto de atraso concorrente (Cláusula 11.4):** durante os Dias 135 a 140 (**5 dias**), a Contratada não dispunha de aço em canteiro na mesma frente crítica.
   - **Extensão de Prazo (*EOT*) recomendável:** **25 dias** (elide multa moratória em todo o período).
   - **Dias compensáveis (com custo de prolongamento):** $25 - 5 = \mathbf{20\text{ dias}}$.

## 5. Quantificação Econômica Auditável (`calc_engine.contracts_cost.prolongation_cost`)
- **Custo bruto de prolongamento (20 dias compensáveis):**
  $$C_{\text{bruto}} = 20\text{ dias} \times \text{R\$ } 3.500,00/\text{dia} = \mathbf{\text{R\$ } 70.000,00}$$
- **Crédito de mitigação comprovado (`RDO-128` a `RDO-134`):** realocação parcial de encarregado e equipamentos para frentes não críticas economizou $\text{R\$ } 10.000,00$.
- **Quantum líquido preliminar:**
  $$Q_{\text{líq}} = 70.000,00 - 10.000,00 = \mathbf{\text{R\$ } 60.000,00}$$

## 6. Contraditório (`#91`), Pendências e Limite Profissional
- **Veredito técnico:** Pleito preliminarmente estruturado para **EOT = 25 dias** e **Quantum líquido = R\$ 60.000,00** (sujeito à auditoria contábil dos comprovantes de folha/locação de equipamentos e conferência de ausência de dupla contagem de BDI).
- **Limite:** Parecer técnico-contratual preliminar; a formalização de termo aditivo exige validação jurídica e aprovação das partes.
