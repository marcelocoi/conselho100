# REF-14 — Memória de Cálculo Completa (Preliminar): Planejamento CPM — Folga Negativa, Duração e Caminho Crítico

> **Classificação:** Verificação preliminar completa (cenário 100% sintético). **Não substitui projeto executivo, assessoria jurídica ou ART/RRT.**

## 1. Identificação e 2. Revisão
- **Código:** `REF-14` | **Revisão:** `Rev. 02` (2026-12-19) | **Módulo:** `M04` | **Perfis:** `#91`, `#92`, `#98`, `#99`.

## 3. Objetivo e 4. Escopo
- Demonstrar verificação preliminar auditável com equações explícitas e substituições passo a passo para `Planejamento CPM — Folga Negativa, Duração e Caminho Crítico`.

## 5–7. Dados Numéricos, Geometria e Condições de Contorno
- Atividade crítica A: $ES = 10, EF = 20, LS = 5, LF = 15$ (duração $= 10\text{ dias}$). (`PREMISSA EXPLÍCITA`, cenário neutro).

## 8. Hipóteses e 9. Normas
- Domínio físico validado no `calc_engine`; **Normas:** **PMI / ISO 21502** (ver `docs/normative-register.csv`).

## 10–14. Equações Explícitas, Unidades e Substituição Numérica Passo a Passo
$$D_{\text{cedo}} = EF - ES = 20 - 10 = 10\text{ d}, \qquad D_{\text{tarde}} = LF - LS = 15 - 5 = 10\text{ d} \quad (\text{coerente})$$
$$TF = LS - ES = 5 - 10 = \mathbf{-5,0\text{ dias}} \Rightarrow \text{status: } \texttt{folga\_negativa\_atraso} \quad (\text{crítica com atraso})$$

## 15. Verificação Independente (Método Analítico Direto)
- Checagem pelo término: $LF - EF = 15 - 20 = -5,0\text{ dias} = TF$ (idêntico).

## 16. Sensibilidade Calculada
| Ação | Novo $ES/EF$ | Novo $TF$ | Status |
|---|---|---|---|
| Base | 10 / 20 | $-5$ d | Atraso crítico |
| Aceleração 5 d | 5 / 15 | $0$ d | Crítico no prazo |

## 17–22. Critérios de Aceitação, Interfaces, Limitações, Conclusão, Pendências e Rastreabilidade
- **Conclusão:** `CÁLCULO VERIFICADO` para o cenário sintético; aprovação executiva condicionada a dados reais de campo/contrato, texto integral da norma aplicável e emissão de ART/RRT.
- **Rastreabilidade:** `skills/conselho-tecnico-100/scripts/calc_engine/` | `tests/test_calc_engine_v2.py` e `tests/test_v21_hardening.py`.
