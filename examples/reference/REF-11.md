# REF-11 — Memória de Cálculo Completa (Preliminar): Terraplenagem — Seções Médias vs. Prismoidal, Massa Seca e DMT

> **Classificação:** Verificação preliminar completa (cenário 100% sintético). **Não substitui projeto executivo, assessoria jurídica ou ART/RRT.**

## 1. Identificação e 2. Revisão
- **Código:** `REF-11` | **Revisão:** `Rev. 02` (2026-12-19) | **Módulo:** `M10` | **Perfis:** `#91`, `#92`, `#98`, `#99`.

## 3. Objetivo e 4. Escopo
- Demonstrar verificação preliminar auditável com equações explícitas e substituições passo a passo para `Terraplenagem — Seções Médias vs. Prismoidal, Massa Seca e DMT`.

## 5–7. Dados Numéricos, Geometria e Condições de Contorno
- $L = 20\text{ m}$, $A_1 = 42, A_m = 48, A_2 = 58\text{ m}^2$; $\rho_{d,\text{corte}} = 1,62, \rho_{d,\text{aterro}} = 1,80\text{ t/m}^3$, perdas $3\%$; Destinos: $600\text{ m}^3$ a $1,20\text{ km}$ e $373,33\text{ m}^3$ a $2,80\text{ km}$. (`PREMISSA EXPLÍCITA`, cenário neutro).

## 8. Hipóteses e 9. Normas
- Domínio físico validado no `calc_engine`; **Normas:** **ABNT NBR 7182:2016 + DNIT** (ver `docs/normative-register.csv`).

## 10–14. Equações Explícitas, Unidades e Substituição Numérica Passo a Passo
$$V_{\text{méd}} = 20 \times \frac{42+58}{2} = \mathbf{1.000,00\text{ m}^3}, \qquad V_{\text{prism}} = \frac{20}{6}(42 + 4\times 48 + 58) = \mathbf{973,33\text{ m}^3} \quad (\Delta = +2,74\%)$$
$$V_{\text{aterro}} = 973,33 \times \frac{1,62}{1,80} \times 0,97 = \mathbf{849,72\text{ m}^3} \quad (f_h = 1,1455), \qquad \text{DMT} = \frac{600(1,20) + 373,33(2,80)}{973,33} = \mathbf{1,8137\text{ km}}$$

## 15. Verificação Independente (Método Analítico Direto)
- Balanço de massa seca: $M_{\text{seca}} = 973,33 \times 1,62 \times 0,97 = 1.529,49\text{ t}$; $V_{\text{aterro}} = 1.529,49 / 1,80 = 849,72\text{ m}^3$ (exato).

## 16. Sensibilidade Calculada
| Perdas | $V_{\text{aterro}}$ ($\text{m}^3$) | $f_h$ |
|---|---|---|
| 3% (Base) | 849,72 | 1,1455 |
| 6% | 823,44 | 1,1820 |

## 17–22. Critérios de Aceitação, Interfaces, Limitações, Conclusão, Pendências e Rastreabilidade
- **Conclusão:** `CÁLCULO VERIFICADO` para o cenário sintético; aprovação executiva condicionada a dados reais de campo/contrato, texto integral da norma aplicável e emissão de ART/RRT.
- **Rastreabilidade:** `skills/conselho-tecnico-100/scripts/calc_engine/` | `tests/test_calc_engine_v2.py` e `tests/test_v21_hardening.py`.
