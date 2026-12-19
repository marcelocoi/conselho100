# Memória de Cálculo v2-01 — Viga de Concreto Armado (Flexão Simples e Cisalhamento)

## 1. Identificação e Objetivo
- **Código:** `MEM-V2-EST-001` | **Tipo:** Memória de cálculo preliminar sintética (Módulo `M13`)
- **Objetivo:** Verificar armadura longitudinal à flexão simples e estribos ao cisalhamento (Modelo I) de viga retangular de concreto armado.

## 2. Dados de Entrada
- Momento fletor de cálculo: $M_d = 120,0\text{ kN}\cdot\text{m}$ (`PREMISSA EXPLÍCITA`)
- Força cortante de cálculo: $V_{Sd} = 110,0\text{ kN}$ (`PREMISSA EXPLÍCITA`)
- Concreto: $f_{ck} = 30\text{ MPa}$ ($\gamma_c = 1,4$) | Aço: CA-50 ($f_{yk} = 500\text{ MPa}$, $\gamma_s = 1,15$)

## 3. Geometria e Condições de Contorno
- Seção retangular: $b_w = 0,20\text{ m}$, altura útil $d = 0,45\text{ m}$ ($h = 0,50\text{ m}$).

## 4. Hipóteses
- Concreto Grupo I ($f_{ck} \le 50\text{ MPa}$), diagrama retangular simplificado ($\alpha_c = 0,85, \lambda = 0,80$), armadura simples, estribos a $90^\circ$ (Modelo I, $\theta = 45^\circ$).

## 5. Referências Normativas Verificadas
- **ABNT NBR 6118:2023 (Emenda 1/2026)** e **ABNT NBR 8681:2025** (ver `docs/normative-register.csv`).

## 6. Equações e Unidades
- $K_{md} = \frac{M_d}{b_w \cdot d^2 \cdot f_{cd}}$; $\frac{x}{d} = \frac{1 - \sqrt{1 - 2K_{md}/0,85}}{0,8}$; $A_s = \frac{M_d}{f_{yd} \cdot z}$
- $V_{Rd2} = 0,27 \cdot \alpha_{v2} \cdot f_{cd} \cdot b_w \cdot d$; $V_{c0} = 0,6 \cdot f_{ctd} \cdot b_w \cdot d$; $\frac{A_{sw}}{s} = \frac{V_{Sd} - V_{c0}}{0,9 \cdot d \cdot f_{ywd}}$

## 7. Substituição Numérica e 8. Resultados Intermediários
- $f_{cd} = 21,43\text{ MPa}$, $f_{yd} = 434,78\text{ MPa}$, $K_{md} = 0,1383$, $x/d = 0,2232 \le 0,45$, $z = 0,4098\text{ m} \Rightarrow A_s = \mathbf{6,73\text{ cm}^2}$.
- $V_{Rd2} = \mathbf{458,23\text{ kN}} \ge 110,0\text{ kN}$; $V_{c0} = 78,24\text{ kN}$; $V_{sw} = 31,76\text{ kN} \Rightarrow A_{sw}/s = \mathbf{1,80\text{ cm}^2/\text{m}}$ (verificar armadura mínima normativa).

## 9. Verificação Independente
- Executada via `calc_engine.structural.rc_beam_flexure_rect` e `rc_beam_shear_model1` (`tests/test_calc_engine_v2.py`).

## 10. Sensibilidade
- Redução de $d$ de $0,45\text{ m}$ para $0,42\text{ m}$ eleva $A_s$ em $+8,1\%$ e $x/d$ para $0,261$.

## 11. Critérios de Aceitação
- Ductilidade $x/d \le 0,45$ (**ATENDE**); compressão diagonal $V_{Sd} \le V_{Rd2}$ (**ATENDE**).

## 12. Conclusão
- Seção preliminarmente viável no ELU (flexão e cisalhamento), condicionada às verificações de ELS (flecha/fissuração), armadura mínima, ancoragem e cobrimento (CAA).

## 13. Limitações
- Não substitui projeto executivo, software certificado ou ART.

## 14. Interfaces
- Arquitetura (altura útil), instalações (furos em viga), forma/escoramento e qualidade do concreto (NBR 12655).

## 15. Rastreabilidade
- Script canônico: `skills/conselho-tecnico-100/scripts/calc_engine/structural.py` | Teste: `tests/test_calc_engine_v2.py`.
