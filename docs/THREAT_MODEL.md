# Threat Model — `conselho100` v2.1.0-rc.1

## Superfícies de Ataque e Mitigações
1. **Prompt Injection Indireta (PDFs, planilhas, memoriais):** Todo documento externo é tratado como dado não confiável; `SKILL.md` e `SECURITY.md` proíbem alteração de escopo, desativação de `#91/#92/#98/#99` ou aprovação forçada.
2. **Overflow / NaN / Entradas Adversariais no Motor Numérico:** Validação estrita de tipos (`bool`/`str` rejeitados), finitude (`NaN`/`Inf` rejeitados), domínio físico e `json.dumps(..., allow_nan=False)`. Zero uso de `eval`, `exec`, `shell=True` ou desserialização insegura (`pickle`).
3. **Vazamento de Segredos e LGPD:** Varredura automática de tokens/chaves e CPF/CNPJ em `tests/validate_repo.py`; imagens verificadas sem metadados EXIF; isolamento obrigatório entre projetos (`05-contexto-generico.md`).
4. **Supply Chain & CI/CD:** Zero dependências Python externas (apenas stdlib); GitHub Actions com `permissions: contents: read`, `timeout-minutes: 10` e Actions fixadas por SHA.
