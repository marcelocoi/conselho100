# Exemplo 02 — Memória de Cálculo: Terraplenagem (Cubagem, Balanço de Massa Seca e DMT)

> **Cenário:** 100% sintético para demonstração da skill `conselho100` v1.2.1 (Nível 3 — Auditoria Crítica).  
> **Perfis acionados:** Terraplenagem, Topografia, Geotecnia, Custos/Medição, `#91` (Contraditório), `#92` (Controle Documental), `#98` (Revisor de Cálculo), `#99` (Aplicabilidade Normativa).  
> **Verificação determinística:** `python scripts/verify_calc.py --self-check`  
> **Referências:** **ABNT NBR 7182:2016** (Ensaio de compactação) e Especificações de Serviço de Terraplenagem **DNIT**.

---

## 1. Delimitação e Dados de Entrada

| Parâmetro | Valor | Unidade | Classificação |
|---|---|---|---|
| Trecho auditado | Estaca `E0+00` a `E0+20` ($L = 20,0\text{ m}$) | m | `PREMISSA EXPLÍCITA` |
| Áreas de corte ($A_1, A_m, A_2$) | $42,0;\; 48,0;\; 58,0$ | $\text{m}^2$ | `FATO DOCUMENTADO` (nota de serviço sintética) |
| Massa específica seca *in situ* ($\rho_{d,\text{corte}}$) | $1,62$ | $\text{t/m}^3$ | `PREMISSA EXPLÍCITA` (ensaio *in situ*) |
| Massa específica seca compactada ($\rho_{d,\text{aterro}}$) | $1,80$ | $\text{t/m}^3$ | `PREMISSA EXPLÍCITA` ($GC = 100\%$ NBR 7182:2016) |
| Perdas operacionais de transporte/espalhamento | $3,0\%$ ($0,03$) | fração | `PREMISSA EXPLÍCITA` |

---

## 2. Comparação de Métodos de Cubagem (`#98`)

- **Seções Médias:** $V_{\text{méd}} = 20,0 \times \frac{42,0 + 58,0}{2} = \mathbf{1.000,00\text{ m}^3}$
- **Método Prismoidal:** $V_{\text{prism}} = \frac{20,0}{6}(42,0 + 4 \times 48,0 + 58,0) = \mathbf{973,33\text{ m}^3}$
- **Divergência geométrica:** $+26,67\text{ m}^3$ (**+2,74%**).

> **Enquadramento contratual (`#91` e `#92`):** Trata-se de **divergência de método de cubagem condicionada ao critério contratual de medição** (seções médias vs. prismoidal vs. MDT topográfico), não caracterizando irregularidade automática sem confronto com a cláusula de medição vigente.

---

## 3. Balanço de Massa Seca e Destinação de Materiais

$$V_{\text{aterro}} = V_{\text{corte}} \times \frac{\rho_{d,\text{corte}}}{\rho_{d,\text{aterro}}} \times (1 - \text{perdas}) = 973,33 \times \frac{1,62}{1,80} \times 0,97 = \mathbf{849,72\text{ m}^3}$$

- **Fator de homogeneização efetivo ($f_h$):** $f_h = \frac{973,33}{849,72} = \mathbf{1,1455}$ ($1,1455\text{ m}^3$ de corte *in situ* por $1,00\text{ m}^3$ de aterro compactado).
- **Base volumétrica da DMT:** O cálculo abaixo usa **volume geométrico de corte (*in situ*)** ($973,33\text{ m}^3$), dividido entre aterro ($600,00\text{ m}^3$ a $1,20\text{ km}$) e bota-fora licenciado ($373,33\text{ m}^3$ a $2,80\text{ km}$). Caso o contrato meça transporte em volume solto ou compactado, a base deve ser convertida explicitamente.

$$\text{DMT} = \frac{600,00 \times 1,20 + 373,33 \times 2,80}{973,33} = \mathbf{1,8137\text{ km}}$$

---

## 4. Plano Executivo (`#91` e `#92`)

- **PROBLEMA:** Ausência de confirmação do critério contratual de cubagem (MDT vs. seções médias) e falta de laudos de densidade *in situ* e de compactação (NBR 7182:2016).
- **AÇÃO:** Conferir critério de medição em contrato, anexar nuvem de pontos/MDT e ensaios de campo, e confirmar a base volumétrica da DMT antes do aceite.
