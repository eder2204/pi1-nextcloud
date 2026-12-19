#!/usr/bin/env python3
"""Sube los .md de una carpeta a un libro de BookStack (crea o actualiza).
Uso: python3 bs_sync.py <carpeta_docs> ["Nombre del libro"]
Lee BS_URL, BS_TOKEN_ID y BS_TOKEN_SECRET del entorno (.env)."""
import json, os, sys, glob, urllib.request, urllib.parse, urllib.error

URL = os.environ["BS_URL"].rstrip("/")
AUTH = f"Token {os.environ['BS_TOKEN_ID']}:{os.environ['BS_TOKEN_SECRET']}"

def api(method, path, data=None, params=None):
    url = f"{URL}/api/{path}"
    if params:
        url += "?" + urllib.parse.urlencode(params)
    body = json.dumps(data).encode() if data is not None else None
    req = urllib.request.Request(url, data=body, method=method, headers={
        "Authorization": AUTH, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req) as r:
            return json.loads(r.read() or b"{}")
    except urllib.error.HTTPError as e:
        sys.exit(f"Error {e.code} en {method} {path}: {e.read().decode()}")

def titulo(fichero, texto):
    for linea in texto.splitlines():
        if linea.startswith("# "):
            return linea[2:].strip()
    return os.path.splitext(os.path.basename(fichero))[0]

def main():
    carpeta = sys.argv[1]
    libro = sys.argv[2] if len(sys.argv) > 2 else "Libro 5: Docs as Code (GitHub)"
    res = api("GET", "books", params={"filter[name]": libro})["data"]
    if res:
        book_id = res[0]["id"]
    else:
        book_id = api("POST", "books", {"name": libro,
            "description": "Sincronizado automáticamente desde GitHub (eder2204/pi1-nextcloud)"})["id"]
        print(f"Libro creado: {libro} (id {book_id})")
    for f in sorted(glob.glob(os.path.join(carpeta, "*.md"))):
        texto = open(f, encoding="utf-8").read()
        nombre = titulo(f, texto)
        existe = api("GET", "pages", params={"filter[book_id]": book_id,
                                             "filter[name]": nombre})["data"]
        if existe:
            api("PUT", f"pages/{existe[0]['id']}", {"markdown": texto})
            print(f"Actualizada: {nombre}")
        else:
            api("POST", "pages", {"book_id": book_id, "name": nombre, "markdown": texto})
            print(f"Creada:      {nombre}")

if __name__ == "__main__":
    main()
