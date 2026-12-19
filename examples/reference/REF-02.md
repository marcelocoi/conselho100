# REF-02 — Pilar de Concreto Armado — Esbeltez e Esforços Combinados

## 1. Identificação
- **Código:** `REF-02` | **Módulo:** `M13` | **Classificação:** Memória de Referência Sintética (22 seções)

## 2. Revisão
- **Rev. 01** — 2026-12-19 (`v2.1.0-rc.2`, cenário 100% sintético).

## 3. Objetivo
- Demonstrar verificação preliminar auditável para `Pilar de Concreto Armado — Esbeltez e Esforços Combinados`.

## 4. Escopo
- Verificação preliminar de engenharia; não substitui projeto executivo nem ART/RRT.

## 5. Dados Numéricos
- Seção 25x40 cm, le=3,00 m, Nd=1200 kN, fck=30 MPa (`PREMISSA EXPLÍCITA`).

## 6. Geometria
- Conforme dados numéricos da Seção 5.

## 7. Condições de Contorno
- Cenário neutro isolado (`05-contexto-generico.md`).

## 8. Hipóteses
- Aplicabilidade restrita ao domínio físico e às hipóteses do método analítico adotado.

## 9. Normas
- **ABNT NBR 6118:2023 + NBR 8681:2025** (ver `docs/normative-register.csv` para estado `N0`/`N1` e limitações de acesso).

## 10. Equações
- Equações canônicas documentadas em `skills/conselho-tecnico-100/scripts/calc_engine/`.

## 11. Unidades
- Sistema Internacional (SI): m, kN, kPa, MPa, m³/s, kW, dias, R$.

## 12. Substituição Numérica
- Entradas da Seção 5 aplicadas diretamente nas equações canônicas sem arredondamento intermediário.

## 13. Resultados Intermediários e 14. Resultado Final
- lambda = sqrt(12)*3,00/0,25 = 41,57 (pilar medianamente esbelto — 2ª ordem obrigatória)

## 15. Verificação Independente
- Checagem analítica: raio de giração i = h/sqrt(12) = 0,07217 m; lambda = le/i = 3,00/0,07217 = 41,57.

## 16. Sensibilidade Calculada
- Aumento de le para 3,60 m (+20%) eleva lambda para 49,88, exigindo aumento da rigidez ou armadura.

## 17. Critérios de Aceitação
- Conformidade simultânea com limites normativos vigentes, critérios contratuais e ensaios de campo.

## 18. Interfaces
- Compatibilização obrigatória com `#91` (Contraditório), `#92` (Controle Documental), `#98` (Cálculo) e `#99` (Normas).

## 19. Limitações
- Não substitui software certificado, ensaios laboratoriais/de campo, assessoria jurídica ou ART/RRT.

## 20. Conclusão
- `CÁLCULO VERIFICADO` para o cenário sintético; aprovação executiva condicionada às pendências da Seção 21.

## 21. Pendências
- Confirmar dados reais de campo/sondagem/contrato, texto integral da norma aplicável e emissão de ART/RRT.

## 22. Rastreabilidade
- Motor: `skills/conselho-tecnico-100/scripts/calc_engine/` | Testes: `tests/test_v21_hardening.py` e `tests/test_calc_engine_v2.py`.
