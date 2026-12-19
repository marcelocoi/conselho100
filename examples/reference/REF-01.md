# REF-01 — Viga de Concreto Armado — Flexão, Cisalhamento e ELS

## 1. Identificação
- **Código:** `REF-01` | **Módulo:** `M13` | **Classificação:** Memória de Referência Sintética (22 seções)

## 2. Revisão
- **Rev. 01** — 2026-12-19 (`v2.1.0-rc.2`, cenário 100% sintético).

## 3. Objetivo
- Demonstrar verificação preliminar auditável para `Viga de Concreto Armado — Flexão, Cisalhamento e ELS`.

## 4. Escopo
- Verificação preliminar de engenharia; não substitui projeto executivo nem ART/RRT.

## 5. Dados Numéricos
- Md=120 kN·m, Vsd=110 kN, bw=0,20 m, d=0,45 m, fck=30 MPa, CA-50 (`PREMISSA EXPLÍCITA`).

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
- Kmd=0,1383; x/d=0,2233<=0,45; z=0,4098 m; As=6,73 cm²; VRd2=458,23 kN; Vc0=78,20 kN; Asw,calc/s=1,80 cm²/m; Asw,min/s=1,16 cm²/m

## 15. Verificação Independente
- Equilíbrio independente: Ts = As*fyd = 6,7348e-4 * 434782,6 = 292,82 kN; Ts*z = 292,82 * 0,4098 = 120,00 kN·m (erro < 0,01%).

## 16. Sensibilidade Calculada
- Redução de d de 0,45 m para 0,42 m (-6,7%) eleva As de 6,73 para 7,28 cm² (+8,2%) e x/d para 0,261.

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
