"""Construye api/static/atlas_index.json a partir de las láminas del Atlas Biomagnético.

Cada lámina en data/pair_visuals/atlas/<nombre>.jpg se publica con su nombre tal cual
(«vejiga derecha») y, además, con nombres equivalentes para que Rastreo la encuentre
aunque el par escriba el punto de otra forma:

  - errores de escritura en el archivo («capsula glisson drecha» -> «derecha»)
  - ordinales de vértebras («dorsal 2da» -> «dorsal 2», «cuarta lumbar» -> «lumbar 4»)
  - sinónimos y plurales usados en los pares («supra renal» -> «suprarrenal(es)»)

Solo se agregan equivalencias que nombran el MISMO punto. Los casos dudosos
(«páncreas» a secas, «riñón contralateral», «punta de páncreas»...) quedan fuera a
propósito hasta que alguien del área los confirme.

Uso:  python3 scripts/build_atlas_index.py
"""
from __future__ import annotations

import json
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ATLAS_DIR = ROOT / "data" / "pair_visuals" / "atlas"
OUT = ROOT / "api" / "static" / "atlas_index.json"
URL_PREFIX = "/therapy-assets/atlas/"

LADOS = r"(derech[oa]|izquierd[oa])"

# Errores de escritura en los nombres de archivo -> forma correcta.
TYPOS = {
    r"\bdrecha\b": "derecha",
    r"\bizquierdai\b": "izquierda",
    r"\bizquierdaa\b": "izquierda",
    r"\btrnasverso\b": "transverso",
    r"\bsalicar\b": "salivar",
    r"\bsubcalavia\b": "subclavia",
    r"\bicersion\b": "insercion",
    r"\bincersion\b": "insercion",
    r"\btermporoccipital\b": "temporooccipital",
    r"\btemporoccipital\b": "temporooccipital",
    r"\bpoplitio\b": "popliteo",
    r"\bcervical 7na\b": "cervical 7ma",
    r"\bcervical 5t\b": "cervical 5ta",
    r"\bdorso ancho\b": "dorsal ancho",
    # Archivos sin lado cuyo título dentro de la lámina sí lo dice
    r"^cervical 2da axis$": "cervical 2da axis derecha",
    r"^cabeza de pancreas$": "cabeza de pancreas derecha",
}

# Nombre base en la lámina -> otros nombres con que los pares llaman al mismo punto.
SINONIMOS = {
    "supra renal": ["suprarrenal", "suprarrenales", "zona suprarrenal"],
    "deltoide": ["deltoides"],
    "gemelo": ["gemelos"],
    "testiculo": ["testiculos"],
    "rinon": ["rinones"],
    "costo hepatico": ["costohepatico"],
    "cabeza de pancreas": ["cabeza pancreas", "cabeza del pancreas"],
    "cola de pancreas": ["cola del pancreas"],
    "cuerpo de pancreas": ["cuerpo del pancreas"],
    "conducto de pancreas": ["conducto pancreas", "conducto del pancreas"],
    "conducto de vesicula": ["conducto vesicula", "conducto de la vesicula"],
    "aquiles superior": ["aquiles alto"],
    "aquiles inferior": ["aquiles bajo"],
    "supra popliteo": ["suprapopliteo"],
    "hueco popliteo": ["popliteo"],
    "glandula salivar": ["salivar"],
    "capsula glisson": ["capsula de glisson"],
    "hiato esofagico": ["hiato del esofago"],
    "cervical 2": ["axis"],
    "angulo": ["angulo gonion", "angulo mandibular"],
    "bulbo": ["bulbo raquideo"],
    "hipofisis": ["adenohipofisis"],
    "coronaria": ["coronarias"],
    "colon ascendente": ["ascendente"],
    "pomulo": ["malar"],
    "esternocleidomastoideo": ["ecm"],
    "interciliar": ["intercilliar"],
    "uretero": ["ureteros", "ureter"],
    "postpineal": ["post pineal"],
    "ojo": ["ojos"],
    "muneca": ["muneca anterior"],
    "mediastino": ["mediastino superior"],
    "trompa": ["trompa de falopio"],
    "ovario": ["ovarios"],
    "ciatico": ["ciatica"],
    "clavicula media": ["clavicula"],
    "hueco de la garganta": ["garganta", "hueco de garganta", "hueco garganta"],
    "frontal": ["frente"],
    "femoral": ["vena femoral"],
    "cervical 1": ["atlas", "primera cervical", "cervical 1ª"],
    # En el manual (pág. 46) es un solo punto: «Cervical 7 – Dorsal 1».
    "cervical 7": ["dorsal 1", "dorsal 1ª"],
    "lobulo posterior del higado": ["higado lobulo posterior", "lobulo posterior higado"],
}

