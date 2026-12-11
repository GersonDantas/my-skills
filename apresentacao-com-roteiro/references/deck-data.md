# Dados da apresentação

Crie um JSON UTF-8 com esta estrutura. Os campos `body` e `notes` aceitam HTML produzido para o documento; nunca execute JavaScript contido em fontes externas. Escape textos de fonte antes de colocá-los em HTML.

```json
{
  "title": "Revisão de critérios",
  "label": "Encontro do time",
  "powerpoint": "apresentacao.pptx",
  "slides": [
    {
      "group": "01 · Tema",
      "phase": "Situação atual",
      "title": "Uma pergunta por slide.",
      "body": "<div class=\"card\"><span class=\"label\">Texto atual</span><p>Trecho a avaliar.</p></div><div class=\"question\"><span class=\"label\">Pergunta para o time</span><p>O texto orienta bem esta decisão?</p></div>",
      "notes": "<p><strong>Diga</strong><br>“Vamos conferir se esta regra explica como tomar a decisão.”</p><p><strong>Faça uma pausa</strong><br>Ouça o entendimento do grupo.</p><p><strong>Se perguntarem</strong><br>“Minha sugestão é esclarecer o alcance, preservando a intenção.”</p>",
      "sources": [["Documento de referência", "https://example.com/documento"]],
      "time": "5 min"
    }
  ]
}
```

O exemplo demonstra o esquema; não o apresente como conteúdo real. `sources` e `time` podem ser omitidos. Use referências verificadas no pedido atual. `powerpoint` é opcional e aponta para um arquivo PPTX já gerado e validado, por caminho relativo ao HTML ou URL HTTP(S). Omitir o campo remove o botão; não use um link sem arquivo entregue.

## Blocos visuais disponíveis

- `.grid` com dois `.card`: comparação em colunas, empilhada no celular.
- `.label`: rótulo curto, como “Texto atual” ou “Proposta para discussão”.
- `.question`: pergunta central destacada.
- `.proposal`: redação sugerida com destaque próprio.
- `.callout`: fato ou consequência importante.
- `.chips` com elementos `span`: tópicos curtos.
- `.agenda` com `div`, `b` e `span`: minutos e atividade.
- `pre > code`: exemplo mínimo. Rotule como ilustrativo quando não vier de fonte inspecionada.
- `table`: comparações ou registro de decisões, sem preencher conclusões ainda não tomadas.

O modo apresentação usa uma área de 1180 × 740, escalada para a janela. Se um slide não couber, reduza o conteúdo ou divida-o; não esconda texto. Roteiros podem ser longos e rolam na janela do facilitador.

## Exemplo de verificação funcional

Em um navegador já disponível, abra o HTML pelo caminho local. Clique em “Visão do apresentador” e confirme:

1. Uma janela contém só slide; a outra contém o roteiro do slide atual.
2. “Próximo” na janela de notas atualiza ambas.
3. Seta à esquerda na janela de slides atualiza ambas.
4. Home e End respeitam o primeiro e o último slide; os botões se desabilitam nos limites.
5. “Encerrar” fecha o roteiro e restaura a visualização normal.
6. “Ocultar cabeçalho” ou H libera a área do roteiro; o botão e H restauram o cabeçalho. Avançar com o cabeçalho oculto atualiza ambas as janelas sem mostrá-lo.
7. Selecionar texto ou arrastar sobre ele no modo apresentação preserva o slide atual; clique simples sem seleção e teclas continuam navegando.
8. “Compartilhar HTML” compartilha ou baixa um arquivo que reabre com o mesmo número de slides e controles, sem duplicação.
9. Quando informado, “Baixar PowerPoint” entrega o arquivo correto, com roteiro e referências nas notas. Sem esse campo, o botão não aparece. Não há botão PDF.
10. Todos os slides cabem no modo apresentação; no celular não há rolagem horizontal.

Não dependa de seletores por texto do tema. Os controles possuem IDs estáveis: `presenter`, `present`, `jump`, `notes-toggle`, `prev`, `next`, `share` e, quando presente, `powerpoint`; na janela do roteiro: `back`, `forward`, `finish`, `position`, `script`, `header-toggle`.
