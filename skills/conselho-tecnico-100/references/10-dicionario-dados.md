# Dicionário de dados sugerido para análises e planilhas

## Registro de fonte

`id_fonte | tipo | documento | revisao | data_documento | obra | disciplina | prancha_aba | status_aprovacao | link | evidencia | verificado_em`

## Registro de quantitativo

`id_item | obra | trecho | disciplina | servico | unidade | q_contrato | q_projeto | q_levantada | q_executada | q_medida | q_aceita | q_comprada | q_recebida | q_saldo | fonte_revisao | metodo_calculo | status_validacao`

Não supor que todas as colunas têm o mesmo regime de unidade. Declarar conversões e critério de medição.

## Registro de restrição

`id_restricao | obra | descricao | origem | data_identificacao | evidencia | predecessora_afetada | responsavel_remocao | data_limite | situacao | impacto_provado | acao_mitigadora`

## Registro de achado de auditoria

`id_achado | obra | disciplina | severidade | classificacao_epistemica | descricao | evidencia | revisao | calculo | hipotese_concorrente | impacto | risco | acao | responsavel | prazo | pendencia | status`

## Registro de mudança/SVP

`id_svp | obra | objeto | solucao_original | revisao_origem | solucao_proposta | justificativa | dados_tecnicos | custo_base | custo_proposto | variacao | prazo | responsabilidade_fornecimento | criterio_aceite | responsavel_aprovacao | status`

## Regras de qualidade

- Evitar data sem fuso quando comparada a outro registro; manter timestamp e timezone quando houver.
- Nunca converter vazios em zero; zero executado e dado ausente são distintos.
- Status aprovados: `comprovado`, `condicional`, `conflitante`, `não verificado`, `não aplicável`.
- Guardar IDs e links efetivos da fonte; sem documento não simular identificador real.
- Preservar o histórico de mudanças e origem dos cálculos; nunca apagar divergências sem justificativa.

## Chaves comuns

Usar id_objeto, id_subsistema, período e versão para segregar registros. Relacionar requisitos e evidências em tabela própria com id_requisito, id_fonte, localizador, critério, método, resultado e decisão. Para cada saldo registrar minuendo, subtraendo, unidade e data de corte. Distinguir ausência de dado de inaplicabilidade.

## Matriz de cobertura

id_perfil | estado | motivo | evidência ou lacuna | ação | decisão afetada
