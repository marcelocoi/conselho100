# REF-03 — Memória de Cálculo Completa (Preliminar): Laje Maciça de Concreto Armado — Flecha Elástica Imediata (ELS)

> **Classificação:** Verificação preliminar completa (cenário 100% sintético). **Não substitui projeto executivo, assessoria jurídica ou ART/RRT.**

## 1. Identificação e 2. Revisão
- **Código:** `REF-03` | **Revisão:** `Rev. 02` (2026-12-19) | **Módulo:** `M13` | **Perfis:** `#91`, `#92`, `#98`, `#99`.

## 3. Objetivo e 4. Escopo
- Demonstrar verificação preliminar auditável com equações explícitas e substituições passo a passo para `Laje Maciça de Concreto Armado — Flecha Elástica Imediata (ELS)`.

## 5–7. Dados Numéricos, Geometria e Condições de Contorno
- Faixa unitária $b = 1,00\text{ m}$, vão biapoiado $L = 5,00\text{ m}$, carga de serviço $q = 12,0\text{ kN/m}$, $E_{ci} = 30.672\text{ MPa}$, $I = 5,0 \times 10^{-4}\text{ m}^4$. (`PREMISSA EXPLÍCITA`, cenário neutro).

## 8. Hipóteses e 9. Normas
- Domínio físico validado no `calc_engine`; **Normas:** **ABNT NBR 6118:2023** (ver `docs/normative-register.csv`).

## 10–14. Equações Explícitas, Unidades e Substituição Numérica Passo a Passo
$$f_{\text{imed}} = \frac{5}{384} \cdot \frac{q \cdot L^4}{E_{ci} \cdot I} = \frac{5}{384} \times \frac{12,0 \times 5,0^4}{30.672 \times 10^3 \times 5,0 \times 10^{-4}} = \frac{97,656}{15.336,0} = 0,006368\text{ m} = \mathbf{6,37\text{ mm}} \quad \left(\frac{L}{785}\right)$$

## 15. Verificação Independente (Método Analítico Direto)
- Checagem via momento máximo $M = \frac{qL^2}{8} = \frac{12 \times 25}{8} = 37,5\text{ kN}\cdot\text{m}$; $f = \frac{5}{48}\frac{M L^2}{E I} = \frac{5}{48}\frac{37,5 \times 25}{15.336} = 0,006368\text{ m} = 6,37\text{ mm}$ (erro $0,00\%$).

## 16. Sensibilidade Calculada
| Cenário | Vão $L$ (m) | $f_{\text{imed}}$ (mm) | Variação |
|---|---|---|---|
| Base | 5,00 | 6,37 | Referência |
| Vão +10% | 5,50 | 9,32 | $+46,4\%$ ($1,1^4$) |

## 17–22. Critérios de Aceitação, Interfaces, Limitações, Conclusão, Pendências e Rastreabilidade
- **Conclusão:** `CÁLCULO VERIFICADO` para o cenário sintético; aprovação executiva condicionada a dados reais de campo/contrato, texto integral da norma aplicável e emissão de ART/RRT.
- **Rastreabilidade:** `skills/conselho-tecnico-100/scripts/calc_engine/` | `tests/test_calc_engine_v2.py` e `tests/test_v21_hardening.py`.
