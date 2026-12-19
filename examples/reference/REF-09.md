# REF-09 — Memória de Cálculo Completa (Preliminar): Estrutura Metálica — Tração (NBR 8800) e Flambagem Elástica de Euler

> **Classificação:** Verificação preliminar completa (cenário 100% sintético). **Não substitui projeto executivo, assessoria jurídica ou ART/RRT.**

## 1. Identificação e 2. Revisão
- **Código:** `REF-09` | **Revisão:** `Rev. 02` (2026-12-19) | **Módulo:** `M14` | **Perfis:** `#91`, `#92`, `#98`, `#99`.

## 3. Objetivo e 4. Escopo
- Demonstrar verificação preliminar auditável com equações explícitas e substituições passo a passo para `Estrutura Metálica — Tração (NBR 8800) e Flambagem Elástica de Euler`.

## 5–7. Dados Numéricos, Geometria e Condições de Contorno
- Aço MR250 ($f_y = 250\text{ MPa}, f_u = 400\text{ MPa}$), $A_g = 25\text{ cm}^2$, $A_e = 20\text{ cm}^2$, $\gamma_{a1} = 1,10, \gamma_{a2} = 1,35$; Pilar: $E = 200\text{ GPa}, I = 4.500\text{ cm}^4, KL = 4,5\text{ m}$. (`PREMISSA EXPLÍCITA`, cenário neutro).

## 8. Hipóteses e 9. Normas
- Domínio físico validado no `calc_engine`; **Normas:** **ABNT NBR 8800** (ver `docs/normative-register.csv`).

## 10–14. Equações Explícitas, Unidades e Substituição Numérica Passo a Passo
$$N_{t,Rd1} = \frac{A_g f_y}{\gamma_{a1}} = \frac{25 \times 10^{-4} \times 250.000}{1,10} = \mathbf{568,18\text{ kN}}, \qquad N_{t,Rd2} = \frac{A_e f_u}{\gamma_{a2}} = \frac{20 \times 10^{-4} \times 400.000}{1,35} = \mathbf{592,59\text{ kN}}$$
$$N_{t,Rd} = \min(568,18;\; 592,59) = \mathbf{568,18\text{ kN}} \quad (\text{escoamento governa})$$
$$N_e = \frac{\pi^2 E I}{(KL)^2} = \frac{\pi^2 \times 200 \times 10^6 \times 4.500 \times 10^{-8}}{4,5^2} = \mathbf{4.386,49\text{ kN}}$$

## 15. Verificação Independente (Método Analítico Direto)
- Checagem: $A_e/A_g = 0,80$; razão $N_{t,Rd2}/N_{t,Rd1} = 1,043 > 1,0$, confirmando que o escoamento da seção bruta governa.

## 16. Sensibilidade Calculada
| Comprimento $KL$ (m) | $N_e$ (kN) | Variação |
|---|---|---|
| 4,50 (Base) | 4.386,49 | Referência |
| 5,50 | 2.936,00 | $-33,1\%$ |

## 17–22. Critérios de Aceitação, Interfaces, Limitações, Conclusão, Pendências e Rastreabilidade
- **Conclusão:** `CÁLCULO VERIFICADO` para o cenário sintético; aprovação executiva condicionada a dados reais de campo/contrato, texto integral da norma aplicável e emissão de ART/RRT.
- **Rastreabilidade:** `skills/conselho-tecnico-100/scripts/calc_engine/` | `tests/test_calc_engine_v2.py` e `tests/test_v21_hardening.py`.
