"""Genera láminas nuevas del Atlas Biomagnético con OpenAI, copiando el estilo de las existentes.

Lee las fichas de data/atlas_laminas_pendientes.json y guarda cada lámina en
data/pair_visuals/atlas_revision/ (NO en la carpeta del atlas). Una persona del área
revisa cada lámina; las aprobadas se mueven a data/pair_visuals/atlas/ y luego se corre
scripts/build_atlas_index.py.

La clave se lee del .env del proyecto (OPENAI_API_KEY; si está repetida, la última,
igual que python-dotenv). El script nunca la imprime.

Uso:
  python3 scripts/generar_laminas_atlas.py                 # todas las pendientes que no existan
  python3 scripts/generar_laminas_atlas.py utero_izquierdo # solo esas
Opciones: --modelo gpt-image-2  --calidad high|medium|low  --rehacer
"""
from __future__ import annotations

import argparse
import base64
import json
import os
import sys
import time
import uuid
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FICHAS = ROOT / "data" / "atlas_laminas_pendientes.json"
ATLAS = ROOT / "data" / "pair_visuals" / "atlas"
SALIDA = ROOT / "data" / "pair_visuals" / "atlas_revision"
# Imán de cada lámina: negro = 1.er punto del par (_derecho), rojo = 2.º (_izquierdo), doble = par X-X.
IMANES = {
    "negro": ("Imán negro (−)", "Colocar el imán NEGRO (−) en esta zona.",
              "un círculo NEGRO con un signo menos blanco (−)"),
    "rojo": ("Imán rojo (+)", "Colocar el imán ROJO (+) en esta zona.",
             "un círculo ROJO con un signo más blanco (+)"),
    "doble": ("Imán de doble polaridad", "Colocar el imán de DOBLE POLARIDAD en esta zona.",
              "un círculo partido a la mitad: mitad ROJA con (+) y mitad NEGRA con (−)"),
}


# Imán de doble polaridad: la mitad roja va del lado izquierdo de la persona y la negra del
# derecho, como en la lámina «Parietal – Parietal».
DOBLE_EXTRA = (
    "\n- Debajo de la instrucción, un recuadro gris claro con ícono: «Imán de doble polaridad."
    " La mitad ROJA (+) siempre del lado izquierdo. La mitad NEGRA (−) siempre del lado derecho.»"
    "\n- En la foto, el círculo partido debe tener la mitad ROJA hacia el lado IZQUIERDO de la persona"
    " y la mitad NEGRA hacia el lado DERECHO de la persona. Si la foto muestra a la persona DE FRENTE,"
    " su lado izquierdo queda a la DERECHA de la imagen: el círculo se ve NEGRO a la izquierda y ROJO a"
    " la derecha (− +). Si la muestra DE ESPALDAS o desde arriba con la nuca hacia abajo, se ve ROJO a la"
    " izquierda y NEGRO a la derecha (+ −). El círculo del subtítulo y del recuadro se dibuja igual que el de la foto."
)


def referencias(f: dict) -> list[Path]:
    """Gemela: solo la lámina madre. Nueva: las láminas de estilo y al final la página del manual."""
    if f.get("base"):
        for carpeta in (SALIDA, ATLAS):
            p = carpeta / f"{f['base']}.jpg"
            if p.exists():
                return [p]
        sys.exit(f"No encuentro la lámina madre {f['base']}.jpg (apruébala primero).")
    return [ATLAS / n for n in f["estilo"]] + [ROOT / f["manual"]]


