<p align="center">
  <img src="docs/assets/banner.jpg" alt="Conselho 100 — Auditoria Multidisciplinar de Engenharia" width="100%" />
</p>

<h1 align="center">Conselho Técnico de Engenharia — <code>conselho100</code></h1>

<p align="center">
  <strong>Skill multidisciplinar sênior para auditoria, análise técnica, revisão de cálculos e conformidade normativa brasileira (ABNT NBR, DNIT, SINAPI/SICRO e NRs).</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/vers%C3%A3o-2.1.0--rc.2-0ea5e9?style=for-the-badge" alt="Versão 2.1.0-rc.2" />
  <img src="https://img.shields.io/badge/Claude-Code%20%26%20Projects-d97706?style=for-the-badge" alt="Claude Code & Projects" />
  <img src="https://img.shields.io/badge/GPT-ChatGPT%20%26%20Codex-10b981?style=for-the-badge" alt="ChatGPT & Codex" />
  <img src="https://img.shields.io/badge/Normas-ABNT%20%7C%20DNIT%20%7C%20NRs-1e293b?style=for-the-badge" alt="Normas ABNT DNIT NRs" />
  <img src="https://img.shields.io/badge/licen%C3%A7a-MIT-6366f1?style=for-the-badge" alt="Licença MIT" />
</p>

---

## O que é o `conselho100`?

O **`conselho100`** é um protocolo metodológico em formato de *Skill* (skills-only, sem servidor próprio e sem envio externo de dados) que estrutura análises e auditorias de engenharia sob **100 perspectivas especializadas simuladas** e **5 níveis de profundidade**.

Ele foi projetado para eliminar respostas genéricas ou "achismos" em engenharia, exigindo:
- **Rastreabilidade documental** (revisão, data, aprovação e conflito de versões);
- **Cálculos verificáveis com base em normas brasileiras vigentes** (ABNT NBR, manuais DNIT/IPR, SINAPI/SICRO e NRs);
- **Contraditório obrigatório (`#91`)**, **controle documental (`#92`)**, **revisão de cálculo (`#98`)** e **aplicabilidade normativa (`#99`)**;
- **Classificação explícita de cada achado** (`FATO DOCUMENTADO`, `CÁLCULO VERIFICADO`, `PREMISSA EXPLÍCITA`, `INFERÊNCIA CONDICIONAL`, `RECOMENDAÇÃO`, `PENDÊNCIA DE VALIDAÇÃO`).

> **Limite profissional:** Esta skill é uma ferramenta de apoio metodológico e auditoria preliminar. Ela **não substitui** responsável técnico habilitado, emissão de **ART/RRT**, ensaios de campo/laboratório ou aprovação formal de projeto.

---

## Início Rápido (Usuário Comum — 30 segundos)

