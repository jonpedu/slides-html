#!/usr/bin/env python3
"""Gera o roteiro de fala (roteiro.html e roteiro.pdf) a partir de roteiro.json e slides.html.

Uso: python roteiro.py <pasta-do-projeto>

O formato do roteiro.json está em references/roteiro.md. O tempo de cada slide é estimado a
130 palavras por minuto (mude com "ritmo"), mais 1 s por clique e 2 s por slide.
"""
import html as H, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import navegador

CSS = """@page{size:A4;margin:16mm 16mm 18mm}body{font:11.5pt/1.5 "Segoe UI",Roboto,Arial,sans-serif;color:#1c1638;max-width:820px;margin:auto;padding:24px}
h1,h2,h3{line-height:1.2}h1{font-size:25pt;margin:0 0 6px}h2{font-size:16pt;margin:28px 0 8px;border-bottom:3px solid var(--d);padding-bottom:4px;break-after:avoid}
article{break-inside:avoid;margin:0 0 15px}h3{font-size:12.5pt;margin:0 0 2px}h3 span{background:#1c1638;color:#fff;border-radius:5px;padding:1px 8px;margin-right:9px}
h3 em{float:right;font:10pt sans-serif;color:#6b6785;font-style:normal}p{margin:3px 0}.i{font-weight:600;color:#12756c}.k{color:var(--d)}
.d{background:#f4f3f8;border-radius:6px;padding:5px 10px;margin-top:6px;font-size:10.5pt}table{border-collapse:collapse;width:100%}
td,th{border-bottom:1px solid #d9d7e3;padding:5px 8px;text-align:left;font-size:10.5pt}.q{margin:16px 0 8px;color:var(--d);break-after:avoid}@media print{body{padding:0}}"""

