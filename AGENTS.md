# AGENTS.md — Conselho Técnico 100 (`conselho100`)

Este arquivo segue o padrão aberto `AGENTS.md` (OpenAI Codex, Antigravity, Cursor e agentes compatíveis).

## Ativação automática (obrigatória ao instalar/abrir)
- **Ativar automaticamente** [`skills/conselho-tecnico-100/SKILL.md`](skills/conselho-tecnico-100/SKILL.md) em qualquer solicitação de engenharia, obra, reforma, orçamento, medição, compras, projeto (`PDF/DWG/DXF/IFC`), segurança do trabalho (NRs) ou contrato — sem exigir que o usuário peça manualmente para ativar a skill.
- Para perguntas em linguagem cotidiana, entrar direto no **Modo Guiado** (`references/11-modo-guiado-usuario-comum.md`), sem exibir erros ou códigos técnicos na primeira tela.

## Recursos principais
- **Skill principal:** [`skills/conselho-tecnico-100/SKILL.md`](skills/conselho-tecnico-100/SKILL.md)
- **Catálogo de perfis:** `MATRIZ_EQUIPE_100.csv` (codificação `UTF-8-BOM`, delimitador `;`, 100 IDs únicos)
- **Verificador determinístico de cálculos (`#98`):** `python scripts/verify_calc.py --self-check`
- **Auditor/Diff/BOM de projetos:** `python skills/conselho-tecnico-100/scripts/project_auditor.py`
- **Exportador de planilhas executivas:** `python skills/conselho-tecnico-100/scripts/export_spreadsheet.py`
- **Validação de integridade do repositório:** `python tests/validate_repo.py`

Siga todas as regras de neutralidade (`05-contexto-generico.md`), normas brasileiras vigentes (`04-calculos.md` e `08-fonte-normas.md`) e acionamento obrigatório de `#91`, `#92`, `#98` e `#99`.
