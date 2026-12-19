# Biblioteca de métodos, normas brasileiras e verificações — não substitui projeto de engenharia

Toda equação deve apresentar **hipóteses, unidades (SI), norma/edição de referência, base de entrada, cálculo numérico verificável, intervalo aplicável e sensibilidade**. As expressões a seguir são referências de verificação e **não dimensionamentos automáticos**. Parâmetros, carregamentos, coeficientes e normas exigem fonte específica e validação por profissional habilitado (ART/RRT).

## Verificação geral antes de selecionar equações

Definir grandeza procurada, fronteira, regime, convenção de sinais, base temporal, unidades e precisão. Registrar proveniência e intervalo de validade. Não extrapolar fórmula setorial. Para uma grandeza conservada sem fontes internas, variação do estoque = entradas − saídas no mesmo intervalo. Energia = integral da potência no tempo. Para potência constante em kW e duração em h, obter kWh. Explicitar perdas e distinguir valores nominais de medidos. Conferir por conversão independente ou balanço inverso. Avaliar extremos plausíveis sem criar tolerância. Se a incerteza atravessa o limite, verificar a regra de decisão antes do aceite.

---

## 1. Geometria, Terraplenagem e Geotecnia

**Normas de referência (Brasil):**
- **ABNT NBR 7182:2016** — Solo — Ensaio de compactação (Proctor normal, intermediário e modificado).
- **ABNT NBR 11682:2009** — Estabilidade de encostas (fatores de segurança mínimos conforme nível de segurança contra danos humanos e materiais).
- **ABNT NBR 6484:2020** — Solo — Sondagem de simples reconhecimento com SPT.
- **DNIT — Especificações de Serviço de Terraplenagem** (cortes, aterros, controle tecnológico de grau de compactação e desvio de umidade ótima $\Delta w$).

**Equações e controles obrigatórios:**
- **Seções médias:** $V \approx L \times \frac{A_1 + A_2}{2}$ [m³], para interpolação linear entre áreas [m²] separadas por $L$ [m]. **Método prismoidal** (quando a seção intermediária $A_m$ for conhecida): $V = \frac{L}{6}(A_1 + 4A_m + A_2)$. Não substituir malha real de superfície (MDT/topografia) sem justificar.
- **Limpeza/desmatamento:** $V = A \times e$ [m³], somente se projeto define área $A$ [m²] e espessura $e$ [m], e se o critério contratual permite converter área em volume.
- **Balanço de massa seca (empolamento / contração):** Volume geométrico solto, *in situ* (corte) e compactado (aterro) **não são equivalentes**. Relacionar por conservação de massa seca:
  $$V_{\text{aterro}} \cdot \rho_{d,\text{aterro}} = V_{\text{corte}} \cdot \rho_{d,\text{corte}} \cdot (1 - \text{perdas})$$
  Não aplicar fator de empolamento/contração padrão sem comprovação de ensaio (NBR 7182 / densidade *in situ*).
- **Relação massa específica úmida/seca:** $\rho_d = \frac{\rho_{\text{úmida}}}{1 + w}$, sendo $w$ o teor de umidade em fração decimal (kg água / kg sólidos).
- **Grau de compactação (GC):** $GC = \frac{\rho_{d,\text{campo}}}{\rho_{d,\text{máx}}} \times 100\%$ (conferir contra especificação de projeto/DNIT e faixa de umidade ótima $w_{\text{ót}} \pm \Delta w$).
- **Massa de aditivo por massa seca:** $m_{\text{aditivo}} = \frac{p}{100} \times m_{\text{seco}}$ apenas quando a especificação estabelece $p\%$ em relação à massa seca; separar pureza, perdas e embalagens.
- **DMT (Distância Média de Transporte):** calcular para rotas e destinos documentados, ponderada pela massa ou volume transportado:
  $$\text{DMT} = \frac{\sum (V_i \cdot d_i)}{\sum V_i}$$
  Distinguir DMT contratual reconhecida de DMT operacional real.

---

## 2. Drenagem e Hidráulica

**Normas e manuais de referência (Brasil):**
- **DNIT IPR-724 (2ª Ed., 2006)** — Manual de Drenagem de Rodovias (critérios hidrológicos, tempos de retorno, dimensionamento hidráulico, velocidades limites e borda livre).
- **ABNT NBR 10844:1989** — Instalações prediais de águas pluviais (intensidade pluviométrica, calhas, condutores verticais e horizontais).
- **ABNT NBR 15527:2019** — Aproveitamento de água de chuva de coberturas para fins não potáveis.

