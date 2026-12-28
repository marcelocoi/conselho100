# Registro Normativo — `conselho100` (v2.1.0-rc.2)

O registro tabular completo está em [`docs/normative-register.csv`](normative-register.csv) (codificação UTF-8, delimitador `;`).

## Distinção obrigatória de natureza normativa

| Categoria | Natureza | Exemplo | Regra no `conselho100` |
|---|---|---|---|
| **Obrigação legal** | Cogente (prevalece sobre contrato) | NRs do MTE (NR-10, NR-12, NR-18, NR-35), leis ambientais, registro ART/RRT (CONFEA/CREA, CAU) | Nunca flexibilizar ou suprimir por "reengenharia". |
| **Norma técnica** | Padrão técnico consensual (vinculante quando citada em lei/contrato) | ABNT NBR 8681:2025, NBR 6118:2023 (+Emenda 1/2026), NBR 6122:2022 | Confirmar edição vigente no Catálogo ABNT; **não reproduzir texto integral protegido por direitos autorais**. |
| **Manual de referência** | Diretriz técnica institucional | DNIT IPR-724 (Drenagem), DNIT IPR-719 (Pavimentação) | Indicar edição e verificar se o órgão/contrato adota método alternativo (ex.: MeDiNa). |
| **Critério contratual** | Regra específica do instrumento firmado | Critério de medição (MDT vs. seções médias), data-base, cláusula de rateio | Nunca presumir sem leitura do contrato vigente. |
| **Hipótese de engenharia** | Premissa adotada na ausência de dado definitivo | Valores sintéticos de $C$, $i$, $n$ ou perdas nos exemplos | Rotular obrigatoriamente como `PREMISSA EXPLÍCITA`. |

## Limitações de acesso
As normas ABNT NBR são protegidas por direitos autorais e exigem licença oficial para consulta ao texto integral. O `conselho100` registra a edição consultada em fontes públicas, mas exige que o responsável técnico confirme cláusulas específicas na norma oficial adquirida.
