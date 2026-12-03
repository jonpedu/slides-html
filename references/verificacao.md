# Verificação

Rode sempre antes de mostrar uma versão à pessoa:

```
python scripts/verificar.py <pasta-do-projeto>
```

Precisa de Python 3.10+ e de Chrome, Edge, Chromium ou Brave instalado (ou da variável `NAVEGADOR` com o caminho). O Pillow (`pip install pillow`) é opcional: sem ele, as miniaturas saem soltas, sem folhas.

## O que a auditoria confere

1. **Área segura**: nenhum título, texto, imagem, canvas, tabela, equação ou botão fora da faixa de 5 % das bordas, em nenhum passo de nenhum slide.
2. **Transbordo**: equação (`.eq`) ou código (`.cod`) mais largo que a caixa.
3. **Imagens vazias**: `data-src` ou `data-seq` apontando para imagem que não existe.
4. **Erros de JavaScript**, inclusive dentro das animações.
5. **Roteiro em sincronia**: todo slide principal tem fala, e o último clique da fala é o último clique do slide.

## O que só os seus olhos conferem

Abra `conferencia/folha-*.png`. Procure:
- imagem cortada, borrada ou pequena demais para ler de longe;
- texto sobreposto a imagem;
- gráfico sem rótulo, eixo ou unidade;
- cores que se confundem;
- slide com texto demais;
- animação vazia no estado final (o PDF usa o estado final).

Para ver um passo específico, abra `apresentacao.html#id.2` (slide `id`, passo 2). Para tirar uma captura igual à das miniaturas, acrescente `?foto` antes do `#`.

## Antes de apresentar

- Abra o HTML no computador da sala, em tela cheia (F), e passe todos os slides uma vez.
- Se o projetor cortar a borda, use **−** até tudo aparecer.
- Leve o PDF de reserva num pendrive.
- Faça um ensaio cronometrado: a estimativa do roteiro é só um ponto de partida.
