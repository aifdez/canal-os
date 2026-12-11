#!/usr/bin/env python3
"""Quita los silencios de un vídeo grabado (los "jump cuts" de un vídeo hablado a cámara).

Uso:
  python3 scripts/cortar_silencios.py ENTRADA.mp4 SALIDA.mp4 [--umbral -35] [--min 0.45] [--margen 0.12]

  --umbral   volumen (dB) por debajo del cual se considera silencio. Más alto (-30) = corta más
  --min      silencio mínimo (segundos) para cortarlo. Más bajo (0.3) = ritmo más rápido
  --margen   aire que se deja antes y después de cada frase (segundos)
  --quitar   JSON con tramos a eliminar además de los silencios (tomas repetidas, errores…):
             el plan-edicion.json de Gemini ({"quitar": [{"inicio": 12.3, "fin": 18.0}, …]}) o [[12.3, 18.0], …]
  --solo-plan  no corta: solo escribe el plan de cortes

Escribe además SALIDA.cortes.json con los tramos que se quedan (en tiempo del original),
para poder colocar subtítulos, zooms o B-roll encima en HyperFrames.

Las tomas repetidas ("perdón, lo digo otra vez") no son silencios: las detecta Gemini con
prompts/plan-edicion.md (o Claude leyendo la transcripción) y se pasan con --quitar.
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path


def duracion(ruta):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", ruta],
                         capture_output=True, text=True).stdout.strip()
    return float(out)


def silencios(ruta, umbral, minimo):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", ruta, "-af", f"silencedetect=noise={umbral}dB:d={minimo}",
                        "-f", "null", "-"], capture_output=True, text=True)
    ini = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r.stderr)]
    fin = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r.stderr)]
    return list(zip(ini, fin + [None] * (len(ini) - len(fin))))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("entrada")
    ap.add_argument("salida")
    ap.add_argument("--umbral", type=float, default=-35)
    ap.add_argument("--min", type=float, default=0.45)
    ap.add_argument("--margen", type=float, default=0.12)
    ap.add_argument("--quitar")
    ap.add_argument("--solo-plan", action="store_true")
    a = ap.parse_args()

    total = duracion(a.entrada)
    tramos, cursor = [], 0.0
    for ini, fin in silencios(a.entrada, a.umbral, a.min):
        fin = total if fin is None else fin
        corte_ini, corte_fin = ini + a.margen, fin - a.margen
        if corte_fin - corte_ini > 0.05:
            if corte_ini > cursor:
                tramos.append([round(cursor, 3), round(corte_ini, 3)])
            cursor = corte_fin
    if cursor < total:
        tramos.append([round(cursor, 3), round(total, 3)])
    if a.quitar:
        datos = json.loads(Path(a.quitar).read_text())
        fuera = datos.get("quitar", []) if isinstance(datos, dict) else datos
        fuera = [(q["inicio"], q["fin"]) if isinstance(q, dict) else tuple(q) for q in fuera]
        for qi, qf in fuera:
            nuevos = []
            for ti, tf in tramos:
                if qf <= ti or qi >= tf:
                    nuevos.append([ti, tf])
                    continue
                if qi > ti:
                    nuevos.append([ti, round(qi, 3)])
                if qf < tf:
                    nuevos.append([round(qf, 3), tf])
            tramos = nuevos
    tramos = [t for t in tramos if t[1] - t[0] > 0.08]

    queda = sum(b - a_ for a_, b in tramos)
    plan = {"original": a.entrada, "duracion_original": round(total, 2), "duracion_final": round(queda, 2),
            "cortes": len(tramos) - 1, "tramos": tramos}
    Path(a.salida).parent.mkdir(parents=True, exist_ok=True)
    Path(a.salida + ".cortes.json").write_text(json.dumps(plan, indent=1))
    print(f"… {len(tramos)} tramos · {total:.0f}s → {queda:.0f}s ({100 - 100 * queda / total:.0f} % menos)",
          file=sys.stderr)
    if a.solo_plan:
        print(json.dumps({k: v for k, v in plan.items() if k != "tramos"}))
        return

    expr = "+".join(f"between(t,{x},{y})" for x, y in tramos)
    filtros = Path(a.salida + ".filtro.txt")
    filtros.write_text(f"[0:v]select='{expr}',setpts=N/FRAME_RATE/TB[v];[0:a]aselect='{expr}',asetpts=N/SR/TB[a]")
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", a.entrada,
                    "-filter_complex_script", str(filtros), "-map", "[v]", "-map", "[a]",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-c:a", "aac", "-b:a", "192k", a.salida],
                   check=True)
    filtros.unlink()
    print(json.dumps({k: v for k, v in plan.items() if k != "tramos"} | {"salida": a.salida}))


if __name__ == "__main__":
    main()
