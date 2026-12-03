# Roteiro de fala

O roteiro é para **ler e decorar**. Escreva como se fala, não como se escreve: frases curtas, sujeito no começo, números ditos por extenso quando ajudam ("seis vírgula seis milissegundos"). Não inclua histórico de versões, comentários sobre o processo nem notas para quem montou os slides.

## roteiro.json

```json
{
  "titulo": "Difusão de calor numa placa",
  "autores": ["Ana Souza", "Bruno Lima"],
  "apresentacao": "Qualquer integrante pode ser sorteado para qualquer parte.",
  "tempo_pedido": "10 a 12 min",
  "ritmo": 130,
  "cor": "#b5367a",
  "resumo": "O trabalho em um parágrafo, para quem precisar improvisar.",
  "cortes": "Se o tempo apertar, pule os slides 4 e 7.",
  "numeros": [["Difusividade do alumínio", "9,7×10⁻⁵ m²/s"]],
  "slides": [
    {"id": "capa", "ideia": "Frase central do slide.",
     "falas": [[0, "O que dizer ao abrir o slide."], [1, "O que dizer depois do clique 1."]],
     "mostrar": "Para onde apontar na tela.",
     "decorar": "Números e termos deste slide."}
  ],
  "perguntas": [{"grupo": "Método", "itens": [["Pergunta provável?", "Resposta curta e verificável."]]}],
  "cuidados": [["Assunto", "O que não dizer e o que dizer no lugar."]],
  "glossario": [["Termo", "Definição em uma linha."]]
}
```

- `falas`: pares `[clique, texto]`, na ordem. Clique 0 é o que se diz ao abrir o slide. O maior clique precisa ser igual ao número de cliques do slide (a auditoria confere).
- Todo slide principal precisa de fala; slides de apoio (A1, A2…) não.
- `ideia`: a frase que salva quem esqueceu o resto.
- `mostrar`: em slides de imagem, diga nesta ordem: o que é a imagem, o que é cada cor, para onde olhar, o que concluir.

## Boas falas

- Abra o slide dizendo do que ele trata, antes de detalhar.
- Em imagens, explique as cores antes da conclusão.
- Termine o bloco com uma frase de passagem para o próximo ("Agora, como medimos").
- Diga a origem de números importantes ("no conjunto de teste", "segundo a documentação").
- Para dado simulado, diga que é ilustrativo.

## Perguntas prováveis

Escreva de 15 a 30, agrupadas por tema (fundamentação, método, resultados, limitações, a própria área). Inclua as perguntas difíceis: por que este método e não outro; o que acontece se mudar um parâmetro; de onde veio tal número; qual a principal limitação. Respostas curtas, verificáveis, sem inventar.

## Cuidados na fala

Erros que estão no material e não devem ser repetidos, termos fáceis de trocar, números parecidos que confundem.
