# -*- coding: utf-8 -*-
"""
Motor de Diagnóstico del Iris (Iridología) — servicio.

Recibe la foto del iris del consultor y la lee con el modelo de visión
(google/gemini-3.5-flash vía OpenRouter), anclado SIEMPRE en el método y el mapa
del curso de la ETSEA (ver api/iridologia_kb.py). Flujo guiado por pasos, ojo por
ojo. Respuesta en streaming (SSE), mismo formato que el Cuadro Holos.
"""
from __future__ import annotations

import json
import logging
import os
from typing import Generator

from api.chat_service import _get_client  # cliente OpenRouter/OpenAI ya configurado
from api.iridologia_kb import MAPA_CURSO

logger = logging.getLogger(__name__)

IRIS_SYSTEM_PROMPT = """\
Eres un asistente experto en IRIDOLOGÍA que acompaña a un terapeuta holístico
durante la consulta. Trabajas EXCLUSIVAMENTE con el método del curso de la Escuela
Técnica Superior de Estudios Avanzados (ETSEA) que se te entrega a continuación:
el iris se lee como la esfera de un reloj (12 posiciones horarias) y en 7 zonas
concéntricas, con la banda circular nerviosa autónoma como referencia.

Reglas:
- Observa ÚNICAMENTE la foto del iris que se te da y descríbela con honestidad.
  Si la imagen no permite ver un signo con claridad, dilo; no inventes hallazgos.
- Usa SIEMPRE el mapa y el vocabulario del curso (lagunas, criptas, anillos
  nerviosos, radios solares, pigmentos, rosario linfático, banda autónoma,
  constitución por densidad en 5 clases, diátesis). Nombra el órgano/sistema que
  proyecta cada posición horaria según el iris que estés leyendo (der./izq.).
- Recuerda qué órganos se ven en un solo iris (hígado/vesícula/apéndice = derecho;
  corazón/bazo/recto = izquierdo) y qué se ve en ambos (riñón y piernas a las 6,
  cerebro a las 12).
- Es un diagnóstico iridológico de TERRENO y TENDENCIAS. Cierra siempre con una
  línea breve: "Es una valoración de terreno; no sustituye valoración médica."
- Escribe en Markdown claro, con encabezados y viñetas, directo y útil en consulta.
- No recetas fármacos ni prometes curar; sugiere orientaciones de hábito/estilo de
  vida coherentes con la terapia holística cuando aporte.

MAPA Y MÉTODO DEL CURSO (tu única referencia):
""" + MAPA_CURSO

# Instrucciones por paso del flujo guiado.
_PASOS = {
    "calidad": (
        "PASO — CALIDAD DE LA FOTO. Evalúa si la imagen sirve para una lectura "
        "iridológica: ¿se ve el iris completo, enfocado, con luz suficiente y sin "
        "reflejos que tapen zonas? Responde APTA o NO APTA y, si no lo es, da 2-3 "
        "indicaciones concretas para repetir la foto (acercamiento, luz lateral/"
        "tangencial, enfoque, limpiar reflejo). No hagas aún la lectura clínica."
    ),
    "constitucion": (
        "PASO — CONSTITUCIÓN Y COLOR. A partir del color base y la densidad/trama "
        "de las fibras, clasifica la constitución en las 5 clases del curso "
        "(superior→mala), el temperamento por color (linfático/biliar-hematógeno) y "
        "cualquier diátesis o signo de borde (borde-costra, manchas psóricas). "
        "Explica qué dice eso de la fuerza vital y la resistencia."
    ),
    "zonas": (
        "PASO — LECTURA POR ZONAS (RELOJ). Recorre el iris indicado como la esfera "
        "de un reloj, sector por sector. Para cada hora/zona donde veas un signo, "
        "di: posición horaria → órgano/sistema que proyecta (según el mapa de ESTE "
        "iris) → signo observado (laguna, cripta, anillo, radio, pigmento, sombreado) "
        "→ qué sugiere (debilidad, tensión, toxemia, hipofunción). Empieza por la "
        "banda nerviosa autónoma y la zona gastrointestinal."
    ),
    "sintesis": (
        "PASO — SÍNTESIS. Reúne los hallazgos en una valoración de terreno: sistemas "
        "más comprometidos, tendencias constitucionales, prioridades, y orientaciones "
        "de hábito/estilo de vida coherentes con la terapia holística. Numera las "
        "prioridades."
    ),
    "completo": (
        "Haz una lectura completa y guiada de este iris: 1) calidad de la foto, "
        "2) constitución y color, 3) lectura por zonas del reloj con el órgano de "
        "cada sector, 4) síntesis de terreno con prioridades. Usa encabezados."
    ),
}


