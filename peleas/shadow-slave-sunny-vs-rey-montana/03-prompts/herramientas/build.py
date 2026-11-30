import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen
from gen import S, REFS, counts, render_refs, render_shots, render_estado, render_rehacer
v, f, vs, fs = counts()
vids = ', '.join(f'`{x[1]}`' for x in S if x[3] == 'V')

ESTADO = render_rehacer() + '\n' + render_estado()
HEAD = f'''# Prompts · Sunny vs. el Rey de la Montaña

Obra: *Shadow Slave*, de Guiltythree. Puesto: artista-prompts. Versión de los prompts: v19 (30 nov 2026: todo en horizontal 16:9, planta del campamento reflejada y bayas «bright red»; v18, 30 nov 2026), sobre el plano a plano del storyboard (154 planos, 524 s) y las fichas actuales. Cambios de la v17: prefijo del supervisor (revisiones.md, «Revisión · prueba de video 1») delante de C03, de su variante segura y de A6-4. A6-4 lleva sus 4 imágenes: `BA-P6` v4, REF-01 v5, REF-02 y REF-36. A6-1, A6-2 y A6-3 llevan lo que les toca: cámara fija salvo donde el storyboard pide movimiento (empuje e inclinación en A6-1, sacudida en A6-2), el Rey con sus 5 ojos lechosos sin pupila y sus 4 brazos, sin destello de impacto y sin jinetes. Cambios de la v16: prompts de video de 6 s del bloque A según `piloto-bloque-a/clips-6s.md` (editor). A6-1 (`BA-P4` + `BA-P5`, desde `BA-P4` v1 con REF-01, REF-02 y REF-38) está listo y va arriba; A6-2, A6-3 y A6-4 quedan pendientes de sus imágenes. Cambios de la v15: máximo 4 imágenes por toma (límite de Higgsfield). Los 9 fotogramas del bloque A adjuntan solo las poses recortadas y el fondo (y, en `BA-P10`, la ficha y las expresiones de Sunny); las fichas de los personajes con pose y las hojas de grupo salen de la lista y quedan en el texto. Los 11 planos de otros bloques que pasaban de 4 se recortan: primero el fondo, luego las fichas (Sunny primero) y luego los objetos. En 5 de ellos no cabe la ficha de Scholar: hay una lámina combinada propuesta, pendiente de consulta. Cambios de la v14: `LARVA-F1` y `LARVA-F2` vuelven a copiarse tal cual de la ficha de la larva, que ya los trae seguros, en todos los prompts vigentes, en REF-71 y en las variantes; las variantes v1b y v2b que solo cambiaban el bloque de la larva quedan marcadas «Sobra desde la v14»; `BA-P1` con Sunny y el corpulento de frente o de tres cuartos a la cámara y `BA-P10` con la larva fuera de cuadro, como el `poses.md` ajustado. Cambios de la v13: método de Luis en el bloque A (entornos, personajes y poses por separado; cada fotograma junta ficha + pose recortada + fondo); hojas de poses REF-68 a REF-71 en la Parte 1, por generar, con el bloque de formato de `produccion/inventario-visual.md` y las poses de `piloto-bloque-a/poses.md`; REF-67 descartada; orden de generación del inventario v3 (REF-65, REF-66, REF-68 a REF-71 y después los 9 fotogramas); `BA-P1` a `BA-P10`, menos `BA-P4` v1 (aprobada), reescritos en composición, con las imágenes numeradas, la pose del fotograma inicial y la del final en los de video, y la versión anterior conservada debajo de cada plano. Cambios de la v12: dos fondos nuevos del bloque A en la Parte 1, por generar con REF-12 v2 como referencia de imagen (REF-65, fondo C1 hacia la pared; REF-66, fondo C2 hacia el abismo) y la hoja de escala del bulto REF-67, opcional; arriba, el orden de generación (primero REF-65 y REF-66, después los planos); cada plano del bloque A adjunta el fondo de su columna Escenario (C1 = REF-65, C2 = REF-66, C3 = REF-12 v2) y lleva la luz nueva del storyboard (C1: hoguera de frente contra la roca y luna detrás de la cámara; C2: contraluz de luna desde el abismo). Cambios de la v11: revisión 2 · piloto (`BA-P1` v3, `BA-P2` v2, `BA-P3` v3, `BA-P5` v2, `BA-P6` v3 y `BA-P9` v2 por rehacer; `BA-P4` v1 y REF-12 v2 aprobadas); eje del bloque A (cámara desde la hoguera hacia la pared, Sunny a la derecha del corpulento) y el Rey al pie de la pared; Sunny de pie en `BA-P2`; campamento con la franja libre entre el círculo y la pared; `LARVA-F1` calva; `VETERANO-F1` a caballo o a pie. Cambios de la v10: el generador bloqueó por violencia algunos rehaceres del bloque A; los planos con el mismo riesgo (el zarpazo sobre el corpulento, el cuerpo tendido, la larva y su aparición) llevan su prompt vigente marcado «Posible rechazo del filtro (2026-11-29)» y debajo una variante segura (v2b o v1b), con la misma escena y el lenguaje suavizado; `BA-P3` con el sitio corregido por el storyboard (entre la caravana y la pared) y una variante v2b de un solo estado, sobre la de Luis. Cambios de la v9: verificación del bloque A contra el volumen 01 (`BA-P1` v2 con el círculo apretado y los soldados repartiendo agua, `BA-P8` v2 nuevo con el cuerpo del corpulento, `BA-P10` v2 con el Rey reconocible y la larva fuera de cuadro); bayas de Bloodbane esparcidas en la nieve en todos los bloques del campamento y en su fragmento; los dos bloques completos de `SOLDADOS-F1`; REF-12 pasa a v2, por rehacer. Cambios de la v8: revisión 2 parcial del bloque A (arriba, «Bloque A: rehacer», imágenes v2 de `BA-P1`, `BA-P3`, `BA-P6`, `BA-P7` y `BA-P10`, y `BA-P9` opcional); soldados a pie en el campamento y bloque «Con gente» del campamento, sin tiendas; los 8 planos con FX-01 en color; nombre de archivo de cada plano. Cambios de la v7: las 64 hojas aprobadas (REF-49 v6); arriba queda solo el paso siguiente. Cambios de la v6: 63 hojas aprobadas tras la tanda v5; arriba solo queda la REF-49 y el paso siguiente (imágenes de un bloque para la animática). Cambios de la v5: 52 hojas aprobadas tras la tanda v3 y, arriba, «Lo que falta generar» con las 12 por rehacer y su prompt corregido. Cambios de la v4: estado de cada hoja tras la revisión del director de arte (arriba, y en cada plano y cada hoja), los prompts corregidos de las 11 hojas por rehacer y el verde oliva del Imperio que decidió Luis (Héroe, soldados, veterano, caballo, lanza). Cambios de la v3: fichas sin «razor» ni «sharpened», fragmentos nuevos de la espada de Héroe, la espada imperial, la capa y las botas, el látigo y la espada rota en la mano de Sunny (`BR-P2`), y la hoja del cuchillo con su variante segura (el original rechazado se guarda). Cambios de la v2: bloques nuevos de escenario (montaña de día, sendero B), fases `SOMBRAS-F4` y `VETERANO-F2`, hojas de vistas nuevas (SUNNY-F0, SUNNY-F2, HEROE-F2, HEROE-F3, ERUDITO-F2, SHIFTY-F2), fragmentos de objeto nuevos, 9 duraciones nuevas y la línea de narración o diálogo de cada plano.

> **Aviso para artista-prompts (director de arte, 30 nov 2026): noche sin luna en el campamento (caps. 3–8).** Luis lo decidió como en la novela [✓ Vol 01 pág. 25]. Todos los bloques de los planos del campamento (bloques A a F, BR) que dicen «moon», «moonlight», «moonlit» o «moon blue» se reescriben con la luz de `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` §3, §5 y §8: la hoguera, el resplandor de la nieve y un cielo negro cubierto, sin estrellas [◇ recomendado]; en C2, contraluz de la hoguera. **REF-12 v2 pasa a «regenerar»** (REF-12 v3); **REF-65 y REF-66, pendientes de reescritura** (filas 1 y 2 de abajo y Parte 1, grupo 6). La luna sigue en el sueño de entrada, en la creciente del cap. 10 y en las noches de los caps. 11–14 (campana, templo): esos bloques no cambian. Unos 170 bloques de este archivo nombran la luna (no todos son del campamento), por eso el aviso va aquí y no en cada uno. Los bloques no los toca el director de arte. **Estado (artista-prompts, v18, 30 nov 2026):** los bloques de escenario de las fichas ya están sin luna y `build.py` los copia; queda pendiente reescribir la luz propia de cada plano (`shots.py`), que aún nombra la luna en planos del campamento.

{ESTADO}
## Resumen

| Tipo | Planos | Segundos de montaje |
|---|---|---|
| **[VIDEO]** (acción: hace falta movimiento real) | **{v}** | {vs} s |
| **[IMAGEN FIJA + movimiento en edición]** (narración, planos sostenidos o lentos) | **{f}** | {fs} s |
| **Total** | **154** | {vs + fs} s |

**Decisión de Luis (final):** solo los planos de acción llevan video. Los de narración, los sostenidos y los lentos se quedan como imagen fija y el movimiento de cámara se hace en edición. Por eso los planos [VIDEO] traen prompt de imagen y prompt de imagen a video, y los [IMAGEN FIJA] traen prompt de imagen y una nota corta de movimiento para el editor. El plano 154 (`BZ-P6`, crédito en negro) no se genera: lo hace el editor.

Planos [VIDEO]: {vids}.

Hojas de referencia: **{len(REFS)}** (`REF-01` a `REF-71`; la `REF-67` está descartada y su ID no se reutiliza), en el orden de prioridad del director de arte.

## Cómo están hechos

- **Fuentes, por prioridad:** plano a plano (`pelea.md`, «Plano a plano (Storyboard)»), las 14 fichas de `biblioteca/personajes/shadow-slave/`, `biblioteca/escenarios/shadow-slave/`, `biblioteca/objetos/shadow-slave/`, `biblioteca/efectos.md` y la biblia visual de `pelea.md`.
- **Reutilizar antes de crear:** cada prompt copia tal cual, sin parafrasear, la «Descripción completa» de la fase de cada personaje, el `Prompt` del golpe o poder, el fragmento del efecto, el bloque del escenario y el fragmento del objeto. Cada plano dice qué IDs copia.
- **Únicos ajustes mecánicos** (no reescriben ni añaden texto propio dentro de un bloque):
  1. En las hojas, `[descripción completa fase N]`, `[cuerpo y cara]` y `[descripción completa]` se sustituyen por ese bloque de la misma ficha, como manda cada ficha.
  2. Los bloques «Fondo limpio» terminan en `no people`; en un plano con personajes se quita esa última cláusula. En las hojas de referencia se deja. En el campamento, los planos con personajes copian el bloque «Con gente», nunca el «Fondo limpio».
  3. Algunos bloques «Objetos» juntan dos objetos separados por `;`: el plano copia solo la parte que sale en cuadro (por ejemplo, la espada de Héroe sin la lanza).
  4. Las variantes que las fichas mandan añadir se añaden con su texto exacto: `SUNNY-F3` + espada (caps. 8–9), `HEROE-F1` + lanza (solo caps. 2–3), `REY-F2` + lazo y quemadura (desde el lazo), `REY-F3` + espada en la muñeca (cap. 14), `SOLDADOS-F1` se copia entero en uno de sus dos bloques: «a pie, en el campamento» (desde que acampan, cap. 3) o «a caballo» (la subida, cap. 2).
  5. En los planos v2 del bloque A se aplican tal cual los cambios del supervisor de calidad (`revisiones.md`, «Prompts corregidos»).
  6. Bloque A en composición (v13): los fotogramas no copian el bloque del escenario (el fondo es la imagen adjunta); en `REY-F1` se quita «falling among a shower of rocks and ice» porque la pose es un bulto quieto; en REF-71 y en `BA-P9` el corpulento va sin manchas, como manda §17 de la ficha de la larva.
- **Estilo fijo al final de cada prompt:** `{gen.STYLE}, 16:9`.
- **FX-01 (impact frame):** en los 8 planos que lo llevan (`BA-P7`, `BB-P4`, `BC-P4`, `BE-P11`, `BF-P6`, `BI-P12`, `BJ-P14` y `BK-P14`) la imagen y el video van **en color**; el fragmento del FX-01 no entra en el prompt. El blanco y negro lo pone el editor sobre el cuadro de contacto.
- **Variantes seguras (v2b, v1b):** en los planos marcados «Posible rechazo del filtro (2026-11-29)» el prompt vigente no se toca; debajo va la variante segura, que cuenta lo mismo con violencia fantástica sugerida: el golpe se intuye por el polvo de nieve, el movimiento y la reacción, las garras y los colmillos van como silueta y nunca tocan a nadie en cuadro, y la larva es «a humanoid larval creature, unsettling but not graphic». Se prueba primero el vigente; si Higgsfield lo bloquea, la variante, que se guarda con la letra `b` (`sunny-rey-BA-P7-v2b.png`).
- **Archivos:** cada plano se entrega suelto en PNG, con su ID y su versión: `sunny-rey-BA-P1-v1.png`; las rehechas, `-v2`. Cada plano dice el nombre de su archivo.
- **Formato:** horizontal 16:9 en todos los planos, fotogramas y clips (decisión de Luis, 30 nov 2026). Los cortes verticales para TikTok y Shorts se hacen en edición; en los planos que el storyboard marca para recorte (V), la acción va en el tercio central.
- **Filtro de Higgsfield:** ningún prompt lleva edades ni las palabras prohibidas (lista en la ficha de Sunny, sección 16); se dice «prisoners», nunca la otra palabra; nadie va desvestido ni con los pies al aire; las muertes y heridas fuertes van fuera de cuadro, en silueta o como tinta negra. Sunny no usa ningún poder de sombra: las sombras del cap. 14 son la bendición del dios (`SOMBRAS-*`, `SS-FX-01`, `SS-FX-07`). No se usan `HEROE-G01`, `HEROE-G02`, `SUNNY-G02` ni `FX-04`. `SS-FX-04` (las bayas) solo sale en `BI-P6`; el veneno en Héroe es `SS-FX-09`.
- **Hojas aprobadas:** cada plano dice, hoja por hoja, si está aprobada y con qué archivo del repositorio. Adjunta ese archivo en lugar de volver a generarla. Las que traen «Nota de la ficha» se pueden sacar de la fase anterior si esa ya está aprobada: respétalo antes de gastar en una hoja nueva.

## Pendientes que no son de este puesto

- **Director de arte:** subir `ref-12-campamento-hoguera-v2.png` a `biblioteca/escenarios/shadow-slave/referencias/` y anotar la v2 como aprobada en la ficha del campamento (hoy la ficha la tiene «por rehacer»).
- **Supervisor de calidad:** en `BA-P2` su nota dice que Sunny no entra en cuadro, pero la fila del storyboard ya lo pone de pie dando un paso atrás (`SUNNY-F1`). El prompt v2 sigue al storyboard; que lo confirme.
- **Coordinación (propuesta, sin añadir):** con 4 imágenes por toma no cabe la ficha de Scholar en `BF-P10`, `BR-P8`, `BR-P9`, `BG-P1` y `BG-P9` (fondo + Sunny + Héroe + Shifty). Propongo una lámina combinada nueva **Shifty + Scholar** en dos versiones: fase 2 de los dos (`BF-P10`) y Shifty F3 + Scholar F2/F3 (`BR-P8`, `BR-P9`, `BG-P1`, `BG-P9`). Liberaría un hueco en cada toma. La pide el director de arte, si se aprueba.
- **Editor y sonido-voz:** la animática del bloque A con voz provisional, en cuanto Luis entregue las 10 imágenes sueltas (revisión 2, pendiente).

---

## Parte 1 · Hojas de referencia

Se generan primero, en este orden. Cada hoja trae su ID, su ficha de origen, el prompt completo y los planos que la usan.
'''

