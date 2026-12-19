# Arquitetura — `conselho100` (v1.2.1)

## 1. Pacote autocontido (`skills/conselho-tecnico-100/`)
A pasta `skills/conselho-tecnico-100/` é a **fonte canônica autocontida** da skill:
- `SKILL.md` — protocolo metodológico principal (5 níveis, 100 perspectivas simuladas).
- `references/01` a `10` — 10 manuais carregados sob demanda (*progressive disclosure*).
- `assets/MATRIZ_EQUIPE_100.csv` — catálogo dos 100 perfis (espelhado na raiz com paridade validada por CI).
- `scripts/verify_calc.py` — verificador numérico determinístico em Python stdlib (com wrapper em `scripts/verify_calc.py`).
- `agents/openai.yaml` — metadados de interface OpenAI.

## 2. Separação de responsabilidades
- **Raciocínio metodológico e contraditório:** conduzido pelo protocolo em `SKILL.md` e `references/` (`#91`, `#92`, `#98`, `#99`).
- **Aritmética determinística:** delegada ao Python em `scripts/verify_calc.py` (sempre preservando precisão interna `*_raw` e rejeitando `NaN`, `Inf` e domínios físicos inválidos).
- **Governança de qualidade:** garantida por `tests/test_verify_calc.py`, `tests/validate_repo.py` e `.github/workflows/validate.yml`.

> **Declaração obrigatória:** Os 100 perfis são **perspectivas metodológicas simuladas**, não profissionais reais nem agentes paralelos independentes.