**Equações e controles obrigatórios:**
- **Método Racional (condições de aplicabilidade — DNIT IPR-724):**
  $$Q = \frac{C \cdot i \cdot A}{360}$$
  com $Q$ [m³/s], $i$ [mm/h], $A$ [ha] e $C$ adimensional. Exige bacia delimitada (em geral restrito a pequenas bacias, tipicamente $A \le 2\text{ km}^2$ ou limite definido pelo manual/órgão aplicável), equação IDF local, tempo de concentração ($t_c$) e tempo de retorno ($T_R$) documentados. Não arbitrar $C$, $i$ ou $T_R$ sem fonte.
- **Fórmula de Manning (escoamento uniforme em canal aberto):**
  $$Q = \frac{1}{n} \cdot A \cdot R_h^{2/3} \cdot S^{1/2}, \qquad v = \frac{Q}{A}$$
  com $A$ [m²], raio hidráulico $R_h = A/P$ [m], declividade de energia $S$ [m/m] e coeficiente de rugosidade $n$ compatível com o revestimento. Verificar obrigatoriamente:
  1. **Velocidade mínima** (autolimpeza / evitar assoreamento, conforme revestimento/manual).
  2. **Velocidade máxima admissível** (evitar erosão do revestimento — concreto, grama, solo natural, gabião).
  3. **Regime de escoamento** (Número de Froude $Fr = \frac{v}{\sqrt{g \cdot y_h}}$) e **borda livre** mínima.
- **Conduto enterrado (bueiros/galerias):** verificar diâmetro interno efetivo, rugosidade, declividade hidráulica, perdas localizadas, controle de entrada/saída, nível de jusante, recobrimento mínimo, suporte lateral, estabilidade, infiltração, sobrepressão e acesso para limpeza. PEAD corrugado não se avalia apenas por diâmetro nominal.
- **Drenagem subterrânea / pé de talude:** avaliar gradiente hidráulico, nível freático, permeabilidade, filtros/geotêxteis (critério de retenção e permeabilidade), risco de colmatação e descarga. Lei de Darcy ($Q = k \cdot i \cdot A$) é restrita ao fluxo laminar em meio poroso saturado e não substitui modelo hidrogeotécnico.
- **Dissipação de energia:** verificar energia/velocidade de saída, solo receptor, proteção contra erosão (enrocamento, bacia de dissipação), nível d'água de jusante e interferências.

---

## 3. Pavimentação

**Normas e manuais de referência (Brasil):**
- **DNIT IPR-719 (3ª Ed., 2006)** — Manual de Pavimentação (método empírico CBR/DNIT e diretrizes construtivas).
- **MeDiNa (DNIT/IPR)** — Método de Dimensionamento Nacional mecanístico-empírico para pavimentos flexíveis (quando exigido em contrato/órgão).
- **Especificações de Serviço DNIT** para reforço do subleito, sub-base, base estabilizada granulometricamente, imprimação, pintura de ligação e revestimento asfáltico (CBUQ/CA).

**Equações e controles obrigatórios:**
- **Conversão geométrica e massa:** $V = A \times e$ [m³]; $m = \rho \times A \times e$ [t] se $\rho$ [t/m³]. Exigir espessura de camada compactada, tipo de material e massa específica de projeto/ensaio (não tratar densidade estimada como valor de aceitação).
- **Aterro/reforço e estrutura do pavimento:** avaliar CBR / módulo de resiliência, expansão, granulometria, número $N$ (tráfego equivalente), drenagem, controle tecnológico e durabilidade. Alterações de espessura ou material demandam redimensionamento e autorização formal.
- **Compatibilização de cotas:** conferir cada camada (subleito / reforço / sub-base / base / imprimação / pintura de ligação / revestimento) com greide e projeto geométrico; não generalizar espessuras entre trechos ou tipos de pavimento.

---

## 4. Estruturas e Fundações

