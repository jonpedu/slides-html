# Estilo ligado ao tema

## De onde vêm as ideias

Comece pelo mundo do assunto, não por um modelo. Liste, para o tema:
- **objetos e instrumentos** (para fluidos: colunas, jatos, partículas, campos de velocidade; para redes: nós e arestas; para finanças: livros-razão e gráficos de vela);
- **materiais e texturas** (papel milimetrado, tela de terminal, prancheta de engenharia, lâmina de microscópio);
- **paletas da área** (mapas de cor científicos como viridis e magma em simulação; cores de normas técnicas; paleta institucional);
- **vocabulário visual** (diagramas de blocos, plantas, notação musical, mapas).

Cada estilo pega um desses fios e o transforma numa escolha concreta de cor, tipografia, layout e elemento-assinatura.

## Três propostas

Faça três estilos realmente diferentes entre si:
1. **Fiel ao tema**: o mais ligado ao mundo do assunto.
2. **Sóbrio**: limpo, seguro para banca ou reunião formal.
3. **Ousado**: uma escolha marcante que ainda serve ao conteúdo.

Se houver identidade obrigatória (da faculdade ou da empresa), ela substitui uma das três.

Para cada estilo, defina os tokens do `tema.css` (todas as cores e fontes vêm daí):

```css
:root{
  --fundo:#ffffff; --tinta:#1c1638; --suave:#5b5773; --linha:#d9d7e3; --lavado:#f4f3f8;
  --destaque:#b5367a; --destaque2:#f8765c; --escuro:#150f2e; --verde:#12756c;
  --fonte-titulo:Bahnschrift,"DIN Alternate","Roboto Condensed","Segoe UI",sans-serif;
  --fonte-texto:"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;
  --fonte-mono:Consolas,"Cascadia Mono",Menlo,monospace;
}
```

E descreva em uma frase o **elemento-assinatura**: a única coisa pela qual o estilo será lembrado (no seminário de fluidos, foi a barra lateral que se enche de partículas conforme a apresentação avança).

## Prévias

Construa cada estilo como uma apresentação de dois slides, com o conteúdo real (a capa e o slide mais visual), em `previas/estilo-1/` etc., e gere com `construir.py`. Mostre as três lado a lado (o `verificar.py` gera miniaturas) e deixe a pessoa escolher ou misturar ("a cor do 1 com a fonte do 3").

## Regras de projeção

Projetor desbota tudo. Por isso:
- **Contraste alto.** Texto sobre fundo precisa de contraste de pelo menos 7:1 para corpo e 4,5:1 para rodapés.
- **Sala clara pede fundo claro.** Fundo escuro funciona em sala escura e em capas.
- **Nada de fonte fina** (peso abaixo de 400) nem texto cinza-claro.
- **Cores de dados distinguíveis** para daltônicos: evite depender só de vermelho contra verde; varie também a claridade.
- **Margem de segurança** de 5 % em cada lado: muitos projetores cortam a borda.

## Fontes portáteis

Uma fonte que existe só no seu sistema muda no computador da sala. Escolha uma destas saídas:
- **Pilhas de fontes do sistema** testadas no Windows, macOS e Linux (como nos tokens acima).
- **Fontes embutidas**: coloque arquivos `.woff2` com licença livre (por exemplo, do Google Fonts, baixados com autorização da pessoa) em `fontes/` dentro do projeto; o `construir.py` os embute no HTML. O nome do arquivo vira o nome da família (`fontes/Inter.woff2` → `font-family: Inter`).

Equações usam MathML, que depende de uma fonte matemática (Cambria Math no Windows, STIX no macOS). Teste no computador da apresentação.

## O que evitar

Os visuais de IA mais repetidos: fundo creme com serifa e destaque terracota; fundo preto com um único verde-ácido; gradientes roxos; cartões com ícones genéricos; emojis como ilustração. Use-os só se o tema pedir de verdade.
