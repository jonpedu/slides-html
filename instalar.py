#!/usr/bin/env python3
"""Instala a skill slides-html na pasta de skills de um ou mais agentes de IA.

Uso (a partir da pasta do repositório clonado):
  python instalar.py                       detecta os agentes instalados e instala em todos
  python instalar.py --alvo claude codex   instala só nos agentes citados
  python instalar.py --projeto             instala na pasta do projeto atual, não na do usuário
  python instalar.py --listar              mostra onde cada agente procura skills

Alvos: claude, codex, cursor, antigravity, gemini, copilot, agents (pasta compartilhada ~/.agents/skills).
Só usa a biblioteca padrão do Python. Não apaga nada fora da pasta slides-html de destino.
"""
import argparse, os, shutil, sys
from pathlib import Path

NOME = "slides-html"
ORIGEM = Path(__file__).resolve().parent
HOME = Path(os.environ.get("SLIDES_HTML_HOME", Path.home()))   # SLIDES_HTML_HOME só para testes

# (pasta global, pasta de projeto, pasta que indica que o agente está instalado)
ALVOS = {
    "claude":      (HOME / ".claude/skills",          ".claude/skills",  HOME / ".claude"),
    "codex":       (HOME / ".agents/skills",          ".agents/skills",  HOME / ".codex"),
    "cursor":      (HOME / ".cursor/skills",          ".cursor/skills",  HOME / ".cursor"),
    "antigravity": (HOME / ".gemini/config/skills",   ".agents/skills",  HOME / ".gemini"),
    "gemini":      (HOME / ".gemini/skills",          ".gemini/skills",  HOME / ".gemini"),
    "copilot":     (HOME / ".copilot/skills",         ".github/skills",  HOME / ".copilot"),
    "agents":      (HOME / ".agents/skills",          ".agents/skills",  None),
}
IGNORAR = shutil.ignore_patterns(".git", ".github", "__pycache__", "*.pyc", "conferencia", "previas", "apresentacao.html", "*_reserva.pdf", "roteiro.html", "roteiro.pdf")

def instalar(destino_pai: Path) -> Path:
    destino = destino_pai / NOME
    if destino.resolve() == ORIGEM:
        return destino                              # já está no lugar
    if destino.exists():
        if not (destino / "SKILL.md").exists():
            sys.exit(f"{destino} existe e não parece ser esta skill; não vou sobrescrever.")
        shutil.rmtree(destino)                      # atualização: troca a versão antiga
    destino_pai.mkdir(parents=True, exist_ok=True)
    shutil.copytree(ORIGEM, destino, ignore=IGNORAR)
    return destino

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--alvo", nargs="*", choices=list(ALVOS), help="agentes onde instalar")
    ap.add_argument("--projeto", action="store_true", help="instalar na pasta do projeto atual")
    ap.add_argument("--listar", action="store_true")
    a = ap.parse_args()
    if not (ORIGEM / "SKILL.md").exists():
        sys.exit("Rode este script de dentro da pasta da skill (onde está o SKILL.md).")
    if a.listar:
        for k, (g, p, _) in ALVOS.items():
            print(f"{k:12} usuário: {g}    projeto: {p}")
        return
    alvos = a.alvo or [k for k, (_, _, sinal) in ALVOS.items() if sinal and sinal.exists()]
    if not alvos:
        alvos = ["agents"]
        print("Nenhum agente detectado; instalando na pasta compartilhada ~/.agents/skills.")
    feitos = {}
    for k in alvos:
        g, p, _ = ALVOS[k]
        pasta = (Path.cwd() / p) if a.projeto else g
        if pasta not in feitos:
            feitos[pasta] = instalar(pasta)
        print(f"{k:12} -> {feitos[pasta]}")
    print("\nPronto. Se o agente já estava aberto, recarregue ou abra uma nova conversa para ele enxergar a skill.")
    print("Para começar, peça: \"Monta uma apresentação sobre <tema>\".")

if __name__ == "__main__":
    main()
