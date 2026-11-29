import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
COPIA_LUIS = '/mnt/project-files/drax-studio/higgsfield-sunny-rey-montana.md'  # fuera del repositorio; se escribe solo si la carpeta existe
import gen
from gen import S, REFS, counts, render_refs, render_shots, render_estado
v, f, vs, fs = counts()
vids = ', '.join(f'`{x[1]}`' for x in S if x[3] == 'V')

ESTADO = render_estado()
HEAD = f'''# Prompts · Sunny vs. el Rey de la Montaña

Obra: *Shadow Slave*, de Guiltythree. Puesto: artista-prompts. Versión de los prompts: v4 (29 nov 2026), sobre el plano a plano del storyboard (154 planos, 524 s) y las fichas actuales. Cambios de la v4: estado de cada hoja tras la revisión del director de arte (arriba, y en cada plano y cada hoja), los prompts corregidos de las 11 hojas por rehacer y el verde oliva del Imperio que decidió Luis (Héroe, soldados, veterano, caballo, lanza). Cambios de la v3: fichas sin «razor» ni «sharpened», fragmentos nuevos de la espada de Héroe, la espada imperial, la capa y las botas, el látigo y la espada rota en la mano de Sunny (`BR-P2`), y la hoja del cuchillo con su variante segura (el original rechazado se guarda). Cambios de la v2: bloques nuevos de escenario (montaña de día, sendero B), fases `SOMBRAS-F4` y `VETERANO-F2`, hojas de vistas nuevas (SUNNY-F0, SUNNY-F2, HEROE-F2, HEROE-F3, ERUDITO-F2, SHIFTY-F2), fragmentos de objeto nuevos, 9 duraciones nuevas y la línea de narración o diálogo de cada plano.

{ESTADO}
## Resumen

| Tipo | Planos | Segundos de montaje |
|---|---|---|
| **[VIDEO]** (acción: hace falta movimiento real) | **{v}** | {vs} s |
| **[IMAGEN FIJA + movimiento en edición]** (narración, planos sostenidos o lentos) | **{f}** | {fs} s |
| **Total** | **154** | {vs + fs} s |

**Decisión de Luis (final):** solo los planos de acción llevan video. Los de narración, los sostenidos y los lentos se quedan como imagen fija y el movimiento de cámara se hace en edición. Por eso los planos [VIDEO] traen prompt de imagen y prompt de imagen a video, y los [IMAGEN FIJA] traen prompt de imagen y una nota corta de movimiento para el editor. El plano 154 (`BZ-P6`, crédito en negro) no se genera: lo hace el editor.

Planos [VIDEO]: {vids}.

Hojas de referencia: **{len(REFS)}** (`REF-01` a `REF-{len(REFS):02d}`), en el orden de prioridad del director de arte.

## Cómo están hechos

- **Fuentes, por prioridad:** plano a plano (`pelea.md`, «Plano a plano (Storyboard)»), las 14 fichas de `personajes/shadow-slave/`, `escenarios/shadow-slave/`, `objetos/shadow-slave/`, `biblioteca/efectos.md` y la biblia visual de `pelea.md`.
- **Reutilizar antes de crear:** cada prompt copia tal cual, sin parafrasear, la «Descripción completa» de la fase de cada personaje, el `Prompt` del golpe o poder, el fragmento del efecto, el bloque del escenario y el fragmento del objeto. Cada plano dice qué IDs copia.
- **Únicos ajustes mecánicos** (no reescriben ni añaden texto propio dentro de un bloque):
  1. En las hojas, `[descripción completa fase N]`, `[cuerpo y cara]` y `[descripción completa]` se sustituyen por ese bloque de la misma ficha, como manda cada ficha.
  2. Los bloques «Fondo limpio» terminan en `no people`; en un plano con personajes se quita esa última cláusula. En las hojas de referencia se deja.
  3. Algunos bloques «Objetos» juntan dos objetos separados por `;`: el plano copia solo la parte que sale en cuadro (por ejemplo, la espada de Héroe sin la lanza).
  4. Las variantes que las fichas mandan añadir se añaden con su texto exacto: `SUNNY-F3` + espada (caps. 8–9), `HEROE-F1` + lanza (solo caps. 2–3), `REY-F2` + lazo y quemadura (desde el lazo), `REY-F3` + espada en la muñeca (cap. 14).
  5. Filtro: en el bloque de la larva, `corpse-grey` pasa a `ash-grey` (la propia ficha prohíbe "corpse" en prompts). Es el único cambio de palabra.
- **Estilo fijo al final de cada prompt:** `{gen.STYLE}, 16:9`.
- **9:16:** en los planos que el storyboard marca vertical (V) se indica cómo sacar el vertical.
- **Filtro de Higgsfield:** ningún prompt lleva edades ni las palabras prohibidas (lista en la ficha de Sunny, sección 16); se dice «prisoners», nunca la otra palabra; nadie va desvestido ni con los pies al aire; las muertes y heridas fuertes van fuera de cuadro, en silueta o como tinta negra. Sunny no usa ningún poder de sombra: las sombras del cap. 14 son la bendición del dios (`SOMBRAS-*`, `SS-FX-01`, `SS-FX-07`). No se usan `HEROE-G01`, `HEROE-G02`, `SUNNY-G02` ni `FX-04`. `SS-FX-04` (las bayas) solo sale en `BI-P6`; el veneno en Héroe es `SS-FX-09`.
- **Hojas aprobadas:** cada plano dice, hoja por hoja, si está aprobada y con qué archivo del repositorio. Adjunta ese archivo en lugar de volver a generarla. Las que traen «Nota de la ficha» se pueden sacar de la fase anterior si esa ya está aprobada: respétalo antes de gastar en una hoja nueva.

## Pendientes que no son de este puesto

- **Director de arte:** el bloque corregido de la larva (`larva-rey-montana.md` §17, hoja de vistas y descripciones) dice `corpse-grey skin`, y la misma ficha prohíbe "corpse" en prompts. Aquí sale como `ash-grey`; falta cambiarlo en la ficha.
- **Productor:** el registro dice 41 hojas aprobadas, pero las fichas marcan 43 como aprobadas, con su archivo en `referencias/`. Esta versión sigue a las fichas.
- **Supervisor de calidad / productor:** la revisión 2 (animática) todavía no está registrada; estos prompts sirven para montarla con imágenes fijas antes de gastar en video.

---

## Parte 1 · Hojas de referencia

Se generan primero, en este orden. Cada hoja trae su ID, su ficha de origen, el prompt completo y los planos que la usan.
'''

