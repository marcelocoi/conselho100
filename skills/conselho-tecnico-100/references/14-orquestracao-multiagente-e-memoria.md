# 14 — Orquestração Multi-Agente Real e Memória Isolada por Obra

Este protocolo eleva o **Conselho Técnico 100** em ambientes que suportam subagentes (Antigravity, Claude Code, OpenAI Codex) sem perder a simplicidade, a transparência e o isolamento total de contexto (`05-contexto-generico.md`).

---

## 1. Orquestração Multi-Agente Hierárquica (Nível 3 e Nível 4)

Quando o ambiente dispuser de execução paralela de subagentes e a demanda for **Nível 3 (auditoria crítica)** ou **Nível 4 (alta consequência / reengenharia / pleito)**:

1. **Coordenador (Síntese):** delimita o escopo, lê as fontes originais e dispara **4 subagentes independentes em paralelo**:
   - **Subagente A — Especialista Técnico e Normativo (`#99`):** valida ABNT NBRs, NRs de SST obrigatórias (trava legal) e coerência técnica.
   - **Subagente B — Revisor Determinístico de Cálculos e Projetos (`#98`):** roda `verify_calc.py`, `project_auditor.py` (`--diff`/`--bom`) e checa unidades, ordens de grandeza e impacto em cascata.
   - **Subagente C — Auditor Documental, Contratual e Jurídico (`#92`):** checa revisões, carimbos, Boletim de Medição, BDI, Lei 14.133/2021, Código Civil (`art. 618`), CDC e ART/RRT.
   - **Subagente D — Contraditório Adversarial (`#91`):** busca ativamente onde a tese pode falhar, premissas ocultas, riscos de campo e cenários adversos.
2. **Consolidação:** o Coordenador cruza os 4 pareceres independentes, expõe divergências sem escondê-las e emite o plano executivo final.
3. **Regra de Transparência:** se o ambiente **não** suportar subagentes (ex.: chat simples no navegador), executar o protocolo normalmente em modo simulado e **nunca** fingir que subagentes paralelos foram executados.

---

## 2. Memória Persistente Isolada por Obra (`.conselho100/memoria_obra.json`)

- **Nunca** salvar dados de obras dentro da pasta global da skill.
- Quando o usuário autorizar acompanhamento contínuo de uma obra específica, usar `scripts/project_memory.py` para gravar decisões, RFIs e histórico de revisões **exclusivamente dentro da pasta daquela obra** (`.conselho100/memoria_obra.json`), garantindo isolamento total entre clientes e empreendimentos.

---

## 3. Autodiagnóstico Seguro do Ambiente (`doctor.py`)

Para verificar em 1 segundo se o ambiente está pronto (Python, arquivos da skill e bibliotecas opcionais como `pypdf`, `openpyxl`, `ezdxf`, `ifcopenshell`) **sem alterar nenhuma configuração global do usuário**:
```bash
python skills/conselho-tecnico-100/scripts/doctor.py
```
