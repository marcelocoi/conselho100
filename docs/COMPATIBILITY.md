# Matriz de Compatibilidade — `conselho100` (v1.2.1)

> **Regra de honestidade técnica:** Nenhuma plataforma é declarada "Testada e aprovada" sem execução real verificada neste ambiente.

| Plataforma | Classificação | Evidência / Observação |
|---|---|---|
| **Python 3.10–3.12 (stdlib — `verify_calc.py` e `validate_repo.py`)** | **Testada e aprovada** | Executado localmente (Windows Python 3.12) e via GitHub Actions (matriz 3.10, 3.11, 3.12). |
| **Antigravity (Agent Skills)** | **Testada com ressalvas** | Estrutura `skills/conselho-tecnico-100/SKILL.md` + `AGENTS.md` validada estruturalmente; testes comportamentais dos 50 casos dependem de execução dedicada por modelo. |
| **Claude Code / Claude Projects** | **Não testada** (execução ao vivo) | Manifestos (`CLAUDE.md`, `.claude-plugin/plugin.json`, `SKILL.md`) seguem a especificação pública documentada; execução ao vivo no runtime Claude não realizada neste ambiente. |
| **OpenAI Codex / ChatGPT Projects** | **Não testada** (execução ao vivo) | Manifestos (`.codex-plugin/plugin.json`, `agents/openai.yaml`, `INSTRUCOES_PROJETO_CHATGPT.md`) validados estruturalmente; execução ao vivo no runtime OpenAI não realizada neste ambiente. |
| **Gemini CLI** | **Não testada** (execução ao vivo) | Compatível por especificação via `AGENTS.md` e `SKILL.md`; execução ao vivo não realizada neste ambiente. |
