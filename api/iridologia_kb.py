# -*- coding: utf-8 -*-
"""
Base de conocimiento del Motor de Diagnóstico del Iris (Iridología).

Fuente: Curso de Iridología — Escuela Técnica Superior de Estudios Avanzados
(ETSEA). Material propiedad de Enrique A. Donovarros Belderrain y Nurit Alonso
Sosa. Módulos: Metodología, Anatomía y Fisiología, Iridodiagnosis y Esclerología,
Fundamentos (IntroIrido), Iridología (conocimientos y técnicas), Fotografías,
Láminas y Casos Prácticos.

El mapa topográfico sigue el método del curso: el iris se lee como la esfera de
un reloj (12 posiciones horarias) y en 7 zonas concéntricas desde la pupila
hacia el borde externo. La banda circular nerviosa autónoma, situada a un tercio
de la distancia entre el borde externo y la pupila, es el primer punto de
referencia y separa la zona digestiva interna del resto.

Este texto se inyecta como contexto al modelo de visión para anclar la lectura
en el método del curso (no en iridología genérica). No modificar las posiciones
horarias sin cotejar con los módulos del curso.
"""

# ---------------------------------------------------------------------------
# MAPA_CURSO: referencia en prosa que se inyecta al modelo como grounding.
# ---------------------------------------------------------------------------
MAPA_CURSO = """\
# MAPA TOPOGRÁFICO DEL IRIS — Método del curso (esfera del reloj)

## Zonas concéntricas (de la pupila hacia el borde externo)
El iris se divide en 7 zonas o áreas concéntricas. De dentro hacia fuera:
1. **Zona del estómago**: anillo blanquecino que circunda la pupila.
2. **Zona de los intestinos**: collar alrededor del estómago, hasta la banda
   nerviosa. (Zonas 1–2 = sistema gastrointestinal: ~1/3 interno de la superficie,
   tono más oscuro por acumulación de toxinas.)
3. **Banda circular nerviosa autónoma** (antes "banda simpática"): línea
   concéntrica a 1/3 de la distancia entre borde externo y pupila. Punto de
   referencia clave. Normalmente no toca la pupila. Deformaciones, dientes,
   ensanchamientos y prolongaciones (crestas) hacia un órgano indican alteración
   de ese órgano.
4.–6. Zonas de órganos (corazón, pulmones, hígado, riñón, huesos, glándulas…),
   situados por posición horaria.
7. **Zona externa**: aparato circulatorio (venas, arterias, linfático) y **piel**
   en el borde externo. Aquí aparece el "rosario linfático" (solo en estados
   tóxicos). La piel suele tener el mismo color que esta zona.

## Reloj — IRIS DERECHO (lado derecho del cuerpo)
- **Hígado**: justo debajo de las **8**. (Solo iris derecho.)
- **Vesícula biliar**: junto al hígado, sobre o al lado de la banda nerviosa.
- **Apéndice**: extensión del área intestinal que se acerca al hígado (solo der.).
- **Colon**: colon transverso de la **1** a las **11**; desciende hasta las **5**
  (ciego a las 5). Intestino delgado desde el centro del transverso hasta las 5.
- **Duodeno**: entre la **1 y las 2** (opuesto a la vesícula).
- **Placas de Peyer** (intestino delgado): entre las **2 y las 3**.
- **Pulmón derecho (lóbulos)**: entre las **9 y las 10**.
- **Bronquios**: entre las **2 y las 4**.
- **Tórax**: entre las **8 y las 9**. (Mama/pezón en el punto medio de esa zona.)
- **Tiroides**: entre las **9 y las 10**.
- **Brazo y mano derecha**: a las **8** (cerca del área de la piel).
- **Caja torácica (huesos)**: entre las **9 y las 8**.
- **Hombro derecho**: a las **10**.
- **Escápula**: punto medio entre las **3 y las 4**.
- **Espina dorsal (posterior)**: entre las **5 y las 4½**.
- **Vértebras cervicales**: área de la médula, a las **11**.
- **Parte posterior de la cabeza**: a las **11**. **Cara**: de las **12 a las 3**.
- **Pelvis**: poco antes de las **7**.
- **Vejiga**: poco antes de las **5**.
- **Sistema reproductor**: Útero/Próstata/Uretra/Vagina a las **5**;
  Ovarios/Testículos a las **7**.

## Reloj — IRIS IZQUIERDO (lado izquierdo del cuerpo)
- **Corazón**: a las **3**, sobre la línea de la banda nerviosa. (Solo iris izq.)
  Aorta justo encima del corazón; plexo solar ligeramente debajo.
- **Bazo**: poco debajo de las **4**. (Solo iris izquierdo.)
- **Recto**: solo iris izquierdo (prolongación en radio hasta la piel / ano).
- **Pulmón izquierdo (2 lóbulos)**: entre las **2 y las 3**.
- **Bronquios**: entre las **8 y las 10**.
- **Tórax**: entre las **3 y las 4**. (Mama/pezón en el punto medio.)
- **Tiroides**: entre las **2 y la 1**.
- **Brazo y mano izquierda**: a las **4**.
- **Caja torácica (huesos)**: entre las **3 y las 4**.
- **Hombro izquierdo**: a las **2**.
- **Escápula**: punto medio entre las **8 y las 9**.
- **Espina dorsal**: entre las **7 y las 8½**.
- **Vértebras cervicales**: área de la médula, a la **1**.
- **Parte superior de la cabeza / cráneo**: hacia la **1** / zona de las **12**.
- **Cara**: entre las **9 y las 12**.
- **Pelvis**: un poco por encima de las **5**.
- **Vejiga**: poco después de las **6**.
- **Sistema reproductor**: Útero/Próstata/Uretra/Vagina a las **7**;
  Ovarios/Testículos a las **5**.

## Ambos iris / zona central
- **Riñón**: a las **6** (ambos ojos). Suprarrenales en el área del riñón, cerca
  de la banda nerviosa.
- **Piernas** (muslo, rodilla, pie): a las **6** (ambos).
- **Cerebro**: a las **12** (central, ambos). Parte sensorial poco después de las
  12 en el iris izquierdo y poco antes en el derecho. Centro de la animación/vida
  a las 12. La médula se refleja dentro del área cerebral.
- **Glándulas pituitaria y pineal**: contiguas a la banda nerviosa, en la línea
  de las **12** (inmediatamente fuera de ella).
- **Páncreas**: dentro de la zona gastrointestinal, lado opuesto a ovarios/testículos.

## Signos a leer en el iris (método del curso)
- **Lagunas / criptas**: huecos o líneas oscuras donde las fibras se separan;
  debilidad o lesión del órgano de esa zona (según profundidad: funcional →
  degenerativa).
- **Anillo nervioso (de contracción/tensión)**: surcos concéntricos; tensión,
  irritabilidad, estrés del órgano/sector (p. ej. anillo estomacal).
- **Radios solares**: líneas que parten de la pupila y perforan la banda nerviosa
  hacia la periferia; debilidad (a veces hereditaria), toxinas, foco intestinal.
- **Banda nerviosa autónoma**: su forma, dientes, ensanchamientos y prolongaciones
  hacia un órgano señalan el estado de ese órgano y del sistema nervioso.
- **Pigmentos / manchas** (pardo herrumbroso, negras): toxemia, parásitos
  (manchas negras en zona intestinal = inactividad/retención), compromiso
  hepático o medicamentoso.
- **Tonalidad / sombreado**: oscurecimiento de un área = acumulación tóxica o
  hipofunción; zona gastrointestinal más oscura al cargarse de toxinas.
- **Rosario linfático** (zona externa): collar de nódulos; congestión linfática,
  solo visible en estados tóxicos.
- **Collarete / borde**: dilatación de áreas (estómago/intestino) = caída de esos
  órganos (ptosis) y debilidad de tejidos.

## Constitución orgánica por DENSIDAD del iris (clasificación del curso)
La densidad y calidad del estroma (trama de fibras + endotelio) expresa la
constitución. El curso usa 5 clases (es convencional; hay una gama continua):
1. **Iris superior (1ª clase)**: color puro y limpio, superficie brillante,
   fibras apretadas, sin signos. Perfección orgánica (rarísima en humanos).
2. **Iris bueno (2ª clase)**: color claro y limpio, superficie densa, solo
   finísimas rayas blanquecinas (visibles con lente). Llegan sanos a edad avanzada.
3. **Iris común (3ª clase)**: color más o menos turbio/mezclado, líneas blancas
   visibles a simple vista (a veces oscuras = subagudo/catarral), fibras densas
   bastante íntegras; a veces anillos nerviosos y corona del simpático. Buena
   salud habitual.
4. **Iris mediano (4ª clase)**: color sucio/manchas, fibras separadas, torcidas o
   rotas, líneas blancas marcadas, abundantes anillos nerviosos. Salud relativa
   solo con higiene; sufren crisis agudas depurativas.
5. **Iris malo (5ª clase)**: color oscuro/sucio, fibras desiguales/rotas con
   signos crónicos y destructivos, lesiones cerradas, anillos múltiples oscuros.
   Pronóstico poco favorable.

De la densidad/categoría se deducen: calidad y cantidad de fuerza vital,
resistencia a la enfermedad, capacidad reactiva a causas lesivas y tratamientos,
tendencia constructiva o destructiva de las crisis, y esperanza de vida.

## Temperamento por color y diátesis (quimismo humoral)
- **Color base**: el azul celeste es el iris de referencia; iris azules/grises =
  temperamento **linfático** (células cromatóforas sin pigmento melánico; el
  estado morboso se traduce en coloraciones blanquecinas/grisáceas). Iris pardos
  o con pigmento = carga **biliar/hematógena**.
- **Diátesis profundas** (perturbación del quimismo humoral): **escrofulosa,
  artrítica, sifilítica**. Se revelan en signos como el **borde-costra / anillo
  costroso** (oscurecimiento del borde externo o área de piel, por supresión de
  erupciones cutáneas; a menudo heredado) y las **manchas psóricas**.
- En las Láminas aparecen tipos combinados (p. ej. "Tetania larvada-mixta",
  "Linfática fibrilar") que describen trama + tendencia.

## Reglas de lectura (metodología del curso)
- Leer como esfera de reloj, con una luz tangencial (no de frente) para ver relieve.
- Los cálculos (renales, biliares) NO se detectan por iridología: el iris refleja
  el estado de la pared del órgano, no su contenido.
- Órganos de un solo lado del cuerpo se reflejan solo en ese iris (hígado/vesícula/
  apéndice = derecho; corazón/bazo/recto = izquierdo).
- Toda lectura es una VALORACIÓN de terreno y tendencias; no sustituye valoración
  médica. (Marco de cumplimiento Holoacademia.)
"""

BANDERAS_ROJAS = """\
## Banderas rojas — derivar SIEMPRE a valoración médica (no interpretar)
Si la nota del consultor o lo que observas sugieren cualquiera de estos, antepón de
forma destacada la recomendación de acudir a valoración médica y NO hagas lectura
interpretativa del signo asociado:
- Dolor agudo, intenso o súbito.
- Síntomas neurológicos (pérdida de fuerza, habla o visión; convulsiones; confusión).
- Embarazo o lactancia.
- Bebés y niños.
- Sangrados, pérdida de peso inexplicada, fiebre persistente.
- Cualquier condición crónica ya diagnosticada que esté empeorando.
Estos casos no son terreno iridológico: son motivo de consulta médica.
"""

__all__ = ["MAPA_CURSO", "BANDERAS_ROJAS"]