ORDINAL_PALABRA = {
    "primera": 1, "segunda": 2, "tercera": 3, "cuarta": 4, "quinta": 5,
    "sexta": 6, "septima": 7, "octava": 8, "novena": 9, "decima": 10,
}
COLUMNA = r"(cervical|dorsal|lumbar|sacro|coxis)"


def norm(s: str) -> str:
    """Igual que normAtlas() en rastreo.html (sin quitar 'ras', que no aparece en archivos)."""
    s = "".join(c for c in unicodedata.normalize("NFD", s) if not (0x300 <= ord(c) <= 0x36F))
    s = re.sub(r"[-–—/_]", " ", s.lower())
    return re.sub(r"\s+", " ", s).strip()


def split_lado(key: str) -> tuple[str, str]:
    m = re.match(rf"^(.*?)\s*\b{LADOS}$", key)
    return (m.group(1).strip(), m.group(2)) if m else (key, "")


def variantes_base(base: str) -> set[str]:
    """Nombres equivalentes de un punto, sin el lado."""
    out = {base}
    # Vértebras: «dorsal 2da» -> «dorsal 2» y «dorsal 2ª»; «cervical 2da axis» -> «cervical 2»
    m = re.match(rf"^{COLUMNA} (\d+)(?:era|ra|da|ta|ma|na|va|a|o|t)?(?: axis)?$", base)
    if m:
        out |= {f"{m.group(1)} {m.group(2)}", f"{m.group(1)} {m.group(2)}ª"}
    # «cuarta lumbar» -> «lumbar 4»
    m = re.match(rf"^(\w+) {COLUMNA}$", base)
    if m and m.group(1) in ORDINAL_PALABRA:
        n = ORDINAL_PALABRA[m.group(1)]
        out |= {f"{m.group(2)} {n}", f"{m.group(2)} {n}ª"}
    for b in list(out):
        out |= set(SINONIMOS.get(b, []))
    return out


def con_lado(base: str, lado: str) -> set[str]:
    if not lado:
        return {base}
    raiz = lado[:-1]
    # El par puede escribir el lado en masculino o femenino; rastreo prueba ambos,
    # pero se publican los dos para que el empate no dependa de eso.
    return {f"{base} {raiz}o", f"{base} {raiz}a"}


def main() -> None:
    files = sorted(p for p in ATLAS_DIR.iterdir() if p.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp"})
    index: dict[str, str] = {}
    alias_count = 0

    def put(key: str, url: str, original: bool = False) -> None:
        nonlocal alias_count
        if key in index and index[key] != url:
            if original:
                index[key] = url  # el nombre real del archivo manda sobre un alias
            return
        if key not in index and not original:
            alias_count += 1
        index[key] = url

    # 1) Nombres reales de archivo primero
    for p in files:
        put(norm(p.stem), URL_PREFIX + p.name, original=True)

    # 2) Equivalencias
    for p in files:
        url = URL_PREFIX + p.name
        key = norm(p.stem)
        fixed = key
        for pat, rep in TYPOS.items():
            fixed = re.sub(pat, rep, fixed)
        partes = fixed.split(" ")
        mitad = len(partes) // 2
        bipolar = len(partes) % 2 == 0 and partes[:mitad] == partes[mitad:]
        if bipolar:  # lámina de doble polaridad «X X»
            for v in variantes_base(" ".join(partes[:mitad])):
                put(f"{v} {v}", url)
            continue
        base, lado = split_lado(fixed)
        for v in variantes_base(base):
            for k in con_lado(v, lado):
                put(k, url)

    OUT.write_text(json.dumps(dict(sorted(index.items())), ensure_ascii=False, indent=0) + "\n", encoding="utf-8")
    print(f"Láminas: {len(files)} · claves publicadas: {len(index)} (equivalencias nuevas: {alias_count})")


if __name__ == "__main__":
    main()
