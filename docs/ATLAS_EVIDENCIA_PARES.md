# Atlas: evidencia de ubicación por par (5 dic 2026)

Revisión de los pares del Rastreo que no tenían lámina y de las láminas nuevas hechas «por anatomía», contra las fuentes de la biblioteca y de Internet.

## Fuentes

| Clave | Fuente | Dónde |
|---|---|---|
| Lavín 2021 | Curso Holobiomagnetismo 2021, tabla «Homologación de puntos Biomagnetismo – MTC» (págs. 312‑315) | `data/processed_library/Salud/curso-holobiomagnetismo-2021/sources/` (cerca de la línea 13360 del .txt) |
| Lavín P1 | Curso parte 1, tabla de áreas de Brodmann | `curso-holobiomagnetismo-parte-1/sources/` |
| Lavín P2 | Curso parte 2, tablas de «Puentes terciarios» | `curso-holobiomagnetismo-parte-2/sources/` |
| Cuántico | Biomagnetismo Cuántico, campos `region_cuantico` / `ubicacion` | `data/cuantico_pairs.json` (se cita la página) |
| Guía | Atlas de 336 puntos de Goiz | https://www.guia-biomagnetismo.net/tutorial/puntos.php (y cabeza.php, cuello.php, torso.php, espalda.php, piernas.php, mujer.php) |
| 600 pares | Lista «600 pares» (PDF datelobueno.com) y copia en studocu | Internet |
| MTC | Código del acupunto (estándar OMS) que da la tabla de Lavín | — |

## 1. Cómo quedó la cobertura

- 1407 pares en `data/biomagnetic_pairs_db.json`.
- Antes: 108 pares con algún punto sin lámina.
- Tras la revisión (5 dic): **24**. Los demás se resolvieron con equivalencias en `scripts/build_atlas_index.py` o con la tabla `api/static/atlas_pares_correccion.json`.
- Tras el lote de láminas del 6 dic: **15**. Son los de «Sin evidencia suficiente» (sección 2).

### Tabla de correcciones (`api/static/atlas_pares_correccion.json`)

La usan `rastreo.html`, `rastreo.pt.html` y `rastreo.en.html` en `lookupPairMaps()`. Si el nombre exacto del par está en la tabla, se usan sus `puntos` (negativo, positivo) en vez de partir el nombre por guiones. Un punto que empieza con «~» es una zona variable: se muestra el texto en vez de una lámina.

Qué corrige:

- **Patógeno o emoción capturado como punto.** Se dejó el par del manual. Ejemplos: Laringe–Laringe, Cuello–Cuello, Subclavia–Subclavia, Angina–Angina, Bazo–Bazo, Bazo–Hígado, Bazo–Punta de páncreas (Lavín P2, puentes terciarios), Ano–Ano, Ano–Píloro, Ano–Testículo izquierdo, Ciego–Riñón derecho, Atlas–Píloro, Cervical 1–Píloro, Coronarias–Pulmón, Apéndice–Pleura, Duodeno–Tiroides.
- **Nombres con guion o pegados.** Fronto-parietal, Temporo-occipital, Retro-mastoides, Antecuerno, Carótida Yugular, Coxis Ciático, Coxis Plexo, Atlas Útero, Corona Hipófisis, Complejo Hipófisis, 4ª Lumbar Derecha–Izquierda, Cervical 3‑4.
- **Errores de captura.** Hiporasis → Hipófisis; Duodeno–Vaso → Duodeno–Bazo; Gen → Ombligo (VC8, Lavín 2021); Hueco → Hueco de la garganta; Agujero → Cardias; Glándula Palatina → Angina; 5 + Cáliz → Cáliz renal derecho–Uretra.
- **Presín → Oído.** Cuántico: «sobre el canal auditivo».
- **Zonas variables («~»).** Articulación, Dolor, Lunar, Cicatriz, Úlcera varicosa, los seis Punto Trauma, Cerebro RAS, Par Vacuna, Biomagnetopuntura, Par Nuevo, «Todo el frente» (barrido, Lavín 2021 A–F), Capitis (Guía 72: «cabeza, cuero cabelludo»).
- **Aproximaciones a revisar.** Prepolo y Antepolo se muestran con la lámina de Polo. Evidencia: «Prepolo – AntePolo: atrás del polo (casi polo‑polo), parte anterior de los parietales» (600 pares); Guía 44: Ante polo = «al frente de Polo».

