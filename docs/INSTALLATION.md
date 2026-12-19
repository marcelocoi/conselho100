# Guia de Instalação por Plataforma — `conselho100` (v1.2.1)

## 1. Antigravity (Google)
- Copie a pasta autocontida `skills/conselho-tecnico-100` para `~/.agents/skills/` (global) ou `.agents/skills/` (no projeto).
- O arquivo `AGENTS.md` na raiz também orienta agentes compatíveis com o padrão aberto.

## 2. Claude Code (CLI / IDE)
- **Linux/macOS:** `cp -r skills/conselho-tecnico-100 ~/.claude/skills/`
- **Windows (PowerShell):** `Copy-Item -Recurse -Force skills\conselho-tecnico-100 "$env:USERPROFILE\.claude\skills\"`
- Ao abrir o repositório diretamente, `CLAUDE.md` e `.claude-plugin/plugin.json` fornecem o ponto de entrada.

## 3. Claude Projects & ChatGPT Projects / Custom GPT
1. Cole o conteúdo de `INSTRUCOES_PROJETO_CHATGPT.md` nas instruções do projeto.
2. Anexe `skills/conselho-tecnico-100/SKILL.md`, `MATRIZ_EQUIPE_100.csv` e os 10 arquivos de `skills/conselho-tecnico-100/references/`.

## 4. OpenAI Codex / Gemini CLI
- **Codex:** `.codex-plugin/plugin.json`, `AGENTS.md` e `skills/conselho-tecnico-100/agents/openai.yaml` seguem o layout do ecossistema Agent Skills.
- **Gemini CLI:** Utilize `AGENTS.md` ou copie `skills/conselho-tecnico-100` para o diretório de skills configurado.

## 5. Verificação local pós-instalação (Python 3.10+)
```bash
python -m unittest tests/test_verify_calc.py -v
python tests/validate_repo.py
```