SHOTS_HEAD = '''
---

## Parte 2 · Planos, en orden de montaje

Cada plano: etiqueta, hojas que adjuntar, bloques copiados, nota de recorte si el storyboard lo marca, duración, prompt de imagen y, según la etiqueta, prompt de imagen a video o nota de movimiento para el editor.
'''

body = HEAD + render_refs() + SHOTS_HEAD + render_shots() + '\n'

INTRO = f'''# Prompts · Sunny vs. el Rey de la Montaña

Archivo único de prompts para Luis y para el estudio (antes había dos copias iguales: `prompts.md` y `higgsfield-sunny-rey-montana.md`). *Shadow Slave*, de Guiltythree.

## Cómo usarlo

1. **Primero, «Orden de generación del bloque A»** (arriba del todo): genera, en este orden, REF-65 y REF-66 (con REF-12 v2 adjunta) y las hojas de poses REF-68, REF-69, REF-70 y REF-71. **Después, «Bloque A: fotogramas en composición»**: los 9 fotogramas (`BA-P4` v1 ya está aprobada), cada uno con las imágenes numeradas que dice el plano (image 1, image 2…) y entregado suelto en PNG con el nombre de su versión. Las hojas aprobadas tienen archivo en el repositorio y no se vuelven a generar. **Máximo 4 imágenes por toma.**
2. **Luego, cada plano** (Parte 2), en orden de montaje: abre el generador de imagen, adjunta las hojas que dice «Referencias que adjuntar», pega el bloque **Imagen** tal cual y genera. Guarda la imagen suelta en PNG con el nombre que dice «Archivo que entrega Luis»: el ID del plano y su versión (`sunny-rey-BA-P1-v1.png`; las rehechas, `-v2`).
3. **Después, según la etiqueta:**
   - **[VIDEO]** ({v} planos): pasa a imagen a video con esa imagen como primer fotograma y pega el bloque **Imagen a video**. Si el clip mínimo del modelo es más largo que el plano, genera el más corto y el editor lo recorta.
   - **[IMAGEN FIJA + movimiento en edición]** ({f} planos): no se anima en Higgsfield. La imagen va al editor con la nota de movimiento que trae el plano.
4. **Formato:** todo en horizontal 16:9. Los cortes verticales para TikTok y Shorts se hacen en edición; donde el plano lo indica, deja la acción al centro para recortar.
5. **Si Higgsfield rechaza un prompt,** no lo cambies a mano: avisa al artista de prompts con el ID del plano.

---

'''
open(os.path.join(HERE, '..', 'prompts.md'), 'w').write(INTRO + body.split('\n', 1)[1])
print('ok', v, f, vs, fs, len(REFS))

