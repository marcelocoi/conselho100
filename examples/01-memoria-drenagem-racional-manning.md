# Exemplo 01 — Memória de Cálculo: Drenagem Superficial (Método Racional + Manning)

> **Cenário:** 100% sintético para demonstração da skill `conselho100` v1.2.1 (Nível 2 — Análise Técnica).  
> **Perfis acionados:** Hidrologia/Drenagem, Geotecnia, `#91` (Contraditório), `#92` (Controle Documental), `#98` (Revisor de Cálculo), `#99` (Aplicabilidade Normativa).  
> **Verificação determinística:** `python scripts/verify_calc.py --self-check`  
> **Referências consultadas:** **DNIT IPR-724 (2ª Ed., 2006 — Manual de Drenagem de Rodovias)** (manual de referência) e **ABNT NBR 10844:1989** (norma técnica complementar para sistemas prediais).

---

## 1. Delimitação, Dados de Entrada e Separação de Fontes

| Parâmetro | Símbolo | Valor | Unidade | Natureza / Origem |
|---|---|---|---|---|
| Área da bacia de contribuição | $A$ | $12,0$ | $\text{ha}$ ($0,12\text{ km}^2$) | `PREMISSA EXPLÍCITA` (hipótese sintética) |
| Coeficiente de escoamento superficial | $C$ | $0,65$ | adimensional | `PREMISSA EXPLÍCITA` (hipótese sintética) |
| Intensidade pluviométrica ($T_R = 10\text{ anos}$) | $i$ | $120,0$ | $\text{mm/h}$ | `PREMISSA EXPLÍCITA` (IDF sintética) |
| Rugosidade de Manning (concreto) | $n$ | $0,015$ | $\text{s/m}^{1/3}$ | Manual de referência (DNIT IPR-724) |
| Base menor / Talude / Lâmina / Declividade | $b, z, y, S$ | $1,00\text{ m}; 1,0; 0,65\text{ m}; 0,005\text{ m/m}$ | SI | `PREMISSA EXPLÍCITA` (geometria sintética) |

> **Separação obrigatória:** Os parâmetros $A, C, i, b, z, y, S$ e a faixa de velocidade $[0,75; 4,50]\text{ m/s}$ são hipóteses/referências de manual para concreto; em projeto real exigem confirmação na IDF local, no contrato e no texto integral da norma aplicável.

---

## 2. Vazão de Projeto — Método Racional

$$Q = \frac{C \cdot i \cdot A}{360} = \frac{0,65 \times 120,0 \times 12,0}{360} = \mathbf{2,6000\text{ m}^3/\text{s}}$$

- **Aplicabilidade (`#99`):** $A = 0,12\text{ km}^2 \le 2,0\text{ km}^2$ (dentro do domínio usual do Método Racional no DNIT IPR-724).

---

## 3. Verificação Hidráulica Comparativa (Manning + Profundidade Normal + Froude)

| Cenário | Geometria ($b, z, y, S$) | $y_n$ p/ $Q=2,60$ | $Q_{\text{cap}}$ ($\text{m}^3/\text{s}$) | Margem s/ $Q$ | $v$ ($\text{m/s}$) | $Fr$ | Regime físico |
|---|---|---|---|---|---|---|---|
| **Original** | $b=1,00\text{ m}; z=1; y=0,65\text{ m}; S=0,0050$ | $0,6445\text{ m}$ | $2,6424$ | **+1,63%** | $2,4638$ | $1,152$ | Supercrítico |
| **Alt. A (insuficiente)** | $b=1,20\text{ m}; z=1; y=0,72\text{ m}; S=0,0025$ | $0,7179\text{ m}$ | $2,6135$ | **+0,52%** | $1,8905$ | $0,834$ | Subcrítico |
| **Alt. B (robusta)** | $b=1,40\text{ m}; z=1; y=0,75\text{ m}; S=0,0025$ | $0,6644\text{ m}$ | $3,1933$ | **+22,82%** | $1,9803$ | $0,848$ | Subcrítico |

### Análise técnica e sensibilidade (`#91` e `#98`)
1. **Por que a Alternativa A NÃO é recomendada:** Apesar de reduzir $Fr$ de $1,152$ para $0,834$, sua margem hidráulica cai para apenas **+0,52%** ($2,6135$ vs. $2,6000\text{ m}^3/\text{s}$). Reduzir o Número de Froude isoladamente não torna uma solução superior.
2. **Separação obrigatória (capacidade nominal × profundidade normal × borda livre × estabilidade global):** A margem de **+22,82%** da Alternativa B é uma **folga de projeto adotada como hipótese de robustez** (não um critério normativo universal). A aprovação executiva exige verificar separadamente profundidade normal ($y_n = 0,6644\text{ m}$), borda livre ($BL \ge 0,20\text{ m}$ sobre $y_n$), curva de remanso, nível d'água de jusante e dissipação de energia.
3. **Sensibilidade à rugosidade ($n$) e declividade ($S$):** Se o concreto envelhecer de $n = 0,015$ para $n = 0,017$ (+13,3%), a capacidade cai em $-11,8\%$: o canal Original ($2,33\text{ m}^3/\text{s}$) e a Alt. A ($2,31\text{ m}^3/\text{s}$) extravasam, enquanto a **Alt. B** mantém $2,82\text{ m}^3/\text{s} > 2,60\text{ m}^3/\text{s}$. O limite `slope <= 0.10` no verificador é uma **hipótese metodológica** de pequena declividade ($\cos\theta \ge 0,995$) para validade de Manning, e não um limite normativo universal.
4. **Limite profissional:** Verificação preliminar sintética; projeto executivo exige levantamento topográfico, IDF oficial e ART.
