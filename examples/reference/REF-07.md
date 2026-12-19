# REF-07 — Muro de Arrimo por Gravidade — Estabilidade Externa e Drenagem

## 1. Identificação
- **Código:** `REF-07` | **Módulo:** `M09` | **Classificação:** Memória de Referência Sintética (22 seções)

## 2. Revisão
- **Rev. 01** — 2026-12-19 (`v2.1.0-rc.2`, cenário 100% sintético).

## 3. Objetivo
- Demonstrar verificação preliminar auditável para `Muro de Arrimo por Gravidade — Estabilidade Externa e Drenagem`.

## 4. Escopo
- Verificação preliminar de engenharia; não substitui projeto executivo nem ART/RRT.

## 5. Dados Numéricos
- W=220 kN/m, xw=1,40 m, Pa,h=60 kN/m, yPa=1,33 m, B=2,60 m, mu=0,55, q_adm=200 kPa (`PREMISSA EXPLÍCITA`).

## 6. Geometria
- Conforme dados numéricos da Seção 5.

## 7. Condições de Contorno
- Cenário neutro isolado (`05-contexto-generico.md`).

## 8. Hipóteses
- Aplicabilidade restrita ao domínio físico e às hipóteses do método analítico adotado.

## 9. Normas
- **ABNT NBR 11682:2009 + NBR 6122:2022** (ver `docs/normative-register.csv` para estado `N0`/`N1` e limitações de acesso).

## 10. Equações
- Equações canônicas documentadas em `skills/conselho-tecnico-100/scripts/calc_engine/`.

## 11. Unidades
- Sistema Internacional (SI): m, kN, kPa, MPa, m³/s, kW, dias, R$.

## 12. Substituição Numérica
- Entradas da Seção 5 aplicadas diretamente nas equações canônicas sem arredondamento intermediário.

## 13. Resultados Intermediários e 14. Resultado Final
- FS_desl=2,017>=1,5; FS_tomb=3,860>=2,0; e=0,2627 m<=0,4333 m; sigma_max=135,92 kPa

## 15. Verificação Independente
- Checagem: Mres=308,0; Mat=79,8; xr=(308-79,8)/220=1,0373 m; e=|1,30-1,0373|=0,2627 m.

## 16. Sensibilidade Calculada
- Colmatação do dreno (+40 kN/m hidrostático) derruba FS_desl para 1,21 (<1,50 — REPROVADO).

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