def armar_prompt_gemela(f: dict) -> str:
    """Lámina gemela de una ya aprobada: mismo todo, cambia el imán (y el lado si es «espejo»)."""
    subtitulo, instruccion, marcador = IMANES[f["iman"]]
    if f["cambio"] == "espejo":
        donde = (f"y se coloca {f['punto']}: es el REFLEJO EXACTO, a la misma altura y a la misma "
                 "distancia de la línea media, de donde estaba el círculo de la lámina adjunta")
    elif f["cambio"] == "mover":  # punto nuevo sobre la misma foto de una lámina aprobada
        donde = f"y se MUEVE a este lugar: {f['punto']}"
        if f.get("anatomia"):
            donde += (f". La anatomía translúcida pasa a mostrar, de forma TENUE y en el mismo estilo, "
                      f"{f['anatomia']}")
    else:
        donde = "en el MISMO lugar exacto donde estaba el círculo de la lámina adjunta"
        if f.get("punto"):  # ancla el lado cuando ChatGPT tiende a reflejar la foto
            donde += f" ({f['punto']}; NO lo pases al otro lado)"
    funcion = (f"«FUNCIÓN:» {f['funcion']}" if f.get("funcion") else "La función queda igual.")
    if f.get("nota"):  # indicación extra sobre la foto (p. ej. zonas íntimas cubiertas)
        funcion += f" {f['nota']}"
    extra = DOBLE_EXTRA if f["iman"] == "doble" else ""
    # Sin «ubicacion» propia (p. ej. la lámina «X – X» de un punto ya hecho) se conserva la de la madre.
    ubicacion = (f"«UBICACIÓN:» {f['ubicacion']}" if f.get("ubicacion")
                 else "El texto de «UBICACIÓN:» se queda IGUAL que en la lámina adjunta (no lo cambies)")
    return f"""Te adjunto una lámina aprobada de mi Atlas Biomagnético. Genera su lámina gemela, en la MISMA proporción que la lámina adjunta (horizontal): copia IDÉNTICA (misma persona, misma foto, mismo encuadre, misma anatomía translúcida, mismo panel, mismos íconos y misma tipografía) cambiando SOLO esto:
- El círculo de la foto pasa a ser {marcador}, {donde}.
- Título: «{f["titulo"]}»
- Subtítulo: «{subtitulo}» con ese mismo círculo debajo.
- {ubicacion}
- «INSTRUCCIÓN:» {instruccion}{extra}
{funcion} Si el ícono de la instrucción es un círculo con + o −, cámbialo por una diana roja. No cambies nada más; copia los textos al pie de la letra, con acentos."""


def leer_clave() -> str:
    clave = os.environ.get("OPENAI_API_KEY", "")
    env = ROOT / ".env"
    if env.exists():
        for linea in env.read_text(encoding="utf-8").splitlines():
            if linea.startswith("OPENAI_API_KEY="):
                clave = linea.split("=", 1)[1].strip().strip("\"'")
    if not clave:
        sys.exit("No encontré OPENAI_API_KEY en el .env del proyecto.")
    return clave


def armar_prompt(f: dict) -> str:
    if f.get("base"):
        return armar_prompt_gemela(f)
    subtitulo, instruccion, marcador = IMANES[f["iman"]]
    n_estilo = len(f["estilo"])
    return f"""Te adjunto {n_estilo + 1} imágenes. Las {n_estilo} primeras son láminas de mi Atlas Biomagnético: úsalas SOLO como referencia de ESTILO. La última es una página de mi manual: úsala SOLO como referencia de la POSICIÓN del punto ({f["manual_punto"]}); no copies su estilo 3D ni sus números.

Genera UNA lámina nueva con EXACTAMENTE el mismo estilo que las láminas del atlas:
formato horizontal en proporción 3:2 (más ancho que alto, como 1536×1024); mitad izquierda: fotografía realista de estudio sobre fondo neutro, piel natural, con la anatomía interna translúcida superpuesta de forma realista; mitad derecha: panel blanco con textos en español.

FOTO (mitad izquierda): {f["vista"]}.
Un único marcador: {marcador}, del tamaño de un imán pequeño, colocado {f["punto"]}. Debe quedar en el mismo lugar que el punto indicado en la página del manual.
Sin otros marcadores, números, flechas ni textos sobre la foto.

PANEL (mitad derecha), título en tipografía sans-serif condensada negra y títulos de sección en rojo con su ícono, como en las referencias:
- Título grande: «{f["titulo"]}»
- Subtítulo: «{subtitulo}» con el círculo del imán debajo.
- «UBICACIÓN:» {f["ubicacion"]}
- «INSTRUCCIÓN:» {instruccion}{DOBLE_EXTRA if f["iman"] == "doble" else ""}
- «FUNCIÓN:» {f["funcion"]}

Copia los textos al pie de la letra, con acentos y sin faltas de ortografía. No agregues logos, marcas de agua ni texto extra."""


