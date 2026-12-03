#!/usr/bin/env python3
"""Confere a apresentação num navegador sem janela.

Uso: python verificar.py <pasta-do-projeto> [--sem-pdf] [--sem-miniaturas]

1. Constrói o HTML (construir.py).
2. Auditoria: percorre todos os slides e cliques e acusa elementos fora da área segura,
   equações ou código largos demais, imagens vazias, erros de JavaScript e falas do roteiro
   que não batem com os cliques.
3. Gera o PDF de reserva (uma página por passo nos slides que trocam conteúdo).
4. Gera miniaturas de todos os slides em conferencia/folha-N.png (precisa do Pillow;
   sem ele, salva as capturas soltas).
Sai com código 1 se houver problema na auditoria.
"""
import json, re, sys, concurrent.futures as cf
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import navegador
from construir import construir

def auditar(html: Path) -> dict:
    r = navegador.rodar(["--virtual-time-budget=15000", "--window-size=1600,900", "--dump-dom", navegador.url(html, "auditoria")], 180)
    m = re.search(r'<pre id="auditoria">(.*?)</pre>', r.stdout, re.S)
    if not m:
        sys.exit("A auditoria não terminou. Abra a apresentação no navegador e veja o console (F12).\n" + r.stderr[-1500:])
    t = m.group(1).replace("&quot;", '"').replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&")
    return json.loads(t)

def pdf(html: Path, destino: Path):
    navegador.rodar(["--virtual-time-budget=10000", "--no-pdf-header-footer", f"--print-to-pdf={destino}", navegador.url(html, "print")], 240)
    print(f"PDF de reserva: {destino}" if destino.exists() else "Não consegui gerar o PDF.")

def ids(html: Path) -> list[str]:
    return re.findall(r'<section[^>]*data-id="([\w-]+)"', html.read_text(encoding="utf-8"))

def miniaturas(html: Path, pasta: Path):
    pasta.mkdir(exist_ok=True)
    lista = ids(html)
    def foto(i):
        alvo = pasta / f"{i}.png"
        navegador.rodar(["--virtual-time-budget=3000", "--window-size=1600,900", f"--screenshot={alvo}", navegador.url(html, "foto", f"{i}.99")], 120)
        return alvo
    with cf.ThreadPoolExecutor(4) as ex:
        fotos = list(ex.map(foto, lista))
    try:
        from PIL import Image
    except ImportError:
        print(f"Capturas em {pasta} (instale o Pillow para ter as folhas de miniaturas).")
        return
    for k in range(0, len(fotos), 6):
        folha = Image.new("RGB", (1920, 1620), "#888")
        for j, f in enumerate(fotos[k:k + 6]):
            if f.exists():
                folha.paste(Image.open(f).convert("RGB").resize((954, 537)), ((j % 2) * 960, (j // 2) * 540))
        folha.save(pasta / f"folha-{k // 6 + 1}.png")
    for f in fotos:
        f.unlink(missing_ok=True)
    print(f"Miniaturas: {pasta}{chr(92) if sys.platform == 'win32' else '/'}folha-*.png")

def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    pasta = Path(sys.argv[1]).resolve()
    html = construir(pasta)
    res = auditar(html)
    print(f"{res['slides']} slides, {res['cliques']} cliques.")
    if res["problemas"]:
        print(f"{len(res['problemas'])} problema(s):")
        for p in res["problemas"]:
            print("  -", p)
    else:
        print("Auditoria sem problemas.")
    if "--sem-pdf" not in sys.argv:
        pdf(html, html.with_name(html.stem + "_reserva.pdf"))
    if "--sem-miniaturas" not in sys.argv:
        miniaturas(html, pasta / "conferencia")
    sys.exit(1 if res["problemas"] else 0)

if __name__ == "__main__":
    main()
