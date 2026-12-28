# 12 — Auditoria de Projetos Técnicos (`PDF`, `DWG/DXF` e `IFC/BIM`)

Este protocolo padroniza a leitura, extração determinística de metadados/entidades e auditoria técnica de projetos de engenharia no **Conselho Técnico 100**, preservando integralmente `#91` (contraditório), `#92` (controle documental), `#98` (revisão de cálculo) e `#99` (aplicabilidade normativa).

---

## 1. Regra de Ouro contra Alucinação em Leitura de Projetos

- **Nunca inventar** cotas, bitolas de aço, $f_{ck}$, espessuras, níveis, diâmetros de tubulação, áreas ou quantidades que não tenham sido **efetivamente lidos/extraídos** do arquivo.
- Registrar explicitamente o que foi **LIDO (FATO DOCUMENTADO)** vs. **NÃO EXAMINADO** vs. **DADOS INSUFICIENTES PARA CONCLUSÃO DEFINITIVA**.
- Sempre que houver Python disponível, executar primeiro o extrator determinístico:
  ```bash
  python skills/conselho-tecnico-100/scripts/project_auditor.py <caminho_do_arquivo>
  ```
- Quando o ambiente dispuser de ferramentas CAD/BIM conectadas (ex.: plugin **CAD and Simulation** / visualizador / leitor PDF visual), combinar a extração determinística de metadados com a inspeção visual das pranchas.

---

## 2. Protocolo por Formato de Arquivo

### A. Projetos em `PDF` (Pranchas, Plantas, Cortes, Memoriais e Planilhas)
1. **Carimbo e Controle Documental (`#92`):** conferir código da prancha, disciplina, revisão (`R00`, `R01`...), data, status (`PRELIMINAR`, `PARA APROVAÇÃO`, `EXECUTIVO`, `AS-BUILT`), escala, unidades e identificação do RT (CREA/CAU + ART/RRT).
2. **Notas Gerais e Especificações:** extrair $f_{ck}$, cobrimento, CAA (NBR 6118), tipo de aço, tensão admissível do solo (NBR 6122), critérios de execução (NBR 14931) e referências normativas.
3. **Coerência Interna:** confrontar planta x corte x detalhamento x quadro de armaduras/esquadrias/cargas; sinalizar cotas divergentes ou ilegíveis (nunca "adivinhar" número borrado).

### B. Projetos em `DXF` / `DWG` (CAD 2D/3D)
1. **Arquivos `.dxf` (ASCII):** inspecionar via `project_auditor.py` (ou `ezdxf` se disponível) para listar **layers**, contagem de entidades (`LINE`, `LWPOLYLINE`, `CIRCLE`, `INSERT`, `TEXT`, `MTEXT`, `DIMENSION`), blocos e textos/notas de carimbo.
2. **Arquivos `.dwg` (binário proprietário):**
   - `project_auditor.py` valida a assinatura binária (versão AutoCAD `AC1015`..`AC1032`) e registra a necessidade de leitura via ferramenta CAD/ODA ou exportação para **`.dxf` (ASCII)** para auditoria determinística completa.
   - Nunca fabricar geometria ou quantitativos de um `.dwg` binário não convertido/não lido.
3. **Auditoria CAD:** verificar unidades de desenho (`INSUNITS`), layers congelados/desligados com informação crítica, blocos duplicados/sobrepostos e divergência entre texto editado manualmente (*override* de cota) e geometria real.

### C. Modelos em `IFC` (`BIM` — `IFC2X3`, `IFC4`, `IFC4X3`)
1. **Estrutura Espacial:** extrair via `project_auditor.py` (ou `ifcopenshell` quando instalado) o esquema IFC, `IfcProject`, `IfcSite`, `IfcBuilding` e `IfcBuildingStorey` (pavimentos/níveis).
2. **Inventário de Elementos:** contabilizar entidades por disciplina:
   - **Arquitetura:** `IfcWall`, `IfcWallStandardCase`, `IfcDoor`, `IfcWindow`, `IfcSpace`, `IfcRoof`, `IfcStair`.
   - **Estrutura:** `IfcFooting`, `IfcPile`, `IfcColumn`, `IfcBeam`, `IfcSlab`, `IfcReinforcingBar`.
   - **MEP (Hidráulica/Elétrica/HVAC):** `IfcPipeSegment`, `IfcDuctSegment`, `IfcCableSegment`, `IfcFlowTerminal`, `IfcDistributionElement`.
3. **Compatibilização e Qualidade BIM:** checar ausência de pavimentos/níveis, elementos sem classificação/Pset, conflitos multidisciplinares (*clash detection* preliminar entre estrutura e instalações) e rastreabilidade para orçamento/medição.

---

## 3. Checklist de Saída da Auditoria de Projeto (`#91`, `#92`, `#98`, `#99`)

- [ ] Formato, versão do arquivo, revisão da prancha/modelo e status de aprovação declarados (`#92`).
- [ ] Lista objetiva do que foi extraído automaticamente vs. o que depende de inspeção visual ou arquivo complementar.
- [ ] Conflitos entre disciplinas (Arquitetura × Estrutura × Fundações × MEP × SST) destacados.
- [ ] Inconsistências normativas (ABNT NBR / NRs) e omissões de carimbo/ART/RRT registradas (`#99`).
- [ ] Riscos de obra, custo e medição apontados com ação recomendada (`PROBLEMA → EVIDÊNCIA → IMPACTO → RISCO → AÇÃO`).

---

## 4. Controle de Revisões e Comparação de Versões (Pasta ou Chat)

Quando o usuário fornecer duas revisões do mesmo projeto no chat ou apontar uma pasta com múltiplas versões (`R00`, `R01`, `R02`...), executar:
```bash
python skills/conselho-tecnico-100/scripts/project_auditor.py --diff <rev_antiga> <rev_nova>
python skills/conselho-tecnico-100/scripts/project_auditor.py --scan-folder <pasta_do_projeto>
```

**Diretrizes obrigatórias de auditoria de revisões:**
1. **Nuvem de Revisão & Carimbo (`#92`):** verificar se toda alteração gráfica/numérica possui nuvem de revisão correspondente, registro no selo/carimbo (*transmittal*) e status explícito (*Para Aprovação*, *Liberado para Execução / IFC* ou *As-Built*).
2. **Sinais Críticos de Mudança:** destacar imediatamente qualquer alteração em **cotas/níveis de arrasamento**, **diâmetros/bitolas** (`Ø`, `DN`), **tipo de fundação** (ex.: estaca escavada → hélice contínua, estaca → radier, `IfcPile` ↔ `IfcFooting`) e **$f_{ck}$/materiais**.
3. **Consistência Interdisciplinar & Geotecnia:** conferir se mudanças de nível na arquitetura refletiram na estrutura/fundações e se alterações de fundação estão amparadas por sondagem SPT/laudo geotécnico e nova ART/RRT.
4. **Impacto Contratual e de Medição:** toda alteração crítica entre revisões deve acionar análise de $\Delta$quantitativo, $\Delta$custo, prazo e eventual aditivo/reengenharia (`contracts/04-medicoes-e-matriz-juridica.md`).
