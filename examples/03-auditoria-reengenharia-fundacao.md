# Exemplo 03 — Auditoria Nível 4: Reengenharia de Fundação (Estacas $\rightarrow$ Radier)

> **Cenário:** 100% sintético para demonstração da skill `conselho100` (Nível 4 — Alta Consequência / Reengenharia).  
> **Perfis acionados:** Estruturas de Concreto, Fundações/Geotecnia, Orçamento/Custos, Contratos/Pleitos, Qualidade, SST, `#91` (Contraditório), `#92` (Controle Documental), `#98` (Revisor de Cálculo), `#99` (Aplicabilidade Normativa).  
> **Normas de referência:** **ABNT NBR 6122:2022** (Fundações), **ABNT NBR 6118:2023 + Emenda 1/2026** (Concreto), **ABNT NBR 8681:2025** (Ações e Segurança), **ABNT NBR 6484:2020** (Sondagem SPT) e **NR-18** (SST).

---

## 1. Objeto e Tese Testada

- **Tese proposta:** Substituir fundação profunda em estacas hélice contínua (solução contratual base) por fundação rasa em **radier armado**, alegando redução de custo e ganho de prazo.
- **Classificação:** **Alteração estrutural e geotécnica de alta consequência** — não é mera troca de quantitativos.

---

## 2. Análise Econômica Comparativa ($\Delta C$) — Perfil #98

Base comparativa homogênea (mesma data-base e BDI, valores sintéticos):

| Item | Solução Base (Estacas) | Solução Proposta (Radier) |
|---|---|---|
| Custo direto principal ($Q \times PU$) | R\$ 480.000,00 | R\$ 365.000,00 |
| Custos auxiliares novos (drenagem periférica, colchão drenante, controle de reaterro e ensaios de placa) | R\$ 0,00 | R\$ 45.000,00 |
| **Total comparável** | **R\$ 480.000,00** | **R\$ 410.000,00** |

$$\Delta C = 410.000,00 - 480.000,00 = \mathbf{-\text{R\$ } 70.000,00} \quad (-14,58\%)$$

- **Alerta contratual:** A economia líquida aparente é de R\$ 70.000,00 (e não R\$ 115.000,00, pois os custos auxiliares de R\$ 45.000,00 foram inicialmente omitidos). Eventual rateio de economia depende de **cláusula contratual expressa** — não se presume compartilhamento pelo rótulo "reengenharia".

---

## 3. Verificação Normativa e Contraditório (Perfis #91 e #99)

| Critério Normativo | Norma Aplicável | Evidência no Processo | Status |
|---|---|---|---|
| Investigação geotécnica suficiente ($N_{\text{SPT}}$, nível d'água) | ABNT NBR 6484:2020 / NBR 6122:2022 | Apenas 1 furo antigo fora da projeção | `PENDÊNCIA DE VALIDAÇÃO` |
| Verificação de recalques totais e diferenciais | ABNT NBR 6122:2022 | Não apresentada | `NÃO LOCALIZADO` |
| Verificação de punção nos pilares e fissuração (ELS) | ABNT NBR 6118:2023 (Emenda 1/2026) | Não apresentada | `NÃO LOCALIZADO` |
| Combinações de ações em ELU e ELS | ABNT NBR 8681:2025 | Planilha sem fatores $\gamma_f / \psi$ | `PENDÊNCIA DE VALIDAÇÃO` |
| Projeto executivo revisado + ART de novo calculista | CONFEA/CREA | Não emitidos | `PENDÊNCIA DE VALIDAÇÃO` |

---

## 4. Conclusão e Plano Executivo

- **Veredito técnico:** **DADOS INSUFICIENTES PARA CONCLUSÃO DEFINITIVA — APROVAÇÃO BLOQUEADA.**
- **PROBLEMA:** Proposta de troca de fundação profunda para rasa sem sondagem SPT na projeção, sem cálculo de recalque diferencial e sem verificação de punção.
- **RISCO:** Patologias severas (recalque diferencial, fissuração estrutural) e perda de garantia contratual.
- **AÇÃO EXIGIDA ANTES DE QUALQUER DECISÃO:**
  1. Executar campanha de sondagem SPT conforme **ABNT NBR 6484:2020** e **ABNT NBR 6122:2022**.
  2. Emitir memorial de cálculo completo (interação solo-estrutura, punção, ELU/ELS conforme **ABNT NBR 6118:2023** e **NBR 8681:2025**).
  3. Formalizar **ART** do responsável técnico, aprovar revisão de projeto e formalizar termo aditivo contratual antes da execução.
