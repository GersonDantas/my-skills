---
name: apresentacao-com-roteiro
description: Cria apresentações HTML com slides enxutos, roteiro de fala e visão do apresentador em duas janelas sincronizadas. Use para reuniões e discussões com propostas, referências e perguntas, ou quando o usuário pedir o formato de slides com roteiro. Respeite pedidos explícitos de PowerPoint ou outro formato.
---

# Apresentação com roteiro

Produza um HTML independente: slides resumidos para o público e um roteiro pronto para o facilitador, em janela separada e sincronizada. O modelo incluído já implementa os dois modos, navegação, cabeçalho ocultável, seleção de texto, compartilhamento HTML e adaptação à tela.

## Preparação e conteúdo

- Recupere tema, público, fontes, tempo e decisões da conversa e dos anexos antes de perguntar. Pergunte somente o que falta e altera o resultado.
- Se o usuário quiser construir a apresentação em conjunto, discuta um ponto por resposta e espere a confirmação antes de avançar. Registre decisões na conversa; não confunda aprovar uma proposta para apresentação com aprovar sua adoção pelo time.
- Quando já houver autorização e conteúdo suficiente, monte o material. Não reinicie a entrevista.
- Ajuste o número de slides ao conteúdo e à duração. Não fixe quatro temas, 15 slides ou 45 minutos: esses números pertencem ao exemplo de origem.
- Para discussões, o fluxo preferido é texto/situação atual, dúvida concreta, evidência com exemplo, proposta e pergunta de decisão. Una etapas quando isso deixar o material mais claro.
- Preserve trechos atuais e a intenção da fonte. Não invente ambiguidades para justificar mudanças. Manter a regra é um resultado válido.
- Diferencie fatos verificados, exemplos ilustrativos, inferências, propostas e decisões confirmadas. Vincule a referência à afirmação que ela realmente sustenta; não atribua a uma documentação externa uma política local.
- Confira fontes primárias pertinentes à versão utilizada. Use links diretos. Se uma fonte não puder ser relida, use material já inspecionado e registre a limitação de forma proporcional, sem pedir novamente arquivos que continuam acessíveis.

## Slides e roteiro

Mantenha uma ideia principal e pouco texto por slide. Coloque exemplos completos e nuances no roteiro; deixe no slide as evidências essenciais ao debate. Use o visual leve do modelo (fundo claro, verde escuro, cartões e proposta em destaque), adaptando às preferências ou identidade do usuário.

As notas são falas utilizáveis, não um relatório sobre como a apresentação foi criada. Para cada slide, escreva os passos pertinentes:

- **Diga:** fala curta em primeira pessoa, pronta para ler ou adaptar.
- **Pergunte ao time:** pergunta concreta e sem resposta imposta.
- **Faça uma pausa:** orientação ao facilitador, fora das aspas.
- **Se perguntarem:** resposta sugerida, justificativa e limite de evidência.
- **Encerre / transição:** como confirmar o entendimento e passar ao próximo ponto.

Não crie todas essas seções mecanicamente. Responda nas notas às perguntas efetivamente colocadas nos slides. Inclua referências clicáveis também no roteiro. Decisões da reunião começam em aberto; se houver campos a preencher, identifique-os como tal.

## Montagem

Leia [references/deck-data.md](references/deck-data.md) para preparar o JSON. Gere com:

```sh
python3 scripts/render_deck.py caminho/conteudo.json --output caminho/apresentacao.html
```

Resolva os caminhos dos recursos a partir da pasta desta skill. O script usa somente a biblioteca padrão do Python. Não copie o conteúdo da apresentação anterior: reutilize o modelo, preenchendo os dados do pedido atual.

Preserve os comportamentos do modelo:

- **Apresentar / P:** só slide, com tela cheia quando disponível; Esc retorna.
- **Visão do apresentador:** abre apenas o roteiro em outra janela; a original mostra apenas o slide.
- Setas, Home/End e botões sincronizam as duas janelas. Janela bloqueada recebe instrução clara para permitir pop-up. A troca de slides reinicia a rolagem das notas.
- **Encerrar** devolve a janela original à visualização normal. Notas ficam fora da janela compartilhada.
- **Ocultar / mostrar cabeçalho · H:** na janela do roteiro, libera espaço para leitura. O botão de restauração permanece acessível; navegar não volta a exibir o cabeçalho.
- Selecionar ou arrastar texto com o mouse não avança o slide. Um clique simples sem seleção pode avançar no modo apresentação; setas e botões continuam disponíveis.
- **Compartilhar HTML:** usa o compartilhamento nativo de arquivos quando disponível; caso contrário, baixa uma cópia independente que reabre sem duplicar slides ou controles. Cancelar o compartilhamento não dispara um download.
- **Baixar PowerPoint:** substitui o botão PDF quando a entrega inclui PPTX. Gere e valide o arquivo com a skill de apresentações disponível, preservando textos editáveis, referências e roteiro nas notas. Informe o caminho em `powerpoint` no JSON; o renderizador apenas vincula o arquivo, não o converte. Sem PPTX entregue, omita esse controle.
- Notas acessíveis no modo normal e links funcionais. A impressão pelo navegador continua disponível, sem exigir um botão PDF. Ao compartilhar arquivos com um link relativo para PowerPoint, envie HTML e PPTX juntos.

## Validação e entrega

Execute o renderizador. Confira os textos e abra o resultado. Quando houver navegador de teste, verifique as ações reais: avanço nas duas direções a partir de ambas as janelas, abertura e saída dos modos, visibilidade correta, preservação do slide atual e ausência de cortes em desktop e celular. Teste também ocultar/restaurar o cabeçalho, navegar com ele oculto, selecionar texto sem avanço, compartilhar e reabrir o HTML, e baixar o PPTX vinculado. Confira impressão quando for parte da entrega. Use as permissões normais do ambiente para iniciar o navegador.

Não trate renderização como validada se só inspecionou o HTML. Informe qualquer verificação que não conseguiu executar. Não adicione dependências ao projeto só para testar o arquivo; prefira o navegador e os recursos já disponíveis.

Salve no destino de entregáveis do trabalho, abra no painel ou navegador disponível e forneça o link. Explique em poucas linhas como abrir a visão do apresentador e compartilhar apenas a janela de slides. Não publique nem altere documentos externos sem autorização.
