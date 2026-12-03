# Componentes do motor

Todo slide é uma `<section class="s" data-id="id-unico" data-sec="Nome do bloco">` dentro de `slides.html`. O `data-sec` aparece no rodapé e organiza o roteiro por blocos. Slides de apoio usam `data-id="A1"`, `"A2"`... e ficam depois do encerramento (`data-id="fim"`).

O palco tem 1600×900 px. A área útil começa em x = 150 (ou 84 sem a barra lateral), termina em x = 1516, vai de y = 56 a y = 810. O rodapé (`.fonte`, à esquerda, e o nome do bloco, à direita) fica em y ≈ 845.

## Estrutura de um slide

```html
<section class="s" data-sec="Bloco 2 · Método" data-id="pipeline"><h2>Título que afirma a conclusão</h2>
<div class="corpo c2">            <!-- c2, c32, c23, c3: colunas; sem classe: uma coluna -->
  <div class="col meio">...</div>  <!-- meio: centraliza na vertical -->
  <div class="col"><div class="fig"><canvas data-v="nome"></canvas></div></div>
</div>
<p class="fonte">De onde vem o que está na tela (ou "animação didática")</p></section>
```

Capa e encerramento: `<section class="s capa" data-id="capa">` com `<div class="tx"><h1>…</h1><p>…</p></div>`, `<div class="aut">…</div>` e, se quiser, `<canvas data-v="capa">` à direita e `<p class="rot">` para rotular a animação.

## Passos (cliques)

| Atributo | Efeito |
|---|---|
| `data-s="2"` | aparece no clique 2 (0 = já visível) |
| `data-e="3"` | some no clique 3 (use com `data-s`) |
| `.pilha` | os filhos ocupam o mesmo lugar: combine `data-s`/`data-e` para trocar o conteúdo |
| `data-modos="a,b,c"` (no canvas) | a animação recebe o modo do clique atual |
| `data-hl="1"` (em `.ln` do código) | destaca a linha no clique 1 |
| `data-foco="2"` (em `<tr>`) | no clique 2, as outras linhas ficam esmaecidas |
| `data-quadros="0,1,2,3"` | tocador de imagens: em cada clique, mostra o quadro indicado |

O número de cliques do slide é o maior valor usado. O roteiro precisa ter falas até esse clique (a auditoria confere).

Troca de texto no mesmo lugar:

```html
<div class="pilha">
  <p class="dest" data-s="0" data-e="1">Primeiro esta frase.</p>
  <p class="dest" data-s="1" data-e="2">Depois esta, no mesmo lugar.</p>
  <p class="dest" data-s="2">Por fim esta.</p>
</div>
```

No PDF de reserva, slides com troca (`data-e`, `data-modos`, `data-quadros`, `data-hl`) viram uma página por passo. Para forçar uma página só, use `class="s pdf-unico"`.

## Texto

- `<ul class="gr">`: lista grande (31 px). `<ul class="gr duas">`: em duas colunas.
- `<p class="dest">`: frase de destaque com barra lateral.
- `<div class="num">0,697</div><p>legenda</p>`: número em destaque.
- `<div class="caixa">`: bloco com fundo.
- `<b class="m">` destaque; `<b class="g">` segunda cor.
- `<span class="dot" style="--k:#1f77b4"></span>`: bolinha de legenda.

## Equações

MathML direto no HTML (o navegador desenha, sem bibliotecas):

```html
<div class="eq"><math><mi>St</mi><mo>=</mo><mfrac><mrow><msub><mi>τ</mi><mi>p</mi></msub><msub><mi>U</mi><mi>g</mi></msub></mrow><mi>L</mi></mfrac></math></div>
```

Ajuste o tamanho com `style="font-size:24px"` se a auditoria acusar equação larga demais. Para vetores em negrito, use caracteres matemáticos (𝐮, 𝐱, 𝐅) com `mathvariant="normal"`; `mathvariant="bold"` não funciona em todos os navegadores.

## Código

```html
<pre class="cod"><span class="ln" data-hl="0">obs = rng.random(n) &lt; 0.2   <em># 20 %</em></span><span class="ln" data-hl="1">cnt = np.bincount(fl)</span></pre>
```

`<em>` deixa o comentário apagado; `<u>` destaca constantes. Use no máximo 12 linhas, resumidas do original, e diga no rodapé que o trecho foi resumido. Escape `<`, `>` e `&`.

## Tabelas

```html
<table><tr><th>Rede</th><th class="n">Dice ↑</th></tr>
<tr data-foco="1"><td>3D U-Net</td><td class="n best">0,697</td></tr></table>
```

`class="n"` alinha números à direita; `class="best"` marca o melhor valor.

## Imagens

- `<img src="@img/figura.png@">`: embute a imagem de `img/`.
- `<img data-src="figura">`: mesma coisa, pelo nome sem extensão.
- `<div class="sprite" data-img="mapa" data-n="4" style="width:200px;height:600px"></div>`: tira com `n` quadros lado a lado (uma imagem só); mostra o quadro atual.
- Tocador por clique:

```html
<div data-quadros="0,1,2,3" data-rotulos="t = 0 s|t = 1 s|t = 2 s|t = 3 s">
  <div class="paineis"><div class="painel"><span>Partículas</span><img data-seq="parc" style="height:480px"></div></div>
  <div class="quadros"></div>   <!-- botões gerados a partir de data-rotulos -->
</div>
```

`data-seq="parc"` procura `img/parc_0.png`, `parc_1.png`... Barra de cor: `<div class="barra-cor"><i style="background:linear-gradient(90deg,#440154,#21918c,#fde725)"></i><span>0</span><em>m/s</em><span>4</span></div>`.

## Animações (canvas)

Em `visuais.js`:

```js
VIS.calor = cv => {                       // chamado uma vez, quando o slide aparece
  const R = mulb(3);                       // aleatório com semente
  return {
    entra() { /* reinicia ao entrar no slide */ },
    q(dt, modo) {                          // a cada quadro; modo vem de data-modos
      const r = tela(cv); if (!r) return; const [x, w, h] = r;
      // desenhar em coordenadas do palco (w x h px)
    }
  };
};
```

Utilidades em `util.js`: `tela`, `mulb`, `gauss`, `imprimindo()`, `movimentoReduzido()`, `MAPA.viridis|magma|cividis|divergente`, `cor(mapa, t)`, `corTabela(mapa)`, `projetor({cx, cy, esc, yaw})` (projeção 3D), `sv`, `txt`, `grupo` (SVG) e `fmt(valor, casas)` (número no formato do idioma).

A barra lateral aceita uma animação própria: `VIS.trilho = cv => ({ q(dt) { … } })`, com o progresso em `#progresso`.

## Gráficos (SVG)

```html
<div class="fig"><svg data-g="curva" viewBox="0 0 900 560"></svg></div>
```

```js
GRAF.curva = s => { const d = DADOS.medidas; /* desenhar com sv(), txt(), grupo(s, passo) */ };
```

`grupo(s, 2)` cria um `<g data-s="2">`: a parte do gráfico aparece no clique 2. Classes prontas: `class="cresce"` (barra que cresce) e `class="traca"` com `pathLength="1"` (linha que se desenha).

## Opções do projeto

`projeto.json`: `titulo`, `saida` (nome do HTML), `idioma` (para números) e `trilho` (`false` remove a barra lateral).