**Normas de referência (Brasil — edições verificadas em 2026-12-19):**
- **ABNT NBR 8681:2025** — Ações e segurança nas estruturas (substituiu a edição de 2003; rege estados-limite ELU/ELS, combinações de carregamento e coeficientes $\gamma_f, \psi_0, \psi_1, \psi_2$).
- **ABNT NBR 6118:2023 (com Emenda 1 de março de 2026)** — Projeto de estruturas de concreto (ELU, ELS, durabilidade, cobrimentos mínimos conforme classe de agressividade ambiental — CAA I a IV, ancoragens e detalhamento).
- **ABNT NBR 6120:2019** — Ações para o cálculo de estruturas de edificações (pesos específicos, sobrecargas e ações variáveis).
- **ABNT NBR 6122:2022** — Projeto e execução de fundações (investigação geotécnica, fatores de segurança globais e parciais, interação solo-estrutura, estacas, tubulões, sapatas e radier, controle de execução e provas de carga).

**Controles obrigatórios:**
- **Combinações e segurança (NBR 8681:2025 / NBR 6118:2023):** verificar ações permanentes ($G$), variáveis ($Q$), excepcionais e combinações normais/especiais em ELU e ELS (fissuração, flecha, vibração). Não dimensionar concreto, aço ou fundações sem geometria, carregamentos, $f_{ck}$, classe de agressividade, sondagem (NBR 6484) e detalhamento.
- **Alteração de fundação (ex.: estacas $\rightarrow$ radier):** constitui alteração estrutural e geotécnica de alta consequência (NBR 6122:2022 + NBR 6118:2023), nunca mera substituição de quantitativos. Exige verificação de capacidade de carga, recalques totais e diferenciais, punção, interação solo-estrutura, projeto revisado, ART e aprovação formal.
- **Quantitativo de aço:** derivar de listas de armação verificadas (bitolas, comprimentos de corte, ganchos, emendas/traspasses e massa linear nominal em kg/m); separar perdas, dobras e fornecimento cortado/dobrado.

---

## 5. Custos, Orçamento, Medições, Prazo e Reengenharia

**Referências oficiais (Brasil):**
- **SINAPI (Caixa/IBGE)** e **SICRO (DNIT)** — Referenciais oficiais de custos e composições unitárias.
- **ABNT NBR 12721:2006** — Avaliação de custos unitários de construção para incorporação imobiliária.
- **Acórdão TCU 2622/2013** — Parâmetros referenciais de faixas de BDI por tipologia de obra pública.
- **NR-18, NR-35, NR-12 e NR-10** — Requisitos obrigatórios de Segurança e Saúde no Trabalho (custos de SST não podem ser suprimidos em reengenharia).

**Equações e controles obrigatórios:**
- **Diferença de custo de solução (mesma base e escopo):**
  $$\Delta C = (Q_n \cdot PU_n + C_{\text{aux,novos}}) - (Q_b \cdot PU_b + C_{\text{aux,evitados}})$$
  com data-base, BDI, encargos sociais, unidades e responsabilidade de fornecimento demonstrados. Incluir transporte, preparo, ensaios, perdas, SST, manutenção e impacto de prazo.
- **Medição vs. custo incorrido:** valor de medição deriva do critério contratual e da comprovação física executada/aceita, **não** do custo incorrido ou da simples compra de materiais.
- **Prazo e caminho crítico:** desvios exigem rede lógica (CPM), calendários, restrições, avanço físico real e comparação à linha de base (*baseline*); não inferir impacto no prazo final sem checar folga total.
- **Classificação de mudança contratual:** separar obrigação prevista, omissão/incompatibilidade de projeto, alternativa técnica equivalente, acréscimo de escopo, exigência de segurança e risco de garantia. Rateio de economia exige cláusula expressa e aceite formal.

---

## 6. Validação numérica obrigatória (Perfil #98)

Testar antes de emitir qualquer resultado:
1. **Coerência dimensional** (unidades SI e fatores de conversão).
2. **Método alternativo** ou ordem de grandeza independente.
3. **Comparabilidade da base** (data-base, BDI, volume solto vs. compactado, área útil vs. total).
4. **Arredondamento e precisão** compatíveis com o critério de medição.
5. **Limites físicos e normativos** (velocidade, Froude, $GC$, fator de segurança, cobrimento).
6. **Propagação de incertezas** nos parâmetros críticos. Em planilhas, usar fórmulas auditáveis e aba explícita de fontes/hipóteses — nunca constantes ocultas.
