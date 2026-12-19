# REF-10 — Memória de Cálculo Completa (Preliminar): Drenagem Superficial — Racional, Manning, Froude e Sensibilidade

> **Classificação:** Verificação preliminar completa (cenário 100% sintético). **Não substitui projeto executivo, assessoria jurídica ou ART/RRT.**

## 1. Identificação e 2. Revisão
- **Código:** `REF-10` | **Revisão:** `Rev. 02` (2026-12-19) | **Módulo:** `M11` | **Perfis:** `#91`, `#92`, `#98`, `#99`.

## 3. Objetivo e 4. Escopo
- Demonstrar verificação preliminar auditável com equações explícitas e substituições passo a passo para `Drenagem Superficial — Racional, Manning, Froude e Sensibilidade`.

## 5–7. Dados Numéricos, Geometria e Condições de Contorno
- Bacia $A = 12\text{ ha}$, $C = 0,65$, $i = 120\text{ mm/h}$; Canal trapezoidal concreto ($n = 0,015$): $b = 1,40\text{ m}, z = 1,0, y = 0,75\text{ m}, S = 0,0025\text{ m/m}$. (`PREMISSA EXPLÍCITA`, cenário neutro).

## 8. Hipóteses e 9. Normas
- Domínio físico validado no `calc_engine`; **Normas:** **DNIT IPR-724** (ver `docs/normative-register.csv`).

## 10–14. Equações Explícitas, Unidades e Substituição Numérica Passo a Passo
$$Q = \frac{C i A}{360} = \frac{0,65 \times 120 \times 12}{360} = \mathbf{2,6000\text{ m}^3/\text{s}}$$
$$A_m = (1,40 + 0,75) \times 0,75 = 1,6125\text{ m}^2, \quad P = 1,40 + 2(0,75)\sqrt{2} = 3,5213\text{ m}, \quad R_h = 0,4579\text{ m}$$
$$v = \frac{1}{0,015}(0,4579)^{2/3}(0,0025)^{1/2} = \mathbf{1,9803\text{ m/s}}, \quad Q_{\text{cap}} = 1,6125 \times 1,9803 = \mathbf{3,1933\text{ m}^3/\text{s}}, \quad Fr = \mathbf{0,848}$$

## 15. Verificação Independente (Método Analítico Direto)
- Profundidade normal para $Q = 2,60$: $y_n = 0,6644\text{ m} < 0,75\text{ m}$; folga de projeto $+22,82\%$ (hipótese de robustez, não limite normativo universal).

## 16. Sensibilidade Calculada
| Rugosidade $n$ | $Q_{\text{cap}}$ ($\text{m}^3/\text{s}$) | Status |
|---|---|---|
| 0,015 (Base) | 3,1933 | Atende ($+22,8\%$) |
| 0,017 (Desgaste) | 2,8176 | Atende ($+8,4\%$) |

## 17–22. Critérios de Aceitação, Interfaces, Limitações, Conclusão, Pendências e Rastreabilidade
- **Conclusão:** `CÁLCULO VERIFICADO` para o cenário sintético; aprovação executiva condicionada a dados reais de campo/contrato, texto integral da norma aplicável e emissão de ART/RRT.
- **Rastreabilidade:** `skills/conselho-tecnico-100/scripts/calc_engine/` | `tests/test_calc_engine_v2.py` e `tests/test_v21_hardening.py`.
