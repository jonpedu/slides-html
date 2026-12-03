---
name: slides-html
description: Cria apresentações de slides em HTML (arquivo único, 16:9 travado, revelação por clique, animações didáticas, janela do apresentador, PDF de reserva) e o roteiro de fala da equipe. Conversa com a pessoa para entender o material que ela tem — artigo, notebook, CSV, planilha, pesquisa, resumo ou só o tema e os subtópicos — pesquisa o assunto, propõe até três estilos ligados ao tema e só usa dado simulado se a pessoa autorizar, sempre marcado na tela. Use sempre que alguém pedir slides, apresentação, seminário, aula, defesa, palestra, "deck", "lâminas", roteiro de apresentação ou quiser transformar um trabalho, artigo, relatório ou pesquisa em apresentação, mesmo sem dizer "HTML". Não use quando a pessoa pedir explicitamente um arquivo .pptx ou Google Slides.
---

# Slides em HTML com roteiro

Esta skill produz três coisas que andam juntas:

1. **A apresentação**: um único `.html` que funciona offline, com palco de 1600×900 escalado para qualquer tela (o 16:9 nunca deforma), passos por clique, animações e janela do apresentador.
2. **O roteiro de fala** (`roteiro.html` e `.pdf`): o que dizer em cada clique, tempo por bloco, perguntas prováveis e números para decorar. Ele sai da mesma fonte que as notas do apresentador, por isso slide e fala não se desencontram.
3. **O PDF de reserva**: uma página por passo, com texto selecionável, para quando o computador da sala falhar.

O motor está em `assets/motor/`, um exemplo completo em `assets/exemplo/` e os scripts em `scripts/`. Todos esses caminhos são relativos à pasta onde está este `SKILL.md`; rode os scripts com o caminho completo dela. Leia as referências na hora em que cada etapa pedir; não precisa ler tudo de uma vez.

**Em qualquer ferramenta** (Claude Code, Codex, Cursor, Antigravity, Gemini CLI, Copilot ou outra), adapte-se ao que existir:
- Sem busca na web: avise a pessoa e trabalhe com o material dela e com o que você já sabe, marcando no registro de afirmações o que precisa ser conferido.
- Sem ferramenta de perguntas com opções: pergunte em texto, numerando as opções.
- Sem Python ou sem navegador: monte os arquivos mesmo assim e diga à pessoa como gerar e conferir depois (`references/verificacao.md`).
- A apresentação é criada na pasta de trabalho da pessoa (pergunte onde, se não for óbvio), nunca dentro da pasta da skill.

## Por que este fluxo

Slide bonito com conteúdo errado é pior que slide feio. Por isso a ordem é: entender a pessoa e o material, garantir a origem de cada afirmação, só então decidir aparência e animação. A apresentação é de quem vai falar: cada decisão que muda o conteúdo (usar dado simulado, cortar uma parte, escolher o estilo) é perguntada, não presumida.

## Etapa 1: conversa inicial

Descubra em que situação a pessoa está e o que ela precisa. Faça poucas perguntas por vez (no máximo quatro), em linguagem simples, e use o que ela já disse para não perguntar de novo. Leia `references/entrevista.md` para o roteiro de perguntas de cada situação:

- **A. Material rico**: artigo, notebook, código, CSV, planilha, relatório, figuras.
- **B. Material leve**: um resumo, anotações, links ou uma pesquisa já feita.
- **C. Só o tema**: título e talvez subtópicos.

Em todas, descubra: público, tempo disponível, contexto (aula, seminário, trabalho, reunião), quem apresenta (uma pessoa, equipe, sorteio), exigências de quem avalia, idioma e onde será projetado.

**Quanto texto na tela**: pergunte de forma direta se a pessoa domina o assunto ou vai se apoiar no slide, e ofereça três modos — **enxuto** (imagens, ela explica falando), **equilibrado** (frases curtas que guiam) e **apoio total** (frases completas para ler e explicar mesmo sem ter estudado muito). Sem julgamento: muitos estudantes apresentam assuntos que não tiveram tempo de dominar, e um slide que sustenta a fala vale mais que um slide bonito que a pessoa não consegue acompanhar. O modo define a densidade de cada slide e o tamanho do roteiro (`references/conteudo.md`).

**Dado simulado**: quando faltar dado verdadeiro para um gráfico ou animação, pergunte se a pessoa aceita um exemplo ilustrativo. Se aceitar, ele aparece na tela com a marca "simulação" ou "ilustrativo" no rodapé. Se não aceitar, use outro recurso visual (esquema, diagrama, citação). Nunca apresente número inventado como se fosse medido.

## Etapa 2: entender o conteúdo e o tema

