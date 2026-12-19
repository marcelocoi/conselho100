# Changelog

Todas as mudanças relevantes deste projeto são documentadas neste arquivo.

## [2.0.0] - 2026-12-19

### Adicionado (Conselho de Engenharia Corporativo 2.0)
- **30 Módulos Corporativos (`M01`–`M30`)** integrados em `skills/conselho-tecnico-100/modules/` com carregamento seletivo.
- **20 Tipologias de Empreendimentos** documentadas em `skills/conselho-tecnico-100/typologies/`.
- **Motor de Cálculo Modular (`calc_engine/`)** com **60 novas rotinas determinísticas** em 6 disciplinas (`structural`, `geotech`, `hydraulics_sanitation`, `transport_paving`, `electrical_hvac`, `contracts_cost`), totalizando 66 rotinas validadas.
- **Biblioteca de 100 Memórias de Cálculo e Estudos de Caso (15 seções)** em `examples/v2/` (`MEM-V2-001.md` a `MEM-V2-100.md`).
- **300 Casos de Regressão** em `skills/conselho-tecnico-100/references/09-casos-de-teste.md`.

## [1.2.2] - 2026-12-19

### Corrigido (Hardening Final Incremental)
- **Normalização e integridade:** Criado `.gitattributes` (política LF para texto e preservação de binários), paridade semântica + binária normalizada das matrizes CSV, documentação da divergência histórica de CRLF em `provenance/MANIFEST-1.2.0.sha256` (preservado sem alteração) e verificação obrigatória de `provenance/MANIFEST.sha256` no CI.
- **Correções numéricas TDD (`REG-01` a `REG-06`):** Fonte não vazia obrigatória para limites de velocidade em Manning (`REG-01`), validação de `near_critical_band` (`REG-02`), tolerância positiva em `solve_normal_depth_trapezoidal` (`REG-03`), diagnóstico de convergência e busca adaptativa para vazões muito baixas (`REG-04`), bloqueio de overflow/NaN em resultados e JSON `allow_nan=False` (`REG-05`), e regra contábil explícita `INDEFINIDO_BASE_NEGATIVA_CREDITO` para base negativa em `delta_cost` (`REG-06`).
- **Validação estrutural:** Parser estruturado de frontmatter YAML, verificação de links em todos os Markdown (incluindo `references/` e `examples/`), checagem real de neutralidade e 20 testes unitários.
- **Engenharia & Autoria:** Documentada a hipótese metodológica `slope <= 0.10` em Manning ($\cos\theta \ge 0,995$), diferenciada margem de projeto de aprovação normativa em `examples/01` e vinculada oficialmente a criadora `coiengenharia.com.br`.

## [1.2.1] - 2026-12-19

### Corrigido (Hardening & Auditoria Final)
- **Robustez numérica (TDD — 8 falhas corrigidas):** `skills/conselho-tecnico-100/scripts/verify_calc.py` agora valida tipos, finitude (`NaN`/`Inf`), domínios físicos ($0 < C \le 1$, $n > 0$, $0 < S \le 0,10$, $L > 0$, $0 \le \text{perdas} < 1$, denominador DMT $> 0$), retorna `delta_pct=None` (`INDEFINIDO_BASE_NULA`) quando base = 0, preserva precisão interna (`*_raw`), separa regime físico de alertas configuráveis e não aplica limites universais de velocidade sem fonte.
- **Exemplos de engenharia:** Revisados `examples/01` (profundidade normal $y_n$, rejeição da Alt. A com margem +0,52%, inclusão da Alt. B robusta +22,82% e sensibilidade), `examples/02` (divergência condicionada ao contrato e base volumétrica da DMT) e `examples/03` (aditivo condicionado ao instrumento contratual).
- **Segurança:** Removidos `COI_Engenharia.rar` e `__pycache__`, endurecido `.gitignore`, criado `SECURITY.md` e adicionada varredura automática de segredos em `tests/validate_repo.py`.
- **GitHub Actions CI:** Permissões mínimas (`contents: read`), `timeout-minutes: 10`, Actions fixadas em commits SHA verificados e matriz Python 3.10–3.12.

### Adicionado
- Pacote autocontido em `skills/conselho-tecnico-100/` (`assets/MATRIZ_EQUIPE_100.csv` e `scripts/verify_calc.py` canônico).
- `docs/normative-register.csv`, `docs/NORMATIVE_REGISTER.md`, `docs/ARCHITECTURE.md`, `docs/INSTALLATION.md`, `docs/COMPATIBILITY.md`, `docs/TESTING.md`, `docs/LIMITATIONS.md`, `docs/AUDIT_REPORT.md`, `provenance/MANIFEST-1.2.0.sha256`, `provenance/MANIFEST.sha256` e `provenance/MIGRATION.md`.
- Catálogo ampliado para **50 casos de regressão** em `references/09-casos-de-teste.md` (separando testes determinísticos de comportamentais).

## [1.2.0] - 2026-12-19

### Adicionado
- Embasamento normativo brasileiro atualizado em `references/04-calculos.md` e `references/08-fonte-normas.md`:
  - ABNT NBR 8681:2025, NBR 6118:2023 (Emenda 1/2026), NBR 6120:2019, NBR 6122:2022, NBR 6484:2020, NBR 7182:2016, NBR 11682:2009, NBR 10844:1989, NBR 15527:2019 e NBR 12721:2006.
  - Manuais DNIT IPR-724 (Drenagem) e IPR-719 (Pavimentação), SINAPI, SICRO, Acórdão TCU 2622/2013 e NRs (NR-18, NR-35, NR-12).
- Pasta `examples/` com 3 memórias de cálculo completas e auditáveis (drenagem, terraplenagem/DMT e reengenharia de fundação).
- Recursos visuais em `docs/assets/` (`banner.jpg` e `exemplo-auditoria.jpg`).
- Suporte nativo para Claude Code via `CLAUDE.md` e instruções detalhadas para Claude Projects, ChatGPT Projects, Codex e Antigravity.
- Documentação padrão de repositório GitHub (`README.md` completo, `LICENSE` MIT, `.gitignore`, `CONTRIBUTING.md`).

### Alterado
- Metadados de `plugin.json` e `.codex-plugin/plugin.json` atualizados para `conselho100` v1.2.0 com `keywords` e URL oficial do repositório.

## [1.1.0] - Versão inicial do pacote
- Protocolo base com 100 perfis, 5 níveis de profundidade, 10 arquivos de referência e 15 casos sintéticos de regressão.
