#!/usr/bin/env python3
"""KIE.ai: una sola API (y un solo saldo) para generar imágenes, vídeo, música y voz con IA
(Veo, Kling, Seedance, Nano Banana, Imagen, Suno, ElevenLabs…).

Uso:
  python3 scripts/kie.py saldo
  python3 scripts/kie.py modelos [--tipo "Text to Image"] [--buscar suno]
  python3 scripts/kie.py precio MODELO
  python3 scripts/kie.py schema MODELO            # qué campos acepta el modelo (el "input")
  python3 scripts/kie.py generar MODELO INPUT OUT_DIR [--nombre PREFIJO]

  Tipos: "Text to Image", "Image to Image", "Text to Video", "Image to Video", "Text to Music"…
  INPUT: archivo .json o JSON en línea con el objeto `input` del schema.
         Cualquier valor "file://ruta/local.png" se sube solo a KIE antes de generar.

Ejemplo:
  python3 scripts/kie.py generar nano-banana-pro \
      '{"prompt": "Coliseo romano al atardecer, cinematográfico, 16:9", "aspect_ratio": "16:9"}' \
      proyectos/2026-12-11-roma/assets --nombre plano-01

Regla: los nombres de modelo cambian. Antes de usar uno, compruébalo con `modelos` y mira su `schema`.
Necesita KIE_API_KEY en .env (https://kie.ai/api-key).
"""
import argparse
import json
import mimetypes
import sys
import time
import urllib.parse
import urllib.request
import uuid
from pathlib import Path

from _env import clave, http

API = "https://api.kie.ai"
SUBIDA = "https://kieai.redpandaai.co/api/file-stream-upload"


def cab(key):
    return {"Authorization": f"Bearer {key}"}


def subir(ruta, key):
    ruta = Path(ruta)
    limite = uuid.uuid4().hex
    tipo = mimetypes.guess_type(ruta.name)[0] or "application/octet-stream"
    cuerpo = b""
    for nombre, valor in (("uploadPath", "canal-os"), ("fileName", ruta.name)):
        cuerpo += f'--{limite}\r\nContent-Disposition: form-data; name="{nombre}"\r\n\r\n{valor}\r\n'.encode()
    cuerpo += (f'--{limite}\r\nContent-Disposition: form-data; name="file"; filename="{ruta.name}"\r\n'
               f"Content-Type: {tipo}\r\n\r\n").encode() + ruta.read_bytes() + f"\r\n--{limite}--\r\n".encode()
    res = http("POST", SUBIDA, cuerpo, {**cab(key), "Content-Type": f"multipart/form-data; boundary={limite}"})
    d = res.get("data") or {}
    url = d.get("downloadUrl") or d.get("fileUrl") or d.get("url")
    if not url:
        sys.exit(f"No se pudo subir {ruta}: {res}")
    return url


def resolver_archivos(obj, key):
    if isinstance(obj, dict):
        return {k: resolver_archivos(v, key) for k, v in obj.items()}
    if isinstance(obj, list):
        return [resolver_archivos(v, key) for v in obj]
    if isinstance(obj, str) and obj.startswith("file://"):
        return subir(obj[len("file://"):], key)
    return obj


def urls_resultado(resp):
    if not isinstance(resp, dict):
        return []
    urls = list(resp.get("resultUrls") or resp.get("result_urls") or [])
    if isinstance(resp.get("data"), list):
        for item in resp["data"]:
            if isinstance(item, dict) and item.get("audio_url"):
                urls.append(item["audio_url"])
    return urls