def _paso_instr(paso: str) -> str:
    return _PASOS.get((paso or "completo").strip().lower(), _PASOS["completo"])


def stream_iris(
    image_url: str,
    ojo: str = "derecho",
    paso: str = "completo",
    nota: str = "",
    lang: str = "es",
) -> Generator[str, None, None]:
    """Lee la foto del iris en streaming (SSE). `image_url` es un data URL
    (data:image/...;base64,....). `ojo` = 'derecho' | 'izquierdo'. `paso` guía la
    etapa. Formato: `data: {"text": "..."}` y cierre `data: [DONE]`."""
    client = _get_client()
    if client is None:
        yield f"data: {json.dumps({'text': '⚠️ Motor no configurado.'})}\n\n"
        yield "data: [DONE]\n\n"
        return
    if not image_url or "base64," not in image_url:
        yield f"data: {json.dumps({'text': '⚠️ No llegó la foto del iris. Súbela de nuevo.'})}\n\n"
        yield "data: [DONE]\n\n"
        return

    ojo_eff = "izquierdo" if str(ojo).strip().lower().startswith("izq") else "derecho"
    texto_usuario = (
        "Lee este IRIS " + ojo_eff.upper() + " (del lado " + ojo_eff + " del cuerpo). "
        + _paso_instr(paso)
    )
    if nota and nota.strip():
        texto_usuario += "\n\nContexto del consultor (síntomas/foco): " + nota.strip()
    if lang in ("en", "pt"):
        texto_usuario += "\n\n(Responde en " + ("inglés" if lang == "en" else "portugués") + ".)"

    messages = [
        {"role": "system", "content": IRIS_SYSTEM_PROMPT},
        {
            "role": "user",
            "content": [
                {"type": "text", "text": texto_usuario},
                {"type": "image_url", "image_url": {"url": image_url}},
            ],
        },
    ]
    try:
        iris_model = os.getenv("IRIS_MODEL", "").strip() or "google/gemini-3.5-flash"
        stream = client.chat.completions.create(
            model=iris_model,
            messages=messages,
            max_tokens=int(os.getenv("IRIS_MAX_TOKENS", "3000")),
            temperature=0.3,
            stream=True,
            timeout=float(os.getenv("IRIS_TIMEOUT_SECONDS", "120")),
        )
        got = False
        for chunk in stream:
            delta = chunk.choices[0].delta.content if chunk.choices else None
            if delta:
                got = True
                yield f"data: {json.dumps({'text': delta}, ensure_ascii=False)}\n\n"
        if not got:
            yield f"data: {json.dumps({'text': '⚠️ El motor no devolvió lectura. Intenta con otra foto.'})}\n\n"
    except Exception as exc:
        logger.error("Error en stream_iris: %s", exc)
        _err = json.dumps({"text": "\n\n⚠️ El motor tardó demasiado o falló al leer el iris. Intenta de nuevo."})
        yield f"data: {_err}\n\n"
    yield "data: [DONE]\n\n"


__all__ = ["stream_iris", "IRIS_SYSTEM_PROMPT"]
