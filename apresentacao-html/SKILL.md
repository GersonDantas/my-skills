---
name: apresentacao-html
description: Cria ou atualiza apresentações HTML para leitura por rolagem, especialmente propostas e análises compartilháveis no celular. Use para transformar conversas e documentos em uma apresentação web clara, com resumo e aprofundamento quando necessários. Pedidos de slides com roteiro e modo apresentador pertencem à skill apresentacao-com-roteiro.
---

# Apresentação HTML

Transforme o conteúdo disponível em uma página que o destinatário consiga ler sozinho e usar para decidir. Priorize texto claro, leitura no celular e implementação pequena.

## Conteúdo

Recupere da conversa o público, o objetivo, as decisões e as restrições. Use anexos acessíveis quando necessários; não atribua ao áudio ou documento algo que não foi verificado. Pergunte apenas sobre lacunas que mudam a entrega.

Organize a narrativa em torno do resultado esperado, das alternativas, dos custos ou esforços relevantes e de uma recomendação sustentada. Adapte a estrutura ao assunto, sem impor quantidade de seções. Comece pelo problema ou benefício para o destinatário, evitando abrir com ferramentas técnicas.

Escreva em linguagem natural. Explique o que cada tecnologia faz quando isso ajudar a decisão. Corte repetições e detalhes que não alteram a conclusão. Use tabelas para comparações e premissas numéricas; evite transformar parágrafos em cartões fragmentados.

Separe fatos confirmados, hipóteses, exemplos e propostas. Pesquise fontes primárias para preços e recursos atuais quando fizerem parte da análise. Vincule cada fonte à afirmação correspondente, com data da consulta. Não afirme equivalência entre produtos só porque suas listas comerciais se parecem.

Em avaliações financeiras, explicite escopo, volume, moeda, período e condições dos planos. Distinga despesas pagas, dedicação de desenvolvimento, manutenção e trabalho operacional. Não trate trabalho sem cobrança como esforço inexistente nem compare serviços de escopos diferentes como se fossem equivalentes. Preserve condições particulares do pedido sem transformá-las em regra para outros projetos.

## Resumo e aprofundamento

Por padrão, entregue uma página resumida com rolagem contínua. Inclua o necessário para compreender a recomendação e suas ressalvas, sem estabelecer limite rígido de palavras.

Quando o usuário pedir uma versão detalhada, preserve o resumo na página principal e coloque o aprofundamento em `detalhada/index.html`, servido em `/detalhada/`. Adicione links “Resumo” e “Versão detalhada” no cabeçalho e rodapé das duas páginas, na mesma aba. Marque a versão atual com `aria-current="page"`.

As duas versões devem concordar em números, escopo, evidências e recomendação. A detalhada desenvolve as premissas, os cálculos e os riscos; não restaura conclusões antigas que a conversa já corrigiu.

## Implementação

Prefira HTML sem etapa de compilação e CSS responsivo, com fontes do sistema. Reaproveite o visual e a hospedagem existentes quando houver. Use JavaScript apenas para uma interação solicitada que HTML e CSS não resolvam.

Mantenha hierarquia de títulos, largura confortável para leitura, contraste, links identificáveis e foco visível. Evite tabelas que exijam rolagem horizontal no celular. Adapte cores e tipografia ao material, sem impor a identidade visual de uma apresentação anterior.

Não acrescente modo apresentador, tela cheia, navegação de slides, notas de fala ou botões de apresentação ao formato de leitura por rolagem. Respeite outro formato explicitamente solicitado.

A publicação segue a autorização do usuário e o fluxo da ferramenta de hospedagem disponível. Para um site existente, preserve domínio, identificador e público. Não inclua no conteúdo público conversas internas, condições pessoais ou dados que não pertencem ao destinatário.

## Verificação e entrega

Confira os cálculos e a coerência entre versões. Abra as páginas no navegador disponível, teste os links no cabeçalho e rodapé e o acesso direto à subpágina, incluindo atualização. Verifique leitura em tela estreita e ausência de cortes ou rolagem horizontal. Não confunda inspeção do arquivo com validação visual; informe limites reais.

Entregue os links ou arquivos prontos e uma confirmação breve do que mudou. Não publique alterações em uma apresentação existente quando o pedido for apenas criar uma skill.
