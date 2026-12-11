#!/usr/bin/env python3
"""Datos públicos de YouTube (API oficial): un canal y sus vídeos, para el onboarding y para elegir referencias.

Uso:
  python3 scripts/youtube.py canal @handle [--n 50] [--out canal/analisis/mi-canal.md]
  python3 scripts/youtube.py video URL

`canal` lista los últimos N vídeos con visitas, duración y "multiplicador" (visitas ÷ mediana del canal):
los de 3x o más son los que mejor funcionaron. Son los candidatos a vídeo de referencia.

Necesita YOUTUBE_API_KEY en .env (gratis: console.cloud.google.com → YouTube Data API v3 → Credenciales).
"""
import argparse
import re
import statistics
import sys
import urllib.parse
from pathlib import Path

from _env import clave, http

API = "https://www.googleapis.com/youtube/v3"


def get(ruta, key, **params):
    params["key"] = key
    return http("GET", f"{API}/{ruta}?{urllib.parse.urlencode(params)}")


def segundos(iso):
    m = re.match(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso or "")
    if not m:
        return 0
    d, h, mi, s = (int(x or 0) for x in m.groups())
    return d * 86400 + h * 3600 + mi * 60 + s


def mmss(seg):
    return f"{seg // 3600}:{seg % 3600 // 60:02d}:{seg % 60:02d}" if seg >= 3600 else f"{seg // 60}:{seg % 60:02d}"


def buscar_canal(texto, key):
    m = re.search(r"(UC[\w-]{22})", texto)
    if m:
        r = get("channels", key, part="snippet,statistics,contentDetails", id=m.group(1))
    else:
        handle = texto.split("youtube.com/")[-1].split("/")[0].split("?")[0]
        handle = handle if handle.startswith("@") else "@" + handle
        r = get("channels", key, part="snippet,statistics,contentDetails", forHandle=handle)
    if not r.get("items"):
        sys.exit(f"No encuentro el canal «{texto}»")
    return r["items"][0]


def id_video(texto):
    m = re.search(r"(?:v=|youtu\.be/|shorts/|live/)([\w-]{11})", texto)
    return m.group(1) if m else texto


def canal(a, key):
    c = buscar_canal(a.canal, key)
    sn, st = c["snippet"], c["statistics"]
    subidas = c["contentDetails"]["relatedPlaylists"]["uploads"]
    ids, token = [], None
    while len(ids) < a.n:
        params = {"part": "contentDetails", "playlistId": subidas, "maxResults": 50}
        if token:
            params["pageToken"] = token
        r = get("playlistItems", key, **params)
        ids += [i["contentDetails"]["videoId"] for i in r.get("items", [])]
        token = r.get("nextPageToken")
        if not token:
            break
    ids = ids[: a.n]
    videos = []
    for i in range(0, len(ids), 50):
        r = get("videos", key, part="snippet,statistics,contentDetails", id=",".join(ids[i:i + 50]))
        for v in r.get("items", []):
            videos.append({
                "id": v["id"], "titulo": v["snippet"]["title"], "fecha": v["snippet"]["publishedAt"][:10],
                "visitas": int(v["statistics"].get("viewCount", 0)), "seg": segundos(v["contentDetails"]["duration"]),
            })
    largos = [v for v in videos if v["seg"] > 60] or videos
    mediana = statistics.median([v["visitas"] for v in largos]) if largos else 0
    for v in videos:
        v["x"] = round(v["visitas"] / mediana, 1) if mediana else 0

    lineas = [
        f"# {sn['title']}",
        f"- URL: https://www.youtube.com/channel/{c['id']}",
        f"- Suscriptores: {int(st.get('subscriberCount', 0)):,} · Vídeos: {st.get('videoCount')} · "
        f"Visitas totales: {int(st.get('viewCount', 0)):,}",
        f"- Mediana de visitas (últimos {len(largos)} vídeos largos): {int(mediana):,}",
        f"- Duración media (largos): {mmss(int(statistics.mean([v['seg'] for v in largos]))) if largos else '-'}",
        "", "## Mejores vídeos (por multiplicador sobre la mediana)", "",
        "| x | Visitas | Duración | Fecha | Título | URL |", "|---|---|---|---|---|---|",
    ]
    for v in sorted(videos, key=lambda v: -v["visitas"])[:15]:
        lineas.append(f"| {v['x']}x | {v['visitas']:,} | {mmss(v['seg'])} | {v['fecha']} | {v['titulo']} | "
                      f"https://youtu.be/{v['id']} |")
    lineas += ["", "## Últimos 10", "", "| x | Visitas | Duración | Fecha | Título |", "|---|---|---|---|---|"]
    for v in videos[:10]:
        lineas.append(f"| {v['x']}x | {v['visitas']:,} | {mmss(v['seg'])} | {v['fecha']} | {v['titulo']} |")
    texto = "\n".join(lineas) + "\n"
    if a.out:
        Path(a.out).parent.mkdir(parents=True, exist_ok=True)
        Path(a.out).write_text(texto)
    print(texto)


def video(a, key):
    r = get("videos", key, part="snippet,statistics,contentDetails", id=id_video(a.url))
    if not r.get("items"):
        sys.exit("No encuentro ese vídeo")
    v = r["items"][0]
    print(f"# {v['snippet']['title']}\n- Canal: {v['snippet']['channelTitle']}\n- Fecha: {v['snippet']['publishedAt'][:10]}"
          f"\n- Visitas: {int(v['statistics'].get('viewCount', 0)):,}\n- Duración: "
          f"{mmss(segundos(v['contentDetails']['duration']))}\n- Etiquetas: {', '.join(v['snippet'].get('tags', [])[:20])}"
          f"\n\n## Descripción\n{v['snippet'].get('description', '')}")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("canal")
    c.add_argument("canal")
    c.add_argument("--n", type=int, default=50)
    c.add_argument("--out")
    sub.add_parser("video").add_argument("url")
    a = ap.parse_args()
    key = clave("YOUTUBE_API_KEY", "leer datos de YouTube")
    canal(a, key) if a.cmd == "canal" else video(a, key)


if __name__ == "__main__":
    main()