### Equivalencias nuevas en el índice (`scripts/build_atlas_index.py`)

- **Afín = Supra poplíteo.** Guía 287 Afín: «sobre el hueco poplíteo», el mismo lugar que Supra poplíteo (Guía 288).
- **Plexo de rodilla = Rótula/Rodilla.** Guía 295: «área de la rodilla»; Cuántico p. 188: «laterales de rodilla». Antes apuntaba al hueco poplíteo, que es la parte de atrás.

## 2. Pares que siguen sin lámina (15)

### Puntos reales: láminas nuevas (hechas el 6 dic)

Las láminas de esta tabla (9 archivos) ya están en `data/pair_visuals/atlas/`. Se generaron en ChatGPT web con fichas de `data/atlas_laminas_pendientes.json` y se revisaron a ojo una por una.

| Lámina nueva | Evidencia |
|---|---|
| Borde calloso derecho, izquierdo y doble | MTC V6 (Lavín 2021: «Borde calloso caudal V6»); Lavín P1, Brodmann: P1 «Borde calloso +», F12 «Borde calloso −» |
| Nudo doble | MTC IG17 (Lavín 2021) |
| Staquibraquis doble | MTC V54 izquierdo (Lavín 2021) |
| Plexo dorsal doble | Cuántico: «Dorsal 3ª» |
| Pecho doble | «Tercer espacio intercostal» (Guía 137; Cuántico p. 172) |
| Supra poplíteo doble (para «Afin – Afin») | Guía 287‑288: sobre el hueco poplíteo |
| Frontoparietal izquierdo | Gemela de la lámina E8 ya hecha (MTC E8, Lavín 2021) |

### Sin evidencia suficiente: decide Gerry

- **V‑8.** Las fuentes chocan: Cuántico dice «donde voltea escápula»; el acupunto V8 (Luoque) está en la cabeza.
- Tallo parietal (2 pares), Cerebro–Riñón mismo lado, Tálamo–Corteza, Cisura de Silvio–Percepción, Cola de mandibular–Páncreas, Suprasensorial–Hipófisis, Ceja–Sincicial respiratorio, Costilla del mismo lado–Punta baja del corazón, Corazón–Ira explosiva, Micelio intestinal, Cérvico útero–Infección vaginal, 154 + Sacro, Posterior–Posterior. No hay ubicación clara en los manuales ni en la Guía. Varios parecen notas de captura más que puntos («Ira explosiva», «Infección vaginal», «Percepción»).

## 3. Láminas existentes que contradicen la evidencia (rehechas el 6 dic)

Las 11 láminas de esta tabla se rehicieron con la ubicación de la evidencia, con todas sus variantes (derecha, izquierda y doble cuando existen): 23 archivos en total, más los 9 nuevos de la sección 2.

| Lámina | Hoy dice | La evidencia dice |
|---|---|---|
| Unguis | Hueso lagrimal | Las uñas (Guía; Cuántico) |
| Adenoides | Base de la nariz | «Sobre el ángulo de la mandíbula» / «debajo de la barbilla» (Guía; Cuántico) |
| Dedo pulgar | Pie | Mano (Guía 116) |
| Dedo anular | Pie | Mano (Guía 119) |
| Cáliz renal | Hilio del riñón | «Debajo de cada riñón» (Cuántico); MTC V52 |
| Próstata | Arriba del pubis | Periné (MTC VC1; Guía 263) |
| Seno auriculoventricular | 4.º espacio intercostal | «Seno superior del corazón», 2.º espacio intercostal (MTC R25) |
| Retronasal | Línea media, bajo la nariz | En el ala de la nariz |
| Acromion | Punta del hombro | «Músculo de flexión entre hombro y cuello» (Cuántico) |
| Cuarto ventrículo | Nuca, sobre el bulbo | «Detrás de pineal» (Cuántico) |
| Semimembranoso | Atrás del muslo, a media altura | Tres dedos arriba del hueco poplíteo |

