# Atlas Biomagnético · Especificación de láminas nuevas

Fuente de las ubicaciones: manual **HoloBiomagnetismo Parte 1 (Alejandro Lavín)**, láminas anatómicas
págs. 39–57 (`data/tablas_images/pares_biomagneticos/maps_landscape/map_p00XX.jpg`).
Estilo: las 237 láminas de `data/pair_visuals/atlas/`.

## 1. Qué hace cada lámina en la app

En **Rastreo**, cada par se muestra con una lámina por punto:

| Posición en el par | Imán | Archivo que busca la app |
|---|---|---|
| 1.er punto | NEGRO, negativo (−) | `<punto>_derecho` (o `_derecha`) |
| 2.º punto | ROJO, positivo (+) | `<punto>_izquierdo` (o `_izquierda`) |
| Par «X – X» (mismo punto dos veces) | DOBLE POLARIDAD (+/−) | `<punto>_<punto>` |

En los archivos, «derecho/izquierdo» quiere decir **qué imán lleva** (negro o rojo).
En los puntos de un solo lado del cuerpo coincide con el lado anatómico, porque en el
manual el imán negro va del lado DERECHO de la persona y el rojo del IZQUIERDO.
En los puntos de la línea media (útero, timo, pineal…) **no** indica un lado del cuerpo:
el punto va donde lo marca el manual y solo cambia el color del imán. Ejemplos que ya
existen: `bazo_derecho` (bazo en su sitio, imán negro), `vagina_izquierda` (vagina al
centro, imán rojo) y `rinon_rinon` (imán de doble polaridad).

## 2. Cómo se leen los círculos del manual

- **Círculo negro con número**: posición del imán negro (−).
- **Círculo rojo con número**: posición del imán rojo (+).
- **Círculo con aro (gris/rojo)**: punto donde va el imán de **doble polaridad**.
  Coincide con las láminas «X X» que ya tiene el atlas: `pleura_pleura`,
  `parietal_parietal`, `corazon_corazon`, `esofago_esofago`.
  *(Confirmado por Gerry el 30 nov.)* En los puntos que solo tienen círculo con aro
  (timo, pineal, hipófisis), el imán negro y el rojo van en ese mismo lugar.
  Si el punto tiene círculo con aro **y** un círculo rojo (p. ej. Bulbo, pág. 41), el aro marca
  el imán **negro** y el rojo va en su propio círculo *(confirmado por Gerry el 30 nov)*.
  Regla general que se siguió después: **el aro ocupa el color que falta**. Si hay negro y aro
  (Lengua, Pómulo, Esternocleidomastoideo, Parótida), el aro es el rojo.
- Ojo con `point_to_maps.json`: su `map_bloque` es la página del **bloque** al que pertenece el
  par, no la página donde está dibujado el punto. La página real se toma de la leyenda del manual.

## 3. Reglas de diseño (iguales a las del atlas)

- Horizontal. A la izquierda, foto realista de estudio con la anatomía translúcida
  encima. A la derecha, panel blanco.
- Un solo marcador en la foto: círculo negro con «−», rojo con «+» o mitad rojo y mitad negro.
- Panel: TÍTULO; «UBICACIÓN:»; «INSTRUCCIÓN:» («Colocar el imán NEGRO (−) / ROJO (+) /
  de DOBLE POLARIDAD en esta zona.»); «FUNCIÓN:».
- Título de los puntos de línea media: solo el nombre del punto («ÚTERO», como «VAGINA» o «BAZO»).
- La ubicación se toma del manual, no se inventa. A ChatGPT se le adjunta la página
  del manual como referencia de posición y dos láminas del atlas como referencia de estilo.

## 4. Láminas de prueba

### Útero · manual pág. 54 «Pelvis femenina y periné», punto 1
En el manual, los dos imanes van **sobre la línea media, justo encima del pubis**: el negro
arriba y el rojo inmediatamente debajo. No van hacia ningún lado.

| Archivo | Imán | Posición | Usos en pares |
|---|---|---|---|
| `utero_izquierdo` | ROJO (+) | línea media, sobre el pubis (posición roja, la de abajo) | 25 |
| `utero_derecho` | NEGRO (−) | línea media, sobre el pubis (posición negra, la de arriba) | 7 |

### Timo · manual pág. 47 «Tórax», punto 6
Un solo círculo **con aro**, sobre el **esternón, en la línea media**, debajo del mango
del esternón (4) y del mediastino (5) y encima del punto Esternón (7).

