# Conteúdo, estrutura e tempo

## Registro de afirmações

Crie `afirmacoes.md` na pasta do projeto antes de escrever slides. Uma linha por número ou fato que vai para a tela ou para a fala:

```
- Dice da 3D U-Net no teste: 0,697 ± 0,003 [material: tabela_resultados.csv]
- O MP-PIC agrupa partículas em parcelas [web: https://...]
- Curva de temperatura do slide 6 [simulação, autorizada em 03/12]
```

Por que: na hora de ajustar slides, é fácil arredondar errado, trocar casas decimais ou misturar resultados. Com o registro, cada número tem de onde veio, e a pessoa pode responder "de onde saiu isso?" na hora das perguntas.

Calcule você mesmo o que puder a partir dos dados (médias, contagens, porcentagens) e anote como calculou.

## Confira a fonte

Material de estudante e de trabalho tem erros. Procure ativamente:
- texto que contradiz a figura ou a tabela;
- unidades e escalas trocadas;
- legenda de figura que descreve outra coisa;
- números diferentes do mesmo resultado em lugares diferentes.

Mostre o que encontrou à pessoa, com a evidência. Use a versão correta nos slides e registre no roteiro, em "cuidados na fala", o que não repetir.

## Estrutura por tipo

**Seminário acadêmico ou defesa** (padrão quando há artigo ou trabalho):
1. Justificativa: por que o problema importa e o que falta na literatura.
2. Fundamentação: o mínimo de teoria para entender o resto, com as equações centrais.
3. Método: dados, pipeline, a parte crucial do código, protocolo.
4. Resultados: do mais geral ao mais específico; imagens antes de tabelas.
5. Discussão: por que os resultados saíram assim.
6. Conclusão: três frases e limitações.
7. Apoio: slides para perguntas, depois do encerramento.

**Aula** (situação C, público aprendendo): pergunta motivadora; conceito; exemplo resolvido passo a passo; erro comum; resumo; exercício ou pergunta para a turma.

**Relatório de trabalho**: conclusão primeiro; evidências; riscos; próximos passos e decisões pedidas.

Se quem avalia pediu blocos específicos, a estrutura segue o pedido, e os blocos aparecem no rodapé de cada slide.

## Títulos

Use **título-afirmação**: a frase diz a conclusão do slide ("A grade densa venceu em qualidade e em custo"), não o assunto ("Resultados"). Teste: lendo só os títulos em sequência, a história inteira faz sentido.

## Densidade

A quantidade de texto segue a escolha da pessoa na conversa inicial:

| Modo | Texto na tela | Como fica o slide | Roteiro |
|---|---|---|---|
| **Enxuto** | até ~15 palavras | imagem, gráfico ou número grande; título-afirmação e quase nada mais | detalhado: a fala carrega tudo |
| **Equilibrado** (padrão) | até ~40 palavras | prova visual + 2 a 4 frases curtas | completo |
| **Apoio total** | até ~70 palavras | frases inteiras que explicam o porquê, com os números e termos que a pessoa precisa dizer; a imagem continua presente, menor | mais curto: as falas repetem e ligam o que já está escrito |

Em **apoio total**, o slide precisa ser lido em voz alta sem soar estranho: escreva frases completas na ordem em que serão ditas, em vez de tópicos soltos, e destaque em negrito a palavra-chave de cada frase para quem apresenta não se perder. Use passos para revelar uma frase por vez, assim a pessoa lê junto com a turma. Mesmo nesse modo, mantenha a letra grande (corpo de 25 px ou mais) e divida em dois slides se passar de ~70 palavras.

Em todos os modos:
- Uma ideia por slide.
- Texto mínimo de 20 px no palco de 1600×900 (rodapés podem ter 17 px); corpo de 25 a 32 px.
- Tabelas com mais de 5 colunas vão para o apoio, ou ganham foco por linha.

## Passos (cliques)

Use passos quando a ordem ajuda a entender: algo que se constrói (diagrama, pipeline, código explicado por partes), imagens que mudam no tempo, ou uma conclusão que deve vir depois da evidência. Não use em listas que são lidas de uma vez. Um slide típico tem 0 a 3 passos.

## Tempo

- 130 palavras faladas por minuto, mais 1 s por clique e 2 s por slide (o script de roteiro calcula).
- Cerca de um slide por 30 a 45 s em seminário; menos slides se houver animação para explicar.
- Mire no meio da faixa pedida, porque nervosismo acelera a fala.
- Tenha uma lista de cortes: dois ou três slides que podem ser pulados se o tempo apertar.

## Slides de apoio

O que é bom mas não cabe vai para depois do encerramento, numerado A1, A2... (tabelas completas, equações extras, detalhes de implementação). Eles respondem perguntas sem alongar a apresentação.
