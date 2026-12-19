# REF-09 — Estrutura Metálica — Tração e Flambagem Elástica de Euler

## 1. Identificação
- **Código:** `REF-09` | **Módulo:** `M14` | **Classificação:** Memória de Referência Sintética (22 seções)

## 2. Revisão
- **Rev. 01** — 2026-12-19 (`v2.1.0-rc.2`, cenário 100% sintético).

## 3. Objetivo
- Demonstrar verificação preliminar auditável para `Estrutura Metálica — Tração e Flambagem Elástica de Euler`.

## 4. Escopo
- Verificação preliminar de engenharia; não substitui projeto executivo nem ART/RRT.

## 5. Dados Numéricos
- Ag=25 cm², Ae=20 cm², fy=250 MPa, fu=400 MPa; Euler: E=200 GPa, I=4500 cm⁴, KL=4,5 m (`PREMISSA EXPLÍCITA`).

## 6. Geometria
- Conforme dados numéricos da Seção 5.

## 7. Condições de Contorno
- Cenário neutro isolado (`05-contexto-generico.md`).

## 8. Hipóteses
- Aplicabilidade restrita ao domínio físico e às hipóteses do método analítico adotado.

## 9. Normas
- **ABNT NBR 8800** (ver `docs/normative-register.csv` para estado `N0`/`N1` e limitações de acesso).

## 10. Equações
- Equações canônicas documentadas em `skills/conselho-tecnico-100/scripts/calc_engine/`.

## 11. Unidades
- Sistema Internacional (SI): m, kN, kPa, MPa, m³/s, kW, dias, R$.

## 12. Substituição Numérica
- Entradas da Seção 5 aplicadas diretamente nas equações canônicas sem arredondamento intermediário.

## 13. Resultados Intermediários e 14. Resultado Final
- Nt,Rd=min(568,18; 592,59)=568,18 kN; Ne=4386,49 kN

## 15. Verificação Independente
- Checagem: 25e-4*250e3/1,10 = 568,18 kN (escoamento governa sobre ruptura).

## 16. Sensibilidade Calculada
- Aumento de KL de 4,5 para 5,5 m reduz Ne em -33,1% (para 2936,0 kN).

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
