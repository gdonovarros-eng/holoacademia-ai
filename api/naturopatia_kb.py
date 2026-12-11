# -*- coding: utf-8 -*-
"""
Complementos de NATUROPATÍA y NUTRICIÓN/DIETÉTICA del Motor de Diagnóstico del
Iris (Iridología).

Fuente: módulos de Naturopatía y de Dietética y Nutrición del Curso de la
Escuela Técnica Superior de Estudios Avanzados (ETSEA) — los mismos CD que
acompañan al curso de Iridología. Tradición higienista (Lezaeta Acharán,
Eduardo Alfonso), fitoterapia por acción, hidroterapia por reacción, flores de
Bach (Edward Bach), oligoterapia del terreno (Menetrier) y medicina china
(órgano–emoción–elemento, reloj de órganos, sabores) + chakras.

Este texto se inyecta como contexto INTERNO del motor para que la sección
"## Hábitos sugeridos" y la lectura de terreno salgan fundamentadas en la
naturopatía y la nutrición del propio curso, con su vocabulario. NO se cita en
el informe (igual que el mapa iridológico).

AVISO DE FIDELIDAD (respetar):
- Los módulos NO enuncian una tipología constitucional "hidrogenoide/carbonoide/
  fosfórico". El terreno del curso proviene de: equilibrio ácido-base e higienismo
  (Lezaeta), diátesis de Menetrier (oligoelementos), medicina china y chakras, e
  indicaciones por tipo de agua. Las correspondencias con las constituciones que
  el iris ya lee (linfático / biliar / hematógeno; diátesis artrítica, escrofulosa)
  son PUENTES con ese material, no una tipología atribuida al curso.

MARCO (no negociable): todo esto es lectura de TERRENO y HÁBITOS de autocuidado.
No es diagnóstico, no cura enfermedades, no sustituye valoración profesional.
En los hábitos NO se recetan fármacos, NI suplementos ni oligoelementos en pastillas,
NI productos presentados como cura: los oligoelementos y las diátesis se usan solo
como LECTURA de terreno y se traducen a ALIMENTOS ricos en ellos y a hábitos. La
fitoterapia se sugiere como infusión suave; la hidroterapia, solo técnicas caseras
seguras. Las aplicaciones frías intensas, baños de vapor, baños genitales, purgantes
y cualquier planta fuerte quedan fuera (requieren supervisión).
"""

