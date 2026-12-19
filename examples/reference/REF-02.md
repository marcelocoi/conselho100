# REF-02 — Memória de Cálculo Completa (Preliminar): Pilar de Concreto Armado — Esbeltez, 2ª Ordem e Verificação Preliminar

> **Classificação:** Verificação preliminar completa (cenário 100% sintético). **Não substitui projeto executivo, assessoria jurídica ou ART/RRT.**

## 1. Identificação e 2. Revisão
- **Código:** `REF-02` | **Revisão:** `Rev. 02` (2026-12-19) | **Módulo:** `M13` | **Perfis:** `#91`, `#92`, `#98`, `#99`.

## 3. Objetivo e 4. Escopo
- Demonstrar verificação preliminar auditável com equações explícitas e substituições passo a passo para `Pilar de Concreto Armado — Esbeltez, 2ª Ordem e Verificação Preliminar`.

## 5–7. Dados Numéricos, Geometria e Condições de Contorno
- Seção retangular $b = 0,40\text{ m}$, $h = 0,25\text{ m}$, comprimento equivalente $l_e = 3,00\text{ m}$, $N_d = 1.200\text{ kN}$, $f_{ck} = 30\text{ MPa}$. (`PREMISSA EXPLÍCITA`, cenário neutro).

## 8. Hipóteses e 9. Normas
- Domínio físico validado no `calc_engine`; **Normas:** **ABNT NBR 6118:2023 + NBR 8681:2025** (ver `docs/normative-register.csv`).

## 10–14. Equações Explícitas, Unidades e Substituição Numérica Passo a Passo
$$i = \frac{h}{\sqrt{12}} = \frac{0,25}{3,4641} = 0,07217\text{ m}, \qquad \lambda = \frac{l_e}{i} = \frac{\sqrt{12} \cdot l_e}{h} = \frac{3,4641 \times 3,00}{0,25} = \mathbf{41,57}$$
- Tensão normal adimensional: $\nu = \frac{N_d}{A_c \cdot f_{cd}} = \frac{1200}{(0,40 \times 0,25) \times 21.428,6} = \mathbf{0,560}$.
- Classificação: $35 < \lambda = 41,57 \le 90 \Rightarrow$ **pilar medianamente esbelto** (efeitos locais de 2ª ordem obrigatórios).

## 15. Verificação Independente (Método Analítico Direto)
- Checagem via momento de inércia $I = \frac{bh^3}{12} = 5,2083 \times 10^{-4}\text{ m}^4$, $A = 0,10\text{ m}^2$, $i = \sqrt{I/A} = 0,07217\text{ m} \Rightarrow \lambda = 3,00/0,07217 = 41,57$ (exato).

## 16. Sensibilidade Calculada
| Cenário | $l_e$ (m) | $\lambda$ | Impacto |
|---|---|---|---|
| Base | 3,00 | 41,57 | 2ª ordem obrigatória |
| Pé-direito +20% | 3,60 | 49,88 | Exige aumento de rigidez/armadura |

## 17–22. Critérios de Aceitação, Interfaces, Limitações, Conclusão, Pendências e Rastreabilidade
- **Conclusão:** `CÁLCULO VERIFICADO` para o cenário sintético; aprovação executiva condicionada a dados reais de campo/contrato, texto integral da norma aplicável e emissão de ART/RRT.
- **Rastreabilidade:** `skills/conselho-tecnico-100/scripts/calc_engine/` | `tests/test_calc_engine_v2.py` e `tests/test_v21_hardening.py`.
