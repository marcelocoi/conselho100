# REF-12 — Memória de Cálculo Completa (Preliminar): Instalação Elétrica Trifásica — Corrente e Queda de Tensão

> **Classificação:** Verificação preliminar completa (cenário 100% sintético). **Não substitui projeto executivo, assessoria jurídica ou ART/RRT.**

## 1. Identificação e 2. Revisão
- **Código:** `REF-12` | **Revisão:** `Rev. 02` (2026-12-19) | **Módulo:** `M18` | **Perfis:** `#91`, `#92`, `#98`, `#99`.

## 3. Objetivo e 4. Escopo
- Demonstrar verificação preliminar auditável com equações explícitas e substituições passo a passo para `Instalação Elétrica Trifásica — Corrente e Queda de Tensão`.

## 5–7. Dados Numéricos, Geometria e Condições de Contorno
- Carga $P = 75\text{ kW}$, $V_L = 380\text{ V}$, $FP = 0,92$ ($\sin\varphi = 0,3919$); Alimentador $L = 80\text{ m}$, $R = 0,387\;\Omega/\text{km}$, $X = 0,080\;\Omega/\text{km}$. (`PREMISSA EXPLÍCITA`, cenário neutro).

## 8. Hipóteses e 9. Normas
- Domínio físico validado no `calc_engine`; **Normas:** **ABNT NBR 5410** (ver `docs/normative-register.csv`).

## 10–14. Equações Explícitas, Unidades e Substituição Numérica Passo a Passo
$$I = \frac{75.000}{\sqrt{3} \times 380 \times 0,92} = \mathbf{123,86\text{ A}}$$
$$\Delta V = \sqrt{3} \cdot I \cdot \frac{L}{1000}(R\cos\varphi + X\sin\varphi) = 1,7321 \times 123,86 \times 0,080 \times (0,387\times 0,92 + 0,080\times 0,3919) = \mathbf{6,64\text{ V}} \quad (\mathbf{1,75\%})$$

## 15. Verificação Independente (Método Analítico Direto)
- Checagem de potência: $P = \sqrt{3} \times 380 \times 123,86 \times 0,92 = 75.000\text{ W} = 75,00\text{ kW}$.

## 16. Sensibilidade Calculada
| Comprimento $L$ (m) | $\Delta V\%$ | Observação |
|---|---|---|
| 80 (Base) | 1,75% | Folga ampla |
| 160 | 3,50% | Próximo ao limite de 4% |

## 17–22. Critérios de Aceitação, Interfaces, Limitações, Conclusão, Pendências e Rastreabilidade
- **Conclusão:** `CÁLCULO VERIFICADO` para o cenário sintético; aprovação executiva condicionada a dados reais de campo/contrato, texto integral da norma aplicável e emissão de ART/RRT.
- **Rastreabilidade:** `skills/conselho-tecnico-100/scripts/calc_engine/` | `tests/test_calc_engine_v2.py` e `tests/test_v21_hardening.py`.
