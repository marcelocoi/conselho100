# 13 — Suprimentos, Lista Revisada de Materiais (Compras), FVS e Entrega de Obra

Este protocolo fecha o ciclo operacional do **Conselho Técnico 100** entre **Projeto → Compras/Suprimentos → Recebimento → Execução (FVS) → Entrega de Obra**, garantindo **zero alucinação de quantitativos**.

---

## 1. Lista Revisada de Materiais para o Setor de Compras (`BOM / RFQ`)

Sempre que o usuário pedir uma lista de materiais/insumos baseada em projeto (`PDF`, `DXF/DWG`, `IFC` ou memorial):

1. **Extração obrigatória antes de listar:** quando houver arquivo `.ifc` ou `.dxf` com Python disponível, rodar:
   ```bash
   python skills/conselho-tecnico-100/scripts/project_auditor.py --bom <arquivo>
   ```
2. **Regra Anti-Alucinação (`#92` e `#98`):**
   - **Nunca inventar** $m^3$ de concreto, $kg$ de aço, $m^2$ de revestimento ou quantidade de tubos se as cotas/espessuras/bitolas não estiverem no projeto lido.
   - Separar obrigatoriamente cada item em um de três estados:
     - `CONFIRMADO_PROJETO` — quantidade e especificação lidas diretamente da prancha/modelo/quadro.
     - `PREMISSA_PERDA_EXPLICITA` — quantidade líquida do projeto acrescida de perda técnica declarada à parte (ex.: aço, argamassa, cerâmica — sempre mostrar **Qtd Líquida**, **% Perda** e **Qtd Compra** separados).
     - `PENDENTE_DADO_PROJETO` — elemento existe no projeto, mas falta especificação (ex.: $f_{ck}$, classe de agressividade, diâmetro, marca/referência ou cota) — **bloquear emissão de pedido de compra até esclarecimento via RFI**.
3. **Estrutura Padrão da Tabela para Compras:**
   | Item | Disciplina | Descrição Técnica Completa | Norma / Ensaio Exigido | Unid. | Qtd. Projeto | Perda (%) | Qtd. Compra | Lead Time / Criticidade | Status |
   |---|---|---|---|---|---|---|---|---|---|
4. **Conferência contra Duplicidade e Estoque:** cruzar a lista com **comprado/entregue** e **saldo de estoque em obra** antes de liberar nova ordem de compra.
5. **Itens de *Lead Time* Crítico (Comprar Cedo):** elevadores, geradores/transformadores, esquadrias sob medida, aço cortado e dobrado, pré-moldados, sistemas de combate a incêndio e impermeabilização especial.

---

## 2. Recebimento de Materiais e FVS (Ficha de Verificação de Serviço)

- **Conferência na portaria/canteiro:** Nota Fiscal × Ordem de Compra × Especificação de Projeto × Validade/Lote × Certificado de Qualidade.
- **Ensaios obrigatórios de recebimento:**
  - Concreto usinado (`NBR 7212` / `NBR 12655`): nota fiscal com $f_{ck}$, slump, horário de saída da usina e moldagem de corpos de prova.
  - Aço estrutural: certificado da usina (CA-50/CA-60) e conferência de bitolas.
  - EPIs (`NR-06`): conferência de **CA válido** antes da entrega ao trabalhador.
- **FVS (Qualidade em Campo):** antes de concretar, fechar parede ou cobrir tubulação, validar prumo, nível, cobrimento (`NBR 14931`), teste de estanqueidade (`NBR 9574` / `NBR 5626`) e registrar fotos no RDO.

---

## 3. Vistoria de Entrega, *As-Built* e Manual do Proprietário

- Conferir emissão do projeto **As-Built** refletindo todas as revisões executadas.
- Exigir **Manual de Uso, Operação e Manutenção** (`ABNT NBR 14037`) com prazos de garantia (`CC art. 618` / `NBR 15575`), plano de manutenção preventiva (`NBR 5674`) e termo de recebimento provisório/definitivo.
