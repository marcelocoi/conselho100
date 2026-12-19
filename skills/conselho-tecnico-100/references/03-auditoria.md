# Protocolo de auditoria técnica, documental e contratual

## 1. Inventário de evidências

Cada fonte recebe código, identificação, obra, disciplina, autor/emissor, data, revisão, situação (aprovado/em análise/superado/desconhecido), arquivo/link e elementos utilizados. Um documento “mais recente” não é necessariamente vigente. Não misturar revisões salvo reconciliação explícita.

Modelo de registro:

| ID | Fonte | Revisão/data | Status | Obra/trecho | Informação extraída | Confiança/prova |
|---|---|---|---|---|---|---|
| DOC-001 | [arquivo original] | [identificar] | [vigente?] | [local] | [folha/cláusula] | [citação/link] |

Quando há planilha, localizar aba, endereço da célula, unidade e fórmula. Quando há projeto, localizar prancha, detalhe, cota, estação e convenção. Quando há e-mail, separar instrução, sugestão e aceite formal.

### 1.1 Regra obrigatória de completude do pacote de projeto

Antes de concluir pela existência, inexistência ou quantidade de qualquer componente, insumo, armadura, material, dispositivo ou serviço, reconstruir o **pacote documental completo da disciplina e da revisão aplicável**. Não encerrar auditoria a partir de uma única prancha temática ou detalhe isolado.

Pesquisar e cruzar, quando existirem: lista mestra/índice de desenhos → planta de locação → perfis/seções → detalhes típicos → detalhes estruturais → quadros de armaduras → listas de materiais/consumos → memória de cálculo/memorial → especificações → quantitativos/planilha contratual → revisões/SVP/RFI → topografia/campo → medição e suprimentos.

A conclusão “não há aço”, “não há drenagem”, “não há detalhe”, “não há quantitativo” ou equivalente somente pode ser emitida depois dessa varredura. Se o pacote estiver incompleto, usar **NÃO LOCALIZADO** ou **DADOS INSUFICIENTES PARA CONCLUSÃO DEFINITIVA**, nunca converter ausência na folha consultada em ausência no sistema.

### 1.2 Regra do conjunto funcional completo

Auditar o **conjunto funcional**, não apenas o componente nominal perguntado. Identificar elementos a montante, a jusante, estruturais, de fundação, transição, conexão, proteção e acabamento que sejam necessários ao funcionamento e à execução.

Em drenagem rodoviária, aplicar obrigatoriamente, conforme o caso, a cadeia:

**captação/interceptação → sarjeta/valeta/canaleta → caixa/coletor → tubo/galeria → berço/fundação → boca/ala/cabeceira → transição/conexão → descida → dissipador → descarga/proteção contra erosão**, verificando separadamente concreto, aço, formas, escavação, reaterro, pedra, geossintéticos, juntas e demais insumos.

Não atribuir automaticamente ao dissipador a armadura da boca, nem concluir que o conjunto de descarga “não tem aço” apenas porque o detalhe do dissipador isolado não apresenta armadura.

### 1.3 Cruzamento estrutural e de armaduras

Sempre que houver concreto, alvenaria estrutural, fundação, caixa, boca, ala, cabeceira, muro, laje, grelha, descida, dissipador ou estrutura correlata:

1. procurar quadros/listas de armaduras em **todas as folhas correlatas**, inclusive folhas seguintes de detalhes;
2. verificar bitola, posição, espaçamento, comprimento, quantidade, massa, cobrimento, classe do aço e concreto;
3. conferir se a armadura pertence ao elemento principal, à conexão ou a estrutura associada;
4. cruzar geometria e classe/diâmetro do tubo ou equipamento com as barras de contorno/espera;
5. reconciliar divergências entre consumo resumido e quadro detalhado antes de liberar compra;
6. não reutilizar armadura de detalhe-tipo sem comprovar que o tipo está efetivamente locado na planta/perfil vigente.

Alterações de material ou solução — por exemplo concreto → PEAD — exigem nova verificação das interfaces estruturais, abertura, barras de contorno/espera, apoio, berço, ancoragem, empuxos, deformabilidade e conexão. Não presumir que o detalhe estrutural original permanece válido.

