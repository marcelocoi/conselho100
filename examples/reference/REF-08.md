# REF-08 — Memória de Cálculo Completa (Preliminar): Contenção Atirantada — Força Axial em Tirante e Fases Construtivas

> **Classificação:** Verificação preliminar completa (cenário 100% sintético). **Não substitui projeto executivo, assessoria jurídica ou ART/RRT.**

## 1. Identificação e 2. Revisão
- **Código:** `REF-08` | **Revisão:** `Rev. 02` (2026-12-19) | **Módulo:** `M09` | **Perfis:** `#91`, `#92`, `#98`, `#99`.

## 3. Objetivo e 4. Escopo
- Demonstrar verificação preliminar auditável com equações explícitas e substituições passo a passo para `Contenção Atirantada — Força Axial em Tirante e Fases Construtivas`.

## 5–7. Dados Numéricos, Geometria e Condições de Contorno
- Componente horizontal de projeto $T_h = 250,0\text{ kN}$, inclinação do tirante $\alpha = 15^\circ$. (`PREMISSA EXPLÍCITA`, cenário neutro).

## 8. Hipóteses e 9. Normas
- Domínio físico validado no `calc_engine`; **Normas:** **ABNT NBR 5629 + NBR 11682:2009** (ver `docs/normative-register.csv`).

## 10–14. Equações Explícitas, Unidades e Substituição Numérica Passo a Passo
$$T_{\text{axial}} = \frac{T_h}{\cos(\alpha)} = \frac{250,0}{\cos(15^\circ)} = \frac{250,0}{0,965926} = \mathbf{258,82\text{ kN}}$$
- Componente vertical transmitida à cortina: $T_v = T_{\text{axial}} \cdot \sin(15^\circ) = 258,82 \times 0,25882 = \mathbf{66,99\text{ kN}}$ (verificar capacidade de ponta da cortina).

## 15. Verificação Independente (Método Analítico Direto)
- Checagem pitagórica: $\sqrt{T_h^2 + T_v^2} = \sqrt{250^2 + 66,99^2} = 258,82\text{ kN}$ (exato).

## 16. Sensibilidade Calculada
| Inclinação $\alpha$ | $T_{\text{axial}}$ (kN) | $T_v$ (kN) |
|---|---|---|
| $15^\circ$ (Base) | 258,82 | 66,99 |
| $30^\circ$ | 288,68 | 144,34 |

## 17–22. Critérios de Aceitação, Interfaces, Limitações, Conclusão, Pendências e Rastreabilidade
- **Conclusão:** `CÁLCULO VERIFICADO` para o cenário sintético; aprovação executiva condicionada a dados reais de campo/contrato, texto integral da norma aplicável e emissão de ART/RRT.
- **Rastreabilidade:** `skills/conselho-tecnico-100/scripts/calc_engine/` | `tests/test_calc_engine_v2.py` e `tests/test_v21_hardening.py`.
