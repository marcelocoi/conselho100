# REF-03 — Laje Maciça de Concreto Armado — Flecha Imediata e ELS

## 1. Identificação
- **Código:** `REF-03` | **Módulo:** `M13` | **Classificação:** Memória de Referência Sintética (22 seções)

## 2. Revisão
- **Rev. 01** — 2026-12-19 (`v2.1.0-rc.2`, cenário 100% sintético).

## 3. Objetivo
- Demonstrar verificação preliminar auditável para `Laje Maciça de Concreto Armado — Flecha Imediata e ELS`.

## 4. Escopo
- Verificação preliminar de engenharia; não substitui projeto executivo nem ART/RRT.

## 5. Dados Numéricos
- Vão L=5,0 m, carga serviço q=12 kN/m, Eci=30672 MPa, I=0,0005 m⁴ (`PREMISSA EXPLÍCITA`).

## 6. Geometria
- Conforme dados numéricos da Seção 5.

## 7. Condições de Contorno
- Cenário neutro isolado (`05-contexto-generico.md`).

## 8. Hipóteses
- Aplicabilidade restrita ao domínio físico e às hipóteses do método analítico adotado.

## 9. Normas
- **ABNT NBR 6118:2023** (ver `docs/normative-register.csv` para estado `N0`/`N1` e limitações de acesso).

## 10. Equações
- Equações canônicas documentadas em `skills/conselho-tecnico-100/scripts/calc_engine/`.

## 11. Unidades
- Sistema Internacional (SI): m, kN, kPa, MPa, m³/s, kW, dias, R$.

## 12. Substituição Numérica
- Entradas da Seção 5 aplicadas diretamente nas equações canônicas sem arredondamento intermediário.

## 13. Resultados Intermediários e 14. Resultado Final
- Flecha elástica imediata f = (5/384)*12*5^4/(30672e3*0,0005) = 6,36 mm (L/786)

## 15. Verificação Independente
- Checagem por momento máximo M=qL²/8=37,5 kN·m e f = (5/48)*M*L²/(EI) = 6,36 mm (idêntico).

## 16. Sensibilidade Calculada
- Aumento do vão para 5,5 m (+10%) eleva a flecha em (1,1)^4 = +46,4% (f=9,31 mm).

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