| Archivo | Imán | Posición | Usos en pares |
|---|---|---|---|
| `timo_izquierdo` | ROJO (+) | esternón, línea media, a la altura del punto 6 | 20 |
| `timo_derecho` | NEGRO (−) | igual | 15 |
| `timo_timo` | DOBLE POLARIDAD | igual | 1 |

### Pineal · manual pág. 40 «Cráneo – Coronilla», punto 2
Un solo círculo **con aro**, en la **coronilla, en la línea media**, entre Prepineal (1,
hacia la frente) y Postpineal (3, hacia la nuca). Vista desde arriba de la cabeza.

| Archivo | Imán | Posición | Usos en pares |
|---|---|---|---|
| `pineal_derecho` | NEGRO (−) | coronilla, línea media, punto 2 | 17 |
| `pineal_izquierdo` | ROJO (+) | igual | 5 |
| `pineal_pineal` | DOBLE POLARIDAD | igual | 1 |

## 5. Estado

| Lámina | Estado |
|---|---|
| `utero_izquierdo` | Publicada (30 nov). 2.º intento |
| `utero_derecho` | Publicada (30 nov). 2.º intento: el ícono de instrucción salía con «+» |
| `timo_izquierdo`, `timo_derecho`, `timo_timo` | Publicadas (30 nov) |
| `pineal_derecho` | Publicada (30 nov). 2.º intento |
| `pineal_izquierdo` | Publicada (30 nov). 2.º intento: el imán salía hacia la nuca |
| `pineal_pineal` | Publicada (30 nov) |
| `hipofisis_derecho` / `_izquierdo` | Publicadas (30 nov). Pág. 43, círculo con aro 2. La roja, 2.º intento (salía en el Tálamo) |
| `tiroides_derecho` / `_izquierdo` | Publicadas (30 nov). Pág. 45, punto 5. La izquierda, 2.º intento (gemela de la derecha) |
| `cerebelo_derecho` / `_izquierdo` | Publicadas (30 nov). Pág. 41, punto 4. El izquierdo, 2.º intento (gemelo del derecho) |
| `bulbo_derecho` / `_izquierdo` | Publicadas (30 nov). Pág. 41, punto 1: negro en el aro, rojo debajo |
| `recto_derecho` / `_izquierdo` | Publicadas (30 nov). Pág. 53, punto 8 |
| `vejiga_izquierda` | Publicada (30 nov). Gemela de `vejiga_derecha` |

ChatGPT a veces entrega 4:3 en lugar de 3:2: `formato_lamina_atlas.sh` deja 1000 px de ancho sin
deformar (1000×667 o 1000×750, las dos medidas que ya usa el atlas). Para variar solo el imán de una
lámina aprobada, lo más fiable es adjuntar esa lámina y pedir «copia idéntica cambiando solo…».

Cómo se hacen: en ChatGPT, un chat nuevo por lámina, con las 2 láminas de estilo y la página
del manual adjuntas, en ese orden, y el texto que arma `armar_prompt()` en
`scripts/generar_laminas_atlas.py`. Se revisa la posición contra el manual, se convierte con
`scripts/formato_lamina_atlas.sh` (JPG de 1000×667), se copia a `data/pair_visuals/atlas/` y se
corre `scripts/build_atlas_index.py`. En zonas íntimas, usar short deportivo y no ropa
interior: ChatGPT rechaza las ediciones con ropa interior.

## 6. Pendiente de confirmar por alguien del área

1. ~~¿El círculo con aro del manual es el imán de doble polaridad?~~ Sí (confirmado).
2. Los textos de «FUNCIÓN»: ¿se toman de algún material de Holo o se redactan aparte?

## 7. Lotes 3 a 7 (30 nov): cabeza, cuello, tronco y extremidades

Todos los puntos del manual con 2 o más usos en pares. Método: una lámina **madre** nueva por
punto (estilo del atlas + página del manual) y su **gemela** (reflejo o cambio de color) hecha a
partir de la madre aprobada, para que el par quede con la misma persona y el mismo encuadre.
Cada lámina se revisó contra la página del manual antes de publicarla.

Correcciones hechas en la revisión (se rehicieron): imán en el punto vecino (útero, hipófisis,
uretra), lado o posición (pineal roja, tiroides izquierda, postpineal), ícono «+» en lámina negra
(útero negro, trompa), faltas de ortografía generadas por ChatGPT («altá», «NEOO») y proporción
demasiado alargada (esternocleidomastoideo).

