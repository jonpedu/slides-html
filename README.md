# slides-html

> **Agente de IA lendo isto porque pediram para instalar a skill:** siga [INSTALAR.md](INSTALAR.md).

## Instalar em uma frase

Abra sua IA de programação (Claude Code, Codex, Cursor, Antigravity, Gemini CLI ou GitHub Copilot) e diga:

```
Instale esta skill: https://github.com/jonpedu/slides-html
```

Ela baixa, instala no lugar certo e já começa a fazer as perguntas para montar a sua apresentação.

## O que é

Skill para a sua IA criar **apresentações em HTML** e o **roteiro de fala** da equipe, pensada para seminários de faculdade e apresentações de trabalho.

Você conta o que tem — um artigo, um notebook, um CSV, uma planilha, uma pesquisa, um resumo ou só o tema e os subtópicos — e a IA conversa com você para entender o assunto, o tempo, o público e quanto texto você quer na tela. Depois ele pesquisa o tema, propõe até três estilos ligados ao assunto e monta a apresentação.

## O que sai

- **Apresentação** num único `.html` que funciona offline, em qualquer computador com navegador.
  - 16:9 travado: o palco de 1600×900 escala para qualquer tela sem deformar.
  - Conteúdo revelado por clique, inclusive trocando texto no mesmo lugar.
  - Animações didáticas do fenômeno estudado (partículas, calor, grafos, ondas, algoritmos).
  - Janela do apresentador (tecla P) com as falas e um cronômetro.
  - Área de segurança de 5 % para projetores que cortam a borda, e teclas para ajustar a margem.
- **Roteiro de fala** (`roteiro.html` e `.pdf`): o que dizer em cada clique, tempo por bloco, números para decorar, perguntas prováveis com resposta e glossário.
- **PDF de reserva**, com uma página por passo, para o dia em que o computador da sala falhar.

## Três jeitos de usar o slide

Logo no começo, a skill pergunta quanto texto você quer na tela:

- **Enxuto**: imagens e poucas palavras; você explica tudo falando.
- **Equilibrado**: frases curtas que guiam a fala.
- **Apoio total**: frases completas, para ler e explicar mesmo sem ter estudado muito o assunto.

## Honestidade com os dados

Todo número na tela tem origem registrada: o seu material, um link pesquisado ou uma simulação. Dado simulado só entra se você autorizar, e aparece marcado como "simulação" no rodapé. Se o seu material tiver contradições (o texto diz uma coisa, a figura mostra outra), a skill avisa.

## Instalação manual

Clone o repositório e rode o instalador, que detecta as ferramentas instaladas no computador:

```
git clone https://github.com/jonpedu/slides-html
cd slides-html
python instalar.py                 # ou: python instalar.py --alvo cursor codex
```

`python instalar.py --listar` mostra a pasta que cada ferramenta usa. No Claude.ai (site ou app, com Skills ativadas), compacte a pasta em `.zip` e envie em *Configurações → Capacidades → Skills*.

Depois é só pedir: "monta um seminário sobre X para 15 minutos", "transforma esse artigo em slides", "faz uma apresentação do meu TCC com base nesse notebook".

| Ferramenta | Pasta do usuário |
|---|---|
| Claude Code | `~/.claude/skills/slides-html` |
| Codex | `~/.agents/skills/slides-html` |
| Cursor | `~/.cursor/skills/slides-html` |
| Antigravity | `~/.gemini/config/skills/slides-html` |
| Gemini CLI | `~/.gemini/skills/slides-html` |
| GitHub Copilot | `~/.copilot/skills/slides-html` |

## Requisitos

- Python 3.10 ou mais novo (só a biblioteca padrão).
- Chrome, Edge, Chromium ou Brave, para conferir a apresentação e gerar os PDFs. Se o navegador estiver num lugar incomum, defina a variável de ambiente `NAVEGADOR` com o caminho dele.
- Opcional: Pillow (`pip install pillow`), para as folhas de miniaturas e para `figuras.py`.

## Usar os scripts sem a IA

```
python scripts/construir.py  meu-projeto     # gera o HTML
python scripts/verificar.py  meu-projeto     # auditoria, PDF de reserva e miniaturas
python scripts/roteiro.py    meu-projeto     # roteiro.html e roteiro.pdf
```

Para começar, copie `assets/exemplo` (uma apresentação sobre difusão de calor) e troque o conteúdo. Os componentes disponíveis estão em `references/componentes.md`.

## Estrutura

```
SKILL.md                 fluxo que a IA segue
INSTALAR.md, AGENTS.md   instruções para a IA instalar a skill
instalar.py              copia a skill para a pasta de cada ferramenta
references/              conversa, conteúdo, estilo, animações, componentes, roteiro, verificação
assets/motor/            motor da apresentação (CSS e JavaScript)
assets/exemplo/          projeto de exemplo completo
scripts/                 construir, verificar, roteiro, figuras
```

## Licença

MIT. Veja [LICENSE](LICENSE).
