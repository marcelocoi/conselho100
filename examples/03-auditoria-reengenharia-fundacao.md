# Exemplo 03 — Auditoria Nível 4: Reengenharia de Fundação (Estacas $\rightarrow$ Radier)

> **Cenário:** 100% sintético para demonstração da skill `conselho100` v1.2.1 (Nível 4 — Alta Consequência / Reengenharia).  
> **Perfis acionados:** Estruturas de Concreto, Fundações/Geotecnia, Orçamento/Custos, Contratos/Pleitos, Qualidade, SST, `#91` (Contraditório), `#92` (Controle Documental), `#98` (Revisor de Cálculo), `#99` (Aplicabilidade Normativa).  
> **Verificação determinística:** `python scripts/verify_calc.py --self-check`  
> **Referências:** **ABNT NBR 6122:2022**, **ABNT NBR 6118:2023 (Emenda 1/2026)**, **ABNT NBR 8681:2025**, **ABNT NBR 6484:2020** e **NR-18**.

---

## 1. Objeto e Tese Testada

- **Tese proposta:** Substituir fundação profunda em estacas hélice contínua (solução contratual base) por fundação rasa em **radier armado**.
- **Classificação:** **Alteração estrutural e geotécnica de alta consequência** — não é mera substituição de quantitativos.

---

## 2. Análise Econômica Comparativa ($\Delta C$) — Perfil `#98`

| Item | Solução Base (Estacas) | Solução Proposta (Radier) |
|---|---|---|
| Custo direto principal ($Q \times PU$) | R\$ 480.000,00 | R\$ 365.000,00 |
| Custos auxiliares novos (drenagem periférica, colchão drenante, reaterro controlado, ensaios) | R\$ 0,00 | R\$ 45.000,00 |
| **Total comparável** | **R\$ 480.000,00** | **R\$ 410.000,00** |

$$\Delta C = 410.000,00 - 480.000,00 = \mathbf{-\text{R\$ } 70.000,00} \quad (-14,58\%)$$

> **Regra contratual (`#91`):** Estimativa preliminar de economia **não constitui direito contratual**, nem autoriza rateio automático de ganhos. Qualquer alteração de escopo, preço ou compartilhamento depende exclusivamente do **instrumento contratual aplicável** e de aprovação formal da autoridade competente.

---

## 3. Verificação Normativa e Cobertura Documental (`#91`, `#92` e `#99`)

| Critério Normativo | Norma Aplicável | Cobertura Documental | Classificação Epistêmica |
|---|---|---|---|
| Investigação geotécnica ($N_{\text{SPT}}$, NA) | ABNT NBR 6484:2020 / NBR 6122:2022 | Incompleta (1 furo fora da projeção) | `PENDÊNCIA DE VALIDAÇÃO` |
| Recalques totais e diferenciais | ABNT NBR 6122:2022 | `NÃO LOCALIZADO` | `PENDÊNCIA DE VALIDAÇÃO` |
| Punção nos pilares e fissuração (ELS) | ABNT NBR 6118:2023 (Emenda 1/2026) | `NÃO LOCALIZADO` | `PENDÊNCIA DE VALIDAÇÃO` |
| Combinações de ações em ELU e ELS | ABNT NBR 8681:2025 | Incompleta (sem fatores $\gamma_f / \psi$) | `PENDÊNCIA DE VALIDAÇÃO` |
| Projeto executivo revisado + ART | CONFEA/CREA | `NÃO LOCALIZADO` | `PENDÊNCIA DE VALIDAÇÃO` |

---

## 4. Conclusão e Plano Executivo

- **Veredito técnico:** **DADOS INSUFICIENTES PARA CONCLUSÃO DEFINITIVA — APROVAÇÃO TÉCNICA BLOQUEADA.**
- **AÇÃO EXIGIDA ANTES DE QUALQUER DECISÃO:**
  1. Executar campanha de sondagem SPT conforme **ABNT NBR 6484:2020** e **ABNT NBR 6122:2022**.
  2. Emitir memorial completo (interação solo-estrutura, recalques, punção, ELU/ELS conforme **ABNT NBR 6118:2023** e **NBR 8681:2025**).
  3. Emitir **ART** do responsável técnico e submeter ao rito de aprovação e instrumento contratual aplicável (aditivo, RFI/SVP ou equivalente, conforme contrato) antes de qualquer execução.