def multipart(campos: dict[str, str], archivos: list[tuple[str, Path]]) -> tuple[bytes, str]:
    limite = uuid.uuid4().hex
    partes: list[bytes] = []
    for k, v in campos.items():
        partes.append(f'--{limite}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode())
    for k, p in archivos:
        tipo = "image/png" if p.suffix.lower() == ".png" else "image/jpeg"
        partes.append(
            f'--{limite}\r\nContent-Disposition: form-data; name="{k}"; filename="{p.name}"\r\nContent-Type: {tipo}\r\n\r\n'.encode()
            + p.read_bytes() + b"\r\n"
        )
    partes.append(f"--{limite}--\r\n".encode())
    return b"".join(partes), f"multipart/form-data; boundary={limite}"


def generar(f: dict, clave: str, modelo: str, calidad: str) -> Path:
    refs = referencias(f)
    cuerpo, tipo = multipart(
        {"model": modelo, "prompt": armar_prompt(f), "size": "1536x1024", "quality": calidad, "n": "1"},
        [("image[]", r) for r in refs],
    )
    req = urllib.request.Request(
        "https://api.openai.com/v1/images/edits",
        data=cuerpo,
        headers={"Authorization": f"Bearer {clave}", "Content-Type": tipo},
    )
    with urllib.request.urlopen(req, timeout=300) as r:
        datos = json.load(r)
    destino = SALIDA / f"{f['archivo']}.png"
    destino.write_bytes(base64.b64decode(datos["data"][0]["b64_json"]))
    return destino


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("archivos", nargs="*", help="nombres de 'archivo' a generar (por defecto, todos)")
    ap.add_argument("--modelo", default="gpt-image-2")
    ap.add_argument("--calidad", default="high", choices=["high", "medium", "low"])
    ap.add_argument("--rehacer", action="store_true", help="vuelve a generar aunque ya exista")
    a = ap.parse_args()

    fichas = json.loads(FICHAS.read_text(encoding="utf-8"))["laminas"]
    if a.archivos:
        fichas = [f for f in fichas if f["archivo"] in a.archivos]
    SALIDA.mkdir(parents=True, exist_ok=True)
    clave = leer_clave()

    hechas = 0
    for f in fichas:
        destino = SALIDA / f"{f['archivo']}.png"
        if destino.exists() and not a.rehacer:
            print(f"· {f['archivo']}: ya existe, la salto (usa --rehacer para repetirla)")
            continue
        t = time.time()
        print(f"· {f['archivo']}: generando con {a.modelo} ({a.calidad})…", flush=True)
        try:
            generar(f, clave, a.modelo, a.calidad)
            hechas += 1
            print(f"  lista en {time.time() - t:.0f} s")
        except urllib.error.HTTPError as e:
            detalle = e.read().decode(errors="replace")[:400]
            print(f"  ERROR HTTP {e.code}: {detalle}")
            if "insufficient_quota" in detalle or "credit_balance" in detalle:
                print("  Sin saldo en la cuenta de OpenAI: me detengo para no repetir el error.")
                break
        except Exception as e:  # noqa: BLE001
            print(f"  ERROR {type(e).__name__}: {e}")
    print(f"\nListo: {hechas} lámina(s) nueva(s) en {SALIDA.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
