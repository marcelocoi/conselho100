# REF-15 — Memória de Cálculo Completa (Preliminar): Contrato e Pleito — Reajuste Lei 14.133/2021 e Prolongamento (SCL)

> **Classificação:** Verificação preliminar completa (cenário 100% sintético). **Não substitui projeto executivo, assessoria jurídica ou ART/RRT.**

## 1. Identificação e 2. Revisão
- **Código:** `REF-15` | **Revisão:** `Rev. 02` (2026-12-19) | **Módulo:** `M02/M03` | **Perfis:** `#91`, `#92`, `#98`, `#99`.

## 3. Objetivo e 4. Escopo
- Demonstrar verificação preliminar auditável com equações explícitas e substituições passo a passo para `Contrato e Pleito — Reajuste Lei 14.133/2021 e Prolongamento (SCL)`.

## 5–7. Dados Numéricos, Geometria e Condições de Contorno
- Saldo contratual $P_0 = \text{R\$ } 2.500.000,00$, $I_0 = 1.000, I_1 = 1.075$; Prolongamento: 20 dias compensáveis $\times \text{R\$ } 3.500/\text{dia}$, mitigação $= \text{R\$ } 10.000,00$. (`PREMISSA EXPLÍCITA`, cenário neutro).

## 8. Hipóteses e 9. Normas
- Domínio físico validado no `calc_engine`; **Normas:** **Lei 14.133/2021 + SCL Protocol** (ver `docs/normative-register.csv`).

## 10–14. Equações Explícitas, Unidades e Substituição Numérica Passo a Passo
$$R = P_0 \cdot \frac{I_1 - I_0}{I_0} = 2.500.000 \times \frac{1.075 - 1.000}{1.000} = \mathbf{\text{R\$ } 187.500,00} \quad (+7,50\%)$$
$$Q_{\text{líq}} = (20 \times 3.500) - 10.000 = 70.000 - 10.000 = \mathbf{\text{R\$ } 60.000,00}$$

## 15. Verificação Independente (Método Analítico Direto)
- Checagem: $P_1 = 2.500.000 \times 1,075 = 2.687.500,00$; $P_1 - P_0 = 187.500,00$ (exato).

## 16. Sensibilidade Calculada
| Dias compensáveis | Quantum Líquido | Variação |
|---|---|---|
| 20 d (Base) | R\$ 60.000,00 | Referência |
| 15 d (5 d concorrentes) | R\$ 42.500,00 | $-29,2\%$ |

## 17–22. Critérios de Aceitação, Interfaces, Limitações, Conclusão, Pendências e Rastreabilidade
- **Conclusão:** `CÁLCULO VERIFICADO` para o cenário sintético; aprovação executiva condicionada a dados reais de campo/contrato, texto integral da norma aplicável e emissão de ART/RRT.
- **Rastreabilidade:** `skills/conselho-tecnico-100/scripts/calc_engine/` | `tests/test_calc_engine_v2.py` e `tests/test_v21_hardening.py`.
