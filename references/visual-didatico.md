# Animações didáticas

Uma boa animação mostra o **mecanismo** que a fala explica. Antes de programar, escreva numa frase o que o público deve perceber ao vê-la ("partículas pesadas não acompanham o gás"; "o algoritmo sempre expande o nó mais próximo"). Se a frase não existir, a animação é enfeite: corte.

## Entender antes de animar

1. Pesquise o fenômeno ou algoritmo (equações, regras, parâmetros típicos) e anote as fontes.
2. Identifique as poucas variáveis que mudam o comportamento (número de Stokes, taxa de aprendizado, carga, temperatura).
3. Use parâmetros reais do material quando existirem; diga no rodapé de onde vieram.
4. Simplifique o resto e declare a simplificação ("sem efeito de volta no gás", "2D", "escala fora de proporção").

## Modelos que cobrem a maioria dos temas

| Modelo | Serve para | Esqueleto |
|---|---|---|
| **Partículas** | fluidos, multidões, gases, difusão, enxames | posição, velocidade, forças, integração explícita com passo pequeno |
| **Campo em grade** | calor, concentração, imagens, autômatos | matriz atualizada por vizinhança, pintada com mapa de cor |
| **Grafo** | redes, rotas, dependências, algoritmos de busca | nós e arestas com estados (visitado, na fila) por passo |
| **Onda ou sinal** | som, PDS, vibração, séries temporais | função do tempo desenhada como curva, com parâmetro em controle deslizante |
| **Passo a passo** | algoritmos, provas, pipelines | estado discreto por clique (`data-modos`), sem tempo contínuo |
| **Comparação lado a lado** | antes/depois, métodos A e B | o mesmo modelo com parâmetros diferentes, sincronizado |

O exemplo em `assets/exemplo/visuais.js` tem um campo em grade (difusão de calor) e um gráfico SVG; o motor tem utilidades para projeção 3D simples de pontos, mapas de cor e gerador aleatório com semente.

## Regras técnicas

- **Registre a animação em `VIS`** e coloque `<canvas data-v="nome">` no slide. O motor chama `VIS.nome(canvas)` uma vez e depois `q(dt, modo)` a cada quadro. O `modo` vem de `data-modos`, um valor por clique.
- **Semente fixa** (`mulb(semente)`), para o PDF e as miniaturas saírem sempre iguais.
- **Estado de impressão**: no PDF, o motor chama `q()` cerca de 90 vezes antes de imprimir (mude com `data-quadros-pdf="N"` no canvas), o equivalente a uns 3 s de animação. Ajuste para que esse estado seja o mais informativo; não acelere a simulação só no PDF, senão ele fica diferente da tela (por exemplo, um campo de calor saturado).
- **Orçamento**: menos de 8 ms por quadro no computador comum. Prefira `fillRect` a `arc` para milhares de pontos; cacheie o que não muda.
- **Legível de longe**: pontos de pelo menos 3 px, linhas de 2 px, rótulos de 20 px.
- **Movimento reduzido**: respeite `prefers-reduced-motion` mostrando o estado final.
- **Rótulo honesto** no rodapé: "animação didática", "simulação (dados ilustrativos)" ou "saída real de X".

## Quando houver dados reais

Quando o material tem resultados salvos (por exemplo, posições de partículas de uma simulação, previsões de um modelo), prefira-os à animação didática. Escreva um script curto que a pessoa possa rodar onde os dados estão (como uma célula do Colab) e que exporte um JSON pequeno: amostras, números quantizados em 8 ou 16 bits, codificados em base64. Coloque o arquivo em `dados/` no projeto; o `construir.py` o embute como `DADOS.nome`. Valide os dados recebidos contra os números do material antes de usar.
