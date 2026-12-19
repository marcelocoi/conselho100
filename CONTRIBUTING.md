# Contribuindo com o `conselho100`

Contribuições para atualizar normas brasileiras, adicionar novas memórias de cálculo sintéticas ou aprimorar a compatibilidade com plataformas de IA (Claude, GPT, Codex, Antigravity) são muito bem-vindas!

## Diretrizes
1. **Neutralidade obrigatória:** Nunca inclua nomes de clientes reais, contratos privados, dados confidenciais ou documentos proprietários em exemplos ou testes. Use exclusivamente cenários 100% sintéticos.
2. **Normas verificadas:** Ao adicionar ou atualizar uma norma (ABNT NBR, DNIT, NR, etc.), informe o número exato, a edição/ano vigente e o escopo aplicável. Nunca invente cláusulas.
3. **Cálculos auditáveis:** Toda memória de cálculo adicionada em `examples/` deve conter dados de entrada, unidades SI, fórmulas explícitas, verificação passo a passo e seção de contraditório (`#91`).
4. **Regressão:** Antes de abrir um Pull Request, valide se os 15 casos sintéticos em `skills/conselho-tecnico-100/references/09-casos-de-teste.md` permanecem íntegros.
