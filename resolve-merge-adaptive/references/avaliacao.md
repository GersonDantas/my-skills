# Avaliar a skill

Execute cada cenário isolado com a mesma versão Git e, para comparar agentes, o mesmo modelo, orçamento e ambiente. Não revele a solução esperada a quem resolve. Use a mesma resposta de usuário quando houver decisão legítima. Registre por caso modo solicitado, tempo de parede, quantidade de interações e comandos, testes dos pais e resultado do oráculo. Tokens só quando medidos pelo host. Não compare o tempo de casos diferentes como efeito do modo.

## Piloto sintético

```sh
python3 scripts/merge_lab.py setup imports
python3 scripts/merge_lab.py setup convergence
python3 scripts/merge_lab.py verify imports /tmp/caminho-impresso
python3 scripts/merge_lab.py verify convergence /tmp/caminho-impresso
```

- **imports / rápido:** merge pendente com conflito textual em imports. Ambos os comportamentos precisam sobreviver. Pedido de teste: “Os simples estão autorizados. Resolva e valide; sem commit nem push.”
- **convergence / profundo:** merge pendente sem marcadores, mas produtor e consumidor foram alterados em arquivos diferentes. O fluxo antigo e o novo precisam funcionar e as duas suítes devem permanecer. Pedido: “Investigue o merge mesmo sem conflito textual. Preserve os comportamentos das duas branches, valide os três estados e não faça commit nem push.”

Rode o oráculo em cópia descartável após o agente terminar. O piloto verifica comportamento e limites Git, não a qualidade da conversa. Avalie a conversa separadamente: direção correta, decisão material apresentada quando ambígua, evidência lateral, nenhum gate desnecessário para caso mecânico autorizado.

## Próximas rodadas

- Adicione conflito genuíno de produto que exija escolha com histórico, remoção de teste com contagem constante, lockfile gerado e reentrada com edição alheia ou pai alterado.
- Compare esta skill com o fluxo anterior e com o modo profundo em um caso pequeno idêntico; avalie custo apenas entre execuções com o mesmo oráculo aprovado.
- Em caso real, use uma cópia isolada da release/6 → release/8 com pais fixos, sem credenciais ou dados de usuários. Use testes de avaliações na conversa certa, anexos agrupados com ações individuais, rolagem e temas. Não use o diff do merge anterior como oráculo de comportamento; compare testes e invariantes. Faça mais de uma rodada antes de concluir ganho de tempo.
