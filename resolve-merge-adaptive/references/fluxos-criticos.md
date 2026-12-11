# Relatórios de fluxos críticos

No modo profundo, ou quando solicitado ou houver risco crítico no modo rápido, crie os dois arquivos abaixo na mesma pasta de evidências local, fora do índice. Sem convenção, use um diretório temporário e entregue os caminhos. Comece o roteiro antes dos testes e complete o histórico com os resultados. Não inclua credenciais ou dados reais de usuários. Se não identificar fluxo crítico, registre alcance e lacunas, sem inventar cenários.

Compare cada pai com a base e siga as mudanças até o comportamento observável, inclusive quando o Git não mostrar conflito textual. Procure junções entre produtor e consumidor, persistência e reabertura, permissão e ação, ou outros contratos compartilhados. Use IDs estáveis para ligar as fichas, testes e evidências nos dois arquivos. Quando receber um relatório anterior, preserve seu conteúdo técnico como registro de origem ou evidência vinculada; não descarte decisões, resultados e limitações ao resumir.

## `fluxos-criticos.md`: leitura humana

Abra com situação do merge, o que bloqueia a conclusão e o próximo passo. Diferencie estado do Git, validação técnica e aceite humano. Priorize as decisões e os testes que mudam a conclusão. Para cada fluxo, use uma ficha curta:

- **O que mudou:** o conflito ou a interação entre mudanças, em termos do produto.
- **Qual é o perigo:** o que pode acontecer com o usuário, distinguindo hipótese de falha observada.
- **Decisão e trade-offs:** opções que realmente existem, o que se ganha e o que se perde, recomendação ou decisão já tomada. Declare se uma opção foi apenas proposta; não invente alternativas históricas.
- **Como conferir:** checklist com dados sintéticos, resultado esperado e limpeza quando relevante. Indique situação e próxima ação. Vincule a ficha técnica pelo mesmo ID.

Deixe SHAs, contagens extensas, comandos e inventários no arquivo técnico, salvo se um detalhe for necessário para decidir.

## `contexto-do-merge.md`: investigação e retomada

1. **Estado Git e árvore.** Registre data, checkout quando confirmado, direção, SHAs completos de destino, origem e base, divergência se medida, operação, `AUTO_MERGE` inicial quando existir, estado inicial do índice e dos arquivos de trabalho, stages salvos e último checkpoint. Registre índice/árvore final e SHA de commit/árvore ou hash do diff com o comando, o escopo e exclusões usados. Diferencie árvore Git de mapa do código. Não invente hashes, caminhos ou comandos ausentes.
2. **Mapa do código por ID.** Registre commits, arquivos, símbolos e cadeia de chamadas ou dependências observadas. Identifique o que cada pai mudou, o contrato a preservar, a junção que explica o risco e a cobertura da investigação. Não presuma relações que não foram verificadas; use hipótese ou não informado.
3. **Decisões.** Registre escolha, motivo, autorização ou pendência, arquivos afetados e checkpoint. Separe candidato ensaiado, solução aplicada e decisão ainda aberta.
4. **Roteiros executáveis ou manuais.** Registre pré-condições, dados sintéticos, passos e asserções observáveis, caso negativo quando relevante e limpeza. Para automação, registre comando exato, diretório, versão e dependências relevantes. Se o comando estiver só em log não acessível, marque não informado e indique qual evidência recuperar; não apresente um comando sugerido como executado.
5. **Execuções e evidências.** Por cenário, versão e ambiente, registre esperado, observado e estado: passou, falhou, bloqueado ou não executado. Compare os pais e o combinado quando comparáveis. Separe falhas preexistentes, novas falhas e lacunas de inventário; preserve os resultados anteriores ao reexecutar. Vincule logs, inventário, stages, capturas e vídeos por caminhos relativos quando disponíveis. Identifique evidências citadas que não foram localizadas.
6. **Ponto de retomada.** Liste o que já foi provado, o que ficou pendente, quais artefatos usar e quais verificações breves de identidade executar antes de reutilizar o contexto. Se a identidade coincidir, retome pelo roteiro pendente sem repetir pesquisa. Se divergir, reavalie somente o que dependeu do estado alterado. Nenhuma conclusão anterior autoriza commit ou push.
