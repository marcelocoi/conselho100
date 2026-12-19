# REF-11 — Terraplenagem — Cubagem Prismoidal, Massa Seca e DMT

## 1. Identificação
- **Código:** `REF-11` | **Módulo:** `M10` | **Classificação:** Memória de Referência Sintética (22 seções)

## 2. Revisão
- **Rev. 01** — 2026-12-19 (`v2.1.0-rc.2`, cenário 100% sintético).

## 3. Objetivo
- Demonstrar verificação preliminar auditável para `Terraplenagem — Cubagem Prismoidal, Massa Seca e DMT`.

## 4. Escopo
- Verificação preliminar de engenharia; não substitui projeto executivo nem ART/RRT.

## 5. Dados Numéricos
- L=20 m, A1=42, Am=48, A2=58 m²; rho_d,corte=1,62, rho_d,aterro=1,80 t/m³, perdas=3% (`PREMISSA EXPLÍCITA`).

## 6. Geometria
- Conforme dados numéricos da Seção 5.

## 7. Condições de Contorno
- Cenário neutro isolado (`05-contexto-generico.md`).

## 8. Hipóteses
- Aplicabilidade restrita ao domínio físico e às hipóteses do método analítico adotado.

## 9. Normas
- **ABNT NBR 7182:2016 + DNIT** (ver `docs/normative-register.csv` para estado `N0`/`N1` e limitações de acesso).

## 10. Equações
- Equações canônicas documentadas em `skills/conselho-tecnico-100/scripts/calc_engine/`.

## 11. Unidades
- Sistema Internacional (SI): m, kN, kPa, MPa, m³/s, kW, dias, R$.

## 12. Substituição Numérica
- Entradas da Seção 5 aplicadas diretamente nas equações canônicas sem arredondamento intermediário.

## 13. Resultados Intermediários e 14. Resultado Final
- V_med=1000 m³; V_prism=973,33 m³ (+2,74%); V_aterro=849,72 m³ (fh=1,1455); DMT=1,8137 km

## 15. Verificação Independente
- Massa seca corte = 973,33*1,62*0,97 = 1529,49 t; V_aterro = 1529,49/1,80 = 849,72 m³.

## 16. Sensibilidade Calculada
- Perdas de 6% em vez de 3% reduzem V_aterro para 823,44 m³ (fh=1,182).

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
