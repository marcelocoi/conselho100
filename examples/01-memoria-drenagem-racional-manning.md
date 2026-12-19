# Exemplo 01 — Memória de Cálculo: Drenagem Superficial (Método Racional + Manning)

> **Cenário:** 100% sintético para demonstração da skill `conselho100` (Nível 2 — Análise Técnica).  
> **Perfis acionados:** Hidrologia/Drenagem, Geotecnia, `#91` (Contraditório), `#92` (Controle Documental), `#98` (Revisor de Cálculo), `#99` (Aplicabilidade Normativa).  
> **Normas de referência:** **DNIT IPR-724 (2ª Ed., 2006 — Manual de Drenagem de Rodovias)** e **ABNT NBR 10844:1989** (referência complementar).

---

## 1. Delimitação e Dados de Entrada

| Parâmetro | Símbolo | Valor | Unidade | Classificação |
|---|---|---|---|---|
| Área da bacia de contribuição | $A$ | $12,0$ | $\text{ha}$ ($0,12\text{ km}^2$) | `PREMISSA EXPLÍCITA` (levantamento sintético) |
| Coeficiente de escoamento superficial | $C$ | $0,65$ | adimensional | `PREMISSA EXPLÍCITA` (superfície mista pavimentada) |
| Intensidade pluviométrica ($T_R = 10\text{ anos}$) | $i$ | $120,0$ | $\text{mm/h}$ | `PREMISSA EXPLÍCITA` (IDF local sintética) |
| Rugosidade de Manning (concreto) | $n$ | $0,015$ | $\text{s/m}^{1/3}$ | `FATO DOCUMENTADO` (DNIT IPR-724) |
| Base menor do canal trapezoidal | $b$ | $1,00$ | $\text{m}$ | `PREMISSA EXPLÍCITA` |
| Inclinação dos taludes (1H:1V) | $z$ | $1,0$ | $\text{m/m}$ | `PREMISSA EXPLÍCITA` |
| Lâmina d'água de projeto | $y$ | $0,65$ | $\text{m}$ | `PREMISSA EXPLÍCITA` |
| Declividade longitudinal do canal | $S$ | $0,005$ | $\text{m/m}$ (0,5%) | `PREMISSA EXPLÍCITA` |

---

## 2. Verificação de Aplicabilidade Normativa (Perfil #99)

- **Método Racional:** Aplicável a pequenas bacias ($A = 0,12\text{ km}^2 \le 2,0\text{ km}^2$, dentro do limite usual do DNIT IPR-724).
- **Pendência para projeto executivo:** Confirmar equação IDF oficial do município, tempo de concentração ($t_c$) e tempo de retorno ($T_R$) exigido pelo órgão licenciador/contrato.

---

## 3. Cálculo da Vazão de Projeto — Método Racional

$$Q = \frac{C \cdot i \cdot A}{360}$$

$$Q = \frac{0,65 \times 120,0 \times 12,0}{360} = \frac{936,0}{360} = \mathbf{2,60\text{ m}^3/\text{s}}$$

- **Status:** `CÁLCULO VERIFICADO` (coerência dimensional conferida: $1\text{ mm/h} \times 1\text{ ha} = \frac{10^{-3}\text{ m}}{3600\text{ s}} \times 10^4\text{ m}^2 = \frac{1}{360}\text{ m}^3/\text{s}$).

---

## 4. Verificação Hidráulica do Canal — Fórmula de Manning

### 4.1 Geometria da seção molhada
- **Área molhada ($A_m$):**
  $$A_m = (b + z \cdot y) \cdot y = (1,00 + 1,0 \times 0,65) \times 0,65 = 1,65 \times 0,65 = \mathbf{1,0725\text{ m}^2}$$
- **Perímetro molhado ($P$):**
  $$P = b + 2y\sqrt{1 + z^2} = 1,00 + 2(0,65)\sqrt{2} = 1,00 + 1,8385 = \mathbf{2,8385\text{ m}}$$
- **Raio hidráulico ($R_h$):**
  $$R_h = \frac{A_m}{P} = \frac{1,0725}{2,8385} = \mathbf{0,3778\text{ m}}$$

### 4.2 Velocidade, capacidade de vazão e Número de Froude (verificado via `scripts/verify_calc.py`)
$$v = \frac{1}{n} \cdot R_h^{2/3} \cdot S^{1/2}$$

$$v = \frac{1}{0,015} \times (0,3778)^{2/3} \times (0,005)^{1/2} = \mathbf{2,4638\text{ m/s}}$$

$$Q_{\text{cap}} = A_m \cdot v = 1,0725 \times 2,4638 = \mathbf{2,6424\text{ m}^3/\text{s}}$$

- **Largura superficial ($T$) e profundidade hidráulica ($y_h$):**
  $$T = b + 2z y = 1,00 + 2(1,0)(0,65) = 2,30\text{ m}, \qquad y_h = \frac{A_m}{T} = \frac{1,0725}{2,30} = 0,4663\text{ m}$$
- **Número de Froude ($Fr$):**
  $$Fr = \frac{v}{\sqrt{g \cdot y_h}} = \frac{2,4638}{\sqrt{9,80665 \times 0,4663}} = \mathbf{1,152}$$

### 4.3 Checagens normativas (DNIT IPR-724)
| Critério | Valor Calculado | Limite de Referência | Resultado |
|---|---|---|---|
| Capacidade ($Q_{\text{cap}} \ge Q$) | $2,6424\text{ m}^3/\text{s}$ | $\ge 2,60\text{ m}^3/\text{s}$ | **ATENDE** (+1,63% de folga) |
| Velocidade mínima (autolimpeza) | $2,4638\text{ m/s}$ | $\ge 0,75\text{ m/s}$ | **ATENDE** |
| Velocidade máxima (concreto) | $2,4638\text{ m/s}$ | $\le 4,50\text{ m/s}$ | **ATENDE** |
| Regime de escoamento ($Fr$) | **$1,152$** | Evitar zona crítica ($0,85 \le Fr \le 1,15$) | **ALERTA (supercrítico próximo ao crítico)** |
| Borda livre adotada ($BL$) | $0,25\text{ m}$ | $\ge 0,20\text{ m}$ ($H_{\text{total}} = 0,90\text{ m}$) | **ATENDE** |

---

## 5. Contraditório e Riscos (Perfil #91)

- **Regime supercrítico próximo ao crítico ($Fr = 1,152$):** Pequenas perturbações de declividade ou rugosidade podem gerar ondulações e ressalto hidráulico instável. Além disso, a folga de vazão (+1,63%) é muito estreita.
- **Recomendação recalculada (`scripts/verify_calc.py`):** Reduzir a declividade para $S = 0,0025\text{ m/m}$ (com degraus/dissipadores) e adotar base $b = 1,20\text{ m}$ ($y = 0,72\text{ m}$), resultando em $v = 1,89\text{ m/s}$, $Q_{\text{cap}} = 2,61\text{ m}^3/\text{s}$ e regime **subcrítico estável** ($Fr = 0,834 < 0,85$).
- **Limite profissional:** Esta memória é uma verificação preliminar; o projeto executivo exige ART do responsável técnico.
