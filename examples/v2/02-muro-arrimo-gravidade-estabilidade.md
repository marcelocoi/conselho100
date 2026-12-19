# Memória de Cálculo v2-02 — Muro de Arrimo por Gravidade (Estabilidade Externa)

## 1. Identificação e Objetivo
- **Código:** `MEM-V2-GEO-001` | **Tipo:** Memória de cálculo preliminar sintética (Módulo `M09`)
- **Objetivo:** Verificar deslizamento, tombamento, excentricidade no terço médio e tensões na base de muro de arrimo.

## 2. Dados de Entrada
- Peso próprio do muro: $W = 220,0\text{ kN/m}$ atuando em $x_w = 1,40\text{ m}$ da crista frontal (`PREMISSA EXPLÍCITA`)
- Empuxo ativo horizontal: $P_{a,h} = 60,0\text{ kN/m}$ atuando em $y_{Pa} = 1,33\text{ m}$ (`PREMISSA EXPLÍCITA`)
- Base $B = 2,60\text{ m}$, coeficiente de atrito base-solo $\mu = 0,55$, tensão admissível $q_{\text{adm}} = 200,0\text{ kPa}$.

## 3. Geometria e Condições de Contorno
- Terreno horizontal drenado (sem poropressão hidrostática — condicionada a sistema de drenagem funcional).

## 4. Hipóteses
- Empuxo de Rankine, solo granular drenado, base rígida, sem sobrecarga não declarada.

## 5. Referências Normativas Verificadas
- **ABNT NBR 11682:2009** (Estabilidade de encostas) e **ABNT NBR 6122:2022** (Fundações).

## 6. Equações e Unidades
- $FS_{\text{desl}} = \frac{W \cdot \mu}{P_{a,h}}$; $FS_{\text{tomb}} = \frac{W \cdot x_w}{P_{a,h} \cdot y_{Pa}}$; $e = \left|\frac{B}{2} - \frac{M_{\text{res}} - M_{\text{at}}}{W}\right|$; $\sigma_{\max,\min} = \frac{W}{B}\left(1 \pm \frac{6e}{B}\right)$

## 7. Substituição Numérica e 8. Resultados Intermediários
- $FS_{\text{desl}} = \frac{220 \times 0,55}{60} = \mathbf{2,017} \ge 1,50$
- $FS_{\text{tomb}} = \frac{308,0}{79,8} = \mathbf{3,860} \ge 2,00$
- $x_r = 1,0373\text{ m} \Rightarrow e = 0,2627\text{ m} \le B/6 = 0,4333\text{ m}$ (**terço médio atendido**)
- $\sigma_{\max} = \mathbf{135,90\text{ kPa}} \le 200\text{ kPa}$; $\sigma_{\min} = \mathbf{33,33\text{ kPa}} \ge 0$.

## 9. Verificação Independente
- Executada via `calc_engine.geotech.retaining_wall_stability` (`tests/test_calc_engine_v2.py`).

## 10. Sensibilidade
- Se o sistema de drenagem colmatar e gerar empuxo hidrostático adicional de $+40\text{ kN/m}$, $FS_{\text{desl}}$ cai para $1,21 < 1,50$ (reprovado).

## 11. Critérios de Aceitação
- Deslizamento ($\ge 1,5$), tombamento ($\ge 2,0$), terço médio ($e \le B/6$) e tensão na base ($\sigma_{\max} \le q_{\text{adm}}$): **ATENDE** na condição drenada.

## 12. Conclusão
- Estabilidade externa preliminarmente atendida; **aprovação condicionada** a sondagem SPT (NBR 6484), análise de estabilidade global (superfície profunda) e projeto de drenagem.

## 13. Limitações
- Não substitui investigação geotécnica, análise de estabilidade global nem ART.

## 14. Interfaces
- Drenagem subterrânea, vizinhança, escavação/fases construtivas (NR-18) e instrumentação.

## 15. Rastreabilidade
- Script canônico: `skills/conselho-tecnico-100/scripts/calc_engine/geotech.py` | Teste: `tests/test_calc_engine_v2.py`.