# ---------------------------------------------------------------------------
# NATURO_KB: referencia en prosa que se inyecta al modelo como grounding.
# ---------------------------------------------------------------------------
NATURO_KB = """\
# COMPLEMENTOS NATUROPÁTICOS Y DIETÉTICOS — Método del curso (uso interno)

## A · Modelo de terreno (base higienista)
- La salud es equilibrio: la enfermedad del terreno se entiende como impurificación
  de la sangre por mala nutrición y eliminaciones deficientes (toxemia /
  autointoxicación), y como desequilibrio térmico (vientre congestionado "caliente"
  con piel fría).
- La **fuerza vital** (vis medicatrix) es la que elimina residuos por los emuntorios
  (intestino, riñón, piel, pulmón). Al bajar la fuerza vital por excesos, mala dieta
  o emociones reprimidas, el terreno se degrada. Hábito-raíz: economizar energía
  vital (sueño, reposo, no encadenar excesos).
- **Ácido-base:** la fruta cruda y las ensaladas alcalinizan y depuran (aunque sepan
  ácidas); los ácidos nocivos vienen de fermentaciones/putrefacciones intestinales.
  Acidifican: carnes, azúcar y harinas refinadas, exceso de cocidos, lácteos, alcohol,
  café/té. Patrón sano: ~75-80% crudos, comer menos y mejor, masticar.
- **Objetivo antes que hábito** (estilo del curso): por cada terreno, fijar primero el
  objetivo (drenar/depurar, alcalinizar, activar un emuntorio, remineralizar, tonificar
  la fuerza vital, calmar el sistema nervioso) y de ahí derivar hábitos concretos.

## B · Puente con las constituciones que el iris ya lee
- **Linfático** (iris azul/gris, rosario linfático, borde costroso) ↔ terreno de
  humedad/frío, congestión y mucosidad, defensas lábiles. Objetivo: drenar linfa y
  activar piel.
- **Biliar / hematógeno pigmentado** (pardo, radios solares) ↔ terreno de calor/sequedad
  hepático, tendencia ácida/artrítica, irritabilidad. Objetivo: descongestionar hígado,
  alcalinizar.
- **Hematógeno empobrecido / asténico** (palidez, trama pobre) ↔ terreno anémico,
  friolero, fatigable. Objetivo: tonificar y remineralizar suave.
- **Diátesis artrítica/úrica** ↔ terreno ácido (reuma, rigidez, litiasis): dieta
  alcalina y crudos. **Diátesis escrofulosa / linfático-exudativa** ↔ piel, mucosas,
  bronquios, ganglios: drenaje cutáneo y depuración.
- Diátesis de Menetrier como lectura de terreno (traducir a alimentos/hábitos, NO a
  pastillas): **I Artrítica/alérgica** (jaquecas, rinitis, asma alérgico, artritis
  migratoria; optimista, irritable) → afinidad manganeso: alimentos ricos y dieta
  alcalina. **II Hiposténica** (infecciones repetidas, astenia, pesimismo) → terreno a
  reforzar con crudos y sol. **III Distónica** (>50, gota, varices, angustia, memoria)
  → circulación y sistema nervioso. **IV Anérgica** (defensas muy bajas, abulia) →
  depuración y defensas. **Desadaptación por estrés** (bajones de azúcar entre comidas,
  nerviosismo) → comidas regulares, integrales, sin azúcar refinado.

## C · Alimentos por sistema (favorecer ↔ evitar)
- **Hígado / vesícula:** favorecer fruta cruda, zumos, zanahoria, alcachofa, rábano,
  menta/salvia/romero, azufre alimentario (cereales, verduras, ajo/cebolla). Evitar
  grasas animales, fritos, chocolate, huevos, alcohol, carnes.
- **Riñón / vías urinarias:** favorecer fruta cruda, ensalada sin sal, sopas de avena/
  cebada, mucha agua; activar la piel (sudor). Evitar carnes, mariscos, legumbres secas,
  quesos curados, café/té, exceso de sal (producen ácido úrico).
- **Digestión / intestino:** masticar, crudos, laurel (antifermentativo); estreñimiento
  → fruta, linaza, ciruelas, vegetales ricos en potasio y agua; diarrea/catarro → monodieta
  suave de manzana rallada 1-3 días. Reducir proteína y almidón muy cocido si hay gases.
- **Linfa / piel:** depurar con fruta y ensalada; para piel, azufre y zinc alimentarios
  (legumbres, semillas, cereales integrales, ajo/cebolla). Evitar acidificantes y grasas.
- **Sistema nervioso:** apio, magnesio (integrales, frutos secos, verde oscuro, legumbres),
  calcio al anochecer, lecitina, levadura. Retirar excitantes (café, té, azúcar, alcohol,
  tabaco).
- **Circulación / sangre:** ajo, cebolla, limón, fruta cruda, dieta sin sal; hierro vegetal
  + vitamina C en terreno anémico.
- **Reproductor:** fruta y ensaladas crudas; germen de trigo, lecitina, sésamo; alimentos
  ricos en zinc y selenio (semillas, cereales integrales). Menstruación dolorosa: magnesio
  y calcio alimentarios.
- **Sustituir la sal** por ajo, cebolla, jengibre, limón y hierbas (la sal se desaconseja:
  tensión, retención).

## D · Fitoterapia (infusiones suaves, como hábito de apoyo)
- **Hígado/vesícula:** alcachofa, achicoria, diente de león, cardo mariano, romero, boldo.
- **Riñón/vías urinarias:** cola de caballo, estigmas de maíz, gayuba, ulmaria (reina de
  los prados), enebro (con moderación).
- **Digestión:** hinojo, anís, menta, melisa, manzanilla (carminativas tras las comidas);
  bardana o ciruela para evacuar.
- **Linfa / piel:** bardana, ortiga, diente de león, saúco (depurativos); saúco y tilo
  como sudoríficos.
- **Sistema nervioso / insomnio:** tila, pasiflora, melisa, azahar, lúpulo, valeriana.
- **Circulación / retorno venoso:** espino albar (corazón), castaño de Indias, alquimila,
  hoja de olivo (tensión).
- **Reconstituyente / desmineralización:** ortiga, avena, salvia, verduras crudas (berro,
  remolacha, zanahoria).

## E · Hidroterapia casera (segura, por reacción, no por temperatura)
- El efecto es la **reacción** del cuerpo: frío corto = tónico/estimulante; calor
  prolongado = sedante; alternancia caliente-frío = estímulo fuerte. Regla de oro: toda
  aplicación fría exige buena reacción (la piel vuelve a entrar en calor). No aplicar frío
  en persona con frío, muy débil o con fiebre; siempre lejos de la digestión.
- **Seguras como hábito:** fricción fría matinal con toalla; terminar la ducha con agua
  fría (tónico cardiovascular y de defensas); cepillado en seco antes del baño (activa
  linfa y circulación); compresa abdominal/renal ("faja"); baño de asiento tibio
  (relaja bajo vientre) o frío breve (deriva congestión de la cabeza, tonifica pelvis e
  intestino); baño de pies (fríos descongestionan cabeza; calientes alivian piernas);
  pasear descalzo sobre hierba o suelo húmedo ("corazón periférico"); baño de sol moderado.
- Fuera de hábito casero: baños de vapor intensos, baños genitales, chorros fríos fuertes
  (requieren supervisión).

## F · Flores de Bach (terreno emocional/nervioso)
- Rumiación, pensamientos que dan vueltas → **White Chestnut**. Miedo concreto → **Mimulus**;
  miedo difuso/aprensión → **Aspen**; pánico/crisis → **Rock Rose** o fórmula **Rescate**.
- Agotamiento físico tras esfuerzo → **Olive**; fatiga mental ("lunes") → **Hornbeam**;
  abrumado por responsabilidad puntual → **Elm**.
- Impaciencia/tensión → **Impatiens**; irritabilidad/celos → **Holly**; amargura/injusticia
  → **Willow**; culpa/autorreproche → **Pine**; falta de confianza/miedo al fracaso → **Larch**.
- Shock, duelo o mala noticia → **Star of Bethlehem** (y Rescate). Cambios/transiciones
  (mudanza, menopausia) → **Walnut**. Sensación de impureza/necesidad de limpieza → **Crab Apple**.
- Las flores se sugieren como apoyo emocional suave, nunca como medicación ni como cura.

## G · Capa holística breve (medicina china y chakras)
- **Emoción ↔ órgano:** ira → hígado/vesícula; miedo → riñón/vejiga; preocupación/obsesión
  → bazo-estómago; tristeza/duelo → pulmón/intestino grueso; exceso de euforia o shock →
  corazón. Hábito: expresar la emoción a tiempo; la emoción reprimida merma la fuerza vital.
- **Reloj de órganos (ritmos):** comer fuerte 7-11h; reparación hepática 1-3h de la
  madrugada (dormir, cena ligera y temprana, sin alcohol).
- **Clima/terreno (factores externos):** humedad/frío agravan el terreno linfático; calor/
  sequedad el biliar; abrigar cuello/abdomen/lumbares y evitar corrientes son hábitos según
  el signo dominante.
- Los chakras (eje raíz=vitalidad, plexo solar=digestivo-emocional, laríngeo=tiroides/linfa)
  son capa opcional, no estructural.

## H · Reglas rápidas "terreno → hábitos" (para redactar los hábitos sugeridos)
1. Sobrecarga hepato-biliar → fruta cruda y amargos (alcachofa, achicoria, diente de león),
   infusión hepática, faja de barro/compresa tibia, menos grasa/alcohol/fritos; emoción: ira.
2. Terreno renal/urinario o retención → más agua y fruta, ensalada sin sal, infusión de cola
   de caballo o maíz, activar el sudor; emoción: miedo.
3. Digestión lenta/gases → masticar, crudos, infusión carminativa (hinojo/menta/manzanilla)
   tras comer, laurel; cuidar la evacuación diaria.
4. Estreñimiento → fruta, linaza, ciruelas, potasio vegetal, agua, pasear descalzo.
5. Terreno linfático/piel → depurativos (bardana, ortiga, saúco), cepillado en seco, ducha
   fría final, reducir lácteos y azúcar.
6. Nervioso/insomnio/ansiedad → infusión de tila/pasiflora/melisa, baño caliente nocturno o
   ducha sedante en la columna, retirar excitantes; flor: White Chestnut o Rescate.
7. Circulación/piernas pesadas/tensión → suprimir sal (ajo/cebolla/limón), espino albar y
   castaño de Indias, baños de pies de contraste, caminar.
8. Terreno ácido/artrítico → dieta alcalina y crudos, remineralizar (verduras, frutos secos),
   sol moderado, menos carne/alcohol.
9. Desmineralización/anemia/convalecencia → ortiga, avena, verduras crudas, hierro vegetal +
   vitamina C, baños tónicos suaves (no fríos intensos).
10. Estrés/bajones de azúcar → comidas regulares, integrales, sin azúcar refinado; respiración
    y descanso; economizar energía vital.
"""

__all__ = ["NATURO_KB"]
