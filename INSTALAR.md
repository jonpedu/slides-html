# Instruções para o agente de IA

Este arquivo é para você, agente (Claude Code, Codex, Cursor, Antigravity, Gemini CLI, Copilot ou outro), quando a pessoa pedir algo como **"instale esta skill: <link deste repositório>"**. Siga os passos em ordem e fale com a pessoa em português, de forma curta.

## 1. Baixar

Clone o repositório numa pasta temporária (troque o link pelo que a pessoa passou):

```
git clone --depth 1 <link-do-repositorio> slides-html-instalacao
```

Sem `git`, baixe o ZIP do repositório (no GitHub: `<link>/archive/refs/heads/main.zip`) e extraia. Antes de seguir, confira que existe `SKILL.md` na raiz da pasta baixada.

## 2. Instalar no lugar certo

Rode o instalador de dentro da pasta baixada, informando a ferramenta em que você está rodando:

```
python instalar.py --alvo <claude|codex|cursor|antigravity|gemini|copilot>
```

Sem `--alvo`, ele detecta os agentes que existem no computador e instala em todos. Use `--projeto` se a pessoa quiser a skill só no projeto atual. Em Windows, troque `python` por `py` se o primeiro não existir.

Onde cada ferramenta procura skills (caso precise copiar à mão a pasta inteira, com o `SKILL.md` na raiz):

| Ferramenta | Pasta do usuário | Pasta do projeto |
|---|---|---|
| Claude Code | `~/.claude/skills/slides-html` | `.claude/skills/slides-html` |
| Codex | `~/.agents/skills/slides-html` | `.agents/skills/slides-html` |
| Cursor | `~/.cursor/skills/slides-html` | `.cursor/skills/slides-html` |
| Antigravity | `~/.gemini/config/skills/slides-html` | `.agents/skills/slides-html` |
| Gemini CLI | `~/.gemini/skills/slides-html` | `.gemini/skills/slides-html` |
| GitHub Copilot | `~/.copilot/skills/slides-html` | `.github/skills/slides-html` |

Sem Python, copie a pasta à mão para o lugar da tabela, sem a pasta `.git`.

## 3. Conferir o que a skill usa

- **Python 3.10+**: necessário para construir e conferir as apresentações.
- **Chrome, Edge, Chromium ou Brave**: para gerar os PDFs e a conferência automática.
- **Pillow** (opcional): para miniaturas e recorte de figuras.

Se faltar algo, diga à pessoa o que falta e para que serve. Não instale programas sem ela concordar.

## 4. Começar já

Algumas ferramentas só carregam skills novas numa conversa nova. Para não fazer a pessoa esperar:

1. Diga em uma frase que a skill foi instalada e onde.
2. **Leia agora o `SKILL.md` instalado e siga-o nesta mesma conversa**, começando pela Etapa 1: apresente-se em uma frase ("Vou te ajudar a montar a apresentação; primeiro, algumas perguntas") e faça as primeiras perguntas da conversa inicial (`references/entrevista.md`).
3. Avise que, nas próximas conversas, basta pedir "monta uma apresentação sobre…", e a skill será usada sozinha.

Apague a pasta temporária do passo 1 quando terminar.
