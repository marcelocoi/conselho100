# REF-06 — Memória de Cálculo Completa (Preliminar): Radier Armado — Recalque Elástico Imediato e Tensão de Punção

> **Classificação:** Verificação preliminar completa (cenário 100% sintético). **Não substitui projeto executivo, assessoria jurídica ou ART/RRT.**

## 1. Identificação e 2. Revisão
- **Código:** `REF-06` | **Revisão:** `Rev. 02` (2026-12-19) | **Módulo:** `M08/M13` | **Perfis:** `#91`, `#92`, `#98`, `#99`.

## 3. Objetivo e 4. Escopo
- Demonstrar verificação preliminar auditável com equações explícitas e substituições passo a passo para `Radier Armado — Recalque Elástico Imediato e Tensão de Punção`.

## 5–7. Dados Numéricos, Geometria e Condições de Contorno
- Radier $B = 12,0\text{ m}$, $q = 95\text{ kPa}$, $E_s = 35.000\text{ kPa}$, $\nu = 0,30$, $I_s = 0,95$; pilar central $F_{Sd} = 950\text{ kN}$, contorno crítico $u = 4,20\text{ m}$, $d = 0,35\text{ m}$. (`PREMISSA EXPLÍCITA`, cenário neutro).

## 8. Hipóteses e 9. Normas
- Domínio físico validado no `calc_engine`; **Normas:** **ABNT NBR 6122:2022 + NBR 6118:2023** (ver `docs/normative-register.csv`).

## 10–14. Equações Explícitas, Unidades e Substituição Numérica Passo a Passo
$$s = \frac{q \cdot B \cdot (1 - \nu^2) \cdot I_s}{E_s} = \frac{95 \times 12,0 \times (1 - 0,30^2) \times 0,95}{35.000} = 0,02815\text{ m} = \mathbf{28,15\text{ mm}}$$
$$\tau_{Sd} = \frac{F_{Sd}}{u \cdot d} = \frac{950}{4,20 \times 0,35} = 646,26\text{ kPa} = \mathbf{0,6463\text{ MPa}}$$

## 15. Verificação Independente (Método Analítico Direto)
- Checagem punção: área crítica $u \cdot d = 1,470\text{ m}^2$; $950 / 1,470 = 646,26\text{ kPa} = 0,6463\text{ MPa}$.

## 16. Sensibilidade Calculada
| Cenário | $E_s$ (kPa) | Recalque $s$ (mm) | Impacto |
|---|---|---|---|
| Base | 35.000 | 28,15 | Referência |
| Solo mais deformável | 25.000 | 39,41 | $+40,0\%$ |

## 17–22. Critérios de Aceitação, Interfaces, Limitações, Conclusão, Pendências e Rastreabilidade
- **Conclusão:** `CÁLCULO VERIFICADO` para o cenário sintético; aprovação executiva condicionada a dados reais de campo/contrato, texto integral da norma aplicável e emissão de ART/RRT.
- **Rastreabilidade:** `skills/conselho-tecnico-100/scripts/calc_engine/` | `tests/test_calc_engine_v2.py` e `tests/test_v21_hardening.py`.