def generar(a, key):
    crudo = Path(a.input).read_text() if Path(a.input).exists() else a.input
    entrada = resolver_archivos(json.loads(crudo), key)
    res = http("POST", f"{API}/api/v1/jobs/createTask", {"model": a.modelo, "input": entrada}, cab(key))
    if res.get("code") != 200:
        sys.exit(f"KIE rechazó la tarea ({a.modelo}): {res.get('code')} {res.get('msg')}")
    tarea = res["data"]["taskId"]
    print(f"… {a.modelo} generando (taskId {tarea})", file=sys.stderr)
    limite = time.time() + a.timeout
    while True:
        time.sleep(5)
        r = http("GET", f"{API}/api/v1/jobs/recordInfo?taskId={tarea}", None, cab(key))
        d = r.get("data") or {}
        if d.get("state") == "success":
            break
        if d.get("state") == "fail":
            sys.exit(f"Falló {a.modelo}: {d.get('failCode')} {d.get('failMsg')}")
        if time.time() > limite:
            sys.exit(f"Se agotó el tiempo esperando a {a.modelo} (taskId {tarea})")
    resp = d.get("response") or json.loads(d.get("resultJson") or "{}")
    urls = urls_resultado(resp)
    out = Path(a.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    prefijo = a.nombre or tarea[:10]
    archivos = []
    for i, url in enumerate(urls):
        ext = Path(url.split("?")[0]).suffix or ".bin"
        destino = out / (f"{prefijo}{ext}" if len(urls) == 1 else f"{prefijo}-{i + 1}{ext}")
        urllib.request.urlretrieve(url, destino)
        archivos.append(str(destino))
    print(json.dumps({"modelo": a.modelo, "creditos": d.get("creditsConsumed"), "archivos": archivos}))


def resumen_schema(r, modelo):
    """Del OpenAPI completo, solo los campos de `input`: nombre, tipo, valores posibles y para qué sirven."""
    try:
        rutas = r["data"]["openapi"]["paths"]
        ruta, op = next(iter(rutas.items()))
        props = op["post"]["requestBody"]["content"]["application/json"]["schema"]["properties"]["input"]
    except (KeyError, StopIteration, TypeError):
        print(json.dumps(r, ensure_ascii=False, indent=1))
        return
    if ruta != "/api/v1/jobs/createTask":
        print(f"Ojo: {modelo} no usa createTask sino {ruta}; `generar` no sirve para este modelo.")
    obligatorios = set(props.get("required", []))
    print(f"Campos de input para {modelo} (* = obligatorio):")
    for nombre, campo in props.get("properties", {}).items():
        tipo = campo.get("type", "")
        extra = []
        if campo.get("enum"):
            extra.append("valores: " + ", ".join(map(str, campo["enum"])))
        if "default" in campo:
            extra.append(f"por defecto: {campo['default']}")
        desc = (campo.get("description") or "").strip().split("\n")[0][:140]
        print(f"- {nombre}{'*' if nombre in obligatorios else ''} ({tipo}) {' · '.join(extra)}\n    {desc}")


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("saldo")
    m = sub.add_parser("modelos")
    m.add_argument("--tipo")
    m.add_argument("--buscar")
    m.add_argument("--proveedor")
    for nombre in ("precio", "schema"):
        sub.add_parser(nombre).add_argument("modelo")
    g = sub.add_parser("generar")
    g.add_argument("modelo")
    g.add_argument("input")
    g.add_argument("out_dir")
    g.add_argument("--nombre")
    g.add_argument("--timeout", type=int, default=1500)
    a = ap.parse_args()

    key = clave("KIE_API_KEY", "generar con KIE")
    if a.cmd == "saldo":
        r = http("GET", f"{API}/api/v1/chat/credit", None, cab(key))
        print(json.dumps({"creditos": r.get("data"), "aprox_usd": round((r.get("data") or 0) * 0.005, 2)}))
    elif a.cmd == "modelos":
        q = {k: v for k, v in (("taskType", a.tipo), ("q", a.buscar), ("provider", a.proveedor)) if v}
        r = http("GET", f"{API}/api/v1/models?{urllib.parse.urlencode(q)}", None, cab(key))
        for mod in (r.get("data") or {}).get("models", []):
            precio = (mod.get("pricingDesc") or "").split("\n")[0]
            print(f"- {mod['model']}  [{', '.join(mod.get('taskType') or [])}]  {precio}")
    elif a.cmd == "precio":
        print(json.dumps(http("GET", f"{API}/api/v1/models/{a.modelo}/price", None, cab(key)), ensure_ascii=False))
    elif a.cmd == "schema":
        r = http("GET", f"{API}/api/v1/models/{a.modelo}/schema", None, cab(key))
        resumen_schema(r, a.modelo)
    else:
        generar(a, key)


if __name__ == "__main__":
    main()
