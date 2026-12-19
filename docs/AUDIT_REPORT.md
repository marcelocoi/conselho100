# Relatório de Auditoria Adversarial Final — `conselho100` v1.2.1

**Data:** 2026-12-19  
**Versão auditada:** `1.2.1` (branch `fix/hardening-1.2.1`, sobre baseline `1.2.0` preservado no commit `37fcfa0`)  
**Critério:** Revisão cruzada nas 13 áreas obrigatórias. Nenhum item aprovado por consenso fictício.

| # | Área | Problema / Verificação | Evidência | Impacto / Risco | Ação / Mitigação | Resultado |
|---|---|---|---|---|---|---|
| 1 | **Arquitetura** | Pacote autocontido e fonte canônica única | `skills/conselho-tecnico-100/` contém `SKILL.md`, 10 refs, `assets/MATRIZ_EQUIPE_100.csv`, `scripts/verify_calc.py` e `agents/openai.yaml` | Alto se quebrado | Validado por `tests/validate_repo.py` (`check_self_contained_skill`) | **PASS** |
| 2 | **Engenharia Civil (Geral)** | Preservação dos 100 perfis, 5 níveis e 10 referências | `MATRIZ_EQUIPE_100.csv` (100 IDs `01..100`), `SKILL.md` (N1–N5), 10 arquivos em `references/` | Crítico | Verificado automaticamente por `validate_repo.py` | **PASS** |
| 3 | **Geotecnia** | Balanço de massa seca e rejeição de perdas inválidas ($\ge 1$) | `test_05_dry_mass_loss_above_one`, `examples/02` | Alto | Corrigido em `verify_calc.py` e retestado via TDD | **PASS** |
| 4 | **Hidráulica** | Rejeição de $C \notin (0,1]$, $n \le 0$, $S > 0,10$, separação regime/alerta e análise de margem | `test_01..03`, `test_normal_depth_solver`, `examples/01` ($y_n$, Alt. A rejeitada, Alt. B +22,82%) | Crítico | Corrigido em `verify_calc.py` e `examples/01` | **PASS** |
| 5 | **Estruturas** | Bloqueio técnico sem SPT/recalque/punção/ELU-ELS/ART | `examples/03-auditoria-reengenharia-fundacao.md` | Crítico | Bloqueio preservado e reforçado | **PASS** |
| 6 | **Contratos** | Não transformar economia estimada em direito contratual | `examples/03` e `04-calculos.md` | Alto | Aditivo condicionado ao instrumento contratual | **PASS** |
| 7 | **Medições** | Não acusar superfaturamento sem critério contratual | `examples/02-memoria-terraplenagem-cubagem-dmt.md` | Alto | Reclassificado como divergência condicionada ao contrato | **PASS** |
| 8 | **Segurança do Trabalho** | Prevalência legal das NRs (NR-10, 12, 18, 35) | `04-calculos.md`, `08-fonte-normas.md`, `docs/normative-register.csv` | Crítico | Registrado como obrigação legal cogente | **PASS** |
| 9 | **Normas** | Rastreabilidade e direitos autorais ABNT | `docs/normative-register.csv` (10 colunas, data `2026-12-19`, URLs oficiais, limitações de acesso) | Alto | Diferenciadas 5 categorias normativas sem reproduzir texto protegido | **PASS** |
| 10 | **Segurança de Software** | Artefatos indevidos (`.rar`, `__pycache__`), segredos, prompt injection, CI | `.rar`/`__pycache__` removidos, `SECURITY.md`, varredura em `validate_repo.py`, CI com SHAs fixados e `contents: read` | Crítico | Validado localmente e pronto para CI | **PASS** |
| 11 | **Qualidade e Testes** | 8 falhas numéricas + 50 casos de regressão | 13/13 testes TDD verdes; 50 casos em `09-casos-de-teste.md` | Crítico | Testes determinísticos: **PASS**; testes comportamentais de IA: **NÃO EXECUTADO** (sem API paga no CI) | **PASS** (determ.) / **NÃO EXECUTADO** (IA) |
| 12 | **Portabilidade** | Honestidade de compatibilidade por plataforma | `docs/COMPATIBILITY.md` classifica explicitamente `Testada e aprovada`, `Testada com ressalvas` e `Não testada` | Médio | Nenhuma compatibilidade inventada | **PASS** |
| 13 | **Licenciamento** | Preservação da licença MIT sem alteração indevida | `LICENSE` (MIT) preservada integralmente | Médio | Nenhuma alteração realizada | **PASS** |

## Veredito de Release (`v1.2.1`)
- **Achados críticos ou altos não mitigados:** **0**
- **Decisão:** **APROVADO PARA PUBLICAÇÃO PRIVADA (`marcelocoi/conselho100`) E TAG `v1.2.1`** após aprovação do workflow GitHub Actions remoto.