> **Porta de entrada única (sempre atualizada automaticamente):** acesse o [**Portal Web do Conselho Técnico 100**](https://marcelocoi.github.io/conselho100/) para copiar o comando oficial sempre atualizado em 1 clique ou arrastar projetos `.dxf` / `.ifc` direto no navegador.

Não precisa ser engenheiro nem saber códigos de normas para usar o `conselho100`. Basta descrever sua situação em português simples — o protocolo ativa o [**Modo Guiado (`references/11-modo-guiado-usuario-comum.md`)**](skills/conselho-tecnico-100/references/11-modo-guiado-usuario-comum.md) e traduz termos técnicos mantendo o rigor completo:

- **Reforma:** *"Quero reformar meu apartamento de 75 m² (trocar piso e elétrica). O que preciso exigir antes de começar?"*
- **Orçamento / Medição:** *"Recebi este orçamento de obra [colar valores]. Há duplicidades, itens faltando ou risco de aditivo?"*
- **Segurança:** *"Minha obra terá trabalho em telhado e andaime. Quais exigências obrigatórias de NR preciso cobrar?"*
- **Contrato:** *"Vou assinar este contrato de empreitada [colar cláusulas]. Quais riscos de prazo, medição e garantia existem?"*
- **Problema na obra:** *"Apareceu uma fissura diagonal na parede e infiltração na laje. Como fazer a triagem segura?"*

---

## Exemplo Visual de Saída (Auditoria Nível 4)

<p align="center">
  <img src="docs/assets/exemplo-auditoria.jpg" alt="Exemplo de Auditoria Nível 4 — Reengenharia de Fundação" width="90%" />
</p>

---

## Arquitetura do Protocolo

```mermaid
flowchart LR
    A["1. Delimitação<br/>Objeto, fase e risco"] --> B["2. Fontes Originais<br/>Revisões e vigência (#92)"]
    B --> C["3. Seleção de Nível<br/>N1 a N5 (100 perfis)"]
    C --> D["4. Cálculos & Normas<br/>ABNT / DNIT (#98 e #99)"]
    D --> E["5. Contraditório<br/>Onde a tese falha? (#91)"]
    E --> F["6. Plano Executivo<br/>Ação, risco, ART e aprovação"]
```

---

## Os 5 Níveis de Profundidade

| Nível | Perfil de Uso | Especialidades Acionadas | Entregável Esperado |
|---|---|---|---|
| **Nível 1** | Objetivo pontual | 4–8 perfis | Resposta direta, fonte e ressalvas essenciais |
| **Nível 2** | Análise técnica | 8–16 perfis | Comparações, interfaces, cálculos e verificações normativas |
| **Nível 3** | Auditoria crítica | 16–30 perfis | Rastreabilidade linha a linha, contraditório, desvios e condicionantes |
| **Nível 4** | Alta consequência / Reengenharia / Pleito | 25–45 perfis | 2 métodos de checagem, $\Delta$Custo, prazo, riscos e rito de aprovação |
| **Nível 5** | Plenário 100 (sob demanda) | Todos os 100 perfis (`01` a `100`) | Matriz integral de aplicabilidade, achados e lacunas sem votos fictícios |

---

## Normas Brasileiras Integradas nos Cálculos

Consulte o detalhamento completo em [`references/04-calculos.md`](skills/conselho-tecnico-100/references/04-calculos.md) e [`references/08-fonte-normas.md`](skills/conselho-tecnico-100/references/08-fonte-normas.md):

- **Estruturas e Ações:** ABNT NBR 8681:2025, ABNT NBR 6118:2023 (Emenda 1/2026), ABNT NBR 6120:2019
- **Fundações e Geotecnia:** ABNT NBR 6122:2022, ABNT NBR 6484:2020 (SPT), ABNT NBR 7182:2016 (Compactação), ABNT NBR 11682:2009 (Encostas)
- **Drenagem e Hidráulica:** DNIT IPR-724 (2ª Ed., 2006), ABNT NBR 10844:1989, ABNT NBR 15527:2019
- **Pavimentação:** DNIT IPR-719 (3ª Ed., 2006) e MeDiNa
- **Custos, Orçamento e SST:** SINAPI, SICRO, ABNT NBR 12721:2006, Acórdão TCU 2622/2013 (BDI), NR-18, NR-35 e NR-12

---

## Memórias de Cálculo de Exemplo (`examples/`)

Veja exemplos reais (cenários sintéticos) produzidos seguindo o protocolo:

1. [**Memória 01 — Drenagem Superficial (Método Racional + Manning)**](examples/01-memoria-drenagem-racional-manning.md) — Nível 2 (DNIT IPR-724)
2. [**Memória 02 — Terraplenagem (Seções Médias vs. Prismoidal, Balanço de Massa Seca e DMT)**](examples/02-memoria-terraplenagem-cubagem-dmt.md) — Nível 3 (ABNT NBR 7182:2016)
3. [**Memória 03 — Reengenharia de Fundação (Estacas → Radier)**](examples/03-auditoria-reengenharia-fundacao.md) — Nível 4 (ABNT NBR 6122:2022, NBR 6118:2023, NBR 8681:2025)

---

## Como Instalar e Usar (Claude, GPT, Codex e Antigravity)

### 0. Uso Instantâneo no Navegador (ChatGPT e Claude — Copie e Cole)
Não precisa baixar nada nem usar terminal. Abra uma nova conversa no **ChatGPT (`chatgpt.com`)** ou no **Claude (`claude.ai`)**, cole o bloco abaixo e envie:

```text
Ative o protocolo "Conselho Técnico 100" (repositório oficial: https://github.com/marcelocoi/conselho100) em Modo Guiado para Usuário Comum.

REGRAS DE ABERTURA:
- Se conseguir consultar o repositório acima, siga integralmente o `SKILL.md` e o Modo Guiado; se não conseguir abrir o link, NÃO mostre nenhuma mensagem de erro sobre o link — siga normalmente com as regras abaixo.
- NÃO puxe dados de conversas ou obras anteriores da sua memória; use apenas o que eu enviar nesta conversa.
- Se eu ainda não tiver descrito meu caso abaixo, NÃO mostre mensagens de erro, códigos (#91/#92/#98/#99) nem "DADOS INSUFICIENTES". Apenas me dê boas-vindas de forma simples e pergunte em qual opção posso ajudar hoje:
  1) Reforma ou obra em casa/apartamento
  2) Conferir orçamento, medição ou lista de compras
  3) Analisar ou comparar versões de um projeto (PDF, planta ou fotos)
  4) Checar segurança do trabalho na obra
  5) Revisar contrato, aditivo ou problema/patologia (fissura, infiltração)
- Assim que eu responder, aplique todo o rigor técnico do Conselho nos bastidores (normas ABNT, NRs obrigatórias, contratos/leis, revisão de cálculos e checagem crítica), sem nunca inventar dados, e lembre brevemente que este apoio não substitui engenheiro/arquiteto (ART/RRT) nem advogado (OAB).
- DASHBOARD INTERATIVO: Ao concluir qualquer auditoria, análise de projeto, comparação de versões, lista de compras ou medição, entregue um resumo curto no chat E renderize automaticamente um **Dashboard HTML interativo (Artifact no Claude / Canvas ou HTML Preview no ChatGPT)** com cartões de KPI (`CRÍTICO`, `PENDENTE`, `OK`), busca, filtro por disciplina, tabela técnica e botão Imprimir/PDF.
- PROJETOS EM `.dwg`: Se eu anexar um `.dwg` binário e você não conseguir ler as entidades diretamente no navegador, explique em 2 linhas simples que basta salvar como `.dxf` ou `.pdf` (ou extrair os dados pelo portal web do Conselho) para liberar a auditoria e a lista de compras completa — sem inventar quantitativos.

MEU PEDIDO: 
```

### 1. Claude Code (CLI / IDE)
Clone o repositório e copie a skill para sua pasta de skills do Claude:

**Linux / macOS (Bash):**
```bash
git clone https://github.com/marcelocoi/conselho100.git
cp -r conselho100/skills/conselho-tecnico-100 ~/.claude/skills/
```

**Windows (PowerShell):**
```powershell
git clone https://github.com/marcelocoi/conselho100.git
Copy-Item -Recurse -Force conselho100\skills\conselho-tecnico-100 "$env:USERPROFILE\.claude\skills\"
```
*(Ou abra o repositório diretamente no Claude Code — os arquivos [`CLAUDE.md`](CLAUDE.md) e [`.claude-plugin/plugin.json`](.claude-plugin/plugin.json) já configuram o carregamento automático.)*

### 2. Claude Projects (claude.ai)
1. Crie um novo **Project** no Claude.
2. Em *Project Instructions*, cole o conteúdo de [`INSTRUCOES_PROJETO_CHATGPT.md`](INSTRUCOES_PROJETO_CHATGPT.md) (ou [`CLAUDE.md`](CLAUDE.md)).
3. Em *Project Knowledge*, faça upload de [`SKILL.md`](skills/conselho-tecnico-100/SKILL.md), `MATRIZ_EQUIPE_100.csv` e dos arquivos da pasta `skills/conselho-tecnico-100/references/`.

### 3. ChatGPT Projects / Custom GPT (OpenAI)
1. Crie um **Projeto** ou **GPT Personalizado** no ChatGPT.
2. Em *Instruções*, cole o texto de [`INSTRUCOES_PROJETO_CHATGPT.md`](INSTRUCOES_PROJETO_CHATGPT.md).
3. Em *Arquivos de Conhecimento*, anexe `skills/conselho-tecnico-100/SKILL.md`, `MATRIZ_EQUIPE_100.csv` e os arquivos de `skills/conselho-tecnico-100/references/`.

### 4. OpenAI Codex / Antigravity
- **Codex:** O repositório inclui `AGENTS.md`, `.codex-plugin/plugin.json` e `skills/conselho-tecnico-100/agents/openai.yaml` prontos para instalação como plugin.
- **Antigravity:** Copie `skills/conselho-tecnico-100` para `~/.agents/skills/` (global) ou `.agents/skills/` (no projeto).

---

## Verificação Determinística de Cálculos (`#98`) e CI

Para evitar erros de aritmética de LLM, o repositório inclui scripts em Python puro (biblioteca padrão, sem dependências externas) executados automaticamente via GitHub Actions:

```bash
# Recomputar os 3 exemplos de memória de cálculo (Racional, Manning+Froude, Prismoidal, Massa Seca, DMT, ΔC)
python scripts/verify_calc.py --self-check

# Validar manifestos JSON, 100 IDs únicos no CSV (UTF-8-BOM, ';'), frontmatter e cálculos
python tests/validate_repo.py

# Abrir o Dashboard Interativo Offline no navegador (modo demonstração)
python skills/conselho-tecnico-100/scripts/export_dashboard.py --demo --open
```

---

## Prompts Prontos para Começar

- **Auditoria padrão (Nível 2–3):**
  > *"Acione o Conselho Técnico 100. Avalie os documentos anexados, indique o nível de profundidade, verifique as normas ABNT/DNIT aplicáveis, revise os cálculos e apresente evidências e contraditório."*
- **Reengenharia / Pleito (Nível 4):**
  > *"Conselho Técnico 100, Nível 4: analise a proposta de alteração de solução anexa, separando obrigação contratual, Δcusto real, riscos normativos e requisitos de aprovação/ART."*
- **Teste integral (Nível 5):**
  > *"Conselho Técnico 100, Nível 5, cenário sintético: emita a matriz completa dos 100 perfis com justificativa individual e lacunas."*

---

## Estrutura do Repositório

```text
conselho100/
├── AGENTS.md                                  # Padrão aberto para Codex / Antigravity / Cursor
├── CLAUDE.md                                  # Integração direta para Claude Code
├── INSTRUCOES_PROJETO_CHATGPT.md              # Instruções para ChatGPT / Claude Projects
├── MATRIZ_EQUIPE_100.csv                      # Catálogo dos 100 perfis (UTF-8-BOM, delimitador ';')
├── LICENSE / CHANGELOG.md / CONTRIBUTING.md   # Governança open-source (MIT)
├── plugin.json                                # Manifesto padrão do plugin (v1.2.0)
├── .claude-plugin/plugin.json                 # Manifesto para Claude Code
├── .codex-plugin/plugin.json                  # Manifesto para OpenAI Codex
├── .github/workflows/validate.yml             # CI automático (Python + integridade do repo)
├── docs/assets/                               # Banner e exemplo visual de uso
├── examples/                                  # 3 memórias de cálculo completas e auditáveis
├── scripts/verify_calc.py                     # Verificador determinístico de cálculos (#98)
├── tests/validate_repo.py                     # Suíte de validação do repositório
└── skills/conselho-tecnico-100/
    ├── SKILL.md                               # Protocolo principal da skill (v1.2.0)
    ├── agents/openai.yaml                     # Configuração de interface OpenAI
    └── references/                            # 10 manuais internos (equipe, normas, cálculos, testes)
```

---

## Documentação Técnica e Governança

- [Arquitetura](docs/ARCHITECTURE.md) • [Instalação por Plataforma](docs/INSTALLATION.md) • [Matriz de Compatibilidade](docs/COMPATIBILITY.md)
- [Registro Normativo (`CSV`)](docs/normative-register.csv) • [Guia Normativo](docs/NORMATIVE_REGISTER.md)
- [Estratégia de Testes](docs/TESTING.md) • [Limitações](docs/LIMITATIONS.md) • [Segurança](SECURITY.md) • [Relatório de Auditoria Final](docs/AUDIT_REPORT.md)
- [Proveniência e Migração](provenance/MIGRATION.md) • [Changelog](CHANGELOG.md)

## Licença e Autoria

Criado por **[COI Engenharia](https://coiengenharia.com.br)** (`coiengenharia.com.br`). Distribuído sob a licença **MIT**. Veja [`LICENSE`](LICENSE) para mais detalhes.
