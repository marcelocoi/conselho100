# REF-04 — Memória de Cálculo Completa (Preliminar): Sapata Isolada Quadrada — Capacidade de Carga (Terzaghi) e Recalque

> **Classificação:** Verificação preliminar completa (cenário 100% sintético). **Não substitui projeto executivo, assessoria jurídica ou ART/RRT.**

## 1. Identificação e 2. Revisão
- **Código:** `REF-04` | **Revisão:** `Rev. 02` (2026-12-19) | **Módulo:** `M08` | **Perfis:** `#91`, `#92`, `#98`, `#99`.

## 3. Objetivo e 4. Escopo
- Demonstrar verificação preliminar auditável com equações explícitas e substituições passo a passo para `Sapata Isolada Quadrada — Capacidade de Carga (Terzaghi) e Recalque`.

## 5–7. Dados Numéricos, Geometria e Condições de Contorno
- Sapata quadrada $B = 2,00\text{ m}$, embutimento $D_f = 1,50\text{ m}$, $c = 15,0\text{ kPa}$, $\gamma = 18,0\text{ kN/m}^3$, $N_c = 30,14$, $N_q = 18,40$, $N_\gamma = 15,10$, $FS = 3,0$. (`PREMISSA EXPLÍCITA`, cenário neutro).

## 8. Hipóteses e 9. Normas
- Domínio físico validado no `calc_engine`; **Normas:** **ABNT NBR 6122:2022 + NBR 6484:2020** (ver `docs/normative-register.csv`).

## 10–14. Equações Explícitas, Unidades e Substituição Numérica Passo a Passo
$$q_{\text{ult}} = 1,3 c N_c + \gamma D_f N_q + 0,4 \gamma B N_\gamma = 1,3(15)(30,14) + 18(1,5)(18,40) + 0,4(18)(2,0)(15,10)$$
$$q_{\text{ult}} = 587,73 + 496,80 + 217,44 = \mathbf{1.301,97\text{ kPa}}, \qquad q_{\text{adm}} = \frac{1.301,97}{3,0} = \mathbf{433,99\text{ kPa}}$$

## 15. Verificação Independente (Método Analítico Direto)
- Soma independente das parcelas: coesão $587,73$ ($45,1\%$) + sobrecarga $496,80$ ($38,2\%$) + peso próprio $217,44$ ($16,7\%$) = $1.301,97\text{ kPa}$.

## 16. Sensibilidade Calculada
| Cenário | Coesão $c$ (kPa) | $q_{\text{adm}}$ (kPa) | Impacto |
|---|---|---|---|
| Base | 15,0 | 433,99 | Referência |
| Solo menos coesivo | 5,0 | 303,38 | $-30,1\%$ |

## 17–22. Critérios de Aceitação, Interfaces, Limitações, Conclusão, Pendências e Rastreabilidade
- **Conclusão:** `CÁLCULO VERIFICADO` para o cenário sintético; aprovação executiva condicionada a dados reais de campo/contrato, texto integral da norma aplicável e emissão de ART/RRT.
- **Rastreabilidade:** `skills/conselho-tecnico-100/scripts/calc_engine/` | `tests/test_calc_engine_v2.py` e `tests/test_v21_hardening.py`.