# Clips de video (orden y duraciones del editor en ../presupuesto-video.md)
import clips
cbody = clips.render()
open(os.path.join(HERE, '..', 'clips-video.md'), 'w').write(cbody)
print('clips', len(clips.CLIPS), 'golpes', len(clips.KEY))

# Prompts de 6 s del bloque A, debajo de cada clip en piloto-bloque-a/clips-6s.md (del editor): solo se toca lo que va entre marcas
import re
C6 = os.path.join(HERE, '..', '..', '02-secuencias', 'piloto-bloque-a', 'clips-6s.md')
t6 = open(C6).read()
t6 = re.sub(r'\n<!-- prompt A6-\d \(artista-prompts\) -->.*?<!-- fin prompt A6-\d -->\n', '\n', t6, flags=re.S)
for c in gen.A6:
    n = c['id'][-1]
    nxt = f'\n## A6-{int(n) + 1} ' if n != '4' else '\n---\n\n## Cómo se monta'
    i = t6.index(f'\n## {c["id"]} ')
    j = t6.index(nxt, i)
    blk = f'\n<!-- prompt {c["id"]} (artista-prompts) -->\n' + gen.render_a6(c, '###').replace('prompt de video, 6 s', 'prompt de video, 6 s (artista-prompts, prompts v17)') + f'<!-- fin prompt {c["id"]} -->\n'
    t6 = t6[:j] + '\n' + blk.rstrip('\n') + '\n' + t6[j:]
open(C6, 'w').write(t6)
print('clips-6s', len(gen.A6))
