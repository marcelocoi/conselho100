# Quality Gates — `conselho100` (Baseline Experimental Estabilizada — Uso Corporativo Assistido e Supervisionado)

> **Classificação oficial desta entrega:** **Baseline experimental para uso corporativo assistido e supervisionado.** Não declarada como release estável `v2.1.0` nem como software certificado. Nenhum gate é marcado `PASS` apenas por existência documental.

| Gate | Escopo | Status Real | Evidência / Pendência |
|---|---|---|---|
| **G0 — Preservação** | Baseline `v1.2.2`/`v2.0.0`, tags e MIT preservados | **PASS** | Hashes e histórico intactos |
| **G1 — Arquitetura** | Separação lógica (Orquestrador / Knowledge Base / Calc Engine / QA) + roteador com `\b...\b` | **PASS** | 66+ testes de roteamento (`test_router_coverage.py`) sem falsos positivos de substring |
| **G2 — Conhecimento Técnico** | Aprofundamento dos 30 módulos técnicos | **PARCIAL** | Lote 1 concluído (Contratos `CASO-01`, `REF-01`, `REF-07`); aprofundamento dos 30 módulos `M01..M30` em andamento por lote (`docs/ENGINEERING_DEPTH_CHECKPOINT.md`) |
| **G3 — Memórias** | 15 memórias prioritárias completas com equações explícitas | **PARCIAL** | `REF-01` e `REF-07` reconstruídas em profundidade (equações explícitas + substituições + equilíbrio independente); `REF-02..06` e `REF-08..15` na fila do Lote 2 |
| **G4 — Motor Numérico** | 60+ rotinas + 20 mutantes reais | **PASS** (núcleo testado) | `run_mutation_check.py` (20 mutantes nos 6 módulos) + `unittest` |
| **G5 — Contratos e Gestão** | Biblioteca contratual + `CASO-01` completo + correção de atraso concorrente | **PARCIAL** | `CASO-01` concluído; casos adicionais (Measured Mile, Reequilíbrio) no Lote 2 |
| **G6 — Normas** | Registro normativo (36 entradas `N0`/`N1`) | **BLOCKED** (para N2/N3) | Textos integrais ABNT protegidos por direitos autorais |
| **G7 — Segurança** | `SECURITY.md`, `THREAT_MODEL.md`, varredura de segredos | **PASS** | Zero segredos; imagens sem EXIF |
| **G8 — Regressão** | 80 casos distintos + 20 mutantes + 46 suítes unitárias | **PASS** (determinístico) | Detector de duplicidade ativo |
| **G9 — Avaliação Comportamental** | Execução em lote de modelos de IA | **NOT RUN** | Sem API paga configurada |
| **G10 — Portabilidade** | `COMPATIBILITY.md` | **PASS** (honestidade) | Python 3.10–3.12 testado; runtimes externos marcados `Não testada` |
| **G11 — Documentação** | `AUDIT_REPORT.md`, `QUALITY_GATES.md`, `REQUIREMENTS_TRACEABILITY.md`, `ENGINEERING_DEPTH_CHECKPOINT.md` | **PASS** | Sincronizados com `v2.1.0-rc.2` |
| **G12 — Auditoria Adversarial** | Correção dos defeitos da 4ª e 5ª auditorias | **PARCIAL** | Defeitos numéricos e de roteamento corrigidos; aprofundamento completo de módulos em curso |
| **G13 — Revisão Humana** | Engenheiros habilitados (CREA/CAU) | **NOT RUN** | Exclusiva de profissional habilitado |
| **G14 — Release Estável `v2.1.0`** | Aprovação integral de todos os gates | **BLOCKED** | Aguarda conclusão dos Lotes 2–4 de profundidade + G6/G9/G13 |