1. **Leia todo o material** que a pessoa der. Em notebook, leia também as saídas; em planilha e CSV, calcule os números você mesmo.
2. **Pesquise o tema** quando houver ferramenta de busca, mesmo com material rico: você precisa entender o fenômeno, o algoritmo ou o processo para conseguir explicá-lo e animá-lo. Guarde os links.
3. **Monte o registro de afirmações** (`afirmacoes.md` na pasta do projeto): cada número ou fato que irá para a tela, com a origem — `[material: arquivo, página ou célula]`, `[web: link]` ou `[simulação]`. Detalhes em `references/conteudo.md`.
4. **Confira a fonte.** Se o material se contradiz (texto diz uma coisa, figura ou dado mostra outra), avise a pessoa em vez de escolher em silêncio. Em trabalho acadêmico isso costuma valer mais que qualquer animação.

## Etapa 3: plano da apresentação

Proponha a estrutura antes de construir: blocos, título-afirmação de cada slide (uma frase que diz a conclusão, não o assunto), o que aparece em cada um e o tempo estimado. Regras e modelos de estrutura (seminário acadêmico, aula, relatório de trabalho, defesa) estão em `references/conteudo.md`.

- Uma ideia por slide, com a quantidade de texto do modo escolhido. O que não couber vira outro slide ou vai para os slides de apoio (para perguntas).
- Tempo: cerca de 130 palavras faladas por minuto, mais 1 s por clique e 2 s por slide. Mire no meio da faixa pedida.
- Marque quais visuais serão **reais** (figuras e dados do material), **didáticos** (animação que explica o mecanismo) ou **simulados** (só se autorizado).

Mostre o plano e ajuste com a pessoa. Em apresentações curtas, um resumo do plano basta.

## Etapa 4: até três estilos

Leia `references/estilo.md`. Derive os estilos do próprio assunto — os objetos, instrumentos, materiais, mapas de cor e vocabulário visual da área — e não de um modelo genérico. Construa **prévias reais** (capa e um slide de conteúdo com o conteúdo verdadeiro) em `previas/estilo-1.html`, `-2` e `-3` com `scripts/construir.py`, e deixe a pessoa escolher ou misturar. Se ela já tiver identidade visual (da faculdade ou da empresa), uma das três segue essa identidade.

## Etapa 5: construir

1. Copie `assets/exemplo/` para a pasta do projeto e substitua o conteúdo. A estrutura e o catálogo de componentes (passos, troca de conteúdo no mesmo lugar, código com linha destacada, tabela com foco, tocador de quadros, gráficos SVG, canvas animado) estão em `references/componentes.md`.
2. **Animações didáticas**: para cada conceito central, pergunte-se qual movimento faria alguém entender em cinco segundos. Leia `references/visual-didatico.md` para escolher o modelo (partículas, campo em grade, grafo, onda, algoritmo passo a passo) e para as regras: parâmetros reais quando existirem, rótulo "didática" quando for simplificação, semente fixa para o PDF sair igual.
3. **Figuras do material**: aproveite as originais. `scripts/figuras.py` apara bordas e recorta painéis; quando a figura é um mapa de cor sobre uma grade, ele reamostra os pixels para recuperar a grade, o que deixa a imagem nítida em qualquer tamanho.
4. Construa com `python scripts/construir.py <pasta-do-projeto>`.

## Etapa 6: conferir antes de mostrar

Rode `python scripts/verificar.py <pasta-do-projeto>`. Ele abre a apresentação num navegador sem janela (Chrome, Edge ou Chromium), percorre todos os slides e passos e acusa: texto fora da área segura (5 % de cada lado, para projetores que cortam a borda), equação ou código transbordando, erros de JavaScript, e falas do roteiro que não batem com o número de cliques. Ele também gera o PDF de reserva e folhas com miniaturas de todos os slides. **Olhe as miniaturas**: a auditoria não percebe uma imagem cortada nem um gráfico feio. Detalhes em `references/verificacao.md`.

## Etapa 7: roteiro da equipe

Escreva `roteiro.json` (formato em `references/roteiro.md`) e gere com `python scripts/roteiro.py <pasta-do-projeto>`. O roteiro deve ser um documento para ler e decorar: fala em linguagem oral, ideia central de cada slide, o que apontar na tela, números para decorar, perguntas prováveis com resposta e glossário. Não inclua histórico de versões nem comentários sobre o processo. Se apresentadores forem sorteados, escreva de modo que qualquer um consiga assumir qualquer parte.

## Etapa 8: entregar e ajustar

Entregue a apresentação, o roteiro e o PDF de reserva, e diga com clareza o que é real, o que é didático e o que é simulado, além do que ainda não foi conferido (por exemplo, o projetor da sala). Em ajustes depois da entrega, mantenha o roteiro em sincronia: mudou um clique no slide, mude a fala no `roteiro.json` e rode a verificação de novo.

## Atalhos da apresentação

→, espaço ou clique avançam; ← volta (clicar na borda esquerda também); **F** tela cheia; **M** índice; **P** janela do apresentador com falas e cronômetro; **N** falas na própria tela; **B** tela preta; **−** e **+** ajustam a margem se o projetor cortar a imagem.