def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    pasta = Path(sys.argv[1]).resolve()
    rot = json.loads((pasta / "roteiro.json").read_text(encoding="utf-8"))
    slides = (pasta / "slides.html").read_text(encoding="utf-8")
    secoes = {re.search(r'data-id="([\w-]+)"', x)[1]: x for x in re.split(r"(?=<section )", slides)[1:]}
    tit = {i: re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", (re.search(r"<h[12][^>]*>(.*?)</h[12]>", x, re.S) or [None, i])[1])).strip() for i, x in secoes.items()}
    bloco = {i: (re.search(r'data-sec="([^"]*)"', x) or [None, ""])[1] for i, x in secoes.items()}
    ritmo = rot.get("ritmo", 130)
    cor = rot.get("cor", "#b5367a")
    partes, total, por_bloco, ult = [], 0, {}, None
    ordem = [s["id"] for s in rot.get("slides", [])]
    faltam = [i for i in secoes if i not in ordem and not re.match(r"A\d", i)]
    if faltam:
        print("Aviso: slides sem fala no roteiro:", ", ".join(faltam))
    for k, s in enumerate(rot.get("slides", []), 1):
        i = s["id"]
        if i not in secoes:
            sys.exit(f"roteiro.json cita o slide '{i}', que não existe em slides.html")
        falas = s.get("falas", [])
        palavras = sum(len(t.split()) for _, t in falas)
        cliques = max([c for c, _ in falas] + [0])
        seg = round(palavras / ritmo * 60 + cliques + 2)
        total += seg
        b = bloco[i] or (ult if ult else "Abertura")
        por_bloco[b] = por_bloco.get(b, 0) + seg
        if b != ult:
            partes.append(f"<h2>{H.escape(b)}</h2>")
            ult = b
        txt, ant = "", 0
        for c, t in falas:
            marca = f"<b class=k>[{c}]</b> " if c and c != ant else ""
            txt += f"<p>{marca}{t}</p>"
            ant = c
        extra = "".join(f"<p class=d><b>{r}:</b> {s[c]}</p>" for c, r in (("mostrar", "Na tela"), ("decorar", "Decorar")) if s.get(c))
        partes.append(f"<article><h3><span>{k}</span>{H.escape(tit[i])}<em>{seg} s · até {total // 60}:{total % 60:02d}</em></h3>"
                      f"<p class=i>{s.get('ideia', '')}</p>{txt}{extra}</article>")
    mm = lambda t: f"{t // 60}:{t % 60:02d}"
    blocos = "".join(f"<tr><td>{H.escape(b)}<td>{mm(t)}</tr>" for b, t in por_bloco.items())
    limite = f" (pedido: {rot['tempo_pedido']})" if rot.get("tempo_pedido") else ""
    autores = ", ".join(rot.get("autores", []))
    secoes_extra = ""
    if rot.get("numeros"):
        secoes_extra += "<h2>Números para decorar</h2><table>" + "".join(f"<tr><td><b>{a}</b><td>{b}</tr>" for a, b in rot["numeros"]) + "</table>"
    corpo = "".join(partes)
    perg = "".join(f"<h3 class=q>{H.escape(g['grupo'])}</h3>" + "".join(f"<article><p><b>{q}</b></p><p>{r}</p></article>" for q, r in g["itens"]) for g in rot.get("perguntas", []))
    cuid = "".join(f"<article><p><b>{a}.</b> {b}</p></article>" for a, b in rot.get("cuidados", []))
    glos = "".join(f"<tr><td><b>{a}</b><td>{b}</tr>" for a, b in rot.get("glossario", []))
    apoio = "".join(f"<tr><td><b>{i}</b><td>{H.escape(tit[i])}</tr>" for i in secoes if re.match(r"A\d", i))
    pag = f"""<!doctype html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Roteiro: {H.escape(rot.get('titulo', ''))}</title><style>:root{{--d:{cor}}}{CSS}</style>
<h1>Roteiro: {H.escape(rot.get('titulo', ''))}</h1>{f'<p>{H.escape(autores)}</p>' if autores else ''}{f"<p>{rot['apresentacao']}</p>" if rot.get('apresentacao') else ''}
<h2>Como usar</h2><p><b class=k>[número]</b> é o clique: a fala vem depois dele. Sem número, o conteúdo já está na tela. A frase verde é a ideia do slide; quem esquecer o resto diz ao menos ela.</p>
<p><b>Atalhos:</b> → avança · ← volta · F tela cheia · M índice · P falas em outra janela · B tela preta · − e + margem do projetor.</p>
<table><tr><th>Parte<th>Tempo estimado</tr>{blocos}<tr><td><b>Total</b><td><b>{mm(total)}</b>{limite}</tr></table><p>Estimativa a {ritmo} palavras por minuto, mais 1 s por clique e 2 s por slide. Cronometre um ensaio.</p>
{f"<h2>Em um minuto</h2><p>{rot['resumo']}</p>" if rot.get('resumo') else ''}{f"<h2>Se o tempo apertar</h2><p>{rot['cortes']}</p>" if rot.get('cortes') else ''}{secoes_extra}
{corpo}{f'<h1 style="break-before:page">Perguntas prováveis</h1>{perg}' if perg else ''}{f'<h2>Cuidados na fala</h2>{cuid}' if cuid else ''}
{f'<h2>Slides de apoio</h2><p>Só se perguntarem (tecla M abre o índice).</p><table>{apoio}</table>' if apoio else ''}{f'<h2>Glossário</h2><table>{glos}</table>' if glos else ''}</html>"""
    out = pasta / "roteiro.html"
    out.write_text(pag, encoding="utf-8")
    navegador.rodar(["--no-pdf-header-footer", f"--print-to-pdf={pasta / 'roteiro.pdf'}", navegador.url(out)], 120)
    print(f"Roteiro: {out} e roteiro.pdf  |  tempo estimado {mm(total)}  |  " + ", ".join(f"{b}: {mm(t)}" for b, t in por_bloco.items()))

if __name__ == "__main__":
    main()
