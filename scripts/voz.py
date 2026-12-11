#!/usr/bin/env python3
"""Locución: convierte un guion en audio con Gemini TTS (por defecto) o ElevenLabs.

Uso:
  python3 scripts/voz.py TEXTO_O_ARCHIVO SALIDA.mp3 [opciones]

  TEXTO_O_ARCHIVO  el texto, o un .md/.txt (los guiones largos se parten por párrafos y se unen solos)
  --motor          gemini (por defecto, barato) | elevenlabs (más natural, clona voces)
  --voz            Gemini: Kore, Puck, Charon, Aoede, Fenrir, Leda, Orus, Zephyr…
                   ElevenLabs: el voice_id (lo ves en elevenlabs.io → Voices)
  --estilo         solo Gemini: notas de dirección, p. ej. "Tono: misterioso y pausado. Acento: España."
  --perfil         solo Gemini: quién habla, p. ej. "Narrador de documentales de historia"
  --escena         solo Gemini: dónde y para qué, p. ej. "Documental nocturno sobre misterios"

Ejemplos:
  python3 scripts/voz.py proyectos/2026-12-11-roma/guion-locucion.md proyectos/2026-12-11-roma/voz.mp3 --voz Charon \
      --estilo "Tono: épico y grave. Ritmo: pausado, con silencios dramáticos."
  python3 scripts/voz.py "Hola, esto es una prueba" prueba.mp3 --motor elevenlabs --voz 21m00Tcm4TlvDq8ikWAM

Necesita ffmpeg. Gemini: GEMINI_API_KEY. ElevenLabs: ELEVENLABS_API_KEY.
"""
import argparse
import base64
import json
import subprocess
import sys
import tempfile
from pathlib import Path

from _env import clave, http

MAX_CARACTERES = 2500  # por trozo; los guiones largos se parten en párrafos


def trozos(texto):
    parrafos = [p.strip() for p in texto.split("\n\n") if p.strip()]
    actual, salida = "", []
    for p in parrafos:
        if actual and len(actual) + len(p) > MAX_CARACTERES:
            salida.append(actual)
            actual = p
        else:
            actual = f"{actual}\n\n{p}" if actual else p
    if actual:
        salida.append(actual)
    return salida


def gemini(texto, destino, a):
    key = clave("GEMINI_API_KEY", "la voz con Gemini")
    # Formato de cabeceras de Google: así Gemini solo LEE lo que va tras TRANSCRIPT.
    # Si pones instrucciones delante del texto sin este formato, las lee en voz alta.
    # Las tres cabeceras van siempre juntas: con solo DIRECTOR'S NOTES, Gemini las lee en voz alta.
    if a.estilo or a.perfil:
        prompt = (f"# AUDIO PROFILE: {a.perfil or 'Narrador profesional de un canal de YouTube'}\n"
                  f"## THE SCENE: {a.escena or 'Grabando la locución de un vídeo de YouTube en un estudio.'}\n"
                  f"### DIRECTOR'S NOTES\n{a.estilo.strip() or 'Style: natural, claro y con energía.'}\n"
                  f"#### TRANSCRIPT\n{texto}")
    else:
        prompt = texto
    res = http("POST", f"https://generativelanguage.googleapis.com/v1beta/models/{a.modelo}:generateContent?key={key}", {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {
            "responseModalities": ["AUDIO"],
            "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": a.voz or "Kore"}}},
        },
    }, timeout=600)
    try:
        parte = res["candidates"][0]["content"]["parts"][0]["inlineData"]
    except (KeyError, IndexError):
        sys.exit(f"Gemini no devolvió audio: {json.dumps(res)[:500]}")
    tasa = 24000
    if "rate=" in parte.get("mimeType", ""):
        tasa = int(parte["mimeType"].split("rate=")[1].split(";")[0])
    pcm = Path(destino).with_suffix(".pcm")  # archivo propio (en Windows un temporal abierto no se puede releer)
    pcm.write_bytes(base64.b64decode(parte["data"]))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", str(tasa), "-ac", "1",
                    "-i", str(pcm), str(destino)], check=True)
    pcm.unlink()


def elevenlabs(texto, destino, a):
    key = clave("ELEVENLABS_API_KEY", "la voz con ElevenLabs")
    if not a.voz:
        sys.exit("Con ElevenLabs indica --voz VOICE_ID (lo ves en elevenlabs.io → Voices)")
    audio = http("POST", f"https://api.elevenlabs.io/v1/text-to-speech/{a.voz}?output_format=mp3_44100_128",
                 {"text": texto, "model_id": a.modelo_eleven,
                  "voice_settings": {"stability": 0.45, "similarity_boost": 0.8}},
                 {"xi-api-key": key}, timeout=600, crudo=True)
    Path(destino).write_bytes(audio)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("texto")
    ap.add_argument("salida")
    ap.add_argument("--motor", choices=["gemini", "elevenlabs"], default="gemini")
    ap.add_argument("--voz")
    ap.add_argument("--estilo", default="")
    ap.add_argument("--perfil", default="")
    ap.add_argument("--escena", default="")
    ap.add_argument("--modelo", default="gemini-3.8-flash-tts")
    ap.add_argument("--modelo-eleven", default="eleven_multilingual_v2")
    a = ap.parse_args()

    p = Path(a.texto)
    texto = p.read_text() if p.exists() else a.texto
    salida = Path(a.salida)
    salida.parent.mkdir(parents=True, exist_ok=True)
    partes = trozos(texto)
    generar = gemini if a.motor == "gemini" else elevenlabs

    with tempfile.TemporaryDirectory() as tmp:
        archivos = []
        for i, t in enumerate(partes, 1):
            print(f"… voz {i}/{len(partes)} ({len(t)} caracteres)", file=sys.stderr)
            destino = Path(tmp) / f"parte-{i:03d}.mp3"
            generar(t, destino, a)
            archivos.append(destino)
        if len(archivos) == 1:
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(archivos[0]), str(salida)], check=True)
        else:
            lista = Path(tmp) / "lista.txt"
            lista.write_text("".join(f"file '{f}'\n" for f in archivos))
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lista),
                            str(salida)], check=True)

    dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(salida)],
                         capture_output=True, text=True).stdout.strip()
    print(json.dumps({"archivo": str(salida), "motor": a.motor, "voz": a.voz or "Kore", "trozos": len(partes),
                      "segundos": round(float(dur or 0), 1)}))


if __name__ == "__main__":
    main()
