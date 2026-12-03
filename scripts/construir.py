#!/usr/bin/env python3
"""Monta a apresentação num único HTML que funciona offline.

Uso: python construir.py <pasta-do-projeto>

A pasta do projeto contém:
  projeto.json   {"titulo": "...", "saida": "apresentacao.html", "idioma": "pt-BR", "trilho": true}
  slides.html    as <section class="s" data-id="..."> da apresentação
  tema.css       tokens de cor e fonte (e estilos próprios do projeto)
  visuais.js     animações (VIS.nome) e gráficos (GRAF.nome) do projeto (opcional)
  img/           imagens: viram IMG["nome-sem-extensao"]; no HTML use @img/arquivo.png@, data-src ou data-img
  dados/         .json viram DADOS["nome"]; .csv e .txt viram texto em DADOS["nome"]
  fontes/        .woff2/.woff/.ttf embutidos; o nome do arquivo vira a família da fonte
  roteiro.json   falas por slide (gera as notas do apresentador; veja roteiro.py)
Só usa a biblioteca padrão do Python.
"""
import base64, json, mimetypes, re, sys
from pathlib import Path

MOTOR = Path(__file__).resolve().parent.parent / "assets" / "motor"
TIPOS = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp", ".svg": "image/svg+xml", ".gif": "image/gif"}

def uri(p: Path) -> str:
    tipo = TIPOS.get(p.suffix.lower()) or mimetypes.guess_type(p.name)[0] or "application/octet-stream"
    return f"data:{tipo};base64," + base64.b64encode(p.read_bytes()).decode()

def ler(p: Path, padrao=""):
    return p.read_text(encoding="utf-8") if p.exists() else padrao

def js(obj) -> str:  # JSON seguro dentro de <script>
    return json.dumps(obj, ensure_ascii=False).replace("</", "<\\/")

def notas_do_roteiro(rot: dict) -> dict:
    """roteiro.json -> {id: {ideia, fala: ["[k] texto", ...]}}; o número entre colchetes só aparece quando o clique muda."""
    out = {}
    for sl in rot.get("slides", []):
        fala, ant = [], 0
        for clique, texto in sl.get("falas", []):
            fala.append(f"[{clique}] {texto}" if clique and clique != ant else texto)
            ant = clique
        if sl.get("mostrar"):
            fala.append(f"<i>Na tela: {sl['mostrar']}</i>")
        out[sl["id"]] = {"ideia": sl.get("ideia", ""), "fala": fala}
    return out

def construir(pasta: Path, saida: Path | None = None) -> Path:
    cfg = json.loads(ler(pasta / "projeto.json", "{}"))
    slides = ler(pasta / "slides.html")
    if not slides.strip():
        sys.exit(f"Faltou {pasta / 'slides.html'}")
    imgs = {p.stem: uri(p) for p in sorted((pasta / "img").glob("*")) if p.suffix.lower() in TIPOS} if (pasta / "img").exists() else {}
    def troca(m):
        p = pasta / m.group(1)
        if not p.exists():
            sys.exit(f"Imagem não encontrada: {p}")
        return uri(p)
    slides = re.sub(r"@(img/[^@\s\"']+)@", troca, slides)
    dados = {}
    if (pasta / "dados").exists():
        for p in sorted((pasta / "dados").glob("*")):
            if p.suffix == ".json":
                dados[p.stem] = json.loads(p.read_text(encoding="utf-8"))
            elif p.suffix in (".csv", ".txt", ".tsv"):
                dados[p.stem] = p.read_text(encoding="utf-8")
    fontes = ""
    if (pasta / "fontes").exists():
        for p in sorted((pasta / "fontes").glob("*")):
            fmt = {".woff2": "woff2", ".woff": "woff", ".ttf": "truetype", ".otf": "opentype"}.get(p.suffix.lower())
            if fmt:
                fam, peso = (p.stem.split("-") + ["400"])[:2]
                peso = {"Regular": "400", "Medium": "500", "SemiBold": "600", "Bold": "700"}.get(peso, peso if peso.isdigit() else "400")
                fontes += f"@font-face{{font-family:'{fam}';font-weight:{peso};font-display:block;src:url(data:font/{fmt};base64,{base64.b64encode(p.read_bytes()).decode()}) format('{fmt}')}}\n"
    rot = json.loads(ler(pasta / "roteiro.json", "{}"))
    notas = notas_do_roteiro(rot)
    titulo = cfg.get("titulo") or rot.get("titulo") or "Apresentação"
    corpo_cls = "" if cfg.get("trilho", True) else "sem-trilho"
    ajuda = ("<div id='ajuda'><h3>Atalhos</h3><p><b>→ espaço clique</b>: avança<br><b>←</b> (ou clique na borda esquerda): volta<br>"
             "<b>M</b>: índice · <b>F</b>: tela cheia<br><b>P</b>: janela do apresentador · <b>N</b>: falas na tela<br>"
             "<b>B</b>: tela preta · <b>+ e −</b>: margem do projetor<br><b>Home / End</b>: primeiro / último</p></div>")
    html = f"""<!doctype html><html lang="{cfg.get('idioma', 'pt-BR')}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{titulo}</title>
<style>{fontes}{ler(MOTOR / 'motor.css')}
{ler(pasta / 'tema.css')}</style></head><body class="{corpo_cls}">
<div id="stage"><div id="trilho"><canvas data-v="trilho"></canvas><div id="progresso"></div><div id="pts"></div><div id="num"></div></div><div id="sec"></div>
{slides}</div>
<div id="nav"><button data-a="ant" aria-label="Anterior">‹</button><button data-a="prox" aria-label="Próximo">›</button><button data-a="ind">Índice (M)</button><button data-a="tela">Tela cheia (F)</button><button data-a="apr">Falas (P)</button></div>
<div id="indice"></div><div id="notas"></div><div id="preto"></div>{ajuda}
<script>const PROJETO={js(cfg)};const IMG={js(imgs)};const DADOS={js(dados)};const NOTAS={js(notas)};</script>
<script>{ler(MOTOR / 'util.js')}</script>
<script>{ler(pasta / 'visuais.js')}</script>
<script>{ler(MOTOR / 'motor.js')}</script></body></html>"""
    destino = saida or (pasta / cfg.get("saida", "apresentacao.html"))
    destino.write_text(html, encoding="utf-8")
    print(f"{destino}  ({len(html) // 1024} KB, {len(re.findall(r'<section', slides))} slides)")
    return destino

if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    construir(Path(sys.argv[1]).resolve())
