"""Acha um navegador baseado em Chromium (Chrome, Edge, Chromium, Brave) e o executa sem janela."""
import os, shutil, subprocess, sys, tempfile, urllib.parse
from pathlib import Path

CANDIDATOS = {
    "win32": [r"%ProgramFiles%\Google\Chrome\Application\chrome.exe", r"%ProgramFiles(x86)%\Google\Chrome\Application\chrome.exe",
              r"%LocalAppData%\Google\Chrome\Application\chrome.exe", r"%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe",
              r"%ProgramFiles%\Microsoft\Edge\Application\msedge.exe", r"%ProgramFiles%\BraveSoftware\Brave-Browser\Application\brave.exe"],
    "darwin": ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
               "/Applications/Chromium.app/Contents/MacOS/Chromium", "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser"],
}
NOMES = ["google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "microsoft-edge", "msedge", "chrome", "brave-browser"]

def achar() -> str:
    if os.environ.get("NAVEGADOR"):
        return os.environ["NAVEGADOR"]
    for c in CANDIDATOS.get(sys.platform, []):
        p = os.path.expandvars(c)
        if Path(p).exists():
            return p
    for n in NOMES:
        if shutil.which(n):
            return shutil.which(n)
    sys.exit("Não achei Chrome, Edge ou Chromium. Instale um deles ou defina a variável NAVEGADOR com o caminho do executável.")

def url(arquivo: Path, consulta: str = "", ancora: str = "") -> str:
    base = arquivo.resolve().as_uri()
    return base + (f"?{consulta}" if consulta else "") + (f"#{ancora}" if ancora else "")

def rodar(args: list[str], tempo: int = 120) -> subprocess.CompletedProcess:
    with tempfile.TemporaryDirectory() as perfil:
        cmd = [achar(), "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run", "--no-default-browser-check", f"--user-data-dir={perfil}", *args]
        return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=tempo)
