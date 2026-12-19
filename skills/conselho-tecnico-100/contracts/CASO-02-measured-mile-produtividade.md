# Estudo de Caso Contratual Completo — `CASO-02`: Perda de Produtividade pelo Método *Measured Mile*

> **Natureza:** Cenário 100% sintético para demonstração de profundidade em Pleitos de Produtividade (`M03`, `M04`, `M05`). **Não substitui assessoria jurídica.**

## 1. Contexto e Cláusula Contratual Sintética
- **Contrato:** Empreitada por Preço Unitário (`CT-SINT-2026-02`), execução de estrutura de concreto de galpão industrial.
- **Cláusula 9.5 (Interferências do Contratante):** Liberações parciais ou frentes fragmentadas por responsabilidade do Contratante que comprovadamente degradem a produtividade da Contratada serão avaliadas mediante comparação com período não impactado comparável (*Measured Mile*), exigindo RDOs diários auditáveis.

## 2. Demonstração de Comparabilidade (AACE RP 25R-03)
| Critério | Período Não Impactado (*Measured Mile* — Semanas 01–04) | Período Impactado (Semanas 05–08) |
|---|---|---|
| Serviço | Armação de vigas e pilares CA-50 (mesma bitola média) | Armação de vigas e pilares CA-50 (mesma equipe e encarregado) |
| Condição da frente | Frente contínua liberada sem interferência | Liberação fragmentada por atraso em interferências elétricas do Contratante (`RDO-29` a `RDO-56`) |
| Taxa de produtividade real | **$12,0\text{ kg/Hh}$** | **$8,5\text{ kg/Hh}$** |
| Quantidade executada no período impactado | — | **$2.040,0\text{ kg}$** |

## 3. Quantificação Auditável (`calc_engine.contracts_cost.measured_mile_productivity_loss`)
- **Horas esperadas sem impacto:**
  $$H_{\text{esp}} = \frac{Q_{\text{imp}}}{R_{\text{não-imp}}} = \frac{2.040,0}{12,0} = \mathbf{170,00\text{ Hh}}$$
- **Horas reais consumidas no período impactado:**
  $$H_{\text{real}} = \frac{Q_{\text{imp}}}{R_{\text{imp}}} = \frac{2.040,0}{8,5} = \mathbf{240,00\text{ Hh}}$$
- **Perda de produtividade apurada:**
  $$\Delta H = H_{\text{real}} - H_{\text{esp}} = 240,00 - 170,00 = \mathbf{70,00\text{ Hh}}$$
- **Impacto financeiro direto (custo unitário de Hh com encargos sociais comprovados = R\$ 65,00/Hh, sem BDI duplicado):**
  $$\Delta C = 70,00 \times 65,00 = \mathbf{\text{R\$ } 4.550,00}$$

## 4. Contraditório (`#91`) e Limites
- **Verificações obrigatórias antes do aceite:** conferir se não houve absenteísmo, troca de equipe ou chuva extraordinária no período impactado que expliquem parte da queda de produtividade.
- **Limite profissional:** Estudo técnico preliminar; eventual acordo ou aditivo depende de validação jurídica e aprovação formal das partes.