**Para revisar por alguien del área:** `uretra_derecho` / `uretra_izquierdo` (el imán queda algo más
abajo que en el manual), los textos de FUNCIÓN (redactados de forma general) y `paratiroides_*`,
`angina_*`, `lengua_*` (el imán queda en el borde de la mandíbula, como en el manual).

### No se generaron (quedan pendientes)

| Punto | Usos | Por qué |
|---|---|---|
| Riñón contralateral / mismo lado / ipsilateral / homolat | ~40 | El lado depende del otro punto del par |
| Páncreas (sin especificar) | 19 | No dice si es cabeza, cuerpo o cola |
| Ano, próstata, pene | ~22 | El manual los marca en el periné; no hay forma digna y precisa de generarlos |
| Vena porta, ombligo, yeyuno, bronquio, mama, cerebro… | ~25 | No aparecen en ninguna leyenda del manual |
| Dental RAS, Cervicales, Lumbares | ~20 | Son barridos (RAS); Rastreo ya muestra el mapa de espalda/cuello |
| Temporal, sien, coxis, uretra «doble» | ~11 | El manual no marca dónde va el imán de doble polaridad |

## 8. Lote 8 (1 dic): láminas «X – X» y puntos de un solo uso

Solo se tomaron puntos que aparecen en la **imagen** de la leyenda del manual. La lista
`ATLAS_POINT_PAGE_LABELS` de `api/pair_visual_engine.py` trae nombres que no están en las páginas
(p. ej. Vena Porta en la pág. 49), así que cada punto se comprobó contra la imagen.

- **Láminas de doble polaridad «X – X»** de puntos que ya tenían lámina: gemela de la lámina negra
  (o de la roja si no hay negra), con el imán de doble polaridad en el mismo lugar, como
  `parietal_parietal` y `braquial_braquial`. Título «X – X».
- **«Dorsal 1»** es el mismo punto que «Cervical 7» (pág. 46, «Cervical 7 – Dorsal 1»): se resolvió
  como sinónimo en `build_atlas_index.py`.
- **Madres nuevas** (generadas y aprobadas el 1 dic, con sus gemelas izquierda y «X – X»): pectoral, carina,
  axila, tráquea, condral, mango del esternón, costilla 7, piso orbital, nariz, canto, párpado,
  mentón, lacrimal, craneal, comisura, trocánter menor, suprapúbico, pudendo, cuerpo cavernoso,
  polo, seno frontal, rama mandibular, quiasma, polígono de Willis, frontoparietal, tibia, peroné,
  empeine, rótula, aductor menor, planta, radio, cúbito, muñeca posterior, dorsal 6, cuadrado,
  cisura media, cisura de Silvio, interilíaco y mesenterio.
- **No se generan:** vena porta, ganglios mesentéricos, retronasal, fémur, tobillo, talón, tríceps,
  nuca (no están en la leyenda del manual); seno auriculoventricular negro e interilíaco rojo (el
  manual solo marca el otro color).

**Para revisar por alguien del área:** en varias láminas «X – X» vistas de frente, el círculo partido
se dibuja «+ −» (rojo a la izquierda de la imagen, que es el lado derecho de la persona), aunque el
texto dice que el rojo va del lado izquierdo. ChatGPT no siempre sigue esa instrucción; también pasa
en láminas originales como `parietal_parietal`.

**Resultado del lote 8 (1 dic):** 126 láminas nuevas publicadas (90 + 34 + 2). El atlas tiene 498
láminas y 1246 claves; 828 de 1404 pares tienen las dos láminas en el atlas (antes 709). Rastreo
carga `atlas_index.json?v=9`.

- **Rechazadas y rehechas:** Frontal izquierdo (la FUNCIÓN decía «derecho»), Amígdala cerebral –
  Amígdala cerebral (título incompleto) y Lumbar 2, Dorsal 2 y Aquiles bajo «X – X» (ChatGPT pasó el
  imán al lado contrario de la madre). Para esto `generar_laminas_atlas.py` acepta en las gemelas
  `punto` (fija el lado con palabras también en los cambios de color) y `funcion` (cambia el texto de
  FUNCIÓN).
- **Zonas íntimas:** Vagina – Vagina y Testículo – Testículo no salían (ChatGPT no devolvía imagen
  o la rechazaba por normas de contenido). Se rehicieron con la persona cubierta por el short negro
  opaco, transparencia anatómica mínima y el imán encima de la tela (campo `nota` de la ficha).
  Testículo no admite copiar su madre (muestra el pene translúcido), así que se hizo a partir de
  `pudendo_pudendo` con un prompt propio.

