# Exemplo 02 — Memória de Cálculo: Terraplenagem (Cubagem, Balanço de Massa Seca e DMT)

> **Cenário:** 100% sintético para demonstração da skill `conselho100` (Nível 3 — Auditoria Crítica).  
> **Perfis acionados:** Terraplenagem, Topografia, Geotecnia, Custos/Medição, `#91` (Contraditório), `#92` (Controle Documental), `#98` (Revisor de Cálculo), `#99` (Aplicabilidade Normativa).  
> **Normas de referência:** **ABNT NBR 7182:2016** (Ensaio de compactação) e Especificações de Serviço de Terraplenagem **DNIT**.

---

## 1. Delimitação e Dados de Entrada

| Parâmetro | Valor | Unidade | Classificação |
|---|---|---|---|
| Trecho auditado | Estaca `E0+00` a `E0+20` ($L = 20,0\text{ m}$) | m | `PREMISSA EXPLÍCITA` |
| Área de corte na seção inicial ($A_1$) | $42,0$ | $\text{m}^2$ | `FATO DOCUMENTADO` (nota de serviço sintética) |
| Área de corte na seção intermediária ($A_m$) | $48,0$ | $\text{m}^2$ | `FATO DOCUMENTADO` |
| Área de corte na seção final ($A_2$) | $58,0$ | $\text{m}^2$ | `FATO DOCUMENTADO` |
| Massa específica seca *in situ* ($\rho_{d,\text{corte}}$) | $1,62$ | $\text{t/m}^3$ | `PREMISSA EXPLÍCITA` (ensaio *in situ*) |
| Massa específica seca compactada ($\rho_{d,\text{aterro}}$) | $1,80$ | $\text{t/m}^3$ | `PREMISSA EXPLÍCITA` ($GC = 100\%$ NBR 7182:2016) |
| Perdas operacionais de transporte/espalhamento | $3,0\%$ | % | `PREMISSA EXPLÍCITA` |

---

## 2. Comparação de Métodos de Cubagem (Perfil #98)

### 2.1 Método das Seções Médias
$$V_{\text{méd}} = L \times \frac{A_1 + A_2}{2} = 20,0 \times \frac{42,0 + 58,0}{2} = \mathbf{1.000,00\text{ m}^3}$$

### 2.2 Método Prismoidal (mais preciso quando há seção intermediária $A_m$)
$$V_{\text{prism}} = \frac{L}{6}(A_1 + 4A_m + A_2) = \frac{20,0}{6}(42,0 + 4 \times 48,0 + 58,0) = \frac{20,0 \times 292,0}{6} = \mathbf{973,33\text{ m}^3}$$

- **Divergência detectada:** O método das seções médias superestima o volume em **+26,67 m³ (+2,74%)** frente ao método prismoidal. Em auditoria de medição, prevalece o critério contratual ou a superfície MDT (topografia real).

---

## 3. Balanço de Massa Seca (Corte $\rightarrow$ Aterro Compactado)

Volumes geométricos de corte e aterro **não são equivalentes**. Pela conservação de massa seca:

$$V_{\text{aterro}} = V_{\text{corte}} \times \frac{\rho_{d,\text{corte}}}{\rho_{d,\text{aterro}}} \times (1 - \text{perdas})$$

$$V_{\text{aterro}} = 973,33 \times \frac{1,62}{1,80} \times (1 - 0,03) = 973,33 \times 0,90 \times 0,97 = \mathbf{849,72\text{ m}^3}$$

- **Fator de homogeneização efetivo:** $f_h = \frac{973,33}{849,72} \approx \mathbf{1,145}$ (são necessários $1,145\text{ m}^3$ de corte para produzir $1,00\text{ m}^3$ de aterro compactado a $GC = 100\%$).

---

## 4. Cálculo da DMT Ponderada

Supondo destinação documentada do volume $V_{\text{prism}} = 973,33\text{ m}^3$:
- Rota A (aterro próximo): $V_1 = 600,00\text{ m}^3$ a $d_1 = 1,20\text{ km}$
- Rota B (bota-fora licenciado): $V_2 = 373,33\text{ m}^3$ a $d_2 = 2,80\text{ km}$

$$\text{DMT} = \frac{V_1 \cdot d_1 + V_2 \cdot d_2}{V_1 + V_2} = \frac{600,00 \times 1,20 + 373,33 \times 2,80}{973,33} = \frac{720,00 + 1.045,32}{973,33} = \mathbf{1,81\text{ km}}$$

---

## 5. Contraditório e Plano Executivo (Perfil #91)

- **PROBLEMA:** Medição proposta por seções médias ($1.000\text{ m}^3$) sem desconto prismoidal nem ensaio de densidade *in situ* anexado.
- **IMPACTO:** Superfaturamento potencial de $2,74\%$ na cubagem e risco de déficit de material de empréstimo caso o fator de homogeneização real divirja de $1,145$.
- **AÇÃO:** Exigir nuvem de pontos/MDT do levantamento primitivo e final, anexar ensaios de compactação (ABNT NBR 7182:2016) e separar DMT contratual de DMT operacional antes do aceite da medição.
