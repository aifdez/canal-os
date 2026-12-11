#!/usr/bin/env python3
"""Gemini mira uno o varios vídeos (archivos o URLs de YouTube) y responde a un prompt.

Es la pieza que permite "replicar el estilo": Gemini ve el vídeo entero (imagen + audio),
algo que Claude no puede hacer por sí solo.

Uso:
  python3 scripts/analizar_video.py ORIGEN [ORIGEN ...] --prompt prompts/estilo.md --out canal/analisis/ref-1.md

  ORIGEN      ruta a un vídeo/audio/imagen local, o URL pública de YouTube
  --prompt    archivo .md con las instrucciones, o el texto directamente
  --contexto  texto extra que se añade al prompt (p. ej. el nicho del canal)
  --out       dónde guardar la respuesta (si no, se imprime)
  --modelo    gemini-pro-latest (por defecto, el mejor) o gemini-flash-latest (más barato)
  --fps       fotogramas por segundo que mira Gemini (por defecto 1). Sube a 2-5 para vídeos muy rápidos
  --baja      resolución baja: ~3 veces menos tokens. Úsalo para vídeos de más de 30 min
  --json      pide la respuesta en JSON

Necesita GEMINI_API_KEY en .env (gratis en https://aistudio.google.com/apikey).
"""
import argparse
import json
import mimetypes
import sys
import time
import urllib.error
from pathlib import Path

from _env import clave, http

API = "https://generativelanguage.googleapis.com"


def es_youtube(origen):
    return "youtube.com/" in origen or "youtu.be/" in origen


def subir(ruta, key):
    """Sube un archivo a la Files API de Gemini (se borra solo a las 48 h)."""
    ruta = Path(ruta)
    if not ruta.exists():
        sys.exit(f"No existe el archivo: {ruta}")
    mime = mimetypes.guess_type(ruta.name)[0] or "video/mp4"
    tam = ruta.stat().st_size
    print(f"… subiendo {ruta.name} ({tam / 1e6:.0f} MB) a Gemini", file=sys.stderr)
    import urllib.request
    req = urllib.request.Request(
        f"{API}/upload/v1beta/files?key={key}", method="POST",
        data=json.dumps({"file": {"display_name": ruta.name}}).encode(),
        headers={
            "X-Goog-Upload-Protocol": "resumable",
            "X-Goog-Upload-Command": "start",
            "X-Goog-Upload-Header-Content-Length": str(tam),
            "X-Goog-Upload-Header-Content-Type": mime,
            "Content-Type": "application/json",
        },
    )
    with urllib.request.urlopen(req, timeout=120) as r:
        url_subida = r.headers["X-Goog-Upload-URL"]
    res = http("POST", url_subida, ruta.read_bytes(), {
        "Content-Length": str(tam), "X-Goog-Upload-Offset": "0", "X-Goog-Upload-Command": "upload, finalize",
    }, timeout=1800)
    archivo = res["file"]
    # Gemini procesa el vídeo antes de poder usarlo
    while archivo.get("state") == "PROCESSING":
        time.sleep(5)
        archivo = http("GET", f"{API}/v1beta/{archivo['name']}?key={key}")
    if archivo.get("state") != "ACTIVE":
        sys.exit(f"Gemini no pudo procesar {ruta.name}: {archivo}")
    return {"file_data": {"mime_type": mime, "file_uri": archivo["uri"]}}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("origenes", nargs="+")
    ap.add_argument("--prompt", required=True)
    ap.add_argument("--contexto", default="")
    ap.add_argument("--out")
    ap.add_argument("--modelo", default="gemini-pro-latest")
    ap.add_argument("--fps", type=float)
    ap.add_argument("--baja", action="store_true")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    key = clave("GEMINI_API_KEY", "analizar vídeos")
    p = Path(a.prompt)
    prompt = p.read_text() if p.exists() else a.prompt
    if a.contexto:
        prompt += "\n\n## Contexto del canal\n" + a.contexto

    partes = []
    for o in a.origenes:
        parte = {"file_data": {"file_uri": o}} if es_youtube(o) else subir(o, key)
        if a.fps:
            parte["video_metadata"] = {"fps": a.fps}
        partes.append(parte)
    partes.append({"text": prompt})

    config = {"temperature": 0.4}
    if a.baja:
        config["mediaResolution"] = "MEDIA_RESOLUTION_LOW"
    if a.json:
        config["responseMimeType"] = "application/json"

    print(f"… {a.modelo} analizando {len(a.origenes)} origen(es)", file=sys.stderr)
    try:
        res = http("POST", f"{API}/v1beta/models/{a.modelo}:generateContent?key={key}",
                   {"contents": [{"parts": partes}], "generationConfig": config}, timeout=900, lanzar=True)
    except urllib.error.HTTPError as e:
        detalle = e.read().decode(errors="replace")[:500]
        if e.code == 403 and any(es_youtube(o) for o in a.origenes):
            sys.exit("Gemini no tiene permiso para ver ese vídeo de YouTube (privado, oculto, con restricción de edad "
                     "o bloqueado por su dueño). Descárgalo con yt-dlp a referencias/ y pásalo como archivo.")
        if e.code == 429:
            sys.exit("Gemini dice que has llegado al límite (429). Espera un minuto, usa --modelo gemini-flash-latest, "
                     "o activa la facturación en aistudio.google.com para tener más cupo.")
        sys.exit(f"Error {e.code} de Gemini: {detalle}")
    try:
        texto = "".join(x.get("text", "") for x in res["candidates"][0]["content"]["parts"])
    except (KeyError, IndexError):
        sys.exit(f"Gemini no devolvió texto: {json.dumps(res)[:800]}")

    uso = res.get("usageMetadata", {})
    if a.out:
        out = Path(a.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(texto)
        print(json.dumps({"archivo": str(out), "tokens_entrada": uso.get("promptTokenCount"),
                          "tokens_salida": uso.get("candidatesTokenCount")}))
    else:
        print(texto)


if __name__ == "__main__":
    main()