## 9. Lote 12 (1–2 dic): todo lo que faltaba y pares nuevos en el menú

**Menú de Rastreo:** se agregaron a `data/biomagnetic_pairs_db.json` los pares «X – X» que tenían
lámina pero no estaban en el menú: Trompa – Trompa (Pelvis › Sexo › Fémina B), Supraciliar –
Supraciliar (Cabeza › Frente › Frente Baja) y Frontal – Frontal (Cabeza › Frente › Frente Alta).
Total: 1407 pares. Los conteos del mapa (Cabeza 225, Pelvis 173) se actualizaron en los 3 idiomas.

**Sinónimos aproximados** (`SINONIMOS_APROX` en `build_atlas_index.py`, a pedido de Gerry): nombres
relativos o con texto extra que traen los pares usan la lámina del punto base. Ejemplos: «riñón
contralateral / mismo lado / ipsilateral» → Riñón; «corazón amargura» → Corazón; «bazo vertical» →
Bazo; «omóplato» → Escápula; «ulna» → Cúbito; «ingle», «triángulo de Scarpa» → Nervio femoral;
«articulación sacroilíaca» → Hoyuelo del glúteo; «tallo cerebral», «base de cráneo» → Bulbo. Son
aproximaciones: **revisar con alguien del área** y quitar las que no apliquen.

**Madres nuevas sin respaldo en la leyenda del manual** (ubicación tomada de la anatomía y la práctica
habitual; **revisar con alguien del área**): Vena porta, Mastoides, Ano, Próstata, Pene (cubiertos con
el short), Cervicales, Lumbares y Dorsales (recorrido de la columna), Ombligo, Cáliz renal, Yeyuno,
Talón, Dedo pulgar, Dedo anular, Bronquio, Mama, Lumbar 5, Hoyuelo del glúteo, Seno
auriculoventricular, Vena mesentérica, Ganglios mesentéricos, Costo diafragmático, Línea arcuata,
Nervio femoral, Cabeza de fémur, Colon sigmoides, Glúteo medio, Costilla 1, Aorta, Plexo axilar, Cola
de caballo, Dental, Maxilar, Retronasal, Tobillo, Tríceps y Nuca. Se hicieron con el tipo de cambio
`mover` de `generar_laminas_atlas.py`: copia una lámina aprobada de la misma zona y mueve el imán.
Páncreas a secas usa la lámina del cuerpo del páncreas.

**No llevan lámina** (no son un lugar del cuerpo): nombres de microorganismos (Bordetella,
Pneumocystis, Herpes 2…), emociones (Depresión, Ira explosiva…) e indicaciones genéricas (Dolor,
Cicatriz, Punto trauma, Articulación dolorosa, Lunar, Hemangioma).

**Resultado del lote 12 (1 dic, noche):** 50 láminas publicadas (índice v=10, 568 láminas, 1115/1407
pares con las dos láminas en el atlas). Dedo pulgar y Dedo anular van en el **pie**, igual que la
lámina de Dedo medio del manual. Se rehacen en el lote 13: Contraciego doble (texto), Arco cigomático
doble, Cáliz renal, Lumbar 5 y Hoyuelo del glúteo (salieron del lado equivocado), Atlas izquierdo
(texto) y Dedo pulgar (decía «mano»); Plexo axilar y Dental fallaron en ChatGPT.

**Lote 13:** gemelas de las madres aprobadas: rojo en el mismo lugar para línea media u órgano de un
solo lado (Ano, Próstata, Pene, Ombligo, Lumbares, Dorsales, Yeyuno, Ganglios mesentéricos, Aorta),
espejo al lado izquierdo para puntos bilaterales (Mastoides, Costo diafragmático, Mama, Nervio femoral,
Maxilar, Dedo anular, Talón) y doble polaridad para todos los pares «X – X» que los piden.

**Resultado del lote 13 (1 dic, noche):** 40 láminas publicadas (índice v=11, 608 láminas,
1223/1407 pares con las dos láminas en el atlas). Las gemelas «espejo» copiaban el texto del lado
derecho: ahora cada ficha espejo lleva su propia `ubicacion` del lado izquierdo y una nota que prohíbe
«derecho». Se rehacen en el lote 14 junto con las gemelas de Lumbar 5, Hoyuelo del glúteo, Cáliz renal,
Plexo axilar, Dental y Dedo pulgar.

