#!/usr/bin/env python3
"""Revisa que todo esté listo: programas, skills y API keys (probando cada una de verdad).

Uso:  python3 scripts/comprobar.py
Lo ejecuta /instalar. Puedes repetirlo cuando quieras.
"""
import json
import os
import shutil
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

from _env import RAIZ, cargar_env

OK, NO, OPC = "✅", "❌", "⚪"


def version(cmd):
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=60).stdout.strip().splitlines()[0]
    except Exception:
        return ""


def probar(url, cabeceras=None):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=cabeceras or {}), timeout=20) as r:
            return True, json.loads(r.read().decode() or "{}")
    except urllib.error.HTTPError as e:
        return False, f"HTTP {e.code}"
    except Exception as e:  # sin red, DNS…
        return False, str(e)[:80]


def main():
    cargar_env()
    filas = []

    # 1. Programas
    py = sys.version_info
    filas.append((OK if py >= (3, 10) else NO, "Python", f"{py.major}.{py.minor}", "Instala Python 3.10+ (python.org)"))
    ff = shutil.which("ffmpeg")
    filas.append((OK if ff else NO, "ffmpeg", version(["ffmpeg", "-version"])[:30] if ff else "no instalado",
                  "Mac: brew install ffmpeg · Windows: winget install ffmpeg"))
    nodo = version(["node", "-v"]) if shutil.which("node") else ""
    mayor = int(nodo.lstrip("v").split(".")[0]) if nodo else 0
    filas.append((OK if mayor >= 22 else NO, "Node.js", nodo or "no instalado", "Instala Node 22+ (nodejs.org)"))
    ytdlp = shutil.which("yt-dlp")
    filas.append((OK if ytdlp else OPC, "yt-dlp (opcional)", "instalado" if ytdlp else "no instalado",
                  "Para descargar referencias: brew install yt-dlp / pip install yt-dlp"))

    # 2. Skills
    sitios = [Path.home() / ".claude" / "skills", RAIZ / ".claude" / "skills", Path.home() / ".agents" / "skills"]
    def tiene(skill):
        return any((s / skill / "SKILL.md").exists() for s in sitios)
    filas.append((OK if tiene("hyperframes") else NO, "Skill HyperFrames", "instalada" if tiene("hyperframes") else "falta",
                  "npx hyperframes skills"))
    rem = tiene("remotion-best-practices") or tiene("remotion")
    filas.append((OK if rem else OPC, "Skill Remotion (opcional)", "instalada" if rem else "no instalada",
                  "npx skills add remotion-dev/skills -g -a claude-code -y"))

    # 3. API keys (se prueba cada una)
    g = os.environ.get("GEMINI_API_KEY")
    if g:
        ok, _ = probar(f"https://generativelanguage.googleapis.com/v1beta/models?key={g}&pageSize=1")
        filas.append((OK if ok else NO, "GEMINI_API_KEY (obligatoria)", "funciona" if ok else "no válida",
                      "Créala en aistudio.google.com/apikey"))
    else:
        filas.append((NO, "GEMINI_API_KEY (obligatoria)", "falta", "Créala gratis en aistudio.google.com/apikey"))

    k = os.environ.get("KIE_API_KEY")
    if k:
        ok, r = probar("https://api.kie.ai/api/v1/chat/credit", {"Authorization": f"Bearer {k}"})
        saldo = r.get("data") if ok and isinstance(r, dict) else None
        filas.append((OK if ok else NO, "KIE_API_KEY", f"funciona · {saldo} créditos" if ok else "no válida",
                      "kie.ai/api-key"))
    else:
        filas.append((OPC, "KIE_API_KEY", "sin configurar", "Para imágenes/vídeo/música con IA: kie.ai/api-key"))

    e = os.environ.get("ELEVENLABS_API_KEY")
    if e:
        ok, _ = probar("https://api.elevenlabs.io/v1/voices?page_size=1", {"xi-api-key": e})
        filas.append((OK if ok else NO, "ELEVENLABS_API_KEY", "funciona" if ok else "no válida", "elevenlabs.io → API Keys"))
    else:
        filas.append((OPC, "ELEVENLABS_API_KEY", "sin configurar", "Opcional: voces más naturales o tu voz clonada"))

    y = os.environ.get("YOUTUBE_API_KEY")
    if y:
        ok, _ = probar(f"https://www.googleapis.com/youtube/v3/videos?part=id&id=dQw4w9WgXcQ&key={y}")
        filas.append((OK if ok else NO, "YOUTUBE_API_KEY", "funciona" if ok else "no válida",
                      "console.cloud.google.com → YouTube Data API v3"))
    else:
        filas.append((OPC, "YOUTUBE_API_KEY", "sin configurar", "Opcional: datos de tu canal y de referencias"))

    # 4. Contexto del canal
    canal = RAIZ / "canal" / "canal.md"
    hecho = canal.exists() and "PENDIENTE" not in canal.read_text()
    filas.append((OK if hecho else NO, "Onboarding del canal", "hecho" if hecho else "pendiente", "Ejecuta /onboarding"))
    estilo = RAIZ / "canal" / "estilo.md"
    hecho = estilo.exists() and "PENDIENTE" not in estilo.read_text()
    filas.append((OK if hecho else NO, "Guía de estilo", "hecha" if hecho else "pendiente", "Ejecuta /estilo"))

    ancho = max(len(f[1]) for f in filas)
    for icono, nombre, estado, arreglo in filas:
        linea = f"{icono} {nombre.ljust(ancho)}  {estado}"
        if icono != OK:
            linea += f"   → {arreglo}"
        print(linea)
    faltan = [f for f in filas if f[0] == NO]
    print(f"\n{'Todo listo.' if not faltan else str(len(faltan)) + ' cosa(s) por arreglar (❌). ⚪ = opcional.'}")


if __name__ == "__main__":
    main()