SHOTS_HEAD = '''
---

## Parte 2 · Planos, en orden de montaje

Cada plano: etiqueta, hojas que adjuntar, bloques copiados, nota 9:16 si va en vertical, duración, prompt de imagen y, según la etiqueta, prompt de imagen a video o nota de movimiento para el editor.
'''

body = HEAD + render_refs() + SHOTS_HEAD + render_shots() + '\n'
# Filtro: la ficha de la larva (bloque corregido de REF-15) dice "corpse-grey", y su propio «No hacer» prohíbe "corpse" en prompts.
body = body.replace('corpse-grey', 'ash-grey')
open(os.path.join(HERE, '..', 'prompts.md'), 'w').write(body)

INTRO = f'''# Higgsfield · Sunny vs. el Rey de la Montaña

Copia de trabajo para Luis de `peleas/shadow-slave-sunny-vs-rey-montana/prompts.md` (mismo contenido). *Shadow Slave*, de Guiltythree.

## Cómo usarlo

1. **Primero las hojas que faltan.** Mira «Estado de las hojas», arriba del todo: las aprobadas ya tienen archivo en el repositorio y no se vuelven a generar. Rehaz las 11 con el prompt nuevo (el Rey, REF-01, va antes que todo) y genera las que no se han hecho. Guarda cada una con su ID y díselo al director de arte para que la revise.
2. **Luego, cada plano** (Parte 2), en orden de montaje: abre el generador de imagen, adjunta las hojas que dice «Referencias que adjuntar», pega el bloque **Imagen** tal cual y genera. Guarda la imagen con el ID del plano (`sunny-rey-BA-P7.png`).
3. **Después, según la etiqueta:**
   - **[VIDEO]** ({v} planos): pasa a imagen a video con esa imagen como primer fotograma y pega el bloque **Imagen a video**. Si el clip mínimo del modelo es más largo que el plano, genera el más corto y el editor lo recorta.
   - **[IMAGEN FIJA + movimiento en edición]** ({f} planos): no se anima en Higgsfield. La imagen va al editor con la nota de movimiento que trae el plano.
4. **Vertical 9:16:** donde el plano lo indica, genera en 16:9 con la acción al centro para recortar, o repite el prompt cambiando `16:9` por `9:16`.
5. **Si Higgsfield rechaza un prompt,** no lo cambies a mano: avisa al artista de prompts con el ID del plano.

---

'''
if os.path.isdir(os.path.dirname(COPIA_LUIS)):
    open(COPIA_LUIS, 'w').write(INTRO + body.split('\n', 1)[1])
else:
    print('aviso: no existe', os.path.dirname(COPIA_LUIS), '- no se escribe la copia de Luis')
print('ok', v, f, vs, fs, len(REFS))