**Resultado del lote 14 (1 dic, noche):** las 20 láminas aprobadas (gemelas izquierdas con su texto
corregido y gemelas de Lumbar 5, Hoyuelo del glúteo, Cáliz renal, Plexo axilar, Dental y Dedo
pulgar). Sinónimos nuevos para erratas y variantes: antecuerno, temporoccipital, suprapopleo (exactos)
y, como aproximación a revisar, oreja / conducto oído / canal auditivo → Oído, pezón → Mama,
parietales / parietal posterior → Parietal, mediastino inferior → Mediastino, rama mandibular lateral →
Rama mandibular, infraaxilar / retro axilar → Axila. Índice v=12: 628 láminas; 1243/1407 pares con
las dos láminas.

**Lote 15 (2 dic, madrugada):** 17 madres nuevas de puntos sin lámina, ubicadas por anatomía (**revisar
con alguien del área**): Xifoides, Hioides, Epiglotis, Tabique nasal, Unguis, Seno etmoidal, Seno
esfenoidal, Adenoides, Epiclavio, Costilla falsa, Gracilis superior, Prominencia occipital, Cisura
lambda, Cuerpo calloso, Cuarto ventrículo, Puente de Varolio e Hipocampo (Corona se rehace).
Sinónimos aproximados nuevos: seno nasal / paranasal → Hueco maxilar, yunque → Oído, área visual →
Occipital, carótica yugular → Carótida, amígdala → Angina (amígdalas de la garganta; en «Tálamo –
Amígdala» quizá sea la amígdala cerebral), alvéolo → Pulmón, epoglotis → Epiglotis, apéndice xifoides →
Xifoides, coronilla → Corona. Índice v=13: 645 láminas; 1254/1407 pares con las dos láminas.

**Sin lámina por ahora** (nombre poco claro, hace falta alguien del área): Prepolo, Antepolo, Borde
calloso, Tallo parietal, Glándula palatina, Capitis, Nudo, Staquibraquis, Plexo dorsal, Afin, Presin,
Agujero, Pasciano, Ecuador, Suprasensorial, Corteza, Percepción, Gen, Cola de mandibular, Pecho.

**Lote 16 (2 dic):** primeras 7 gemelas publicadas (Prominencia occipital, Tabique nasal, Puente de
Varolio y Xifoides en rojo; Gracilis superior y Costilla falsa izquierdas; Xifoides doble). El cupo
de imágenes se agotó; el resto del lote (12 dobles y Corona) sigue cuando se libere. Índice v=14.
Al liberarse el cupo (2 dic, noche) se aprobaron las 12 dobles (Unguis, Senos etmoidal y esfenoidal,
Hipocampo, Hioides, Epiclavio, Cuerpo calloso, Cisura lambda, Adenoides, Hueco maxilar, Ante cuerno) y
Corona rehecha, ahora con el círculo al centro de la coronilla.

**Lote 17 (2 dic, noche):** 11 madres nuevas de músculos, plexos y huesos del pie (**revisar con
alguien del área**): Acromion, Plexo lumbar, Psoas ilíaco, Semimembranoso, Aductor, Sartorio, Ligamento
externo de rodilla, Arco del pie, Metatarso, Tarso y Canal medular. Psoas ilíaco (salió de espalda y
del lado izquierdo) y Arco del pie (quedó en el empeine) se rehicieron y quedaron bien. Sinónimos
exactos nuevos: acromium → Acromion, músculo psoasilíaco → Psoas ilíaco. Aproximaciones nuevas a
revisar: espiclavia / entre clavícula y cuello → Epiclavio, latisimus → Dorsal ancho, 4ª lumbar →
Cuarta lumbar, pelvis hueso pélvico → Pelvis, espina ilíaca posterior → Hoyuelo del glúteo, rama
isquion → Isquion, retrotensor de la fascia lata → Tensor fascia lata, costillas 1 al 12 → Costal,
cérvico útero → Útero, contracrago → Oído, punta escápula → Escápula, tendón tríceps → Tríceps, plexo rodilla → Hueco poplíteo.

**Lote 18 (2 dic, noche):** gemelas de las madres del lote 17 que piden los pares (dobles de Tarso,
Semimembranoso, Plexo lumbar, Psoas ilíaco, Metatarso, Dorsal ancho, Canal medular, Arco del pie,
Aductor y Acromion; Sartorio izquierdo). Las 11 aprobadas. Índice v=15: 686 láminas; 1299/1407 pares
con las dos láminas. Lo que falta son sobre todo patógenos, emociones, etiquetas genéricas («punto
trauma», «cicatriz», «área de dolor») y los nombres poco claros de arriba.
