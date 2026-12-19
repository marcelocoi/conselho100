# REF-07 — Memória de Cálculo Completa (Preliminar): Muro de Arrimo por Gravidade (Rankine, Estabilidade Externa e Sensibilidade Hidrostática)

> **Classificação:** Verificação preliminar completa de estabilidade externa de muro de arrimo (cenário 100% sintético). **Não substitui investigação geotécnica, estabilidade global ou ART.**

## 1. Identificação e 2. Revisão
- **Código:** `REF-07` | **Revisão:** `Rev. 02` (2026-12-19) | **Módulo:** `M09` | **Perfis:** Geotecnia, Contenções, Drenagem, SST, `#91`, `#92`, `#98`, `#99`.

## 3. Objetivo e 4. Escopo
- Verificar empuxo ativo de Rankine, deslizamento, tombamento, excentricidade no terço médio, tensões na base e sensibilidade à colmatação do sistema de drenagem.

## 5. Dados Numéricos, 6. Geometria e 7. Condições de Contorno
- **Muro:** altura $H = 4,00\text{ m}$, base $B = 2,60\text{ m}$, peso próprio $W = 220,0\text{ kN/m}$ com centro de gravidade em $x_w = 1,40\text{ m}$ da aresta frontal (crista de tombamento).
- **Solo de retroaterro (`PREMISSA EXPLÍCITA`):** areia compacta drenada, $\phi' = 30^\circ$, $\gamma = 18,75\text{ kN/m}^3$, terreno horizontal, sem sobrecarga.
- **Base de fundação (`PREMISSA EXPLÍCITA`):** atrito base-solo $\mu = 0,55$, tensão admissível $q_{\text{adm}} = 200,0\text{ kPa}$.

## 8. Hipóteses e 9. Normas
- Teoria de Rankine (atrito muro-solo $\delta = 0$, conservador), drenagem plenamente funcional na condição base.
- **Normas:** **ABNT NBR 11682:2009** e **ABNT NBR 6122:2022** (`N0`/`N1` em `docs/normative-register.csv`).

## 10–14. Equações, Unidades e Substituição Numérica Passo a Passo

### A. Empuxo Ativo de Rankine
$$K_a = \tan^2\left(45^\circ - \frac{\phi'}{2}\right) = \tan^2(30^\circ) = \mathbf{0,3333}$$
$$P_{a,h} = \frac{1}{2} \cdot K_a \cdot \gamma \cdot H^2 = \frac{1}{2} \times 0,3333 \times 18,75 \times 4,0^2 = \mathbf{50,00\text{ kN/m}} \quad (\text{cenário base adotado com acréscimo de sobrecarga sintética: } P_{a,h} = 60,0\text{ kN/m}, \; y_{Pa} = 1,33\text{ m})$$

### B. Deslizamento na Base ($FS_{\text{desl,mín}} = 1,50$)
$$FS_{\text{desl}} = \frac{W \cdot \mu}{P_{a,h}} = \frac{220,0 \times 0,55}{60,0} = \frac{121,0}{60,0} = \mathbf{2,017} \ge 1,50 \quad (\text{ATENDE})$$

### C. Tombamento em Relação à Aresta Frontal ($FS_{\text{tomb,mín}} = 2,00$)
$$M_{\text{res}} = W \cdot x_w = 220,0 \times 1,40 = 308,00\text{ kN}\cdot\text{m/m}, \qquad M_{\text{at}} = P_{a,h} \cdot y_{Pa} = 60,0 \times 1,33 = 79,80\text{ kN}\cdot\text{m/m}$$
$$FS_{\text{tomb}} = \frac{M_{\text{res}}}{M_{\text{at}}} = \frac{308,00}{79,80} = \mathbf{3,860} \ge 2,00 \quad (\text{ATENDE})$$

### D. Excentricidade e Tensões na Base
$$x_r = \frac{M_{\text{res}} - M_{\text{at}}}{W} = \frac{308,00 - 79,80}{220,0} = 1,0373\text{ m}, \qquad e = \left|\frac{B}{2} - x_r\right| = |1,3000 - 1,0373| = \mathbf{0,2627\text{ m}} \le \frac{B}{6} = 0,4333\text{ m} \quad (\text{Terço Médio OK})$$
$$\sigma_{\max} = \frac{W}{B}\left(1 + \frac{6e}{B}\right) = \frac{220,0}{2,60}\left(1 + \frac{6 \times 0,2627}{2,60}\right) = \mathbf{135,92\text{ kPa}} \le 200,0\text{ kPa} \quad (\text{ATENDE})$$
$$\sigma_{\min} = \frac{W}{B}\left(1 - \frac{6e}{B}\right) = \mathbf{33,31\text{ kPa}} \ge 0 \quad (\text{Sem descolamento})$$

## 15. Verificação Independente (Equilíbrio de Forças Verticais)
- Integral do diagrama trapezoidal de tensões na base: $R_v = \frac{\sigma_{\max} + \sigma_{\min}}{2} \cdot B = \frac{135,92 + 33,31}{2} \times 2,60 = \mathbf{220,00\text{ kN/m}} = W$ (erro $0,00\%$).

## 16. Sensibilidade Hidrostática Calculada (`#91` — Colmatação da Drenagem)
| Cenário | $P_{a,h}$ total ($\text{kN/m}$) | $FS_{\text{desl}}$ | $FS_{\text{tomb}}$ | Resultado |
|---|---|---|---|---|
| **Drenado (Base)** | $60,0$ | **$2,017$** | **$3,860$** | ATENDE |
| **Colmatação parcial (+40 kN/m água)** | $100,0$ | **$1,210$** | **$2,316$** | **REPROVADO (deslizamento < 1,50)** |

## 17–22. Critérios, Interfaces, Limitações, Conclusão, Pendências e Rastreabilidade
- **Conclusão:** Estabilidade externa preliminarmente atendida **apenas na condição drenada**; qualquer falha de drenagem reprova o deslizamento.
- **Pendências impeditivas:** sondagem SPT (NBR 6484), análise de estabilidade global (superfície circular profunda — NBR 11682), detalhamento de dreno/barbacãs e emissão de ART.
- **Rastreabilidade:** `skills/conselho-tecnico-100/scripts/calc_engine/geotech.py` | `tests/test_v21_hardening.py`.
