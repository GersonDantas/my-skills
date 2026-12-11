---
name: resolve-merge-adaptive
description: Resolve ou conduz merges Git em modo rápido ou profundo escolhido pelo usuário. Use para integrar branches, retomar conflitos ou decidir resoluções com histórico lado a lado e validação proporcional ao risco.
---

# Resolver merge por risco

Preserve o comportamento exigido da branch de destino e a intenção compatível da origem. Trate conflitos como decisões sobre fluxos; a ausência de marcadores não prova compatibilidade.

## Entrada e escolha

Confirme branch atual, direção origem → destino, operação em andamento, SHAs dos pais e base, estado do índice e alterações do usuário. Confira também o destino de publicação, se solicitado. Nunca escolha staging ou outra branch protegida por conveniência. Retome a operação existente sem trocar de branch ou iniciar outra. Se não houver operação e a direção estiver autorizada, prepare o merge sem commit, preferencialmente em worktree isolada quando houver risco para trabalho existente; use fast-forward só se o avanço direto da branch estiver autorizado. Em um ensaio que precisa parar antes de mover a branch, use `--no-ff --no-commit`. Sem direção clara, pergunte antes de mutar.

- **Rápido**: conflitos locais, mecânicos ou de comportamento isolado. Examine os dois lados e testes próximos. Resolva em lote apenas casos simples dentro da autorização. Rode verificações Git e testes/lint focados.
- **Profundo**: releases divergentes, mesmo fluxo alterado dos dois lados, persistência, concorrência, contratos, remoção de testes ou regressão sem marcadores. Leia [profundo.md](references/profundo.md).
- Respeite o modo escolhido. Sem escolha, faça inspeção breve, recomende um modo com motivo e peça a escolha antes de editar; não repita a pergunta se já houver preferência. Se o rápido revelar risco relevante, avance nas partes independentes, explique a evidência e proponha aprofundar o ponto. Não declare cobertura que o modo não entregou.

## Decidir e executar

1. Inspecione os stages e os diffs de cada pai contra a base. Nomeie as branches, sem presumir que ours/theirs têm o mesmo sentido em merge e rebase. Classifique por decisão, não só por arquivo. Conte risco por comportamento, não por quantidade de arquivos.
2. Para decisão material, apresente **um ponto de cada vez**: arquivo e linha/símbolo, tabela Base / Destino / Origem ou dois lados com contexto comum, commits relevantes, comportamento a preservar, opções, recomendação e como provar. Aguarde a decisão quando houver alternativas de produto ou impacto material sem autorização clara. Aceite autorização inequívoca em linguagem natural.
3. Combine imports, testes e configurações apenas quando independentes. Em removido/modificado, preserve os blobs relevantes antes de decidir. Para gerados, regenere com o comando do pacote e confira o diff; para referência de lint, meça antes de atualizar e investigue regressões por arquivo. Prefira os testes existentes; adicione prova focada quando faltar cobertura para risco concreto.
4. Registre ponto, decisão, motivo, arquivos e verificação em log local. Use `git add` seletivo como checkpoint dentro do escopo autorizado. Preserve alterações do usuário. Se stage estiver proibido, valide o conteúdo e informe que o índice continua com conflitos; não exija lista vazia antes do stage.
5. Valide marcadores reais, diffs de trabalho e índice e ausência de entradas não resolvidas quando o stage for autorizado. Use o modo escolhido para testes. Em comportamento visual, valide estados reais no navegador quando aplicável; diferencie aprovado, falhou e não exercitado. Liste falhas preexistentes apenas com evidência ou atribuição explícita.
6. Em modo profundo, quando solicitado ou ao identificar fluxo crítico no modo rápido, produza os [dois relatórios vinculados](references/fluxos-criticos.md): `fluxos-criticos.md` para decisão e validação humana e `contexto-do-merge.md` para investigação e retomada pelo modelo, inclusive para mudanças sem conflito textual. Ofereça vídeo nos cenários de interface em que a interação ou transição se beneficia da gravação. Entregue escopo, evidências, limites e estado Git. Commit e push são autorizações separadas; sem autorização correspondente, não execute. Não publique diretamente em branch protegida, não force push e não descarte alterações para destravar o fluxo.

Se exigida auditoria formal, registre separadamente plano, decisões aprovadas, alterações auxiliares e evidências; compare arquivos modificados com a inspeção inicial. Não imponha esse processo a merges comuns.

Para avaliar a própria skill em repositórios descartáveis, leia [avaliação.md](references/avaliacao.md).