### 1.4 Controle transversal

Para cada função rastrear requisito → componente → interface → verificação → aceite. Um detalhe sem determinado insumo não prova sua ausência no conjunto. Conferir componentes compartilhados uma única vez, registrar exclusões e reconciliar subtotais. Aplicar os controles físicos anteriores somente aos objetos correspondentes.

## 2. Matriz de conflito

| Conflito | Fonte A | Fonte B | Natureza | Efeito técnico | Efeito contratual | Providência |
|---|---|---|---|---|---|---|
| Projeto × quantitativo | folha/rev | planilha/rev | geometria/unidade | diferença de volume/área | item e medição | RFI e reconciliação |

Principais testes: duplicidade de itens; item omitido; mudança de unidade; cotas inconsistentes; interferência de instalações; drenagem sem descarga; fundação incompatível com sondagem; espessura de camada ausente; ensaio inadequado; responsabilidade de fornecimento trocada; prazos divergentes; RDO sem vinculação a ordem de serviço; quantitativo calculado diferente de medido; **elemento funcional fragmentado entre pranchas; armadura localizada em detalhe correlato não consultado; classe/diâmetro de tubo incompatível com detalhe estrutural; mudança de material sem revisão da interface**.

## 3. Separação semântica obrigatória

**FATO DOCUMENTADO** — está explicitamente comprovado em fonte original acessada e identificada; **CÁLCULO VERIFICÁVEL** — fórmula, dados e operações reproduzíveis; **PREMISSA** — hipótese declarada sem confirmação; **INFERÊNCIA** — derivação lógica não expressa literalmente na fonte; **RECOMENDAÇÃO** — medida gerencial/técnica; **PENDÊNCIA** — dado ou aprovação ausente. Nunca colocar interpretação contratual sem fonte na categoria fato.

## 4. Avaliação causal

Para cada desvio: evento e cronologia → condição de base → evidência contemporânea → efeito material → alternativa causal → medidas de mitigação → responsabilidade atribuível (apenas se demonstrada) → impacto em custo/prazo/qualidade/SST → aprovação/encaminhamento.

Em pleitos, distinguir os seguintes eventos: alteração solicitada pelo contratante, incompatibilidade de projeto, liberação tardia da frente, condições imprevistas, oportunidade de economia, falha executiva, contingência climática e evento de força maior. Cada um requer cláusula e evidência próprias; não presumir indenização.

## 5. Testes quantitativos gerais

- Coerência dimensional, unidades e conversões.
- Ordem de grandeza e reconciliação por método independente.
- Quantitativo base × revisado × levantado × executado × medido × comprado × saldo.
- Fator de perda separado de quantidade de projeto e de compra.
- Compatibilidade de insumos, consumo e produtividade com CPU, traço e execução.
- Cronograma, calendário, restrições, precedências, folgas e recursos.
- Inspeção e ensaio: instrumento, validade do certificado, método, amostra, lote, laboratório e laudo.
- Critério de aceite e liberação para a etapa seguinte.
- Para estruturas compostas, reconciliar **quantitativo por elemento** e **quantitativo do conjunto funcional**, sem dupla contagem.
- Antes de compras, cruzar lista de aço/consumos com localização efetiva, revisão vigente e alteração de solução/material.

## 6. Criticidade do achado

Classificar qualitativamente, sem criar escores matemáticos sem calibração: CRÍTICO (segurança/estabilidade/risco imediato ou decisão irreversível), ALTO (falha relevante, impacto financeiro/prazo ou aprovação indispensável), MODERADO (desvio com controle possível) e BAIXO (documental ou melhoria não bloqueante). Ação de engenharia de segurança independe de classificação financeira.

## 7. Resultado mínimo

Emitir: resumo executivo; fontes; limitações; quadro de achados; cálculos; alternativas; efeito contratual e de medição; plano de ação com responsável e evidência de conclusão; decisões pendentes. Ao faltar elemento determinante usar a expressão **DADOS INSUFICIENTES PARA CONCLUSÃO DEFINITIVA**.

Antes da emissão, responder internamente: **“Examinei a lista mestra e todas as folhas correlatas capazes de alterar esta conclusão?”** Se não, a conclusão deve permanecer pendente.
