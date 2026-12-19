# REF-13 — Memória de Cálculo Completa (Preliminar): Instalação Hidrossanitária — Perda de Carga (Darcy) e Bombeamento

> **Classificação:** Verificação preliminar completa (cenário 100% sintético). **Não substitui projeto executivo, assessoria jurídica ou ART/RRT.**

## 1. Identificação e 2. Revisão
- **Código:** `REF-13` | **Revisão:** `Rev. 02` (2026-12-19) | **Módulo:** `M17` | **Perfis:** `#91`, `#92`, `#98`, `#99`.

## 3. Objetivo e 4. Escopo
- Demonstrar verificação preliminar auditável com equações explícitas e substituições passo a passo para `Instalação Hidrossanitária — Perda de Carga (Darcy) e Bombeamento`.

## 5–7. Dados Numéricos, Geometria e Condições de Contorno
- Bombeamento $Q = 0,04\text{ m}^3/\text{s}$, $H_{\text{man}} = 35\text{ m}$, $\eta = 0,72$; Adutora $f = 0,020, L = 500\text{ m}, D = 0,20\text{ m}, v = 1,50\text{ m/s}$. (`PREMISSA EXPLÍCITA`, cenário neutro).

## 8. Hipóteses e 9. Normas
- Domínio físico validado no `calc_engine`; **Normas:** **ABNT NBR 5626 + NBR 12218** (ver `docs/normative-register.csv`).

## 10–14. Equações Explícitas, Unidades e Substituição Numérica Passo a Passo
$$P = \frac{\rho g Q H_{\text{man}}}{1000 \eta} = \frac{1000 \times 9,80665 \times 0,04 \times 35}{1000 \times 0,72} = \mathbf{19,068\text{ kW}}$$
$$h_f = f \cdot \frac{L}{D} \cdot \frac{v^2}{2g} = 0,020 \times \frac{500}{0,20} \times \frac{1,50^2}{2 \times 9,80665} = \mathbf{5,736\text{ m}}$$

## 15. Verificação Independente (Método Analítico Direto)
- Potência hidráulica útil = $9,80665 \times 0,04 \times 35 = 13,729\text{ kW}$; $13,729 / 0,72 = 19,068\text{ kW}$ (exato).

## 16. Sensibilidade Calculada
| Rendimento $\eta$ | Potência (kW) | Impacto |
|---|---|---|
| 0,72 (Base) | 19,07 | Referência |
| 0,60 (Desgaste) | 22,88 | $+20,0\%$ |

## 17–22. Critérios de Aceitação, Interfaces, Limitações, Conclusão, Pendências e Rastreabilidade
- **Conclusão:** `CÁLCULO VERIFICADO` para o cenário sintético; aprovação executiva condicionada a dados reais de campo/contrato, texto integral da norma aplicável e emissão de ART/RRT.
- **Rastreabilidade:** `skills/conselho-tecnico-100/scripts/calc_engine/` | `tests/test_calc_engine_v2.py` e `tests/test_v21_hardening.py`.
