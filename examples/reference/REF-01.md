# REF-01 — Memória de Cálculo Completa (Preliminar): Viga de Concreto Armado (Flexão, Cisalhamento, Armadura Mínima, Ancoragem e Flecha)

> **Classificação:** Verificação preliminar completa de viga retangular biapoiada (cenário 100% sintético). **Não substitui projeto executivo, detalhamento completo ou ART.**

## 1. Identificação e 2. Revisão
- **Código:** `REF-01` | **Revisão:** `Rev. 02` (2026-12-19) | **Módulo:** `M13` | **Perfis:** Estruturas, Qualidade, `#91`, `#92`, `#98`, `#99`.

## 3. Objetivo e 4. Escopo
- Verificar no **ELU** (flexão simples, cisalhamento Modelo I, ductilidade, armadura mínima e ancoragem básica) e no **ELS** (flecha elástica imediata) uma viga retangular de concreto armado.

## 5. Dados Numéricos, 6. Geometria e 7. Condições de Contorno
- **Geometria:** seção retangular $b_w = 0,20\text{ m}$, altura total $h = 0,50\text{ m}$, cobrimento $c = 30\text{ mm}$ (CAA II), altura útil $d = 0,45\text{ m}$, vão teórico biapoiado $L = 5,00\text{ m}$.
- **Materiais:** Concreto $C30$ ($f_{ck} = 30\text{ MPa}$, $\gamma_c = 1,4$, $E_{ci} = 5600\sqrt{30} = 30.672\text{ MPa}$); Aço CA-50 ($f_{yk} = 500\text{ MPa}$, $\gamma_s = 1,15$).
- **Solicitações de cálculo (ELU — `PREMISSA EXPLÍCITA`):** $M_d = 120,0\text{ kN}\cdot\text{m}$, $V_{Sd} = 110,0\text{ kN}$.
- **Carga de serviço (ELS — `PREMISSA EXPLÍCITA`):** $q_{\text{serv}} = 12,0\text{ kN/m}$, momento de inércia bruto $I_c = \frac{b_w h^3}{12} = \frac{0,20 \times 0,50^3}{12} = 2,0833 \times 10^{-3}\text{ m}^4$.

## 8. Hipóteses e 9. Normas
- Concreto Grupo I ($f_{ck} \le 50\text{ MPa}$), diagrama retangular simplificado ($\alpha_c = 0,85, \lambda = 0,80$), estribos a $90^\circ$ (Modelo I, $\theta = 45^\circ$).
- **Normas:** **ABNT NBR 6118:2023 (Emenda 1/2026)** e **ABNT NBR 8681:2025** (estado `N1` em `docs/normative-register.csv`; texto integral protegido por direitos autorais).

## 10. Equações, 11. Unidades e 12–14. Substituição Numérica Passo a Passo

### A. Resistências de cálculo
$$f_{cd} = \frac{f_{ck}}{\gamma_c} = \frac{30}{1,4} = 21,4286\text{ MPa} = 21.428,6\text{ kPa}, \qquad f_{yd} = \frac{f_{yk}}{\gamma_s} = \frac{500}{1,15} = 434,7826\text{ MPa} = 434.782,6\text{ kPa}$$

### B. Flexão Simples (ELU)
$$K_{md} = \frac{M_d}{b_w \cdot d^2 \cdot f_{cd}} = \frac{120,0}{0,20 \times 0,45^2 \times 21.428,6} = \frac{120,0}{867,857} = \mathbf{0,1383}$$
$$\frac{x}{d} = \frac{1 - \sqrt{1 - \frac{2 K_{md}}{0,85}}}{0,8} = \frac{1 - \sqrt{1 - \frac{2 \times 0,1383}{0,85}}}{0,8} = \frac{1 - 0,82135}{0,8} = \mathbf{0,2233} \le 0,45 \quad (\text{Ductilidade OK})$$
$$x = 0,2233 \times 0,45 = 0,1005\text{ m}, \qquad z = d(1 - 0,4 \cdot x/d) = 0,45(1 - 0,4 \times 0,2233) = \mathbf{0,4098\text{ m}}$$
$$A_s = \frac{M_d}{f_{yd} \cdot z} = \frac{120,0}{434.782,6 \times 0,4098} \times 10^4 = \mathbf{6,73\text{ cm}^2}$$
- **Armadura longitudinal mínima ($\rho_{\min} = 0,15\%$):** $A_{s,\min} = 0,0015 \times 20 \times 50 = \mathbf{1,50\text{ cm}^2} < 6,73\text{ cm}^2$ (adotar $6,73\text{ cm}^2$, ex.: $4\phi 16\text{ mm} = 8,04\text{ cm}^2$).

