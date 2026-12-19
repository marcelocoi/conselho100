# REF-05 — Memória de Cálculo Completa (Preliminar): Bloco sobre Estacas — Capacidade Estática Preliminar de Estaca Hélice

> **Classificação:** Verificação preliminar completa (cenário 100% sintético). **Não substitui projeto executivo, assessoria jurídica ou ART/RRT.**

## 1. Identificação e 2. Revisão
- **Código:** `REF-05` | **Revisão:** `Rev. 02` (2026-12-19) | **Módulo:** `M08` | **Perfis:** `#91`, `#92`, `#98`, `#99`.

## 3. Objetivo e 4. Escopo
- Demonstrar verificação preliminar auditável com equações explícitas e substituições passo a passo para `Bloco sobre Estacas — Capacidade Estática Preliminar de Estaca Hélice`.

## 5–7. Dados Numéricos, Geometria e Condições de Contorno
- Estaca hélice contínua $\phi = 0,50\text{ m}$, $L = 14,0\text{ m}$, resistência de ponta $q_p = 1.800\text{ kPa}$, atrito lateral médio $f_s = 45\text{ kPa}$, $FS = 2,0$. (`PREMISSA EXPLÍCITA`, cenário neutro).

## 8. Hipóteses e 9. Normas
- Domínio físico validado no `calc_engine`; **Normas:** **ABNT NBR 6122:2022** (ver `docs/normative-register.csv`).

## 10–14. Equações Explícitas, Unidades e Substituição Numérica Passo a Passo
$$A_p = \frac{\pi \phi^2}{4} = \frac{\pi \times 0,50^2}{4} = 0,19635\text{ m}^2, \qquad A_l = \pi \phi L = \pi \times 0,50 \times 14,0 = 21,9911\text{ m}^2$$
$$R_{\text{ult}} = q_p A_p + f_s A_l = 1.800(0,19635) + 45(21,9911) = 353,43 + 989,60 = \mathbf{1.343,03\text{ kN}}, \qquad R_{\text{adm}} = \frac{1.343,03}{2,0} = \mathbf{671,52\text{ kN}}$$

## 15. Verificação Independente (Método Analítico Direto)
- Participação lateral = $989,60 / 1343,03 = 73,7\%$ (estaca predominantemente por atrito); ponta = $26,3\%$.

## 16. Sensibilidade Calculada
| Cenário | $f_s$ (kPa) | $R_{\text{adm}}$ (kN) | Impacto |
|---|---|---|---|
| Base | 45,0 | 671,52 | Referência |
| Atrito $-20\%$ | 36,0 | 572,56 | $-14,7\%$ |

## 17–22. Critérios de Aceitação, Interfaces, Limitações, Conclusão, Pendências e Rastreabilidade
- **Conclusão:** `CÁLCULO VERIFICADO` para o cenário sintético; aprovação executiva condicionada a dados reais de campo/contrato, texto integral da norma aplicável e emissão de ART/RRT.
- **Rastreabilidade:** `skills/conselho-tecnico-100/scripts/calc_engine/` | `tests/test_calc_engine_v2.py` e `tests/test_v21_hardening.py`.