Revisar, con menos urgencia: Costo diafragmático (más lateral, MTC B16), Línea arcuata, Dental (MTC VG27, encía superior), Maxilar, Hipocampo («se checa en la nuca»).

## 4. Láminas confirmadas por la evidencia

Epiclavio (P2), Hioides, Bronquio, Aorta, Costilla 1, Yeyuno, Ano (VG1), Pene, Ombligo (VC8), Nervio femoral (Guía 280), Arco del pie, Ligamento externo de rodilla (E35), Aductor (B11), Plexo lumbar, Mastoides (VB12), Lumbar 5, Vena porta, Talón, Tobillo, entre otras.

## Cómo repetir la revisión

Los scripts de apoyo no están en el repo (se corrieron desde una carpeta temporal). Lo que hacen:

- Replican `atlasImageFor()` y la tabla de correcciones sobre los 1407 pares y listan los que quedan sin lámina.
- Comparan el «punto» pedido en `data/atlas_laminas_pendientes.json` con Cuántico y con la tabla MTC de Lavín.

## Anexo: ubicación de los acupuntos citados

Fuente: la ficha de cada punto en Yin Yang House, `https://www.yinyanghouse.com/theory/acupuncturepoints/<código>`. Esa web escribe la vejiga UB, el hígado LV, el riñón KD y el triple calentador TH; ejemplos: `ub6`, `kd25`, `li20`. Tres fichas tienen errores y se corrigieron con meandqi.com:

- VB17: 2,5 cun dentro de la línea del cabello, no 3,5.
- VB22: 4.º espacio intercostal, no 5.º (versión OMS 2008).
- VB9: 0,5 cun detrás de VB8 (la ficha dice GV8 por errata).

B13 (Fushe) no se pudo comprobar contra la OMS.

Los puntos que deciden las láminas de este documento:

| Código | Ubicación | Para qué lámina |
|---|---|---|
| V6 Chengguang | 2,5 cun dentro de la línea del cabello, 1,5 cun lateral a la línea media | Borde calloso |
| V8 Luoque | 5,5 cun dentro de la línea del cabello, 1,5 cun lateral (en la cabeza) | V‑8 (choca con Cuántico) |
| IG17 Tianding | Borde posterior del esternocleidomastoideo, 1 cun bajo IG18 | Nudo |
| V54 Zhibian | 3 cun lateral, a nivel del 4.º agujero sacro | Staquibraquis |
| E8 Touwei | Esquina de la frente, 0,5 cun dentro del cabello, 4,5 cun lateral | Frontoparietal |
| R25 Shencang | 2.º espacio intercostal, 2 cun lateral | Seno auriculoventricular |
| VC1 Huiyin | Centro del periné | Próstata |
| V52 Zhishi | 3 cun lateral, a nivel de L2 | Cáliz renal |
| IG20 Yingxiang | Surco nasolabial, a la altura del ala de la nariz | Retronasal |
| VG27 Duiduan | Unión del labio superior con el filtrum | Dental |
| B16 Fuai | 4 cun lateral, 3 cun sobre el ombligo | Costo diafragmático |
| E16 Yingchuang | 3.er espacio intercostal, 4 cun lateral | Pecho |
| P2 Yunmen | Bajo la clavícula, 6 cun lateral, medial a la coracoides | Epiclavio (confirmada) |
| E35 Dubi | Depresión lateral al ligamento rotuliano | Ligamento externo de rodilla (confirmada) |
| B11 Jimen | 6 cun sobre B10, cara interna del muslo | Aductor (confirmada) |