### C. Cisalhamento — Modelo I (ELU)
$$\alpha_{v2} = 1 - \frac{f_{ck}}{250} = 1 - \frac{30}{250} = 0,88$$
$$V_{Rd2} = 0,27 \cdot \alpha_{v2} \cdot f_{cd} \cdot b_w \cdot d = 0,27 \times 0,88 \times 21.428,6 \times 0,20 \times 0,45 = \mathbf{458,23\text{ kN}} \ge 110,0\text{ kN} \quad (\text{Biela OK})$$
$$f_{ctm} = 0,3 \cdot f_{ck}^{2/3} = 0,3 \times 30^{2/3} = 2,8965\text{ MPa}, \qquad f_{ctd} = \frac{0,7 \cdot f_{ctm}}{1,4} = 1,4482\text{ MPa}$$
$$V_{c0} = 0,6 \cdot f_{ctd} \cdot b_w \cdot d = 0,6 \times 1.448,2 \times 0,20 \times 0,45 = \mathbf{78,20\text{ kN}}$$
$$V_{sw} = V_{Sd} - V_{c0} = 110,0 - 78,20 = 31,80\text{ kN}$$
$$\left(\frac{A_{sw}}{s}\right)_{\text{calc}} = \frac{V_{sw}}{0,9 \cdot d \cdot f_{ywd}} = \frac{31,80}{0,9 \times 0,45 \times 434.782,6} \times 10^4 = \mathbf{1,81\text{ cm}^2/\text{m}}$$
$$\left(\frac{A_{sw}}{s}\right)_{\min} = 0,2 \cdot \frac{f_{ctm}}{f_{ywk}} \cdot b_w = 0,2 \times \frac{2,8965}{500} \times 20 \times 100 = \mathbf{2,32\text{ cm}^2/\text{m}} \quad (\text{Governa a armadura mínima!})$$
- **Adotado:** $\max(1,81;\; 2,32) = \mathbf{2,32\text{ cm}^2/\text{m}}$.

### D. Ancoragem Básica ($\phi = 16\text{ mm}$, boa aderência $f_{bd} \approx 3,10\text{ MPa}$ — premissa explícita)
$$l_b = \frac{\phi}{4} \cdot \frac{f_{yd}}{f_{bd}} = \frac{16}{4} \times \frac{434,78}{3,10} = \mathbf{561,0\text{ mm}}$$

### E. Flecha Elástica Imediata (ELS — estádio I de referência)
$$f_{\text{imed}} = \frac{5}{384} \cdot \frac{q_{\text{serv}} \cdot L^4}{E_{ci} \cdot I_c} = \frac{5}{384} \times \frac{12,0 \times 5,0^4}{30.672 \times 10^3 \times 2,0833 \times 10^{-3}} = \mathbf{1,53\text{ mm}} \quad \left(\frac{L}{3.274}\right)$$

## 15. Verificação Independente (Equilíbrio Estático Direto)
- Força de tração no aço: $T_s = A_s \cdot f_{yd} = 6,7348 \times 10^{-4} \times 434.782,6 = 292,82\text{ kN}$.
- Momento resistente: $M_R = T_s \cdot z = 292,82 \times 0,4098 = \mathbf{120,00\text{ kN}\cdot\text{m}} = M_d$ (erro $< 0,01\%$).

## 16. Sensibilidade Calculada
| Variação | Parâmetro Alterado | Novo $A_s$ ($\text{cm}^2$) | Novo $x/d$ | Impacto |
|---|---|---|---|---|
| Base | $d = 0,45\text{ m}, f_{ck} = 30\text{ MPa}$ | $6,73$ | $0,2233$ | Referência |
| Erro de execução de cobrimento | $d = 0,42\text{ m}$ ($-6,7\%$) | $7,34$ | $0,2606$ | $+9,0\%$ em $A_s$ |
| Queda de resistência do concreto | $f_{ck} = 25\text{ MPa}$ | $6,89$ | $0,2741$ | $+2,3\%$ em $A_s$ |

> **Nota normativa:** O limite de ductilidade $x/d \le 0,45$ aplica-se especificamente a concreto Grupo I ($f_{ck} \le 50\text{ MPa}$, ABNT NBR 6118:2023) e **não** constitui critério universal para concretos de alta resistência (Grupo II) ou outras normas.

## 17. Critérios de Aceitação, 18. Interfaces, 19. Limitações, 20. Conclusão, 21. Pendências e 22. Rastreabilidade
- **Aceitação:** $x/d = 0,2233 \le 0,45$ (**OK**); $V_{Sd} \le V_{Rd2}$ (**OK**); estribo mínimo governa ($2,32\text{ cm}^2/\text{m}$).
- **Interfaces:** Arquitetura ($h = 50\text{ cm}$), instalações (proibir furos não verificados), escoramento e controle de concreto (NBR 12655).
- **Pendências para projeto executivo:** verificação de fissuração (ELS-W), flecha diferida no tempo (fluência/retração — estádio II), decalagem do diagrama de momentos e emissão de ART.
- **Rastreabilidade:** `skills/conselho-tecnico-100/scripts/calc_engine/structural.py` | `tests/test_v21_hardening.py`.
