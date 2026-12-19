# Quality Gates — `conselho100` v2.1.0-rc.1

| Gate | Escopo | Status Real | Evidência / Pendência |
|---|---|---|---|
| **Gate 0 — Preservação** | Baseline `v2.0.0` (`b79d0b3`), `MANIFEST-2.0.0.sha256`, branch `feature/engineering-depth-v2.1` | **PASS** | Tags anteriores e licença MIT preservadas |
| **Gate 1 — Arquitetura** | `SKILL.md` enxuto + `scripts/router.py` + carregamento seletivo | **PASS** | Roteamento testado em `test_v21_hardening.py` |
| **Gate 2 — Conhecimento Técnico** | 30 módulos (`M01..M30`) + 20 tipologias | **PASS** (estrutural) | Aprofundamento contínuo por disciplina |
| **Gate 3 — Memórias** | Reclassificação honesta dos 100 exemplos computacionais (`examples/v2/00-index.md`) | **BLOCKED** (para `v2.1.0` estável) | 100 arquivos corretamente classificados como exemplos computacionais; 15 memórias executivas completas de 22 seções pendentes |
| **Gate 4 — Motor Numérico** | 60+ rotinas auditadas, 7 defeitos da 3ª auditoria corrigidos (TDD) + verificações analíticas independentes | **PASS** | `unittest` 100% PASS |
| **Gate 5 — Contratos e Gestão** | `contracts_cost.py` (EVM, BDI, reajuste, prolongamento, Measured Mile, CPM) | **PASS** (determinístico) | Não substitui assessoria jurídica |
| **Gate 6 — Normas** | `docs/normative-register.csv` (nível N1 — identificação/edição em fonte pública) | **BLOCKED** (para N2/N3) | Textos integrais ABNT protegidos por direitos autorais exigem licença oficial |
| **Gate 7 — Segurança** | `SECURITY.md`, `docs/THREAT_MODEL.md`, varredura de segredos, CI com SHAs fixados | **PASS** | Zero segredos detectados; imagens sem EXIF |
| **Gate 8 — Regressão** | 80 casos distintos (220 repetições artificiais removidas) + detector automático de duplicidade | **PASS** (determinístico) | Detector ativo em `validate_repo.py` |
| **Gate 9 — Avaliação Comportamental** | Execução em lote nos modelos de IA | **NOT RUN** | Sem API paga configurada no ambiente |
| **Gate 10 — Portabilidade** | `docs/COMPATIBILITY.md` | **PASS** (honestidade) | Python 3.10–3.12 testado; runtimes Claude/GPT/Codex/Gemini marcados como `Não testada` |
| **Gate 11 — Documentação** | ADRs, Threat Model, Quality Gates, Registro Normativo | **PASS** | Todos os links e versões consistentes |
| **Gate 12 — Auditoria Adversarial** | Verificação em cópia limpa extraída do ZIP `v2.1.0-rc.1` | **PASS** | Executado em diretório temporário isolado |
| **Gate 13 — Revisão Técnica Humana** | Revisão por engenheiros habilitados (CREA/CAU) | **NOT RUN** | Responsabilidade exclusiva de profissional habilitado |
| **Gate 14 — Release** | Classificação semântica coerente (`v2.1.0-rc.1`, não estável) | **PASS** (RC) | Publicado na branch `feature/engineering-depth-v2.1` |
