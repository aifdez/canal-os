"""Carga el .env de la raíz del proyecto. Lo importan todos los scripts.

Solo usa la librería estándar de Python: no hace falta instalar nada con pip.
"""
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def cargar_env():
    env = RAIZ / ".env"
    if env.exists():
        for linea in env.read_text().splitlines():
            if "=" in linea and not linea.lstrip().startswith("#"):
                k, v = linea.split("=", 1)
                v = v.strip().strip('"').strip("'")
                if v:
                    os.environ.setdefault(k.strip(), v)


def clave(nombre, para=""):
    cargar_env()
    v = os.environ.get(nombre)
    if not v:
        sys.exit(f"Falta {nombre} en el archivo .env{(' (hace falta para ' + para + ')') if para else ''}. "
                 f"Ejecuta /instalar en Claude Code para configurarla.")
    return v


def http(metodo, url, cuerpo=None, cabeceras=None, timeout=300, crudo=False, lanzar=False):
    """Petición HTTP simple. Devuelve el JSON (o los bytes si crudo=True)."""
    datos = None
    h = dict(cabeceras or {})
    if cuerpo is not None:
        if isinstance(cuerpo, (bytes, bytearray)):
            datos = bytes(cuerpo)
        else:
            datos = json.dumps(cuerpo).encode()
            h.setdefault("Content-Type", "application/json")
    req = urllib.request.Request(url, data=datos, method=metodo, headers=h)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            contenido = r.read()
            return contenido if crudo else json.loads(contenido.decode() or "{}")
    except urllib.error.HTTPError as e:
        if lanzar:
            raise
        detalle = e.read().decode(errors="replace")[:800]
        sys.exit(f"Error {e.code} en {url.split('?')[0]}: {detalle}")
