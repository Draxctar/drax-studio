# Prompts · Sunny vs. el Rey de la Montaña

Archivo único de prompts para Luis y para el estudio (antes había dos copias iguales: `prompts.md` y `higgsfield-sunny-rey-montana.md`). *Shadow Slave*, de Guiltythree.

## Cómo usarlo

1. **Primero, «Orden de generación del bloque A»** (arriba del todo): genera, en este orden, REF-65 y REF-66 (con REF-12 v2 adjunta) y las hojas de poses REF-68, REF-69, REF-70 y REF-71. **Después, «Bloque A: fotogramas en composición»**: los 9 fotogramas (`BA-P4` v1 ya está aprobada), cada uno con las imágenes numeradas que dice el plano (image 1, image 2…) y entregado suelto en PNG con el nombre de su versión. Las hojas aprobadas tienen archivo en el repositorio y no se vuelven a generar. **Máximo 4 imágenes por toma.**
2. **Luego, cada plano** (Parte 2), en orden de montaje: abre el generador de imagen, adjunta las hojas que dice «Referencias que adjuntar», pega el bloque **Imagen** tal cual y genera. Guarda la imagen suelta en PNG con el nombre que dice «Archivo que entrega Luis»: el ID del plano y su versión (`sunny-rey-BA-P1-v1.png`; las rehechas, `-v2`).
3. **Después, según la etiqueta:**
   - **[VIDEO]** (68 planos): pasa a imagen a video con esa imagen como primer fotograma y pega el bloque **Imagen a video**. Si el clip mínimo del modelo es más largo que el plano, genera el más corto y el editor lo recorta.
   - **[IMAGEN FIJA + movimiento en edición]** (86 planos): no se anima en Higgsfield. La imagen va al editor con la nota de movimiento que trae el plano.
4. **Vertical 9:16:** donde el plano lo indica, genera en 16:9 con la acción al centro para recortar, o repite el prompt cambiando `16:9` por `9:16`.
5. **Si Higgsfield rechaza un prompt,** no lo cambies a mano: avisa al artista de prompts con el ID del plano.

---


Obra: *Shadow Slave*, de Guiltythree. Puesto: artista-prompts. Versión de los prompts: v18 (30 nov 2026; v17, 29 nov 2026), sobre el plano a plano del storyboard (154 planos, 524 s) y las fichas actuales. Cambios de la v17: prefijo del supervisor (revisiones.md, «Revisión · prueba de video 1») delante de C03, de su variante segura y de A6-4. A6-4 lleva sus 4 imágenes: `BA-P6` v4, REF-01 v5, REF-02 y REF-36. A6-1, A6-2 y A6-3 llevan lo que les toca: cámara fija salvo donde el storyboard pide movimiento (empuje e inclinación en A6-1, sacudida en A6-2), el Rey con sus 5 ojos lechosos sin pupila y sus 4 brazos, sin destello de impacto y sin jinetes. Cambios de la v16: prompts de video de 6 s del bloque A según `piloto-bloque-a/clips-6s.md` (editor). A6-1 (`BA-P4` + `BA-P5`, desde `BA-P4` v1 con REF-01, REF-02 y REF-38) está listo y va arriba; A6-2, A6-3 y A6-4 quedan pendientes de sus imágenes. Cambios de la v15: máximo 4 imágenes por toma (límite de Higgsfield). Los 9 fotogramas del bloque A adjuntan solo las poses recortadas y el fondo (y, en `BA-P10`, la ficha y las expresiones de Sunny); las fichas de los personajes con pose y las hojas de grupo salen de la lista y quedan en el texto. Los 11 planos de otros bloques que pasaban de 4 se recortan: primero el fondo, luego las fichas (Sunny primero) y luego los objetos. En 5 de ellos no cabe la ficha de Scholar: hay una lámina combinada propuesta, pendiente de consulta. Cambios de la v14: `LARVA-F1` y `LARVA-F2` vuelven a copiarse tal cual de la ficha de la larva, que ya los trae seguros, en todos los prompts vigentes, en REF-71 y en las variantes; las variantes v1b y v2b que solo cambiaban el bloque de la larva quedan marcadas «Sobra desde la v14»; `BA-P1` con Sunny y el corpulento de frente o de tres cuartos a la cámara y `BA-P10` con la larva fuera de cuadro, como el `poses.md` ajustado. Cambios de la v13: método de Luis en el bloque A (entornos, personajes y poses por separado; cada fotograma junta ficha + pose recortada + fondo); hojas de poses REF-68 a REF-71 en la Parte 1, por generar, con el bloque de formato de `produccion/inventario-visual.md` y las poses de `piloto-bloque-a/poses.md`; REF-67 descartada; orden de generación del inventario v3 (REF-65, REF-66, REF-68 a REF-71 y después los 9 fotogramas); `BA-P1` a `BA-P10`, menos `BA-P4` v1 (aprobada), reescritos en composición, con las imágenes numeradas, la pose del fotograma inicial y la del final en los de video, y la versión anterior conservada debajo de cada plano. Cambios de la v12: dos fondos nuevos del bloque A en la Parte 1, por generar con REF-12 v2 como referencia de imagen (REF-65, fondo C1 hacia la pared; REF-66, fondo C2 hacia el abismo) y la hoja de escala del bulto REF-67, opcional; arriba, el orden de generación (primero REF-65 y REF-66, después los planos); cada plano del bloque A adjunta el fondo de su columna Escenario (C1 = REF-65, C2 = REF-66, C3 = REF-12 v2) y lleva la luz nueva del storyboard (C1: hoguera de frente contra la roca y luna detrás de la cámara; C2: contraluz de luna desde el abismo). Cambios de la v11: revisión 2 · piloto (`BA-P1` v3, `BA-P2` v2, `BA-P3` v3, `BA-P5` v2, `BA-P6` v3 y `BA-P9` v2 por rehacer; `BA-P4` v1 y REF-12 v2 aprobadas); eje del bloque A (cámara desde la hoguera hacia la pared, Sunny a la derecha del corpulento) y el Rey al pie de la pared; Sunny de pie en `BA-P2`; campamento con la franja libre entre el círculo y la pared; `LARVA-F1` calva; `VETERANO-F1` a caballo o a pie. Cambios de la v10: el generador bloqueó por violencia algunos rehaceres del bloque A; los planos con el mismo riesgo (el zarpazo sobre el corpulento, el cuerpo tendido, la larva y su aparición) llevan su prompt vigente marcado «Posible rechazo del filtro (2026-11-29)» y debajo una variante segura (v2b o v1b), con la misma escena y el lenguaje suavizado; `BA-P3` con el sitio corregido por el storyboard (entre la caravana y la pared) y una variante v2b de un solo estado, sobre la de Luis. Cambios de la v9: verificación del bloque A contra el volumen 01 (`BA-P1` v2 con el círculo apretado y los soldados repartiendo agua, `BA-P8` v2 nuevo con el cuerpo del corpulento, `BA-P10` v2 con el Rey reconocible y la larva fuera de cuadro); bayas de Bloodbane esparcidas en la nieve en todos los bloques del campamento y en su fragmento; los dos bloques completos de `SOLDADOS-F1`; REF-12 pasa a v2, por rehacer. Cambios de la v8: revisión 2 parcial del bloque A (arriba, «Bloque A: rehacer», imágenes v2 de `BA-P1`, `BA-P3`, `BA-P6`, `BA-P7` y `BA-P10`, y `BA-P9` opcional); soldados a pie en el campamento y bloque «Con gente» del campamento, sin tiendas; los 8 planos con FX-01 en color; nombre de archivo de cada plano. Cambios de la v7: las 64 hojas aprobadas (REF-49 v6); arriba queda solo el paso siguiente. Cambios de la v6: 63 hojas aprobadas tras la tanda v5; arriba solo queda la REF-49 y el paso siguiente (imágenes de un bloque para la animática). Cambios de la v5: 52 hojas aprobadas tras la tanda v3 y, arriba, «Lo que falta generar» con las 12 por rehacer y su prompt corregido. Cambios de la v4: estado de cada hoja tras la revisión del director de arte (arriba, y en cada plano y cada hoja), los prompts corregidos de las 11 hojas por rehacer y el verde oliva del Imperio que decidió Luis (Héroe, soldados, veterano, caballo, lanza). Cambios de la v3: fichas sin «razor» ni «sharpened», fragmentos nuevos de la espada de Héroe, la espada imperial, la capa y las botas, el látigo y la espada rota en la mano de Sunny (`BR-P2`), y la hoja del cuchillo con su variante segura (el original rechazado se guarda). Cambios de la v2: bloques nuevos de escenario (montaña de día, sendero B), fases `SOMBRAS-F4` y `VETERANO-F2`, hojas de vistas nuevas (SUNNY-F0, SUNNY-F2, HEROE-F2, HEROE-F3, ERUDITO-F2, SHIFTY-F2), fragmentos de objeto nuevos, 9 duraciones nuevas y la línea de narración o diálogo de cada plano.

> **Aviso para artista-prompts (director de arte, 30 nov 2026): noche sin luna en el campamento (caps. 3–8).** Luis lo decidió como en la novela [✓ Vol 01 pág. 25]. Todos los bloques de los planos del campamento (bloques A a F, BR) que dicen «moon», «moonlight», «moonlit» o «moon blue» se reescriben con la luz de `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` §3, §5 y §8: la hoguera, el resplandor de la nieve y un cielo negro cubierto, sin estrellas [◇ recomendado]; en C2, contraluz de la hoguera. **REF-12 v2 pasa a «regenerar»** (REF-12 v3); **REF-65 y REF-66, pendientes de reescritura** (filas 1 y 2 de abajo y Parte 1, grupo 6). La luna sigue en el sueño de entrada, en la creciente del cap. 10 y en las noches de los caps. 11–14 (campana, templo): esos bloques no cambian. Unos 170 bloques de este archivo nombran la luna (no todos son del campamento), por eso el aviso va aquí y no en cada uno. Los bloques no los toca el director de arte. **Estado (artista-prompts, v18, 30 nov 2026):** los bloques de escenario de las fichas ya están sin luna y `build.py` los copia; queda pendiente reescribir la luz propia de cada plano (`shots.py`), que aún nombra la luna en planos del campamento.

## Orden de generación del bloque A

**Regla: máximo 4 imágenes por toma.** Higgsfield solo deja adjuntar 4 imágenes por generación, además del prompt. Prioridad: el fondo, que siempre va; después las poses recortadas, que ya traen el vestuario y la cara; la ficha, solo para un personaje sin pose de hoja o para una cara en primer plano (REF-02, REF-20). Los extras del fondo (soldados, prisioneros, la caravana) van descritos en el texto, no adjuntos.

Método de Luis (`produccion/inventario-visual.md`, «Hoja de poses»; `piloto-bloque-a/inventario.md` v3): los entornos, los personajes y las poses se generan por separado, y cada fotograma junta tres referencias, **ficha + pose recortada + fondo vacío**. Cada lámina pasa por el supervisor sobre su PNG antes de generar la siguiente.

| # | Lámina | Adjuntar como referencia de imagen | Prompt |
|---|---|---|---|
| 1 | **REF-65** · fondo C1, desde la hoguera hacia la pared (`BA-P1`, `BA-P3` a `BA-P8`) | REF-12 v2 | Parte 1, grupo 6 |
| 2 | **REF-66** · fondo C2, contraplano hacia el abismo (`BA-P9`, `BA-P10`) | REF-12 v2 | Parte 1, grupo 6 |
| 3 | **REF-68** · hoja de poses L1, el Rey se despliega y ataca (6 poses) | REF-01 v5 y REF-02 | Parte 1, grupo 1 |
| 4 | **REF-69** · hoja de poses L2, Sunny encadenado al corpulento (5 poses; los pies de Sunny con trapos, como en REF-03) | REF-03, REF-36 y REF-17 | Parte 1, grupo 2 |
| 5 | **REF-70** · hoja de poses L3, Sunny bajo la lluvia de rocas (4 poses) | REF-03 y REF-17 | Parte 1, grupo 2 |
| 6 | **REF-71** · hoja de poses L4, el cadáver se vuelve larva (5 poses; la última, por el riesgo con el filtro; tiene variante de 4 poses) | REF-36 y REF-15 v5 | Parte 1, grupo 8 |
| 7 | **Los 9 fotogramas**, abajo: `BA-P1`, `BA-P2`, `BA-P3`, `BA-P5`, `BA-P6`, `BA-P7`, `BA-P8`, `BA-P9` y `BA-P10`. **`BA-P4` v1 ya está aprobada** y no se rehace | Las que dice cada plano, numeradas (image 1, image 2…) | Abajo |

**REF-67** (hoja de escala del bulto) queda **descartada**: la cubre la pose L1-1 de REF-68, con la silueta humana de escala. Su ID no se reutiliza.

**Recorte de las poses:** de la hoja aprobada se recorta solo la pose que dice cada plano (`REF-NN · Lx-y`, la tabla «Qué pose usa cada plano» de `poses.md`) y se adjunta como imagen suelta. En los planos de video, el fotograma inicial y el final llevan las mismas imágenes y cambian solo la pose.

## Bloque A en clips de 6 s

El editor dividió el bloque A en clips de 6 s (`piloto-bloque-a/clips-6s.md`), que Luis genera de uno en uno. **A6-1 va primero:** no necesita ninguna imagen nueva. Los prompts de A6-2, A6-3 y A6-4 están en `clips-6s.md` y en `clips-video.md`, pendientes de sus imágenes.

### A6-1 · `BA-P4` + `BA-P5` · prompt de video, 6 s

**Imágenes que se adjuntan** (máximo 4; la 1 es el fotograma inicial):

1. `sunny-rey-BA-P4-v1.png` · `BA-P4` v1, aprobada
2. REF-01 v5 · `ref-01-rey-de-la-montana-f2-v5.png`
3. REF-02 v1 · `ref-02-rey-de-la-montana-cabeza-v1.png`
4. REF-38 v1 · `ref-38-esclavos-caravana-v1.png`

```
One single continuous shot, no cuts, the camera moves only as described below. The monster is the Mountain King exactly as in the references: five milky white blind eyes in an arc with no pupils that never move, no ears, four arms: two long many-jointed upper arms ending in bone claws as long as swords, two shorter lower arms with grey almost human hands, about two and a half times the height of the men, the rock wall behind it. Prisoners fall and scatter in panic, soldiers on foot only, no riders, no horses. No impact flash; full color throughout. Image 1 is the start frame: the low-angle close-up of the snow-covered mound of dirty fur with five milky white eyes, against the black rock wall. Image 2 is the character sheet of the Mountain King: keep its design exactly. Image 3 is the head detail sheet of the Mountain King: keep its five eyes and its mouth exactly. Image 4 is the group sheet of the chained prisoners: keep their clothing and chains exactly. 6-second shot, one continuous camera move, no cuts. 0 to 2 seconds: start exactly on image 1. Five milky white pupil-less eyes open slowly, one after another, in the mound, snow crumbling off the fur around them; the eyes are blind and stay fixed, they never move; a slow push toward the eyes. 2 to 6 seconds: the camera pulls back and tilts up in one smooth move while the mound unfolds at the foot of the rock wall: short thick legs, a thin hunched torso, four arms spreading, two long many-jointed upper arms ending in long bone claws and two shorter lower arms with grey almost human hands, the joints cracking and unfolding one by one, snow and ice sliding off the matted fur, until it stands at full height, about four meters tall, about two and a half times the height of the prisoners, hunched, the long arms hanging, blotting out the rock and the night sky. In the foreground the chained prisoners of image 4 fall in panic over one another, dragged by the long iron chain, not in an orderly line; imperial soldiers on foot among them; no riders and no mounted horses. The monster does not roar or howl. Camera: camera C1, from beside the bonfire toward the black rock wall, low angle; it starts as a close-up on the eyes and ends as a wide shot of the monster at full height in front of the rock wall; one continuous pull back and tilt up, no handheld shake. Character: the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin. Light and color: bonfire light from the front and from below on the monster, against the black rock wall, a thin cold blue rim of moonlight on its fur, the moon behind the camera and out of frame; the eyes bone white on black. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

## Bloque A: fotogramas en composición (v13)

Cada prompt empieza por «Generate a single image, not a grid or sheet.», numera las imágenes que se adjuntan (fichas, poses recortadas y fondo, en ese orden), pide mantener el vestuario, la escala y la dirección del movimiento según el eje, y lleva la luz del storyboard: en C1, la hoguera de frente contra la roca y la luna detrás de la cámara; en C2, contraluz de luna desde el abismo; en C3, azul de luna y naranja revuelto. Debajo de cada uno se conserva, plegada, la versión anterior (escena completa).

**Entrega:** cada fotograma suelto, en PNG, a resolución completa, sin rótulos ni recortes, con el nombre que dice cada plano (`sunny-rey-BA-P1-v4.png`…); los fotogramas finales de los clips, con `-final` (`sunny-rey-BA-P9-v3-final.png`).

### Fotograma · N.º 15 · `sunny-rey-BA-P1` · 5 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v17 (artista-prompts) · imagen **v4**, en composición (ficha + pose + fondo, método de Luis) · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BA-P1-v4.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Imágenes que adjuntar, en este orden** (2 de 4 como máximo; 0 aprobadas; las poses y los fondos se generan antes, ver «Orden de generación»):
  - **image 1** · pose recortada **REF-69 · L2-1**: REF-69 (Sunny · hoja de poses L2, encadenado al corpulento (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-03, REF-36 y REF-17 como referencia de imagen).
  - **image 2** · fondo: REF-65 (Campamento de la hoguera · fondo C1, desde la hoguera hacia la pared (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-12 v2 (`ref-12-campamento-hoguera-v2.png`) como referencia de imagen).
- **Bloques copiados:** fases `SUNNY-F1`, `CORPULENTO-F1`, `PRISIONEROS-F1`, `SOLDADOS-F1 · a pie, en el campamento`.
- **Narración / diálogo (storyboard):** N6.
- **Duración:** 5 s.

**Imagen · v4**
```
Generate a single image, not a grid or sheet. Use the attached images: image 1 is the cropped pose REF-69 · L2-1 of Sunny chained to the burly man; image 2 is the empty background plate REF-65 (camera C1: from beside the bonfire toward the black rock wall). Wide shot, eye level, static, the calm before the attack: Sunny and the burly man in the pose of image 1, sitting hunched side by side at the cold outer edge of a tight circle of chained prisoners around the bonfire, on the side facing the rock wall, both facing the camera or in three-quarter view toward it, not seen from behind, their backs to the freezing dark, far from the warmth, their legs hidden in deep shadow and drifted snow; the chained prisoners pressed together around the fire sharing warmth, the stronger ones closest to the flames; two imperial soldiers on foot walking among the prisoners handing out water. Place everything into the empty background of image 2, keeping its camera, its rock ledge, its cart and its bonfire exactly as they are. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; the burly man: huge broad muscular bald man, bull neck, heavy brows, deep frown, scars on his arms and forehead, fully clothed in a sleeveless dark grey tunic stretched tight across the shoulders, the back of the tunic torn open diagonally with dark stains along the tear, ragged dark grey trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain, a long iron chain running from the shackles; a long line of gaunt, weary men and women, fully clothed in ragged faded grey and brown tunics and trousers, some with tattered blankets over their shoulders, feet wrapped in dirty cloth rags, iron shackles on their wrists, each pair of shackles fixed to a long iron chain linking the whole line, heads bowed against the wind, frost in their hair; imperial soldiers: weathered grown men with short hair and short beards, some with brown wool hoods, fully clothed in ancient-style hardened brown leather cuirasses with skirts of leather strips over faded dark olive green wool tunics, plain brown leather boots, a small bronze badge on the belt, short swords at the hip, standing on foot and holding wooden spears with iron leaf-shaped heads, dismounted. Keep each character's outfit and face exactly as in the attached pose images; keep the scale: Sunny short and slight next to the huge burly man, the prisoners and soldiers at the same human scale; keep the direction of movement along the axis: camera from the bonfire toward the rock wall; Sunny on the right of the burly man, the chain running from Sunny to the left toward him. Light and color: calm bonfire light from the front against the black rock wall, the moon behind the camera and out of frame, only a thin cold blue rim of moonlight on the edges of the rocks and the snow. No riders and no horses in the camp. Sunny's feet out of frame. Every prisoner is linked by the long iron chain. Only one young man with messy black hair in the scene: Sunny; the other prisoners are older, grey-haired, bearded or hooded. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Deriva muy lenta (100 % a 102 % en 5 s). Humo y nieve en partículas.

<details><summary>Versión anterior · v3, escena completa (antes del método de Luis). Se conserva; no se usa con el método nuevo.</summary>


- **Archivo que entrega Luis:** `sunny-rey-BA-P1-v3.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (5 de 6 aprobadas):
  - REF-65 (Campamento de la hoguera · fondo C1, desde la hoguera hacia la pared (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-12 v2 (`ref-12-campamento-hoguera-v2.png`) como referencia de imagen).
  - REF-03 (Sunny · hoja de vistas, fase 1 encadenado (SUNNY-F1)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-03-sunny-f1-v1.png`.
  - REF-38 (Prisioneros de la caravana · hoja de grupo): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-38-esclavos-caravana-v1.png`.
  - REF-36 (Prisionero corpulento · hoja de vistas): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-36-esclavo-corpulento-v5.png`.
  - REF-37 (Soldados imperiales · hoja de grupo): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-37-soldados-imperiales-v1.png`.
  - REF-17 (Objeto · grilletes y cadena): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-17-grilletes-cadena-v1.png`.
- **Bloques copiados:** fases `SUNNY-F1`, `PRISIONEROS-F1`, `CORPULENTO-F1`, `SOLDADOS-F1 · a pie, en el campamento`; escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Establishing»; objetos `biblioteca/objetos/shadow-slave/grilletes-cadena.md` «Fragmento para planos».
- **Narración / diálogo (storyboard):** N6.
- **Duración:** 5 s.

**Imagen**
```
Wide shot, eye level, static: calm before the attack, the bonfire, chained prisoners pressed together in a tight circle around the fire sharing warmth, the stronger ones closest to the flames, Sunny and the burly man chained side by side at the cold outer edge of the circle on the side facing the rock wall of the mountain, Sunny on the right of the burly man, both seen from behind, their backs to the freezing dark, far from the warmth, their legs hidden in deep shadow and drifted snow, two imperial soldiers on foot walking among the prisoners handing out water. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; a long line of gaunt, weary men and women, fully clothed in ragged faded grey and brown tunics and trousers, some with tattered blankets over their shoulders, feet wrapped in dirty cloth rags, iron shackles on their wrists, each pair of shackles fixed to a long iron chain linking the whole line, heads bowed against the wind, frost in their hair; the burly man: huge broad muscular bald man, bull neck, heavy brows, deep frown, scars on his arms and forehead, fully clothed in a sleeveless dark grey tunic stretched tight across the shoulders, the back of the tunic torn open diagonally with dark stains along the tear, ragged dark grey trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain, a long iron chain running from the shackles; imperial soldiers: weathered grown men with short hair and short beards, some with brown wool hoods, fully clothed in ancient-style hardened brown leather cuirasses with skirts of leather strips over faded dark olive green wool tunics, plain brown leather boots, a small bronze badge on the belt, short swords at the hip, standing on foot and holding wooden spears with iron leaf-shaped heads, dismounted. Set: a night camp on a black mountainside where an ancient snowy road widens into a clearing, sheltered under an overhanging black rock ledge with icicles, a great bonfire in the center, ragged figures huddled in a circle around the fire, a wide strip of open trampled snow between the circle and the rock wall, a heavy wooden cart parked sideways at the high end of the clearing with its back toward a bottomless black abyss, small low bushes with red berries scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, the bonfire the only light, warm orange firelight from below, a faint cold blue-grey glow reflected off the snow at the edges, everything beyond the firelight sinking into black, no moon, no moonlight. Objects: heavy iron shackles on both wrists joined by a short thin iron chain, fixed to a long thick iron chain linking the line. Light and color: calm bonfire light from the front against the black rock wall, the moon behind the camera and out of frame, only a thin cold blue rim of moonlight on the edges of the rocks and the snow. No riders and no horses in the camp. Sunny's feet out of frame. Every prisoner is linked by the long iron chain. Only one young man with messy black hair in the scene: Sunny; the other prisoners are older, grey-haired, bearded or hooded. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Deriva muy lenta (100 % a 102 % en 5 s). Humo y nieve en partículas.

</details>

### Fotograma · N.º 16 · `sunny-rey-BA-P2` · 2 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v17 (artista-prompts) · imagen **v3**, en composición (ficha + pose + fondo, método de Luis) · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BA-P2-v3.png` y el fotograma final `sunny-rey-BA-P2-v3-final.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Imágenes que adjuntar, en este orden** (2 de 4 como máximo; 0 aprobadas; las poses y los fondos se generan antes, ver «Orden de generación»):
  - **image 1** · pose recortada **REF-70 · L3-1**: REF-70 (Sunny · hoja de poses L3, bajo la lluvia de rocas (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-03 y REF-17 como referencia de imagen).
  - **image 2** · fondo: REF-12 (Campamento de la hoguera): **por regenerar** (prompt nuevo en «Estado de las hojas»; adjuntar ref-12-campamento-hoguera-v2.png solo como planta (no como luz); ver la ficha).
- **Poses (`poses.md`):** fotograma inicial **REF-70 · L3-1**; fotograma final **REF-70 · L3-3** (mismas imágenes, cambiando solo la pose).
- **Bloques copiados:** fases `SUNNY-F1`, `PRISIONEROS-F1`; efectos `FX-06` (Escombros en cubos).
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 2 s en montaje. Genera el clip más corto que dé el modelo y recorta a 2 s.

**Imagen · v3 · fotograma inicial**
```
Generate a single image, not a grid or sheet. Use the attached images: image 1 is the cropped pose REF-70 · L3-1 of Sunny; image 2 is the empty camp REF-12 v2 (camera C3: from the end of the paved road, along the stone platform). Medium shot, low angle: Sunny in the pose of image 1, standing rigid and looking up at the sky, as a shower of rocks and ice crashes down on the camp; behind him the chained prisoners falling and dragging each other down by the heavy chain; no riders, no horses in frame. Place everything into the empty background of image 2, keeping its camera, its rock ledge, its cart and its bonfire exactly as they are. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; a long line of gaunt, weary men and women, fully clothed in ragged faded grey and brown tunics and trousers, some with tattered blankets over their shoulders, feet wrapped in dirty cloth rags, iron shackles on their wrists, each pair of shackles fixed to a long iron chain linking the whole line, heads bowed against the wind, frost in their hair. Effects: debris breaking into angular cube-shaped chunks of ice and rock. Keep each character's outfit and face exactly as in the attached pose images; keep the scale: Sunny at human scale among the prisoners, the chunks of ice and rock up to the size of a torso; keep the direction of movement along the axis: camera along the stone platform; Sunny steps back toward the far end of the frame, the long chain from his shackles running out of the side of the frame toward the burly man. Light and color: moon blue and churning orange firelight. Sunny's feet out of frame. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen · v3 · fotograma final** (archivo `sunny-rey-BA-P2-v3-final.png`; para el modelo de video que admita fotograma final)
```
Generate a single image, not a grid or sheet. Use the attached images: image 1 is the cropped pose REF-70 · L3-3 of Sunny; image 2 is the empty camp REF-12 v2 (camera C3: from the end of the paved road, along the stone platform). Medium shot, low angle: Sunny in the pose of image 1, one step back, covering his face with his forearm as a chunk of ice the size of a torso shatters in front of him; behind him the chained prisoners falling and dragging each other down by the heavy chain; no riders, no horses in frame. Place everything into the empty background of image 2, keeping its camera, its rock ledge, its cart and its bonfire exactly as they are. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; a long line of gaunt, weary men and women, fully clothed in ragged faded grey and brown tunics and trousers, some with tattered blankets over their shoulders, feet wrapped in dirty cloth rags, iron shackles on their wrists, each pair of shackles fixed to a long iron chain linking the whole line, heads bowed against the wind, frost in their hair. Effects: debris breaking into angular cube-shaped chunks of ice and rock. Keep each character's outfit and face exactly as in the attached pose images; keep the scale: Sunny at human scale among the prisoners, the chunks of ice and rock up to the size of a torso; keep the direction of movement along the axis: camera along the stone platform; Sunny steps back toward the far end of the frame, the long chain from his shackles running out of the side of the frame toward the burly man. Light and color: moon blue and churning orange firelight. Sunny's feet out of frame. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
Rocks and blocks of ice rain down from the dark sky and shatter into angular cube-shaped chunks on impact, figures flinch and scatter, the bonfire flares; violent camera shake. Keep character designs identical to the reference image.
```

<details><summary>Versión anterior · v2, escena completa (antes del método de Luis). Se conserva; no se usa con el método nuevo.</summary>


- **Archivo que entrega Luis:** `sunny-rey-BA-P2-v2.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 3 aprobadas):
  - REF-12 (Campamento de la hoguera): **por regenerar** (prompt nuevo en «Estado de las hojas»; adjuntar ref-12-campamento-hoguera-v2.png solo como planta (no como luz); ver la ficha).
  - REF-03 (Sunny · hoja de vistas, fase 1 encadenado (SUNNY-F1)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-03-sunny-f1-v1.png`.
  - REF-38 (Prisioneros de la caravana · hoja de grupo): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-38-esclavos-caravana-v1.png`.
- **Bloques copiados:** fases `SUNNY-F1`, `PRISIONEROS-F1`; efectos `FX-06` (Escombros en cubos), `FX-10` (Sacudida de cámara); escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 2 s en montaje. Genera el clip más corto que dé el modelo y recorta a 2 s.

**Imagen**
```
Medium shot, low angle: a shower of rocks and ice crashing down on the camp, chained prisoners falling and dragging each other down by the heavy chain, imperial soldiers on foot shouting, no riders, no horses in frame, Sunny still standing among them, taking one measured step back as a chunk of ice bursts in front of him. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; a long line of gaunt, weary men and women, fully clothed in ragged faded grey and brown tunics and trousers, some with tattered blankets over their shoulders, feet wrapped in dirty cloth rags, iron shackles on their wrists, each pair of shackles fixed to a long iron chain linking the whole line, heads bowed against the wind, frost in their hair. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Effects: debris breaking into angular cube-shaped chunks of ice and rock; camera shake in the direction of the hit. Light and color: moon blue and churning orange firelight. Sunny's feet out of frame. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
Rocks and blocks of ice rain down from the dark sky and shatter into angular cube-shaped chunks on impact, figures flinch and scatter, the bonfire flares; violent camera shake. Keep character designs identical to the reference image.
```

</details>

### Fotograma · N.º 17 · `sunny-rey-BA-P3` · 3 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v17 (artista-prompts) · imagen **v4**, en composición (ficha + pose + fondo, método de Luis) · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BA-P3-v4.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Imágenes que adjuntar, en este orden** (2 de 4 como máximo; 0 aprobadas; las poses y los fondos se generan antes, ver «Orden de generación»):
  - **image 1** · pose recortada **REF-68 · L1-1**: REF-68 (Rey de la Montaña · hoja de poses L1, se despliega y ataca (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-01 v5 y REF-02 como referencia de imagen).
  - **image 2** · fondo: REF-65 (Campamento de la hoguera · fondo C1, desde la hoguera hacia la pared (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-12 v2 (`ref-12-campamento-hoguera-v2.png`) como referencia de imagen).
- **Bloques copiados:** fases `REY-F1`, `PRISIONEROS-F1`. En `REY-F1` se quita «falling among a shower of rocks and ice»: la pose es un bulto quieto.
- **Duración:** 3 s.

**Imagen · v4**
```
Generate a single image, not a grid or sheet. Use the attached images: image 1 is the cropped pose REF-68 · L1-1 of the Mountain King; image 2 is the empty background plate REF-65 (camera C1: from beside the bonfire toward the black rock wall). Wide shot, low angle, single still frame: the folded mound of image 1, resting motionless at the foot of the rock wall under the overhanging ledge, in the strip of open snow between the wall and the outer edge of the circle of chained prisoners, the bonfire and the cart to one side; the chained prisoners frozen in fear at the edge of the firelight, the closest of them only a few steps from the mound; the body fully folded, no unfolding or standing pose. Place everything into the empty background of image 2, keeping its camera, its rock ledge, its cart and its bonfire exactly as they are. Characters: a huge folded mound of dirty snow-covered fur the size of a rider on horseback, crusted with ice, the tip of one long bone claw showing; a long line of gaunt, weary men and women, fully clothed in ragged faded grey and brown tunics and trousers, some with tattered blankets over their shoulders, feet wrapped in dirty cloth rags, iron shackles on their wrists, each pair of shackles fixed to a long iron chain linking the whole line, heads bowed against the wind, frost in their hair. Keep each character's outfit and face exactly as in the attached pose images; keep the scale: the mound as tall as a rider on horseback, about one and a half times the height of the prisoners; keep the direction of movement along the axis: camera from the bonfire toward the rock wall; the mound fills the foot of the wall, the rock wall fills the background. Light and color: churned bonfire light from the front and from below against the black rock wall, the moon behind the camera and out of frame, only a thin cold blue rim of moonlight on the edges of the rocks and the snow, smoke. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija, en silencio. Empuje imperceptible (100 % a 103 % en 3 s).

<details><summary>Versión anterior · v3, escena completa (antes del método de Luis). Se conserva; no se usa con el método nuevo.</summary>


- **Archivo que entrega Luis:** `sunny-rey-BA-P3-v3.png` (o `sunny-rey-BA-P3-v3b.png` si usa la variante) (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 3 aprobadas):
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
  - REF-65 (Campamento de la hoguera · fondo C1, desde la hoguera hacia la pared (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-12 v2 (`ref-12-campamento-hoguera-v2.png`) como referencia de imagen).
  - REF-38 (Prisioneros de la caravana · hoja de grupo): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-38-esclavos-caravana-v1.png`.
- **Bloques copiados:** fases `REY-F1`, `PRISIONEROS-F1`; golpes/poderes `REY-G04`; escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente».
- **Duración:** 3 s.

**Imagen** · v3 (al pie de la pared, entre la pared y el borde del círculo; prompt del supervisor, revisión 2 · piloto). Es la vigente.
```
Wide shot, low angle, static, looking toward the rock wall of the mountain: a hunched mound of dirty snow-covered fur, as tall as a rider on horseback, sitting perfectly still at the foot of the rock wall under the overhanging ledge, in the strip of ground between the wall and the outer edge of the circle of chained prisoners, the bonfire and the cart to one side, prisoners frozen in fear at the edge of the firelight, the closest of them only a few steps from the mound. Characters: a huge folded mound of dirty snow-covered fur the size of a rider on horseback, crusted with ice, the tip of one long bone claw showing, falling among a shower of rocks and ice; a long line of gaunt, weary men and women, fully clothed in ragged faded grey and brown tunics and trousers, some with tattered blankets over their shoulders, feet wrapped in dirty cloth rags, iron shackles on their wrists, each pair of shackles fixed to a long iron chain linking the whole line, heads bowed against the wind, frost in their hair. Action: a hunched mound like dirty snow, the size of a mounted rider, crashes down from the night sky between a column of chained prisoners and the black mountain rock wall, amid falling rocks and ice, then unfolds into a towering four-armed furred monster. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Light and color: churned bonfire light from the front and from below against the black rock wall, the moon behind the camera and out of frame, only a thin cold blue rim of moonlight on the edges of the rocks and the snow, smoke. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen · variante v3b, un solo estado** (archivo `sunny-rey-BA-P3-v3b.png`). Base: la variante de Luis en `produccion/contextos/piloto-bloque-a.md` (rama `mejora/agentes-contexto-calidad-v2`, «BA-P3 · Un solo estado de imagen» [◇]), con el sitio de la v3 y el bloque actual del campamento. Quita la caída y el despliegue de `REY-G04` y `REY-F1`: el bulto plegado, quieto. Pendiente de storyboard y director de arte; úsala si la v3 sale con el monstruo desplegado o en varias poses.
```
Wide shot, low angle, single still frame: a huge folded mound of dirty snow-covered fur, the size of a rider on horseback, resting motionless at the foot of the rock wall under the overhanging ledge, in the strip of ground between the wall and the outer edge of the circle of chained prisoners, looking toward the rock wall of the mountain, the bonfire and the cart to one side, prisoners frozen in fear at the edge of the firelight, the closest of them only a few steps from the mound. Characters: the mound: the body remains fully folded, crusted with ice, with the tip of one long bone claw showing; the fall has finished; no unfolding or standing pose; a long line of gaunt, weary men and women, fully clothed in ragged faded grey and brown tunics and trousers, some with tattered blankets over their shoulders, feet wrapped in dirty cloth rags, iron shackles on their wrists, each pair of shackles fixed to a long iron chain linking the whole line, heads bowed against the wind, frost in their hair. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Light and color: churned bonfire light from the front and from below against the black rock wall, the moon behind the camera and out of frame, only a thin cold blue rim of moonlight on the edges of the rocks and the snow, smoke. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija, en silencio. Empuje imperceptible (100 % a 103 % en 3 s).

</details>

### Fotograma · N.º 19 · `sunny-rey-BA-P5` · 4 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v17 (artista-prompts) · imagen **v3**, en composición (ficha + pose + fondo, método de Luis) · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BA-P5-v3.png` y el fotograma final `sunny-rey-BA-P5-v3-final.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Imágenes que adjuntar, en este orden** (2 de 4 como máximo; 0 aprobadas; las poses y los fondos se generan antes, ver «Orden de generación»):
  - **image 1** · pose recortada **REF-68 · L1-3**: REF-68 (Rey de la Montaña · hoja de poses L1, se despliega y ataca (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-01 v5 y REF-02 como referencia de imagen).
  - **image 2** · fondo: REF-65 (Campamento de la hoguera · fondo C1, desde la hoguera hacia la pared (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-12 v2 (`ref-12-campamento-hoguera-v2.png`) como referencia de imagen).
- **Poses (`poses.md`):** fotograma inicial **REF-68 · L1-3**; fotograma final **REF-68 · L1-4** (mismas imágenes, cambiando solo la pose).
- **Clip:** En el clip C02 (con `BA-P4`) el fotograma inicial es la imagen de `BA-P4` v1 (L1-2) y el final, este fotograma final (L1-4).
- **Bloques copiados:** fases `REY-F2`, `PRISIONEROS-F1`.
- **Duración:** 4 s en montaje. Genera el clip más corto que dé el modelo y recorta a 4 s.

**Imagen · v3 · fotograma inicial**
```
Generate a single image, not a grid or sheet. Use the attached images: image 1 is the cropped pose REF-68 · L1-3 of the Mountain King; image 2 is the empty background plate REF-65 (camera C1: from beside the bonfire toward the black rock wall). Wide shot, low angle: at the foot of the rock wall, the Mountain King in the pose of image 1, half unfolded, the long limbs opening, snow sliding off the fur, the torso still folded; in the foreground the chained prisoners fallen and scattered in panic, falling over one another, dragged by the chain, not in an orderly line; imperial soldiers on foot, no riders, no horses in frame. Place everything into the empty background of image 2, keeping its camera, its rock ledge, its cart and its bonfire exactly as they are. Characters: the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin; a long line of gaunt, weary men and women, fully clothed in ragged faded grey and brown tunics and trousers, some with tattered blankets over their shoulders, feet wrapped in dirty cloth rags, iron shackles on their wrists, each pair of shackles fixed to a long iron chain linking the whole line, heads bowed against the wind, frost in their hair. Keep each character's outfit and face exactly as in the attached pose images; keep the scale: standing, the monster is about two and a half times the height of the prisoners near it; keep the direction of movement along the axis: camera from the bonfire toward the rock wall; the monster rises vertically from the foot of the wall. Light and color: bonfire light from the front and from below on the monster, against the black rock wall, a thin cold blue rim of moonlight on its fur, the moon behind the camera and out of frame. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen · v3 · fotograma final** (archivo `sunny-rey-BA-P5-v3-final.png`; para el modelo de video que admita fotograma final)
```
Generate a single image, not a grid or sheet. Use the attached images: image 1 is the cropped pose REF-68 · L1-4 of the Mountain King; image 2 is the empty background plate REF-65 (camera C1: from beside the bonfire toward the black rock wall). Wide shot, low angle: at the foot of the rock wall, the Mountain King in the pose of image 1, standing at full height, hunched on short thick legs, the long arms hanging, blotting out the rock and the night sky; in the foreground the chained prisoners fallen and scattered in panic, falling over one another, dragged by the chain, not in an orderly line; imperial soldiers on foot, no riders, no horses in frame. Place everything into the empty background of image 2, keeping its camera, its rock ledge, its cart and its bonfire exactly as they are. Characters: the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin; a long line of gaunt, weary men and women, fully clothed in ragged faded grey and brown tunics and trousers, some with tattered blankets over their shoulders, feet wrapped in dirty cloth rags, iron shackles on their wrists, each pair of shackles fixed to a long iron chain linking the whole line, heads bowed against the wind, frost in their hair. Keep each character's outfit and face exactly as in the attached pose images; keep the scale: standing, the monster is about two and a half times the height of the prisoners near it; keep the direction of movement along the axis: camera from the bonfire toward the rock wall; the monster rises vertically from the foot of the wall. Light and color: bonfire light from the front and from below on the monster, against the black rock wall, a thin cold blue rim of moonlight on its fur, the moon behind the camera and out of frame. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
The mound unfolds and rises to full height, four arms spreading, joints cracking, snow sliding off the fur; slow tilt up from the legs to the head as it blots out the night sky. Keep character designs identical to the reference image.
```

<details><summary>Versión anterior · v2, escena completa (antes del método de Luis). Se conserva; no se usa con el método nuevo.</summary>


- **Archivo que entrega Luis:** `sunny-rey-BA-P5-v2.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 3 aprobadas):
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
  - REF-65 (Campamento de la hoguera · fondo C1, desde la hoguera hacia la pared (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-12 v2 (`ref-12-campamento-hoguera-v2.png`) como referencia de imagen).
  - REF-38 (Prisioneros de la caravana · hoja de grupo): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-38-esclavos-caravana-v1.png`.
- **Bloques copiados:** fases `REY-F2`, `PRISIONEROS-F1`; golpes/poderes `REY-G04`; escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente».
- **Duración:** 4 s en montaje. Genera el clip más corto que dé el modelo y recorta a 4 s.

**Imagen**
```
Wide shot, low angle: at the foot of the rock wall, the mound unfolds into the full monster, about two and a half times the height of the soldiers and prisoners near it, short thick legs, hunched torso, four arms, blotting out the rock and the night sky, chained prisoners fallen and scattered in panic in the foreground, imperial soldiers on foot, no riders, no horses in frame. Characters: the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin; a long line of gaunt, weary men and women, fully clothed in ragged faded grey and brown tunics and trousers, some with tattered blankets over their shoulders, feet wrapped in dirty cloth rags, iron shackles on their wrists, each pair of shackles fixed to a long iron chain linking the whole line, heads bowed against the wind, frost in their hair. Action: a hunched mound like dirty snow, the size of a mounted rider, crashes down from the night sky between a column of chained prisoners and the black mountain rock wall, amid falling rocks and ice, then unfolds into a towering four-armed furred monster. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Light and color: bonfire light from the front and from below on the monster, against the black rock wall, a thin cold blue rim of moonlight on its fur, the moon behind the camera and out of frame. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
The mound unfolds and rises to full height, four arms spreading, joints cracking, snow sliding off the fur; slow tilt up from the legs to the head as it blots out the night sky. Keep character designs identical to the reference image.
```

</details>

### Fotograma · N.º 20 · `sunny-rey-BA-P6` · 2 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v17 (artista-prompts) · imagen **v4**, en composición (ficha + pose + fondo, método de Luis) · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BA-P6-v4.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Imágenes que adjuntar, en este orden** (3 de 4 como máximo; 0 aprobadas; las poses y los fondos se generan antes, ver «Orden de generación»):
  - **image 1** · pose recortada **REF-68 · L1-5**: REF-68 (Rey de la Montaña · hoja de poses L1, se despliega y ataca (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-01 v5 y REF-02 como referencia de imagen).
  - **image 2** · pose recortada **REF-69 · L2-2**: REF-69 (Sunny · hoja de poses L2, encadenado al corpulento (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-03, REF-36 y REF-17 como referencia de imagen).
  - **image 3** · fondo: REF-65 (Campamento de la hoguera · fondo C1, desde la hoguera hacia la pared (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-12 v2 (`ref-12-campamento-hoguera-v2.png`) como referencia de imagen).
- **Clip:** Fotograma inicial del clip C03 (con `BA-P7`); el final del clip es la imagen de `BA-P7` (L1-6 + L2-3).
- **Bloques copiados:** fases `REY-F2`, `SUNNY-F1`, `CORPULENTO-F1`.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 2 s en montaje. Genera el clip más corto que dé el modelo y recorta a 2 s.

**Imagen · v4**
```
Generate a single image, not a grid or sheet. Use the attached images: image 1 is the cropped pose REF-68 · L1-5 of the Mountain King; image 2 is the cropped pose REF-69 · L2-2 of Sunny chained to the burly man; image 3 is the empty background plate REF-65 (camera C1: from beside the bonfire toward the black rock wall). Medium shot framed from the knees up, low angle: in the background the Mountain King in the pose of image 1, at the foot of the rock wall, one long many-jointed arm raised high above its head, the long bone claw held up at the upper left in silhouette against the night sky, the blow not yet falling; in the foreground Sunny and the burly man in the pose of image 2, Sunny crouched with his head raised toward the monster, his weight on his right leg, about to jump, the burly man beside him; their feet out of frame. Place everything into the empty background of image 3, keeping its camera, its rock ledge, its cart and its bonfire exactly as they are. Characters: the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin; Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; the burly man: huge broad muscular bald man, bull neck, heavy brows, deep frown, scars on his arms and forehead, fully clothed in a sleeveless dark grey tunic stretched tight across the shoulders, the back of the tunic torn open diagonally with dark stains along the tear, ragged dark grey trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain, a long iron chain running from the shackles. Keep each character's outfit and face exactly as in the attached pose images; keep the scale: the monster two and a half times the height of Sunny and the burly man; keep the direction of movement along the axis: camera from the bonfire toward the rock wall; Sunny on the right of the burly man; the claw will come down diagonally from the upper left toward the burly man, and Sunny will jump to the right and toward the camera. Light and color: bonfire light from the front and from below, the black rock wall behind, the moon behind the camera and out of frame, only a thin cold blue rim of moonlight on the edges of the rocks and the snow. The stains along the tear of the burly man's tunic almost black, no red. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
The long arm rises slowly above the camp, joints unfolding one by one, the claw catching the firelight; Sunny looks up; static camera, hold half a second at the top. Keep character designs identical to the reference image.
```

<details><summary>Versión anterior · v3, escena completa (antes del método de Luis). Se conserva; no se usa con el método nuevo.</summary>


- **Archivo que entrega Luis:** `sunny-rey-BA-P6-v3.png` (o `sunny-rey-BA-P6-v3b.png` si usa la variante) (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (4 de 5 aprobadas):
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
  - REF-03 (Sunny · hoja de vistas, fase 1 encadenado (SUNNY-F1)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-03-sunny-f1-v1.png`.
  - REF-36 (Prisionero corpulento · hoja de vistas): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-36-esclavo-corpulento-v5.png`.
  - REF-17 (Objeto · grilletes y cadena): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-17-grilletes-cadena-v1.png`.
  - REF-65 (Campamento de la hoguera · fondo C1, desde la hoguera hacia la pared (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-12 v2 (`ref-12-campamento-hoguera-v2.png`) como referencia de imagen).
- **Bloques copiados:** fases `REY-F2`, `SUNNY-F1`, `CORPULENTO-F1`; golpes/poderes `REY-G01`; escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente»; objetos `biblioteca/objetos/shadow-slave/grilletes-cadena.md` «Fragmento para planos».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 2 s en montaje. Genera el clip más corto que dé el modelo y recorta a 2 s.

**Imagen** · v3 · **Posible rechazo del filtro (2026-11-29).** Se deja como está; si Higgsfield lo bloquea, usa la variante segura v3b de debajo.
```
Medium shot framed from the knees up, low angle: the Mountain King towering over Sunny and the burly man, two and a half times their height, one long many-jointed arm rising high with a bone claw as long as a sword, Sunny on the right of the burly man as in the previous shot, both facing the monster and looking up at the claw, the rock wall of the mountain behind the monster, their feet out of frame. Characters: the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin; Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; the burly man: huge broad muscular bald man, bull neck, heavy brows, deep frown, scars on his arms and forehead, fully clothed in a sleeveless dark grey tunic stretched tight across the shoulders, the back of the tunic torn open diagonally with dark stains along the tear, ragged dark grey trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain, a long iron chain running from the shackles. Action: the Mountain King slowly raises one long many-jointed arm high, the bone claw poised above them, lit from the front by the campfire, the blow not yet falling. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: heavy iron shackles on both wrists joined by a short thin iron chain, fixed to a long thick iron chain linking the line. Light and color: bonfire light from the front and from below, the black rock wall behind, the moon behind the camera and out of frame, only a thin cold blue rim of moonlight on the edges of the rocks and the snow. The stains along the tear of the burly man's tunic almost black, no red. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen · variante segura v3b** (archivo `sunny-rey-BA-P6-v3b.png`): la misma escena, con el lenguaje suavizado. Violencia sugerida, nunca explícita.
```
Medium shot framed from the knees up, low angle: the Mountain King towering over Sunny and the burly man, two and a half times their height, one long many-jointed arm raised high, a long bone claw in silhouette held up against the night sky, Sunny on the right of the burly man as in the previous shot, both facing the monster and looking up, the rock wall of the mountain behind the monster, their feet out of frame. Characters: the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin; Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; the burly man: huge broad muscular bald man, bull neck, heavy brows, deep frown, scars on his arms and forehead, fully clothed in a sleeveless dark grey tunic stretched tight across the shoulders, the back of the tunic torn open diagonally, ragged dark grey trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain, a long iron chain running from the shackles. Action: the Mountain King slowly raises one long many-jointed arm high, a long bone claw in silhouette held up in the air, lit from the front by the campfire, nothing falling yet. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: heavy iron shackles on both wrists joined by a short thin iron chain, fixed to a long thick iron chain linking the line. Light and color: bonfire light from the front and from below, the black rock wall behind, the moon behind the camera and out of frame, only a thin cold blue rim of moonlight on the edges of the rocks and the snow. The stains along the tear of the burly man's tunic almost black, no red. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
The long arm rises slowly above the camp, joints unfolding one by one, the claw catching the firelight; Sunny looks up; static camera, hold half a second at the top. Keep character designs identical to the reference image.
```

</details>

### Fotograma · N.º 21 · `sunny-rey-BA-P7` · 1 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v17 (artista-prompts) · imagen **v3**, en composición (ficha + pose + fondo, método de Luis) · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BA-P7-v3.png` (PNG suelto, a resolución completa, sin rótulos ni recortes). La v1 en blanco y negro también se entrega suelta (`sunny-rey-BA-P7-v1.png`): el editor la usa como los 2 fotogramas del FX-01.
- **Imágenes que adjuntar, en este orden** (3 de 4 como máximo; 0 aprobadas; las poses y los fondos se generan antes, ver «Orden de generación»):
  - **image 1** · pose recortada **REF-68 · L1-6**: REF-68 (Rey de la Montaña · hoja de poses L1, se despliega y ataca (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-01 v5 y REF-02 como referencia de imagen).
  - **image 2** · pose recortada **REF-69 · L2-3**: REF-69 (Sunny · hoja de poses L2, encadenado al corpulento (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-03, REF-36 y REF-17 como referencia de imagen).
  - **image 3** · fondo: REF-65 (Campamento de la hoguera · fondo C1, desde la hoguera hacia la pared (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-12 v2 (`ref-12-campamento-hoguera-v2.png`) como referencia de imagen).
- **Clip:** Fotograma final del clip C03: el cuadro de contacto. El inicio del clip es la imagen de `BA-P6` (L1-5 + L2-2).
- **Bloques copiados:** fases `SUNNY-F1`, `CORPULENTO-F1`, `REY-F2`; efectos `FX-02` (Smear), `FX-10` (Sacudida de cámara), `FX-01` (Impact frame) **en edición, no va en el prompt**.
- **FX-01:** la imagen y el video van **en color**. El impact frame en blanco y negro lo pone el editor sobre el cuadro de contacto.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 1 s en montaje. Genera el clip más corto que dé el modelo y recorta a 1 s.

**Imagen · v3**
```
Generate a single image, not a grid or sheet. Use the attached images: image 1 is the cropped pose REF-68 · L1-6 of the Mountain King; image 2 is the cropped pose REF-69 · L2-3 of Sunny chained to the burly man; image 3 is the empty background plate REF-65 (camera C1: from beside the bonfire toward the black rock wall). Medium shot, eye level, framed from the waist up, full color: Sunny and the burly man in the pose of image 2, Sunny in mid-air thrown sideways to the right, pulling the chain with both hands, the burly man as a dark silhouette crossing between him and the monster; behind them the Mountain King in the pose of image 1, its long bone claw in silhouette already swept down past the burly man, the torso turned with the swing; a burst of snow powder hides the moment, the claw never touching anyone in frame. Place everything into the empty background of image 3, keeping its camera, its rock ledge, its cart and its bonfire exactly as they are. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; the burly man: huge broad muscular bald man, bull neck, heavy brows, deep frown, scars on his arms and forehead, fully clothed in a sleeveless dark grey tunic stretched tight across the shoulders, the back of the tunic torn open diagonally with dark stains along the tear, ragged dark grey trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain, a long iron chain running from the shackles; the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin. Effects: smear frames, stretched motion blur shapes along the swing; camera shake in the direction of the hit. Keep each character's outfit and face exactly as in the attached pose images; keep the scale: the monster two and a half times the height of Sunny and the burly man; keep the direction of movement along the axis: camera from the bonfire toward the rock wall; the claw sweeps diagonally from the upper left down to the right; Sunny on the right of the burly man, jumping to the right and toward the camera. Light and color: full color, churned orange bonfire light from the front against the black rock wall, the moon behind the camera and out of frame, only a thin cold blue rim of moonlight on the edges of the rocks and the snow. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
Sunny dives sideways, the claw falls in a single frame with a smear, full color throughout, the burly man's figure in dark silhouette at the moment of the hit; camera shake in the direction of the hit. Keep character designs identical to the reference image.
```

<details><summary>Versión anterior · v2, escena completa (antes del método de Luis). Se conserva; no se usa con el método nuevo.</summary>


- **Archivo que entrega Luis:** `sunny-rey-BA-P7-v2.png` (o `sunny-rey-BA-P7-v2b.png` si usa la variante) (PNG suelto, a resolución completa, sin rótulos ni recortes). La v1 en blanco y negro también se entrega suelta (`sunny-rey-BA-P7-v1.png`): el editor la usa como los 2 fotogramas del FX-01.
- **Referencias que adjuntar** (4 de 5 aprobadas):
  - REF-03 (Sunny · hoja de vistas, fase 1 encadenado (SUNNY-F1)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-03-sunny-f1-v1.png`.
  - REF-36 (Prisionero corpulento · hoja de vistas): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-36-esclavo-corpulento-v5.png`.
  - REF-17 (Objeto · grilletes y cadena): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-17-grilletes-cadena-v1.png`.
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
  - REF-65 (Campamento de la hoguera · fondo C1, desde la hoguera hacia la pared (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-12 v2 (`ref-12-campamento-hoguera-v2.png`) como referencia de imagen).
- **Bloques copiados:** fases `SUNNY-F1`, `CORPULENTO-F1`; golpes/poderes `SUNNY-G06`, `REY-G01`; efectos `FX-01` (Impact frame) **en edición, no va en el prompt**, `FX-02` (Smear), `FX-10` (Sacudida de cámara); escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente»; objetos `biblioteca/objetos/shadow-slave/grilletes-cadena.md` «Fragmento para planos».
- **FX-01:** la imagen y el video van **en color**. El impact frame en blanco y negro lo pone el editor sobre el cuadro de contacto.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 1 s en montaje. Genera el clip más corto que dé el modelo y recorta a 1 s.

**Imagen** · v2 · **Posible rechazo del filtro (2026-11-29).** Se deja como está; si Higgsfield lo bloquea, usa la variante segura v2b de debajo.
```
Medium shot, eye level, framed from the waist up: Sunny throws himself sideways yanking the chain, the burly man left between him and the falling claw, the blow hidden in silhouette, full color. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; the burly man: huge broad muscular bald man, bull neck, heavy brows, deep frown, scars on his arms and forehead, fully clothed in a sleeveless dark grey tunic stretched tight across the shoulders, the back of the tunic torn open diagonally with dark stains along the tear, ragged dark grey trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain, a long iron chain running from the shackles. Action: Sunny throws himself sideways out of the path of a huge descending bone claw, a burly chained man left between him and the blow, framed from the waist up, campfire backlight, the impact hidden in silhouette; the Mountain King raises one long many-jointed arm and brings a sabre-long bone claw down in a single frame, campfire backlight, the target hidden in silhouette. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: heavy iron shackles on both wrists joined by a short thin iron chain, fixed to a long thick iron chain linking the line. Effects: smear frames, stretched motion blur shapes along the swing; camera shake in the direction of the hit. Light and color: full color, churned orange bonfire light from the front against the black rock wall, the moon behind the camera and out of frame, only a thin cold blue rim of moonlight on the edges of the rocks and the snow. Camera from the bonfire toward the rock wall of the mountain; Sunny on the right of the burly man. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen · variante segura v2b** (archivo `sunny-rey-BA-P7-v2b.png`): la misma escena, con el lenguaje suavizado. Violencia sugerida, nunca explícita.
```
Medium shot, eye level, framed from the waist up: Sunny throws himself sideways yanking the chain, a huge bone claw in silhouette sweeping down past the burly man beside him, a burst of snow powder hiding the moment, full color. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; the burly man: huge broad muscular bald man, bull neck, heavy brows, deep frown, scars on his arms and forehead, fully clothed in a sleeveless dark grey tunic stretched tight across the shoulders, the back of the tunic torn open diagonally, ragged dark grey trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain, a long iron chain running from the shackles. Action: Sunny dives sideways out of the path of a huge descending bone claw in silhouette, the claw never touching anyone in frame, a burst of snow powder and the jerk of the chain showing the force of the blow, lit from the front by the campfire. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: heavy iron shackles on both wrists joined by a short thin iron chain, fixed to a long thick iron chain linking the line. Effects: smear frames, stretched motion blur shapes along the swing; camera shake in the direction of the hit. Light and color: full color, churned orange bonfire light from the front against the black rock wall, the moon behind the camera and out of frame, only a thin cold blue rim of moonlight on the edges of the rocks and the snow. Camera from the bonfire toward the rock wall of the mountain; Sunny on the right of the burly man. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
Sunny dives sideways, the claw falls in a single frame with a smear, full color throughout, the burly man's figure in dark silhouette at the moment of the hit; camera shake in the direction of the hit. Keep character designs identical to the reference image.
```

**Imagen a video · variante segura v2b** (con la imagen v2b)
```
Sunny dives sideways, a long bone claw in silhouette sweeps down in a single frame with a smear and a burst of snow powder fills the space beside him, the chain jerks taut; full color throughout; camera shake in the direction of the blow. Keep character designs identical to the reference image.
```

</details>

### Fotograma · N.º 22 · `sunny-rey-BA-P8` · 4 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v17 (artista-prompts) · imagen **v3**, en composición (ficha + pose + fondo, método de Luis) · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BA-P8-v3.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Imágenes que adjuntar, en este orden** (3 de 4 como máximo; 0 aprobadas; las poses y los fondos se generan antes, ver «Orden de generación»):
  - **image 1** · pose recortada **REF-69 · L2-5**: REF-69 (Sunny · hoja de poses L2, encadenado al corpulento (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-03, REF-36 y REF-17 como referencia de imagen).
  - **image 2** · pose recortada **REF-68 · L1-6**: REF-68 (Rey de la Montaña · hoja de poses L1, se despliega y ataca (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-01 v5 y REF-02 como referencia de imagen).
  - **image 3** · fondo: REF-65 (Campamento de la hoguera · fondo C1, desde la hoguera hacia la pared (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-12 v2 (`ref-12-campamento-hoguera-v2.png`) como referencia de imagen).
- **Bloques copiados:** fases `SUNNY-F1`, `CORPULENTO-F1`, `REY-F2`, `PRISIONEROS-F1`.
- **Duración:** 4 s.

**Imagen · v3**
```
Generate a single image, not a grid or sheet. Use the attached images: image 1 is the cropped pose REF-69 · L2-5 of Sunny chained to the burly man; image 2 is the cropped pose REF-68 · L1-6 of the Mountain King; image 3 is the empty background plate REF-65 (camera C1: from beside the bonfire toward the black rock wall). Wide shot, eye level, static: the camp in chaos after the attack; in the foreground Sunny and the burly man in the pose of image 1, Sunny on the ground on his elbows, chained, dragging himself to the right, about one and a half meters away from the burly man lying motionless, face down, in deep shadow on his left, recognizable by his bald head and broad back, the chain between them slack and tangled in the snow, Sunny's legs hidden in churned snow; in the background the Mountain King in the pose of image 2, small against the black rock at the foot of the wall, among the fleeing chained prisoners. Place everything into the empty background of image 3, keeping its camera, its rock ledge, its cart and its bonfire exactly as they are. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; the burly man: huge broad muscular bald man, bull neck, heavy brows, deep frown, scars on his arms and forehead, fully clothed in a sleeveless dark grey tunic stretched tight across the shoulders, the back of the tunic torn open diagonally with dark stains along the tear, ragged dark grey trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain, a long iron chain running from the shackles, lying motionless, face down, seen as a dark shape in shadow; the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin; a long line of gaunt, weary men and women, fully clothed in ragged faded grey and brown tunics and trousers, some with tattered blankets over their shoulders, feet wrapped in dirty cloth rags, iron shackles on their wrists, each pair of shackles fixed to a long iron chain linking the whole line, heads bowed against the wind, frost in their hair. Keep each character's outfit and face exactly as in the attached pose images; keep the scale: the monster in the background still two and a half times the height of the prisoners around it; keep the direction of movement along the axis: camera from the bonfire toward the rock wall; Sunny on the right of the burly man's body, the monster at the foot of the wall. Light and color: churned bonfire light lighting the monster from the front against the black rock wall, the moon behind the camera and out of frame, only a thin cold blue rim of moonlight on the edges of the rocks and the snow. The only bald man in the scene is the one lying motionless; every other prisoner has hair. The snow clean, white and trampled, with no red anywhere. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Entra con una sacudida residual de 4 fotogramas y queda quieta. Humo y nieve en partículas.

<details><summary>Versión anterior · v2, escena completa (antes del método de Luis). Se conserva; no se usa con el método nuevo.</summary>


- **Archivo que entrega Luis:** `sunny-rey-BA-P8-v2.png` (o `sunny-rey-BA-P8-v2b.png` si usa la variante) (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (4 de 5 aprobadas):
  - REF-65 (Campamento de la hoguera · fondo C1, desde la hoguera hacia la pared (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-12 v2 (`ref-12-campamento-hoguera-v2.png`) como referencia de imagen).
  - REF-03 (Sunny · hoja de vistas, fase 1 encadenado (SUNNY-F1)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-03-sunny-f1-v1.png`.
  - REF-36 (Prisionero corpulento · hoja de vistas): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-36-esclavo-corpulento-v5.png`.
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
  - REF-38 (Prisioneros de la caravana · hoja de grupo): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-38-esclavos-caravana-v1.png`.
- **Bloques copiados:** fases `SUNNY-F1`, `CORPULENTO-F1`, `REY-F2`, `PRISIONEROS-F1`; escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente»; objetos `biblioteca/objetos/shadow-slave/grilletes-cadena.md` «Fragmento para planos».
- **Duración:** 4 s.

**Imagen** · v2 · **Posible rechazo del filtro (2026-11-29).** Se deja como está; si Higgsfield lo bloquea, usa la variante segura v2b de debajo.
```
Wide shot, eye level, static: the camp in chaos after the strike, in the foreground Sunny on the ground on his elbows, chained, dragging himself back from the heavy body of the huge bald burly man lying face down in deep shadow about one and a half meters from him, the bald head and broad shoulders clearly recognizable, the chain between them slack and tangled in the snow, Sunny's legs hidden in churned snow, the monster at the foot of the rock wall in the background among fleeing prisoners, lit from the front by the bonfire against the black rock. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; the burly man: huge broad muscular bald man, bull neck, heavy brows, deep frown, scars on his arms and forehead, fully clothed in a sleeveless dark grey tunic stretched tight across the shoulders, the back of the tunic torn open diagonally with dark stains along the tear, ragged dark grey trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain, a long iron chain running from the shackles, lying still, face down, seen as a dark shape in shadow; the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin; a long line of gaunt, weary men and women, fully clothed in ragged faded grey and brown tunics and trousers, some with tattered blankets over their shoulders, feet wrapped in dirty cloth rags, iron shackles on their wrists, each pair of shackles fixed to a long iron chain linking the whole line, heads bowed against the wind, frost in their hair. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: heavy iron shackles on both wrists joined by a short thin iron chain, fixed to a long thick iron chain linking the line. Light and color: churned bonfire light lighting the monster from the front against the black rock wall, the moon behind the camera and out of frame, only a thin cold blue rim of moonlight on the edges of the rocks and the snow. Camera from the bonfire toward the rock wall of the mountain; Sunny on the right of the burly man's body. The only bald man in the scene is the one lying still; every other prisoner has hair. The snow clean and trampled, with no stains and no red anywhere. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen · variante segura v2b** (archivo `sunny-rey-BA-P8-v2b.png`): la misma escena, con el lenguaje suavizado. Violencia sugerida, nunca explícita.
```
Wide shot, eye level, static: the camp in chaos after the attack, in the foreground Sunny on the ground on his elbows, chained, dragging himself back from the burly man lying motionless, face down, half in shadow, about one and a half meters from him, recognizable by his bald head and broad back, the chain between them slack and tangled in the snow, Sunny's legs hidden in churned snow, the monster at the foot of the rock wall in the background among fleeing prisoners, lit from the front by the bonfire against the black rock. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; the burly man: huge broad muscular bald man, bull neck, heavy brows, deep frown, scars on his arms and forehead, fully clothed in a sleeveless dark grey tunic stretched tight across the shoulders, the back of the tunic torn open diagonally, ragged dark grey trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain, a long iron chain running from the shackles, lying motionless, face down, half in shadow; the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin; a long line of gaunt, weary men and women, fully clothed in ragged faded grey and brown tunics and trousers, some with tattered blankets over their shoulders, feet wrapped in dirty cloth rags, iron shackles on their wrists, each pair of shackles fixed to a long iron chain linking the whole line, heads bowed against the wind, frost in their hair. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: heavy iron shackles on both wrists joined by a short thin iron chain, fixed to a long thick iron chain linking the line. Light and color: churned bonfire light lighting the monster from the front against the black rock wall, the moon behind the camera and out of frame, only a thin cold blue rim of moonlight on the edges of the rocks and the snow. Camera from the bonfire toward the rock wall of the mountain; Sunny on the right of the burly man's body. The only bald man in the scene is the one lying motionless; every other prisoner has hair. The snow clean, white and trampled. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Entra con una sacudida residual de 4 fotogramas y queda quieta. Humo y nieve en partículas.

</details>

### Fotograma · N.º 23 · `sunny-rey-BA-P9` · 4 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v17 (artista-prompts) · imagen **v3**, en composición (ficha + pose + fondo, método de Luis) · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BA-P9-v3.png` y el fotograma final `sunny-rey-BA-P9-v3-final.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Imágenes que adjuntar, en este orden** (2 de 4 como máximo; 0 aprobadas; las poses y los fondos se generan antes, ver «Orden de generación»):
  - **image 1** · pose recortada **REF-71 · L4-1**: REF-71 (Larva · hoja de poses L4, el cadáver se vuelve larva (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-36 y REF-15 v5 como referencia de imagen).
  - **image 2** · fondo: REF-66 (Campamento de la hoguera · fondo C2, contraplano hacia el abismo (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-12 v2 (`ref-12-campamento-hoguera-v2.png`) como referencia de imagen).
- **Poses (`poses.md`):** fotograma inicial **REF-71 · L4-1**; fotograma final **REF-71 · L4-5** (mismas imágenes, cambiando solo la pose).
- **Bloques copiados:** fases `CORPULENTO-F1`, `LARVA-F1`. El corpulento va sin manchas, según §17 de la ficha de la larva; `LARVA-F1`, tal cual.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 4 s en montaje. Genera el clip más corto que dé el modelo y recorta a 4 s.

**Imagen · v3 · fotograma inicial**
```
Generate a single image, not a grid or sheet. Use the attached images: image 1 is the cropped pose REF-71 · L4-1 of the fallen figure; image 2 is the empty background plate REF-66 (camera C2: the reverse view, from the foot of the rock wall toward the bonfire and the abyss). Medium shot, high angle looking down: a fallen figure in the pose of image 1, lying still face down as a dark silhouette on the trampled snow on the right of the frame, always backlit by the moon; dark blurred figures fleeing in the background; nothing graphic. Place everything into the empty background of image 2, keeping its camera, its rock ledge, its cart and its bonfire exactly as they are. Characters: the burly man: huge broad muscular bald man, bull neck, heavy brows, deep frown, scars on his arms and forehead, fully clothed in a sleeveless dark grey tunic stretched tight across the shoulders, the back of the tunic torn open diagonally, ragged dark grey trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain, a long iron chain running from the shackles, lying still, face down. Keep each character's outfit and face exactly as in the attached pose images; keep the scale: the figure at the size of the burly man, slightly larger once half risen; keep the direction of movement along the axis: reverse view from the foot of the rock wall toward the bonfire and the abyss; the figure on the right of the frame, Sunny out of frame on the left; it rises slowly and vertically. Light and color: cold moon backlight from the abyss and campfire light, a sickly bile-yellow rim light on the silhouette. The bald head, the ragged grey tunic and the iron shackles with the chain stay the same from the first frame to the last. No liquids, no marks. No riders, no horses, no calm soldiers watching. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen · v3 · fotograma final** (archivo `sunny-rey-BA-P9-v3-final.png`; para el modelo de video que admita fotograma final)
```
Generate a single image, not a grid or sheet. Use the attached images: image 1 is the cropped pose REF-71 · L4-5 of the fallen figure; image 2 is the empty background plate REF-66 (camera C2: the reverse view, from the foot of the rock wall toward the bonfire and the abyss). Medium shot, high angle looking down: the same figure in the pose of image 1, half risen, slow and dazed, head tilted, as a dark silhouette on the right of the frame, becoming a humanoid larval creature, unsettling but not graphic, bone spikes rising along the spine as clear dark shapes, long claws as clear dark shapes, always backlit by the moon; dark blurred figures fleeing in the background; nothing graphic. Place everything into the empty background of image 2, keeping its camera, its rock ledge, its cart and its bonfire exactly as they are. Characters: a humanoid larval creature, unsettling but not graphic: hulking human-shaped figure, bald head, unevenly swollen muscles, crest of bone spikes along the spine, long curved jet-black claws, ash-grey skin with a faint yellowish tint and no purple or mauve tones, worm-like shapes beneath, its face formed by a tall vertical jagged mouth lined with needle-like fangs, wearing a ragged grey tunic stretched tight and hanging in tatters, iron shackles on its wrists trailing a long chain, sluggish, head hanging. Keep each character's outfit and face exactly as in the attached pose images; keep the scale: the figure at the size of the burly man, slightly larger once half risen; keep the direction of movement along the axis: reverse view from the foot of the rock wall toward the bonfire and the abyss; the figure on the right of the frame, Sunny out of frame on the left; it rises slowly and vertically. Light and color: cold moon backlight from the abyss and campfire light, a sickly bile-yellow rim light on the silhouette. The bald head, the ragged grey tunic and the iron shackles with the chain stay the same from the first frame to the last. No liquids, no marks. No riders, no horses, no calm soldiers watching. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
The fallen figure stirs in silhouette, its back arches, a crest of bone spikes rises along the spine as clear dark shapes, the hands lengthen into claws, and it slowly half rises, head tilted, nothing graphic; static camera, firelight flickering behind it. Keep character designs identical to the reference image.
```

<details><summary>Versión anterior · v2, escena completa (antes del método de Luis). Se conserva; no se usa con el método nuevo.</summary>


- **Archivo que entrega Luis:** `sunny-rey-BA-P9-v2.png` (o `sunny-rey-BA-P9-v2b.png` si usa la variante) (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (1 de 2 aprobadas):
  - REF-15 (Larva · hoja de vistas (LARVA-F1; sirve para LARVA-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-15-larva-rey-montana-v5.png`.
  - REF-66 (Campamento de la hoguera · fondo C2, contraplano hacia el abismo (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-12 v2 (`ref-12-campamento-hoguera-v2.png`) como referencia de imagen).
- **Bloques copiados:** fases `LARVA-F1`; golpes/poderes `REY-P01`; escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 4 s en montaje. Genera el clip más corto que dé el modelo y recorta a 4 s.

**Imagen** · v2 · **Posible rechazo del filtro (2026-11-29).** Se deja como está; si Higgsfield lo bloquea, usa la variante segura v2b de debajo.
```
Medium shot, high angle looking down: the fallen body twisting in silhouette, bone spikes, claws, its face splitting open into a mouth of needle fangs, always backlit. Characters: a humanoid larval creature, unsettling but not graphic: hulking human-shaped figure, bald head, unevenly swollen muscles, crest of bone spikes along the spine, long curved jet-black claws, ash-grey skin with a faint yellowish tint and no purple or mauve tones, worm-like shapes beneath, its face formed by a tall vertical jagged mouth lined with needle-like fangs, wearing a ragged grey tunic stretched tight and hanging in tatters, iron shackles on its wrists trailing a long chain, sluggish, head hanging, no hair. Action: the body of a fallen man in a ragged tunic twisting in silhouette against a campfire, bone spikes pushing up along the spine, transforming into a larva creature, nothing graphic. Set: a night camp in chaos, trampled snow, the bonfire flaring and scattered, dark blurred figures fleeing in the background, in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Light and color: cold moon backlight from the abyss and campfire light, a sickly bile-yellow rim light on the silhouette. No riders, no horses, no calm soldiers watching. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen · variante segura v2b** (archivo `sunny-rey-BA-P9-v2b.png`): la misma escena, con el lenguaje suavizado. Violencia sugerida, nunca explícita.
```
Medium shot, high angle looking down: a fallen figure in a ragged tunic rising in silhouette against the firelight, becoming a humanoid larval creature, unsettling but not graphic, a crest of bone spikes and long claws as clear dark shapes, always backlit. Characters: a humanoid larval creature, unsettling but not graphic: hulking human-shaped figure, bald head, unevenly swollen muscles, crest of bone spikes along the spine, long curved jet-black claws, ash-grey skin with a faint yellowish tint and no purple or mauve tones, worm-like shapes beneath, its face formed by a tall vertical jagged mouth lined with needle-like fangs, wearing a ragged grey tunic stretched tight and hanging in tatters, iron shackles on its wrists trailing a long chain, sluggish, head hanging, no hair. Action: a dark figure in a ragged tunic slowly changing shape in silhouette against a campfire, a crest of bone spikes rising along the spine, becoming a humanoid larval creature, nothing graphic. Set: a night camp in chaos, trampled snow, the bonfire flaring and scattered, dark blurred figures fleeing in the background, in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Light and color: cold moon backlight from the abyss and campfire light, a sickly bile-yellow rim light on the silhouette. No riders, no horses, no calm soldiers watching. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
The dark figure convulses and swells in silhouette, bone spikes push up along the spine, claws extend; static camera, firelight flickering behind it. Keep character designs identical to the reference image.
```

**Imagen a video · variante segura v2b** (con la imagen v2b)
```
The dark figure stirs and slowly grows larger in silhouette, a crest of bone spikes rises along the spine, the long claws take shape; static camera, firelight flickering behind it. Keep character designs identical to the reference image.
```

</details>

### Fotograma · N.º 24 · `sunny-rey-BA-P10` · 5 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v17 (artista-prompts) · imagen **v3**, en composición (ficha + pose + fondo, método de Luis) · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BA-P10-v3.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Imágenes que adjuntar, en este orden** (4 de 4 como máximo; 2 aprobadas; las poses y los fondos se generan antes, ver «Orden de generación»):
  - **image 1** · ficha: REF-03 (Sunny · hoja de vistas, fase 1 encadenado (SUNNY-F1)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-03-sunny-f1-v1.png`.
  - **image 2** · ficha: REF-20 (Sunny · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-20-sunny-expresiones-v1.png`.
  - **image 3** · pose recortada **REF-68 · L1-4**: REF-68 (Rey de la Montaña · hoja de poses L1, se despliega y ataca (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-01 v5 y REF-02 como referencia de imagen).
  - **image 4** · fondo: REF-66 (Campamento de la hoguera · fondo C2, contraplano hacia el abismo (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-12 v2 (`ref-12-campamento-hoguera-v2.png`) como referencia de imagen).
- **Bloques copiados:** fases `SUNNY-F1`, `REY-F2`.
- **Narración / diálogo (storyboard):** N7.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 5 s.

**Imagen · v3**
```
Generate a single image, not a grid or sheet. Use the attached images: image 1 is the character sheet of Sunny (REF-03); image 2 is the expression sheet of Sunny (use the cold calculating expression) (REF-20); image 3 is the cropped pose REF-68 · L1-4 of the Mountain King; image 4 is the empty background plate REF-66 (camera C2: the reverse view, from the foot of the rock wall toward the bonfire and the abyss). Close-up, eye level: Sunny from image 1 with the cold calculating expression of image 2, on the left of the frame, not frozen, coldly studying the larva just out of frame to the right, the larva never in frame; far in the background, out of focus, the Mountain King in the pose of image 3 as a dark silhouette wrecking the far end of the stone platform. Place everything into the empty background of image 4, keeping its camera, its rock ledge, its cart and its bonfire exactly as they are. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin. Keep each character's outfit and face exactly as in the attached pose and character images; keep the scale: the monster small in the far background but clearly huge against the bonfire; keep the direction of movement along the axis: reverse view from the foot of the rock wall toward the bonfire and the abyss; Sunny on the left of the frame, on the left of the burly man's body out of frame. Light and color: orange bonfire light on his face, cold moon backlight from the abyss behind him. The snow behind him clean, white and trampled, with no red anywhere on the ground. No cuts on his face, only soot on his cheek. The monster in the background out of focus but solid, not transparent, clearly the Mountain King: four arms, two long arms with long bone claws. No tents in the camp. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Empuje lento de 100 % a 112 % en 5 s.

<details><summary>Versión anterior · v2, escena completa (antes del método de Luis). Se conserva; no se usa con el método nuevo.</summary>


- **Archivo que entrega Luis:** `sunny-rey-BA-P10-v2.png` (o `sunny-rey-BA-P10-v2b.png` si usa la variante) (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 4 aprobadas):
  - REF-03 (Sunny · hoja de vistas, fase 1 encadenado (SUNNY-F1)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-03-sunny-f1-v1.png`.
  - REF-20 (Sunny · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-20-sunny-expresiones-v1.png`.
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
  - REF-66 (Campamento de la hoguera · fondo C2, contraplano hacia el abismo (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-12 v2 (`ref-12-campamento-hoguera-v2.png`) como referencia de imagen).
- **Bloques copiados:** fases `SUNNY-F1`, `REY-F2`; golpes/poderes `SUNNY-G03`; efectos `FX-09` (Ojos antes del poder); escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente».
- **Narración / diálogo (storyboard):** N7.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 5 s.

**Imagen** · v2 · **Posible rechazo del filtro (2026-11-29).** Se deja como está; si Higgsfield lo bloquea, usa la variante segura v2b de debajo.
```
Close-up, eye level: Sunny not frozen, coldly reading the stunned larva just out of frame in front of him, the monster wrecking the camp out of focus in the background. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin. Action: extreme close-up of Sunny's very dark grey eyes, perfectly still and unblinking, reading the scene, slow push-in. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Effects: extreme close-up of the eyes, fast push-in. Light and color: orange bonfire light on his face, cold moon backlight from the abyss behind him. The snow behind him clean, white and trampled, with no stains and no red anywhere on the ground. No cuts on his face, only soot on his cheek. The monster in the background out of focus but solid, not transparent, clearly the Mountain King: four arms, two long arms with bone claws, five milky eyes, at the far end of the stone platform. No tents in the camp. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen · variante segura v2b** (archivo `sunny-rey-BA-P10-v2b.png`): la misma escena, con el lenguaje suavizado. Violencia sugerida, nunca explícita.
```
Close-up, eye level: Sunny not frozen, coldly studying something just out of frame in front of him, the monster looming out of focus in the far background. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin. Action: extreme close-up of Sunny's very dark grey eyes, perfectly still and unblinking, reading the scene, slow push-in. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Effects: extreme close-up of the eyes, fast push-in. Light and color: orange bonfire light on his face, cold moon backlight from the abyss behind him. The snow behind him clean, white and trampled. No marks on his face, only soot on his cheek. The monster in the background out of focus but solid, not transparent, clearly the Mountain King: four arms, two long arms with long bone claws in silhouette, five milky eyes, at the far end of the stone platform. No tents in the camp. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Empuje lento de 100 % a 112 % en 5 s.

</details>

## Estado de las hojas

**63 de 70 aprobadas**, **6 por generar** (REF-65, REF-66, REF-68, REF-69, REF-70, REF-71; cada una dice qué referencia de imagen lleva) y la REF-67 descartada; **1 por rehacer**. Las notas de las que van «con nota» están en cada ficha.

### Por rehacer (1)

#### REF-12 v2 · Campamento de la hoguera
- **Fuente:** `biblioteca/escenarios/shadow-slave/campamento-hoguera.md §9 «Fondo limpio»` (el motivo está en la tabla de referencias de la ficha).
- **Adjuntar como referencia de imagen:** ref-12-campamento-hoguera-v2.png solo como planta (no como luz); ver la ficha
- **La usan:** 8 planos. Es la planta del campamento que adjuntan todos ellos: genérala antes que sus planos.

```
an empty night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire, the rock wall bare of plants, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight, no people
```

### Aprobadas (63) · adjuntar este archivo, no volver a generar

| Hoja | Qué es | Archivo |
|---|---|---|
| REF-01 · con nota | Rey de la Montaña · hoja de vistas, fase 2 (REY-F2) | `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png` |
| REF-02 | Rey de la Montaña · hoja de detalle de cabeza | `biblioteca/personajes/shadow-slave/referencias/ref-02-rey-de-la-montana-cabeza-v1.png` |
| REF-03 | Sunny · hoja de vistas, fase 1 encadenado (SUNNY-F1) | `biblioteca/personajes/shadow-slave/referencias/ref-03-sunny-f1-v1.png` |
| REF-04 | Sunny · hoja de vistas, fase 2 sin grilletes (SUNNY-F2) | `biblioteca/personajes/shadow-slave/referencias/ref-04-sunny-f2-v3.png` |
| REF-05 | Sunny · hoja de vistas, fase 3 capa y botas (SUNNY-F3) | `biblioteca/personajes/shadow-slave/referencias/ref-05-sunny-f3-v1.png` |
| REF-06 | Objeto · capa de piel y botas del veterano | `biblioteca/objetos/shadow-slave/referencias/ref-06-capa-piel-botas-v1.png` |
| REF-07 | Héroe · hoja de vistas, fase 1 (HEROE-F1) | `biblioteca/personajes/shadow-slave/referencias/ref-07-heroe-f1-v1.png` |
| REF-08 | Héroe · hoja de vistas, fase 2 sucio y rayado (HEROE-F2) | `biblioteca/personajes/shadow-slave/referencias/ref-08-heroe-f2-v3.png` |
| REF-09 · con nota | Héroe · hoja de vistas, fase 3 envenenado (HEROE-F3) | `biblioteca/personajes/shadow-slave/referencias/ref-09-heroe-f3-v3.png` |
| REF-10 | Templo de la cima · exterior | `biblioteca/escenarios/shadow-slave/referencias/ref-10-templo-cima-exterior-v1.png` |
| REF-11 · con nota | Templo de la cima · interior | `biblioteca/escenarios/shadow-slave/referencias/ref-11-templo-cima-interior-v1.png` |
| REF-13 | Objeto · el carro y sus cuñas | `biblioteca/objetos/shadow-slave/referencias/ref-13-carro-cunas-v1.png` |
| REF-14 · con nota | Sunny · hoja de vistas, fase 4 herido (SUNNY-F4) | `biblioteca/personajes/shadow-slave/referencias/ref-14-sunny-f4-v1.png` |
| REF-15 · con nota | Larva · hoja de vistas (LARVA-F1; sirve para LARVA-F2) | `biblioteca/personajes/shadow-slave/referencias/ref-15-larva-rey-montana-v5.png` |
| REF-16 · con nota | Sombras del dios · hoja de forma (SOMBRAS-F1 a F4) | `biblioteca/personajes/shadow-slave/referencias/ref-16-sombras-del-dios-v1.png` |
| REF-17 | Objeto · grilletes y cadena | `biblioteca/objetos/shadow-slave/referencias/ref-17-grilletes-cadena-v1.png` |
| REF-18 | Objeto · lazo de cadena | `biblioteca/objetos/shadow-slave/referencias/ref-18-lazo-cadena-v1.png` |
| REF-19 · con nota | Objeto · Campana de Plata | `biblioteca/objetos/shadow-slave/referencias/ref-19-campana-plata-v1.png` |
| REF-20 | Sunny · hoja de expresiones | `biblioteca/personajes/shadow-slave/referencias/ref-20-sunny-expresiones-v1.png` |
| REF-21 | Héroe · hoja de expresiones | `biblioteca/personajes/shadow-slave/referencias/ref-21-heroe-expresiones-v1.png` |
| REF-22 | Erudito (Scholar) · hoja de vistas, fase 1 (sirve para F2) | `biblioteca/personajes/shadow-slave/referencias/ref-22-erudito-f1-v1.png` |
| REF-23 | Erudito (Scholar) · hoja de vistas, fase 2 liberado (ERUDITO-F2) | `biblioteca/personajes/shadow-slave/referencias/ref-23-erudito-f2-v3.png` |
| REF-24 | Erudito (Scholar) · hoja de vistas, fase 3 | `biblioteca/personajes/shadow-slave/referencias/ref-24-erudito-f3-v5.png` |
| REF-25 | Shifty · hoja de vistas, fase 1 (sirve para F2) | `biblioteca/personajes/shadow-slave/referencias/ref-25-shifty-f1-v1.png` |
| REF-26 | Shifty · hoja de vistas, fase 2 liberado (SHIFTY-F2) | `biblioteca/personajes/shadow-slave/referencias/ref-26-shifty-f2-v3.png` |
| REF-27 | Shifty · hoja de vistas, fase 3 | `biblioteca/personajes/shadow-slave/referencias/ref-27-shifty-f3-v5.png` |
| REF-28 | Sendero de los peregrinos · momento A (tarde) | `biblioteca/escenarios/shadow-slave/referencias/ref-28-sendero-peregrinos-a-v5.png` |
| REF-29 · con nota | Sendero de los peregrinos · momento B (atardecer, cap. 12) | `biblioteca/escenarios/shadow-slave/referencias/ref-29-sendero-peregrinos-b-v5.png` |
| REF-30 | Sendero de los peregrinos · momento C (luna) | `biblioteca/escenarios/shadow-slave/referencias/ref-30-sendero-peregrinos-c-v5.png` |
| REF-31 · con nota | Cueva sin fuego · visión de Sunny | `biblioteca/escenarios/shadow-slave/referencias/ref-31-cueva-sin-fuego-vision-v1.png` |
| REF-32 | Refugio de roca | `biblioteca/escenarios/shadow-slave/referencias/ref-32-refugio-roca-v1.png` |
| REF-33 · con nota | Refugio de roca · vista abajo (la plataforma) | `biblioteca/escenarios/shadow-slave/referencias/ref-33-refugio-roca-vista-abajo-v5.png` |
| REF-34 · con nota | Ladera del derrumbe | `biblioteca/escenarios/shadow-slave/referencias/ref-34-ladera-derrumbe-v1.png` |
| REF-35 | Veterano del látigo · hoja de vistas | `biblioteca/personajes/shadow-slave/referencias/ref-35-veterano-latigo-v1.png` |
| REF-36 | Prisionero corpulento · hoja de vistas | `biblioteca/personajes/shadow-slave/referencias/ref-36-esclavo-corpulento-v5.png` |
| REF-37 · con nota | Soldados imperiales · hoja de grupo | `biblioteca/personajes/shadow-slave/referencias/ref-37-soldados-imperiales-v1.png` |
| REF-38 | Prisioneros de la caravana · hoja de grupo | `biblioteca/personajes/shadow-slave/referencias/ref-38-esclavos-caravana-v1.png` |
| REF-39 | Policía viejo · hoja de vistas | `biblioteca/personajes/shadow-slave/referencias/ref-39-policia-viejo-v1.png` |
| REF-40 | Caballo blanco de Héroe · hoja de vistas | `biblioteca/personajes/shadow-slave/referencias/ref-40-caballo-blanco-heroe-v1.png` |
| REF-41 | Bueyes del carro · hoja de vistas | `biblioteca/personajes/shadow-slave/referencias/ref-41-bueyes-carro-v1.png` |
| REF-42 | Sunny · hoja de vistas, fase 0 mundo real (SUNNY-F0) | `biblioteca/personajes/shadow-slave/referencias/ref-42-sunny-f0-v3.png` |
| REF-43 | Mundo real · A, parque | `biblioteca/escenarios/shadow-slave/referencias/ref-43-mundo-real-sunny-parque-v1.png` |
| REF-44 · con nota | Mundo real · C, sala blindada | `biblioteca/escenarios/shadow-slave/referencias/ref-44-mundo-real-sunny-sala-blindada-v1.png` |
| REF-45 | Camino empedrado | `biblioteca/escenarios/shadow-slave/referencias/ref-45-camino-empedrado-v5.png` |
| REF-46 · con nota | Montaña negra | `biblioteca/escenarios/shadow-slave/referencias/ref-46-montana-negra-v1.png` |
| REF-47 | Montaña negra · de día (caps. 8–9) | `biblioteca/escenarios/shadow-slave/referencias/ref-47-montana-negra-dia-v3.png` |
| REF-48 · con nota | Vacío de la evaluación | `biblioteca/escenarios/shadow-slave/referencias/ref-48-vacio-evaluacion-v1.png` |
| REF-49 · con nota | Campamento · tras la masacre | `biblioteca/escenarios/shadow-slave/referencias/ref-49-campamento-hoguera-tras-masacre-v6.png` |
| REF-50 | Cueva sin fuego · sin visión (negro de Héroe) | `biblioteca/escenarios/shadow-slave/referencias/ref-50-cueva-sin-fuego-negro-v1.png` |
| REF-51 · con nota | Templo · detalle del altar | `biblioteca/escenarios/shadow-slave/referencias/ref-51-templo-cima-altar-v1.png` |
| REF-52 | Ladera del derrumbe · vista desde arriba (cap. 11) | `biblioteca/escenarios/shadow-slave/referencias/ref-52-ladera-derrumbe-desde-arriba-v1.png` |
| REF-53 · con nota | Objeto · llave de los grilletes | `biblioteca/objetos/shadow-slave/referencias/ref-53-llave-grilletes-v1.png` |
| REF-54 · con nota | Objeto · espada corta de Héroe | `biblioteca/objetos/shadow-slave/referencias/ref-54-espada-corta-heroe-v3.png` |
| REF-55 | Objeto · espada corta imperial (la de Sunny, caps. 8–9) | `biblioteca/objetos/shadow-slave/referencias/ref-55-espada-corta-imperial-v1.png` |
| REF-56 | Objeto · espada rota del veterano | `biblioteca/objetos/shadow-slave/referencias/ref-56-espada-rota-v5.png` |
| REF-57 | Objeto · lanza imperial | `biblioteca/objetos/shadow-slave/referencias/ref-57-lanza-imperial-v1.png` |
| REF-58 | Objeto · látigo del veterano | `biblioteca/objetos/shadow-slave/referencias/ref-58-latigo-veterano-v3.png` |
| REF-59 | Objeto · cantimploras | `biblioteca/objetos/shadow-slave/referencias/ref-59-cantimploras-v1.png` |
| REF-60 · con nota | Objeto · las bayas rojas (veneno) | `biblioteca/objetos/shadow-slave/referencias/ref-60-bloodbane-v1.png` |
| REF-61 · con nota | Objeto · anillos de los muertos | `biblioteca/objetos/shadow-slave/referencias/ref-61-anillos-muertos-v1.png` |
| REF-62 | Objeto · cuchillo y piedra de afilar de Héroe | `biblioteca/objetos/shadow-slave/referencias/ref-62-cuchillo-heroe-v1.png` |
| REF-63 | Erudito (Scholar) · hoja de expresiones | `biblioteca/personajes/shadow-slave/referencias/ref-63-erudito-expresiones-v1.png` |
| REF-64 | Shifty · hoja de expresiones | `biblioteca/personajes/shadow-slave/referencias/ref-64-shifty-expresiones-v1.png` |

Planos con todas sus hojas ya aprobadas: **135** de 152 que llevan hojas.

## Resumen

| Tipo | Planos | Segundos de montaje |
|---|---|---|
| **[VIDEO]** (acción: hace falta movimiento real) | **68** | 170 s |
| **[IMAGEN FIJA + movimiento en edición]** (narración, planos sostenidos o lentos) | **86** | 354 s |
| **Total** | **154** | 524 s |

**Decisión de Luis (final):** solo los planos de acción llevan video. Los de narración, los sostenidos y los lentos se quedan como imagen fija y el movimiento de cámara se hace en edición. Por eso los planos [VIDEO] traen prompt de imagen y prompt de imagen a video, y los [IMAGEN FIJA] traen prompt de imagen y una nota corta de movimiento para el editor. El plano 154 (`BZ-P6`, crédito en negro) no se genera: lo hace el editor.

Planos [VIDEO]: `BL-P5`, `BA-P2`, `BA-P4`, `BA-P5`, `BA-P6`, `BA-P7`, `BA-P9`, `BB-P1`, `BB-P2`, `BB-P3`, `BB-P4`, `BB-P5`, `BC-P1`, `BC-P2`, `BC-P3`, `BC-P4`, `BC-P5`, `BC-P7`, `BC-P8`, `BC-P9`, `BD-P1`, `BD-P2`, `BD-P3`, `BD-P5`, `BD-P6`, `BE-P1`, `BE-P2`, `BE-P3`, `BE-P4`, `BE-P5`, `BE-P6`, `BE-P7`, `BE-P8`, `BE-P9`, `BE-P10`, `BE-P11`, `BE-P12`, `BF-P1`, `BF-P2`, `BF-P3`, `BF-P4`, `BF-P6`, `BF-P7`, `BF-P8`, `BF-P9`, `BR-P5`, `BR-P6`, `BG-P3`, `BG-P5`, `BG-P6`, `BG-P10`, `BG-P11`, `BH-P3`, `BH-P4`, `BI-P9`, `BI-P11`, `BI-P12`, `BJ-P2`, `BJ-P5`, `BJ-P6`, `BJ-P9`, `BJ-P14`, `BK-P3`, `BK-P8`, `BK-P9`, `BK-P12`, `BK-P13`, `BK-P14`.

Hojas de referencia: **70** (`REF-01` a `REF-71`; la `REF-67` está descartada y su ID no se reutiliza), en el orden de prioridad del director de arte.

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
- **Estilo fijo al final de cada prompt:** `dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9`.
- **FX-01 (impact frame):** en los 8 planos que lo llevan (`BA-P7`, `BB-P4`, `BC-P4`, `BE-P11`, `BF-P6`, `BI-P12`, `BJ-P14` y `BK-P14`) la imagen y el video van **en color**; el fragmento del FX-01 no entra en el prompt. El blanco y negro lo pone el editor sobre el cuadro de contacto.
- **Variantes seguras (v2b, v1b):** en los planos marcados «Posible rechazo del filtro (2026-11-29)» el prompt vigente no se toca; debajo va la variante segura, que cuenta lo mismo con violencia fantástica sugerida: el golpe se intuye por el polvo de nieve, el movimiento y la reacción, las garras y los colmillos van como silueta y nunca tocan a nadie en cuadro, y la larva es «a humanoid larval creature, unsettling but not graphic». Se prueba primero el vigente; si Higgsfield lo bloquea, la variante, que se guarda con la letra `b` (`sunny-rey-BA-P7-v2b.png`).
- **Archivos:** cada plano se entrega suelto en PNG, con su ID y su versión: `sunny-rey-BA-P1-v1.png`; las rehechas, `-v2`. Cada plano dice el nombre de su archivo.
- **9:16:** en los planos que el storyboard marca vertical (V) se indica cómo sacar el vertical.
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

### 1 · Rey de la Montaña

#### REF-01 · Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)
- **Fuente:** `biblioteca/personajes/shadow-slave/rey-de-la-montana.md §17 «Hoja de vistas · fase 2»`
- **Estado:** **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
- **La usan:** `BA-P3`, `BA-P4`, `BA-P5`, `BA-P6`, `BA-P7`, `BA-P8`, `BA-P10`, `BD-P1`, `BD-P2`, `BD-P3`, `BD-P4`, `BD-P5`, `BD-P6`, `BE-P5`, `BE-P6`, `BE-P8`, `BE-P10`, `BE-P11`, `BE-P12`, `BF-P2`, `BF-P8`, `BF-P9`, `BG-P3`, `BG-P4`, `BG-P6`, `BG-P7`, `BJ-P13`, `BJ-P14`, `BK-P7`, `BK-P8`, `BK-P13`, `BK-P14` (32 planos)

```
creature turnaround sheet, single creature only, the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin, front view, three-quarter view, side view and back view, full body, strongly hunched forward with a tall hump between the shoulders, each long upper arm bending at three separate elbow joints like an insect leg, short thick legs only a third of its total height, a plain human silhouette beside it for scale, the creature exactly two and a half times as tall as the human, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```

#### REF-02 · Rey de la Montaña · hoja de detalle de cabeza
- **Fuente:** `biblioteca/personajes/shadow-slave/rey-de-la-montana.md §17 «Hoja de detalle de cabeza»`
- **Estado:** **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-02-rey-de-la-montana-cabeza-v1.png`.
- **La usan:** `BA-P4`, `BD-P2`, `BE-P8`, `BF-P8`, `BG-P6`, `BJ-P13`, `BK-P7` (7 planos)

```
creature head detail sheet, single creature only, the Mountain King's head: broad low skull sunk between fur-covered shoulders, five milky white pupil-less eyes in an arc with the central one largest, two vertical nostril slits, very wide mouth with rows of long jagged yellowish teeth and thick drool, worm-like shapes under the thin-furred skin, four views in a grid: mouth closed and still, head tilted listening, head raised sniffing with nostrils flared, mouth wide open howling, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```

#### REF-68 · Rey de la Montaña · hoja de poses L1, se despliega y ataca (bloque A)
- **Fuente:** `peleas/shadow-slave-sunny-vs-rey-montana/02-secuencias/piloto-bloque-a/poses.md «L1» + produccion/inventario-visual.md «Bloque de formato» + biblioteca/personajes/shadow-slave/rey-de-la-montana.md (REY-F1, REY-F2)`
- **Estado:** **por generar** (prompt en la Parte 1; adjuntar REF-01 v5 y REF-02 como referencia de imagen).
- **La usan:** `BA-P3`, `BA-P5`, `BA-P6`, `BA-P7`, `BA-P8`, `BA-P10` (6 planos)
- **Adjuntar como referencia de imagen:** REF-01 v5 y REF-02. Seis poses, L1-1 a L1-6, cámara C1 en contrapicado. Escala: el bulto mide unas 1,4 siluetas; de pie, 2,5. Archivo: `ref-68-rey-de-la-montana-poses-ba-v1.png`. La pose L1-1 sustituye a la REF-67, descartada.

```
pose sheet of one action of a single creature, the Mountain King unfolding and attacking, six poses. Poses 1 and 2: a huge folded mound of dirty snow-covered fur the size of a rider on horseback, crusted with ice, the tip of one long bone claw showing. Poses 3 to 6: the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin. Camera in every pose: low angle, wide full-body view from far away at the height of a campfire, the creature facing the camera. Poses from left to right: 1) a motionless mound of dirty snow-covered fur, as tall as a rider on horseback, about 1.4 times the height of the grey human silhouette, not readable as a body; 2) the same motionless mound with five milky white eyes showing near the top; 3) half unfolded, the long limbs opening, snow sliding off the fur, the torso still folded; 4) standing upright, about 2.5 times the height of the grey human silhouette, hunched on short thick legs, the long arms hanging; 5) one long arm raised above the head, the bone claw as long as a sword held high at the upper left, the wind-up; 6) the claw already swept down to the right of the body, the torso turned with the swing, the rest after the follow-through. Light in every pose: warm bonfire light from the front and from below, only a thin cold blue rim of moonlight on the edges, the moon behind the camera. pose sheet, a single row of separate full-body poses from left to right in story order, the exact same camera angle and the same lighting in every pose, poses evenly spaced and not touching or overlapping, every pose fully inside the frame, outfit identical to the reference character sheet in every pose, a plain flat grey standing human silhouette at the far left edge for scale, plain flat neutral grey background, no ground, no scenery, no cast shadows, no text, no numbers, no labels, no arrows, dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```


### 2 · Sunny encadenado

#### REF-03 · Sunny · hoja de vistas, fase 1 encadenado (SUNNY-F1)
- **Fuente:** `biblioteca/personajes/shadow-slave/sunny.md §17 «Hoja de vistas · fase 1»`
- **Estado:** **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-03-sunny-f1-v1.png`.
- **La usan:** `BL-P2`, `BL-P4`, `BL-P7`, `BL-P8`, `BA-P1`, `BA-P2`, `BA-P6`, `BA-P7`, `BA-P8`, `BA-P10`, `BB-P1`, `BB-P2`, `BB-P3`, `BB-P4`, `BB-P5`, `BB-P6`, `BB-P7`, `BC-P6`, `BC-P7`, `BC-P8` (20 planos)

```
character turnaround sheet, single character only, Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles, front view, three-quarter view, side view and back view, full body, same outfit in every view, the tear across the back of the tunic visible in the back view, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```

#### REF-69 · Sunny · hoja de poses L2, encadenado al corpulento (bloque A)
- **Fuente:** `peleas/shadow-slave-sunny-vs-rey-montana/02-secuencias/piloto-bloque-a/poses.md «L2» + produccion/inventario-visual.md «Bloque de formato» + biblioteca/personajes/shadow-slave/sunny.md (SUNNY-F1) + biblioteca/personajes/shadow-slave/esclavo-corpulento.md (CORPULENTO-F1)`
- **Estado:** **por generar** (prompt en la Parte 1; adjuntar REF-03, REF-36 y REF-17 como referencia de imagen).
- **La usan:** `BA-P1`, `BA-P6`, `BA-P7`, `BA-P8` (4 planos)
- **Adjuntar como referencia de imagen:** REF-03, REF-36 y REF-17. Cinco poses, L2-1 a L2-5, cámara C1 baja; Sunny siempre a la derecha del corpulento. Los pies de Sunny van envueltos en trapos, como en REF-03; el fotograma los saca de cuadro. Archivo: `ref-69-sunny-poses-ba-cadena-v1.png`.

```
pose sheet of one action, Sunny chained to the burly man, five poses, each pose a single unit of the two figures. Main character: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles. With him in every pose, as a dark figure in shadow: the burly man: huge broad muscular bald man, bull neck, heavy brows, deep frown, scars on his arms and forehead, fully clothed in a sleeveless dark grey tunic stretched tight across the shoulders, the back of the tunic torn open diagonally with dark stains along the tear, ragged dark grey trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain, a long iron chain running from the shackles. In every pose Sunny is on the right of the burly man and the long chain runs from Sunny's shackles to the left toward the burly man. Sunny's feet wrapped in dirty brown cloth rags tied with cord in every pose, exactly as in the reference character sheet. Camera in every pose: low camera at hip height, full body. Poses from left to right: 1) Sunny sitting hunched, the chain taut toward the burly man sitting on his left; 2) Sunny crouched, head raised toward something huge above him, his weight on his right leg, about to jump; 3) Sunny in mid-air, sideways to the right, pulling the chain with both hands, the burly man in dark silhouette crossing to the left in front of something unseen; 4) Sunny on the ground, pinned under the burly man lying over him in shadow, only Sunny's arm and head visible; 5) Sunny dragging himself out to the right, about one and a half meters, the burly man lying still face down on his left, nothing graphic. Light in every pose: warm bonfire light from the front and from below, only a thin cold blue rim of moonlight on the edges, the moon behind the camera. pose sheet, a single row of separate full-body poses from left to right in story order, the exact same camera angle and the same lighting in every pose, poses evenly spaced and not touching or overlapping, every pose fully inside the frame, outfit identical to the reference character sheet in every pose, a plain flat grey standing human silhouette at the far left edge for scale, plain flat neutral grey background, no ground, no scenery, no cast shadows, no text, no numbers, no labels, no arrows, dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

#### REF-70 · Sunny · hoja de poses L3, bajo la lluvia de rocas (bloque A)
- **Fuente:** `peleas/shadow-slave-sunny-vs-rey-montana/02-secuencias/piloto-bloque-a/poses.md «L3» + produccion/inventario-visual.md «Bloque de formato» + biblioteca/personajes/shadow-slave/sunny.md (SUNNY-F1)`
- **Estado:** **por generar** (prompt en la Parte 1; adjuntar REF-03 y REF-17 como referencia de imagen).
- **La usan:** `BA-P2` (1 planos)
- **Adjuntar como referencia de imagen:** REF-03 y REF-17. Cuatro poses, L3-1 a L3-4, cámara C3 en contrapicado; las rocas no van en la hoja (son el fondo y FX-06). Archivo: `ref-70-sunny-poses-ba-rocas-v1.png`.

```
pose sheet of one action of a single character, Sunny under a shower of rocks and ice, four poses; the rocks and the ice are not in the sheet. Character: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles. Sunny's feet wrapped in dirty brown cloth rags tied with cord in every pose, exactly as in the reference character sheet. In every pose the long chain from his shackles runs out to the left edge of his pose. Camera in every pose: low angle, medium distance, full body. Poses from left to right: 1) standing rigid, looking up at the sky; 2) one step back, his weight on the back foot, shoulders hunched; 3) covering his face with his forearm as if from something shattering in front of him; 4) lowering the arm, crouched, looking off to the side. Light in every pose: cold blue moonlight and churning orange firelight. pose sheet, a single row of separate full-body poses from left to right in story order, the exact same camera angle and the same lighting in every pose, poses evenly spaced and not touching or overlapping, every pose fully inside the frame, outfit identical to the reference character sheet in every pose, a plain flat grey standing human silhouette at the far left edge for scale, plain flat neutral grey background, no ground, no scenery, no cast shadows, no text, no numbers, no labels, no arrows, dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

#### REF-04 · Sunny · hoja de vistas, fase 2 sin grilletes (SUNNY-F2)
- **Fuente:** `biblioteca/personajes/shadow-slave/sunny.md §17 «Hoja de vistas · fase 2»`
- **Estado:** **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-04-sunny-f2-v3.png`.
- **La usan:** `BC-P8`, `BC-P9`, `BD-P7`, `BD-P9`, `BE-P3`, `BE-P4`, `BE-P9`, `BE-P10`, `BF-P5`, `BF-P10`, `BF-P11`, `BR-P2`, `BR-P3`, `BR-P4`, `BR-P5`, `BR-P6` (16 planos)
- **Nota de la ficha:** es la fase 1 sin grilletes, con las muñecas vendadas y hollín; si la hoja de la fase 1 (SUNNY-F1) está aprobada, basta con sacarla de ella cambiando solo eso. La vista de espaldas enseña la túnica rota.

```
character turnaround sheet, single character only, Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, wrists wrapped in dirty cloth strips, soot on his hands and knees, front view, three-quarter view, side view and back view, full body, same outfit in every view, no shackles, the tear across the back of the tunic visible in the back view, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```


### 3 · Sunny con capa y botas

#### REF-05 · Sunny · hoja de vistas, fase 3 capa y botas (SUNNY-F3)
- **Fuente:** `biblioteca/personajes/shadow-slave/sunny.md §17 «Hoja de vistas · fase 3»`
- **Estado:** **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-05-sunny-f3-v1.png`.
- **La usan:** `BR-P6`, `BR-P7`, `BR-P8`, `BR-P9`, `BR-P10`, `BG-P1`, `BG-P2`, `BG-P5`, `BG-P8`, `BG-P9`, `BG-P12`, `BG-P13`, `BG-P14`, `BG-P15`, `BH-P1`, `BH-P5`, `BH-P7`, `BI-P1`, `BI-P2`, `BI-P4`, `BI-P5`, `BI-P6`, `BI-P11`, `BI-P12` (24 planos)

```
character turnaround sheet, single character only, Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey tunic and trousers under a heavy grey-brown fur cloak too big for him, tied at the throat, with dried dark rust-brown stains on the collar, sturdy dark leather officer's boots too big for him, wrists wrapped in dirty cloth strips, front view, three-quarter view, side view and back view, full body, same outfit in every view, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```

#### REF-06 · Objeto · capa de piel y botas del veterano
- **Fuente:** `biblioteca/objetos/shadow-slave/capa-piel-botas.md §8 «Hoja de objeto»`
- **Estado:** **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-06-capa-piel-botas-v1.png`.
- **La usan:** `BR-P6` (1 planos)

```
prop design sheet, a heavy semicircular grey-brown long-haired fur cloak with the leather side inward and a leather cord tie at the neck, and a pair of sturdy dark greased leather officer's boots to mid-calf with crossed laces and thick hobnailed soles, three states side by side: clean, with dried dark rust-brown stains on the collar, torn at the hem with frost, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```


### 4 · Héroe

#### REF-07 · Héroe · hoja de vistas, fase 1 (HEROE-F1)
- **Fuente:** `biblioteca/personajes/shadow-slave/heroe.md §17 «Hoja de vistas · fase 1»`
- **Estado:** **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-07-heroe-f1-v1.png`.
- **La usan:** `BL-P3`, `BL-P6`, `BC-P4`, `BC-P5`, `BC-P6` (5 planos)

```
character turnaround sheet, single character only, Hero: strikingly handsome young soldier, athletic lean build, perfect symmetrical features, calm amber-brown eyes, short clean light-brown hair swept to one side, fully clothed in a plain hardened brown leather cuirass with no metal plates over a dark olive green wool tunic, dark brown trousers and leather boots, a short sword on the left hip, a water flask on the belt, no cape, spotless, front view, three-quarter view, side view and back view, full body, same outfit in every view, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```

#### REF-08 · Héroe · hoja de vistas, fase 2 sucio y rayado (HEROE-F2)
- **Fuente:** `biblioteca/personajes/shadow-slave/heroe.md §17 «Hoja de vistas · fase 2»`
- **Estado:** **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-08-heroe-f2-v3.png`.
- **La usan:** `BD-P4`, `BD-P5`, `BD-P6`, `BD-P9`, `BE-P5`, `BE-P6`, `BE-P7`, `BF-P2`, `BF-P10`, `BR-P8`, `BR-P9`, `BG-P1`, `BG-P9`, `BG-P12`, `BG-P13`, `BG-P15`, `BH-P2`, `BH-P3`, `BH-P4`, `BH-P6`, `BI-P1`, `BI-P2`, `BI-P3` (23 planos)
- **Nota de la ficha:** necesita hoja propia (las tres marcas de garra en la coraza y la manga rota tienen que quedar fijas).

```
character turnaround sheet, single character only, Hero: strikingly handsome young soldier, athletic lean build, perfect symmetrical features, calm amber-brown eyes, short light-brown hair swept to one side, soot on his right cheek, fully clothed in a plain brown leather cuirass scratched with three parallel gouges and smeared with mud over an ash-stained dark olive green wool tunic, dark brown trousers and leather boots, a short sword on the left hip, no cape, front view, three-quarter view, side view and back view, full body, same outfit in every view, the three parallel gouges across the chest of the cuirass identical in every front and three-quarter view, the torn left sleeve visible, no spear, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```

#### REF-09 · Héroe · hoja de vistas, fase 3 envenenado (HEROE-F3)
- **Fuente:** `biblioteca/personajes/shadow-slave/heroe.md §17 «Hoja de vistas · fase 3»`
- **Estado:** **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-09-heroe-f3-v3.png`.
- **La usan:** `BI-P8`, `BI-P9`, `BI-P10`, `BI-P13`, `BJ-P2`, `BJ-P6`, `BJ-P8`, `BJ-P11`, `BJ-P13`, `BJ-P14` (10 planos)
- **Nota de la ficha:** el vestuario es el de la fase 2; si la hoja de la fase 2 está aprobada, basta con ella y con la hoja de expresiones ("sickly sweating but defiant"). Esta hoja solo hace falta para los planos de cuerpo entero.

```
character turnaround sheet, single character only, Hero: strikingly handsome young soldier, athletic lean build, perfect features gone grey and sickly, cold sweat on his forehead, darkened lips, cold amber-brown eyes, short light-brown hair, fully clothed in a scratched plain brown leather cuirass over a stained dark olive green wool tunic with a dark stain at the collar, a short sword on the left hip, no cape, standing upright, front view, three-quarter view, side view and back view, full body, same outfit in every view, the three parallel gouges across the chest of the cuirass, standing upright, no spear, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```


### 5 · Templo de la cima

#### REF-10 · Templo de la cima · exterior
- **Fuente:** `biblioteca/escenarios/shadow-slave/templo-cima.md §9 «Fondo limpio · exterior»`
- **Estado:** **aprobada** → `biblioteca/escenarios/shadow-slave/referencias/ref-10-templo-cima-exterior-v1.png`.
- **La usan:** `BK-P1`, `BK-P2`, `BK-P3` (3 planos)

```
an empty colossal ruined black marble temple on a snowy summit plateau at night, eight colossal columns, worn reliefs on the pediment, collapsed roof, broken tall doors, a snowy staircase covered in white bones, moonlight, no people, no creatures
```

#### REF-11 · Templo de la cima · interior
- **Fuente:** `biblioteca/escenarios/shadow-slave/templo-cima.md §9 «Fondo limpio · interior»`
- **Estado:** **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-11-templo-cima-interior-v1.png`.
- **La usan:** `BK-P4`, `BK-P7`, `BK-P8`, `BK-P12`, `BK-P13`, `BK-P15` (6 planos)

```
an empty vast ruined black marble hall, colossal columns, five circles of silver moonlight on a snowy icy floor, deep black shadows around them, a dry clean black marble altar block as wide as a bed at the far end, no people, no creatures
```


### 6 · Campamento y carro

#### REF-12 (por regenerar) · Campamento de la hoguera
- **Fuente:** `biblioteca/escenarios/shadow-slave/campamento-hoguera.md §9 «Fondo limpio»`
- **Estado:** **por regenerar** (prompt nuevo en «Estado de las hojas»; adjuntar ref-12-campamento-hoguera-v2.png solo como planta (no como luz); ver la ficha).
- **La usan:** `BL-P7`, `BL-P9`, `BA-P2`, `BC-P1`, `BD-P1`, `BD-P4`, `BD-P8`, `BE-P7` (8 planos)

```
an empty night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire, the rock wall bare of plants, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight, no people
```

#### REF-13 · Objeto · el carro y sus cuñas
- **Fuente:** `biblioteca/objetos/shadow-slave/carro-cunas.md §8 «Hoja de objeto»`
- **Estado:** **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-13-carro-cunas-v1.png`.
- **La usan:** `BL-P7`, `BD-P4`, `BD-P8`, `BE-P1`, `BE-P2`, `BE-P12`, `BF-P1`, `BF-P3`, `BF-P4`, `BF-P5`, `BF-P6`, `BF-P7` (12 planos)

```
prop design sheet, a heavy four-wheeled wooden supply cart with solid iron-rimmed wooden wheels, plank sides, a frost-stiff brown canvas tied over sacks, barrels and crates, a front pole for ox yokes, a large iron ring on the front axle with a thick iron chain tied to it, two triangular wooden wedges with rope handles under the rear wheels, front view, side view, three-quarter view, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```

#### REF-65 · Campamento de la hoguera · fondo C1, desde la hoguera hacia la pared (bloque A)
- **Fuente:** `biblioteca/escenarios/shadow-slave/campamento-hoguera.md §9 «Fondo C1 · hacia la pared (REF-65)»`
- **Estado:** **por generar** (prompt en la Parte 1; adjuntar REF-12 v2 (`ref-12-campamento-hoguera-v2.png`) como referencia de imagen).
- **La usan:** `BA-P1`, `BA-P3`, `BA-P4`, `BA-P5`, `BA-P6`, `BA-P7`, `BA-P8` (7 planos)
- **Adjuntar REF-12 v2 como referencia de imagen:** `ref-12-campamento-hoguera-v2.png`, para mantener la roca saliente, el carro y la hoguera. El encuadre y la luz los marca el prompt, no la referencia (ficha del campamento, §9). Lámina de fondo sin gente, cámara C1 de §3; la usan `BA-P1` y `BA-P3` a `BA-P8`.

```
background plate, use the attached reference image only for the design of the black rock ledge with icicles, the heavy wooden cart and the bonfire, with a new camera angle: an empty night camp on a black mountainside seen from beside a great bonfire looking straight at the mountain wall, a sheer black rock wall filling the whole background, an overhanging black rock ledge with long icicles above it, a wide strip of open trampled snow between the fire and the foot of the wall, completely clear, the end of an ancient paved road with sharp rocks and a few small red berry bushes scattered in the snow on the left, a heavy wooden cart parked sideways on the right with its front toward the wall, the edge of the bonfire flames in the lower foreground throwing warm orange light from below up onto the black rock, a moonless night, the only cold light a faint blue-grey glow reflected off the snow along the edges of the rocks, everything beyond the firelight falling into black, no moon, no moonlight, no sky, no tents, no people, dark cinematic anime, action manhwa style, clean linework, hard shadows
```

#### REF-66 · Campamento de la hoguera · fondo C2, contraplano hacia el abismo (bloque A)
- **Fuente:** `biblioteca/escenarios/shadow-slave/campamento-hoguera.md §9 «Fondo C2 · contraplano hacia el abismo (REF-66)»`
- **Estado:** **por generar** (prompt en la Parte 1; adjuntar REF-12 v2 (`ref-12-campamento-hoguera-v2.png`) como referencia de imagen).
- **La usan:** `BA-P9`, `BA-P10` (2 planos)
- **Adjuntar REF-12 v2 como referencia de imagen:** `ref-12-campamento-hoguera-v2.png`, para mantener la roca saliente, el carro y la hoguera. El encuadre y la luz los marca el prompt, no la referencia (ficha del campamento, §9). Lámina de fondo sin gente, cámara C2 de §3; la usan `BA-P9` y `BA-P10`.

```
background plate, use the attached reference image only for the design of the black rock ledge with icicles, the heavy wooden cart and the bonfire, with a new camera angle: the reverse view of the same empty night camp, seen from the foot of the black rock wall looking out toward the abyss, the tips of icicles hanging from the rock ledge at the top of the frame, a wide strip of open trampled snow in the foreground, a great bonfire in the middle ground backlighting the scene, its flames throwing long shadows toward the camera, beyond it the snowy stone platform ending at a straight sheer edge with no railing and no parapet, a bottomless pitch-black abyss beyond the edge untouched by the firelight, merging with a pitch-black overcast sky with no moon and no stars, no clear horizon, warm orange firelight on the snow around the bonfire, a faint cold blue-grey glow reflected off the snow at the edges, no moon, no moonlight, the heavy wooden cart parked sideways at the left edge with its back toward the abyss, a few small red berry bushes scattered in the snow on the right, no tents, no people, dark cinematic anime, action manhwa style, clean linework, hard shadows
```


### 7 · Sunny herido

#### REF-14 · Sunny · hoja de vistas, fase 4 herido (SUNNY-F4)
- **Fuente:** `biblioteca/personajes/shadow-slave/sunny.md §17 «Hoja de vistas · fase 4»`
- **Estado:** **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-14-sunny-f4-v1.png`.
- **La usan:** `BI-P12`, `BI-P13`, `BI-P14`, `BJ-P1`, `BJ-P3`, `BJ-P4`, `BJ-P5`, `BJ-P6`, `BJ-P9`, `BJ-P10`, `BJ-P12`, `BJ-P15`, `BK-P1`, `BK-P2`, `BK-P3`, `BK-P4`, `BK-P5`, `BK-P6`, `BK-P8`, `BK-P10`, `BK-P11`, `BK-P15`, `BZ-P1`, `BZ-P2`, `BZ-P4` (25 planos)

```
character turnaround sheet, single character only, Sunny: slight, lean young man, short and narrow-shouldered, pale grey skin, bluish lips, frost in his messy black hair and eyelashes, sunken dull very dark grey eyes, a dark smear at the corner of his mouth, bruises and scratches on his face and hands, fully clothed in a torn ragged ash-grey tunic and a torn grey-brown fur cloak covered in dark rust-brown stains, snow-caked dark leather boots, hunched over, left hand pressed to the left side of his chest, front view, three-quarter view, side view and back view, full body, same outfit and same hunched pose in every view, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```


### 8 · Larva

#### REF-15 · Larva · hoja de vistas (LARVA-F1; sirve para LARVA-F2)
- **Fuente:** `biblioteca/personajes/shadow-slave/larva-rey-montana.md §17 «Hoja de vistas»`
- **Estado:** **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-15-larva-rey-montana-v5.png`.
- **La usan:** `BA-P9`, `BB-P1`, `BB-P2`, `BB-P3`, `BB-P4`, `BB-P5`, `BB-P6`, `BC-P1`, `BC-P2`, `BC-P3`, `BC-P4`, `BC-P5` (12 planos)

```
creature turnaround sheet, single creature only, a humanoid larval creature, unsettling but not graphic: hulking human-shaped figure, bald head, unevenly swollen muscles, crest of bone spikes along the spine, long curved jet-black claws, ash-grey skin with a faint yellowish tint and no purple or mauve tones, worm-like shapes beneath, its face formed by a tall vertical jagged mouth lined with needle-like fangs, wearing a ragged grey tunic stretched tight and hanging in tatters, iron shackles on its wrists trailing a long chain, sluggish, head hanging, front view, three-quarter view, side view and back view, full body, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```

#### REF-71 · Larva · hoja de poses L4, el cadáver se vuelve larva (bloque A)
- **Fuente:** `peleas/shadow-slave-sunny-vs-rey-montana/02-secuencias/piloto-bloque-a/poses.md «L4» + produccion/inventario-visual.md «Bloque de formato» + biblioteca/personajes/shadow-slave/larva-rey-montana.md §17 «Hoja de poses L4» + biblioteca/personajes/shadow-slave/esclavo-corpulento.md (CORPULENTO-F1)`
- **Estado:** **por generar** (prompt en la Parte 1; adjuntar REF-36 y REF-15 v5 como referencia de imagen).
- **La usan:** `BA-P9` (1 planos)
- **Adjuntar como referencia de imagen:** REF-36 y REF-15 v5. Cinco poses, L4-1 a L4-5, cámara C2 en picado y a contraluz de luna. Es la última de la cola por el riesgo con el filtro. Sigue las reglas de §17 de la ficha de la larva: `LARVA-F1` va tal cual (bloque seguro de la ficha, v14) y al bloque del corpulento se le quitan las manchas («sin manchas», §17). Archivo: `ref-71-larva-rey-montana-poses-ba-v1.png`.

**Prompt vigente · 5 poses.** Si el filtro bloquea la pose L4-4 (la cabeza que se abre), usa la variante de 4 poses de debajo (§17 de la ficha de la larva); el storyboard y el editor deciden entonces si el clip de `BA-P9` va de L4-3 a L4-5.

```
pose sheet of one action of a single figure, five poses, a fallen figure changing shape in silhouette, becoming a humanoid larval creature, unsettling but not graphic, nothing graphic. Poses 1 and 2: the burly man: huge broad muscular bald man, bull neck, heavy brows, deep frown, scars on his arms and forehead, fully clothed in a sleeveless dark grey tunic stretched tight across the shoulders, the back of the tunic torn open diagonally, ragged dark grey trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain, a long iron chain running from the shackles. From pose 3 on: a humanoid larval creature, unsettling but not graphic: hulking human-shaped figure, bald head, unevenly swollen muscles, crest of bone spikes along the spine, long curved jet-black claws, ash-grey skin with a faint yellowish tint and no purple or mauve tones, worm-like shapes beneath, its face formed by a tall vertical jagged mouth lined with needle-like fangs, wearing a ragged grey tunic stretched tight and hanging in tatters, iron shackles on its wrists trailing a long chain, sluggish, head hanging. Camera in every pose: high angle looking down, medium distance, full body. Every pose is a black silhouette backlit by cold moonlight: only the outline and the size change, never the inside. The bald head, the ragged grey tunic, worn in every pose, and the iron shackles with the chain always trailing to the same side never change. Poses from left to right: 1) a fallen figure lying still face down; 2) the back arched in a slow spasm, tense; 3) bone spikes rising along the line of the back as clear dark shapes, the hands lengthening into claws; 4) the head in profile and in silhouette opening into a jagged shape, needle-like teeth only hinted at the edge, no open mouth toward the camera; 5) half risen, slow and dazed, head tilted. The figure grows slightly larger in each pose against the grey human silhouette. Nothing breaks, no liquids, no marks. Light in every pose: cold moon backlight. pose sheet, a single row of separate full-body poses from left to right in story order, the exact same camera angle and the same lighting in every pose, poses evenly spaced and not touching or overlapping, every pose fully inside the frame, outfit identical to the reference character sheet in every pose, a plain flat grey standing human silhouette at the far left edge for scale, plain flat neutral grey background, no ground, no scenery, no cast shadows, no text, no numbers, no labels, no arrows, dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Variante · 4 poses, sin L4-4** (mismo archivo con `b`: `ref-71-larva-rey-montana-poses-ba-v1b.png`)
```
pose sheet of one action of a single figure, four poses, a fallen figure changing shape in silhouette, becoming a humanoid larval creature, unsettling but not graphic, nothing graphic. Poses 1 and 2: the burly man: huge broad muscular bald man, bull neck, heavy brows, deep frown, scars on his arms and forehead, fully clothed in a sleeveless dark grey tunic stretched tight across the shoulders, the back of the tunic torn open diagonally, ragged dark grey trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain, a long iron chain running from the shackles. From pose 3 on: a humanoid larval creature, unsettling but not graphic: hulking human-shaped figure, bald head, unevenly swollen muscles, crest of bone spikes along the spine, long curved jet-black claws, ash-grey skin with a faint yellowish tint and no purple or mauve tones, worm-like shapes beneath, its face formed by a tall vertical jagged mouth lined with needle-like fangs, wearing a ragged grey tunic stretched tight and hanging in tatters, iron shackles on its wrists trailing a long chain, sluggish, head hanging. Camera in every pose: high angle looking down, medium distance, full body. Every pose is a black silhouette backlit by cold moonlight: only the outline and the size change, never the inside. The bald head, the ragged grey tunic, worn in every pose, and the iron shackles with the chain always trailing to the same side never change. Poses from left to right: 1) a fallen figure lying still face down; 2) the back arched in a slow spasm, tense; 3) bone spikes rising along the line of the back as clear dark shapes, the hands lengthening into claws; 4) half risen, slow and dazed, head tilted. The figure grows slightly larger in each pose against the grey human silhouette. Nothing breaks, no liquids, no marks. Light in every pose: cold moon backlight. pose sheet, a single row of separate full-body poses from left to right in story order, the exact same camera angle and the same lighting in every pose, poses evenly spaced and not touching or overlapping, every pose fully inside the frame, outfit identical to the reference character sheet in every pose, a plain flat grey standing human silhouette at the far left edge for scale, plain flat neutral grey background, no ground, no scenery, no cast shadows, no text, no numbers, no labels, no arrows, dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```


### 9 · Sombras del dios

#### REF-16 · Sombras del dios · hoja de forma (SOMBRAS-F1 a F4)
- **Fuente:** `biblioteca/personajes/shadow-slave/sombras-del-dios.md §17 «Hoja de forma»`
- **Estado:** **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-16-sombras-del-dios-v1.png`.
- **La usan:** `BK-P4`, `BK-P8`, `BK-P11`, `BK-P12`, `BK-P13`, `BK-P14`, `BK-P15` (7 planos)

```
effect design sheet, black ink shadow tentacles with thin glowing violet edges, four states in a grid: still shadows around circles of moonlight, shadows rising and rippling, tentacles lashing upward, tentacles coiled tight around a dark limb silhouette, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```


### 10 · Cadenas, lazo y campana

#### REF-17 · Objeto · grilletes y cadena
- **Fuente:** `biblioteca/objetos/shadow-slave/grilletes-cadena.md §8 «Hoja de objeto»`
- **Estado:** **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-17-grilletes-cadena-v1.png`.
- **La usan:** `BL-P1`, `BL-P2`, `BL-P7`, `BA-P1`, `BA-P6`, `BA-P7`, `BB-P1`, `BB-P2`, `BB-P3`, `BB-P4`, `BB-P7`, `BC-P2`, `BC-P6`, `BC-P8`, `BE-P3`, `BE-P4` (16 planos)

```
prop design sheet, a pair of heavy hand-forged black iron shackles, each a hinged band with a box lock on one side and a ring on the other, joined by a short thin oval-link chain, hanging by its ring from one link of a long thick oval-link iron chain, rust at the joints, worn shiny inner faces, front view, side view, open and closed, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```

#### REF-18 · Objeto · lazo de cadena
- **Fuente:** `biblioteca/objetos/shadow-slave/lazo-cadena.md §8 «Hoja de objeto»`
- **Estado:** **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-18-lazo-cadena-v1.png`.
- **La usan:** `BE-P4`, `BE-P9`, `BE-P10`, `BE-P11`, `BE-P12`, `BF-P9` (6 planos)

```
prop design sheet, a running noose made from the broken end of a long thick iron chain, the loop held by two old iron shackles locked around its links so it slides tight, a broken open link dangling at the tip, the rest of the chain trailing away, front view and detail of the shackles, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```

#### REF-19 · Objeto · Campana de Plata
- **Fuente:** `biblioteca/objetos/shadow-slave/campana-plata.md §8 «Hoja de objeto»`
- **Estado:** **aprobada** con nota → `biblioteca/objetos/shadow-slave/referencias/ref-19-campana-plata-v1.png`.
- **La usan:** `BR-P5`, `BJ-P5`, `BJ-P6`, `BJ-P9` (4 planos)

```
prop design sheet, a small silver hand bell about seven centimeters tall that fits in the palm, a smooth thin polished silver cup with a slightly flared mouth and one very fine engraved ring near the rim, a silver clapper, a small arched handle on top held between two fingers, no ribbon, soft patina of an old cherished object, front view, side view and held between fingers, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```


### 11 · Expresiones de Sunny y Héroe

#### REF-20 · Sunny · hoja de expresiones
- **Fuente:** `biblioteca/personajes/shadow-slave/sunny.md §17 «Hoja de expresiones»`
- **Estado:** **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-20-sunny-expresiones-v1.png`.
- **La usan:** `B0-P1`, `B0-P2`, `B0-P4`, `BL-P4`, `BL-P8`, `BA-P10`, `BB-P5`, `BD-P7`, `BD-P9`, `BE-P9`, `BF-P5`, `BF-P11`, `BR-P2`, `BR-P3`, `BG-P2`, `BG-P8`, `BG-P14`, `BH-P5`, `BI-P4`, `BI-P5`, `BI-P12`, `BJ-P3`, `BJ-P4`, `BJ-P10`, `BJ-P12`, `BK-P2`, `BK-P6`, `BK-P11` (28 planos)

```
character expression sheet, single character only, head and shoulders, Sunny: slight, lean young man, short and narrow-shouldered, thin neck and bony wrists, long thin fingers, pale skin, dark grey circles under his eyes, gaunt narrow face with sharp cheekbones and a small chin, very dark grey eyes with a wary, measuring gaze, messy black hair falling to his eyebrows and the nape of his neck, fully clothed in a ragged ash-grey tunic, eight expressions in a grid: wary neutral, calculating unblinking stare, suppressed fear with wide eyes and tight lips, straining effort with clenched teeth, cold empty face, silent pain with eyes squeezed shut, holding his breath perfectly still, exhausted half-closed sunken eyes, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```

#### REF-21 · Héroe · hoja de expresiones
- **Fuente:** `biblioteca/personajes/shadow-slave/heroe.md §17 «Hoja de expresiones»`
- **Estado:** **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-21-heroe-expresiones-v1.png`.
- **La usan:** `BD-P5`, `BD-P9`, `BE-P5`, `BE-P7`, `BH-P2`, `BI-P3`, `BI-P8`, `BI-P10`, `BJ-P2`, `BJ-P8`, `BJ-P11` (11 planos)

```
character expression sheet, single character only, head and shoulders, Hero: strikingly handsome young soldier, about a head taller than Sunny, athletic lean build with square shoulders and long legs, perfect symmetrical features, clean jawline, straight nose, calm amber-brown eyes, short clean light-brown hair swept to one side with one loose strand over the forehead, healthy fair skin, upright noble posture, fully clothed in a plain brown leather cuirass over a dark olive green tunic, seven expressions in a grid: kind calm half smile, focused battle frown, shouting defiance, stoic calm with lowered eyes, cold emotionless stare, sickly sweating but defiant, wide-eyed surprise turning around, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```


### 12 · Scholar y Shifty

#### REF-22 · Erudito (Scholar) · hoja de vistas, fase 1 (sirve para F2)
- **Fuente:** `biblioteca/personajes/shadow-slave/erudito.md §17 «Hoja de vistas · fase 1»`
- **Estado:** **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-22-erudito-f1-v1.png`.
- **La usan:** `BL-P3`, `BC-P6` (2 planos)

```
character turnaround sheet, single character only, Scholar: tall, thin, elegant man, unsettlingly handsome long face, pale grey eyes, courteous half smile, dark brown hair with grey temples swept back, short neat stubble, fully clothed in a knee-length slate blue-grey tunic cinched with a cord, ragged dark grey trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain, front view, three-quarter view, side view and back view, full body, same outfit in every view, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```

#### REF-23 · Erudito (Scholar) · hoja de vistas, fase 2 liberado (ERUDITO-F2)
- **Fuente:** `biblioteca/personajes/shadow-slave/erudito.md §17 «Hoja de vistas · fase 2»`
- **Estado:** **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-23-erudito-f2-v3.png`.
- **La usan:** `BC-P9`, `BE-P1`, `BE-P2`, `BE-P12`, `BF-P4`, `BF-P10`, `BR-P8` (7 planos)
- **Nota de la ficha:** es la fase 1 sin grilletes, con las muñecas vendadas y hollín en el bajo; si la hoja de la fase 1 está aprobada, basta con sacarla de ella cambiando solo eso.

```
character turnaround sheet, single character only, Scholar: tall, thin, elegant man, unsettlingly handsome long face, pale grey eyes, courteous half smile, dark brown hair with grey temples swept back, short neat stubble, fully clothed in a knee-length slate blue-grey tunic cinched with a cord, ragged dark grey trousers, feet wrapped in cloth rags, wrists wrapped in cloth strips, front view, three-quarter view, side view and back view, full body, same outfit in every view, no shackles, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```

#### REF-24 · Erudito (Scholar) · hoja de vistas, fase 3
- **Fuente:** `biblioteca/personajes/shadow-slave/erudito.md §17 «Hoja de vistas · fase 3»`
- **Estado:** **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-24-erudito-f3-v5.png`.
- **La usan:** `BR-P9`, `BG-P1`, `BG-P9`, `BG-P12`, `BG-P13`, `BG-P15`, `BH-P1`, `BH-P3`, `BH-P4`, `BH-P6` (10 planos)

```
character turnaround sheet, single character only, Scholar: tall, thin, elegant man, unsettlingly handsome long face, pale grey eyes, calculating half smile, dark brown hair with grey temples swept back, short neat stubble, fully clothed in a slate blue-grey tunic under a short-haired dark grey fur cloak reaching mid-leg with its collar turned up, held closed with one hand, wrists wrapped in cloth strips with no shackles or metal cuffs, plain soldier's boots, leaning on a wooden spear like a staff, front view, three-quarter view, side view and back view, full body, same outfit in every view, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```

#### REF-25 · Shifty · hoja de vistas, fase 1 (sirve para F2)
- **Fuente:** `biblioteca/personajes/shadow-slave/shifty.md §17 «Hoja de vistas · fase 1»`
- **Estado:** **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-25-shifty-f1-v1.png`.
- **La usan:** `BL-P2`, `BC-P2`, `BC-P6` (3 planos)

```
character turnaround sheet, single character only, Shifty: wiry scrawny man, hunched, narrow bony face, crooked nose, small darting light-brown eyes, unevenly shaved mousy-brown hair, patchy stubble, scar through the left eyebrow, fully clothed in a sleeveless mud-brown tunic and ragged dark brown trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain, front view, three-quarter view, side view and back view, full body, same outfit in every view, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```

#### REF-26 · Shifty · hoja de vistas, fase 2 liberado (SHIFTY-F2)
- **Fuente:** `biblioteca/personajes/shadow-slave/shifty.md §17 «Hoja de vistas · fase 2»`
- **Estado:** **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-26-shifty-f2-v3.png`.
- **La usan:** `BC-P9`, `BE-P1`, `BE-P2`, `BE-P12`, `BF-P4`, `BF-P10` (6 planos)
- **Nota de la ficha:** es la fase 1 sin grilletes y con las muñecas vendadas; si Luis aprueba la hoja de la fase 1, puede sacar esta de ella cambiando solo las muñecas.

```
character turnaround sheet, single character only, Shifty: wiry scrawny man, hunched, narrow bony face, crooked nose, small darting light-brown eyes, unevenly shaved mousy-brown hair, patchy stubble, scar through the left eyebrow, fully clothed in a sleeveless mud-brown tunic and ragged dark brown trousers, feet wrapped in cloth rags, wrists wrapped in cloth strips, front view, three-quarter view, side view and back view, full body, same outfit in every view, no shackles, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```

#### REF-27 · Shifty · hoja de vistas, fase 3
- **Fuente:** `biblioteca/personajes/shadow-slave/shifty.md §17 «Hoja de vistas · fase 3»`
- **Estado:** **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-27-shifty-f3-v5.png`.
- **La usan:** `BR-P8`, `BR-P9`, `BG-P1`, `BG-P9`, `BG-P10`, `BG-P11`, `BI-P7` (7 planos)

```
character turnaround sheet, single character only, Shifty: wiry scrawny man, hunched and visibly weak, shivering, pallid grey sickly skin, sunken cheeks, deep dark circles, cracked lips, small dull light-brown eyes, unevenly shaved hair, patchy stubble, fully clothed in a sleeveless mud-brown tunic and ragged dark brown trousers with no coat, mismatched rings on his fingers and on a cord around his neck, a short sword stuck through his rope belt, feet wrapped in cloth rags, front view, three-quarter view, side view and back view, full body, same outfit in every view, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```


### 13 · Sendero, cueva, refugio y ladera

#### REF-28 · Sendero de los peregrinos · momento A (tarde)
- **Fuente:** `biblioteca/escenarios/shadow-slave/sendero-peregrinos.md §9 «Fondo limpio · A»`
- **Estado:** **aprobada** → `biblioteca/escenarios/shadow-slave/referencias/ref-28-sendero-peregrinos-a-v5.png`.
- **La usan:** `BG-P13`, `BG-P14`, `BH-P1` (3 planos)

```
an empty narrow flat ancient path carved smoothly into black rock, winding up a jagged mountain in long curves like a dragon's tail, patches of snow, a drop on one side, the outer edge a smooth worn rounded lip flush with the path with no raised curb, no parapet and no railing, one continuous carved rock surface with no paving slabs, no trees or bushes, grey afternoon light, no people
```

#### REF-29 · Sendero de los peregrinos · momento B (atardecer, cap. 12)
- **Fuente:** `biblioteca/escenarios/shadow-slave/sendero-peregrinos.md §9 «Fondo limpio · B»`
- **Estado:** **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-29-sendero-peregrinos-b-v5.png`.
- **La usan:** `BH-P2`, `BH-P3`, `BH-P4`, `BH-P5`, `BH-P6`, `BH-P7`, `BI-P1` (7 planos)

```
an empty narrow flat ancient path carved smoothly into black rock at dusk, winding in long curves like a dragon's tail, patches of snow, a drop on one side, the outer edge a smooth worn rounded lip flush with the path with no raised curb, no parapet and no railing, one continuous carved rock surface with no paving slabs, no trees or bushes, the last cold blue light fading from the sky, no sun, deepening shadows, no people
```

#### REF-30 · Sendero de los peregrinos · momento C (luna)
- **Fuente:** `biblioteca/escenarios/shadow-slave/sendero-peregrinos.md §9 «Fondo limpio · C»`
- **Estado:** **aprobada** → `biblioteca/escenarios/shadow-slave/referencias/ref-30-sendero-peregrinos-c-v5.png`.
- **La usan:** `BI-P14`, `BJ-P1`, `BJ-P2`, `BJ-P6`, `BJ-P8`, `BJ-P11`, `BJ-P15` (7 planos)

```
an empty narrow flat path carved into black rock at night, open sky on one side, the outer edge a smooth worn rounded lip flush with the path with no raised curb, no parapet and no railing, one continuous carved rock surface with no paving slabs, no trees or bushes, a pale bright moon, long hard shadows, still air, no people
```

#### REF-31 · Cueva sin fuego · visión de Sunny
- **Fuente:** `biblioteca/escenarios/shadow-slave/cueva-sin-fuego.md §9 «Fondo limpio · visión de Sunny»`
- **Estado:** **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-31-cueva-sin-fuego-vision-v1.png`.
- **La usan:** `BI-P2`, `BI-P4`, `BI-P9`, `BI-P11`, `BI-P13` (5 planos)

```
an empty small hidden rock cave with no fire, a narrow vertical crack as the only entrance, cold desaturated blue-grey clarity with no light source, no people
```

#### REF-32 · Refugio de roca
- **Fuente:** `biblioteca/escenarios/shadow-slave/refugio-roca.md §9 «Fondo limpio · refugio»`
- **Estado:** **aprobada** → `biblioteca/escenarios/shadow-slave/referencias/ref-32-refugio-roca-v1.png`.
- **La usan:** `BG-P1`, `BG-P5` (2 planos)

```
an empty shallow rock shelter under a black stone overhang with icicles, a small low campfire, loose stones at the edge, a dark mountainside dropping away below, thin crescent moon, no people
```

#### REF-33 · Refugio de roca · vista abajo (la plataforma)
- **Fuente:** `biblioteca/escenarios/shadow-slave/refugio-roca.md §9 «Fondo limpio · vista abajo (visión de Sunny)»`
- **Estado:** **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-33-refugio-roca-vista-abajo-v5.png`.
- **La usan:** `BG-P3`, `BG-P4`, `BG-P6`, `BG-P7` (4 planos)

```
a view from a high rock shelter at night down onto the mountain camp far below: a snowy clearing under a black rock overhang on a bare black mountainside, its outer edge dropping into a bottomless black abyss, a cold dead fire pit in the middle, dark snow-covered shapes scattered across it, no trees or forests anywhere, only black rock and snow, seen with unnatural clarity in cold desaturated blue-grey tones with no light source, thin crescent moon, no people
```

#### REF-34 · Ladera del derrumbe
- **Fuente:** `biblioteca/escenarios/shadow-slave/ladera-derrumbe.md §9 «Fondo limpio»`
- **Estado:** **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-34-ladera-derrumbe-v1.png`.
- **La usan:** `BG-P9`, `BG-P10`, `BG-P11`, `BG-P12` (4 planos)

```
an empty steep unstable rockslide slope on a black mountain, loose angular boulders, broken paving stones, hard snow and black ice, a large rounded black boulder at the bottom, flat grey daylight, no people
```


### 14 · Veterano, corpulento, soldados y prisioneros

#### REF-35 · Veterano del látigo · hoja de vistas
- **Fuente:** `biblioteca/personajes/shadow-slave/veterano-latigo.md §17 «Hoja de vistas»`
- **Estado:** **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-35-veterano-latigo-v1.png`.
- **La usan:** `BL-P3`, `BL-P5`, `BL-P6`, `BR-P1` (4 planos)

```
character turnaround sheet, single character only, the veteran officer: burly weathered soldier, broad square-jawed face with an old scar across the upper lip, small grey eyes, short grey hair and beard, fully clothed in a heavy grey-brown fur cloak, a worn brown leather cuirass with a small verdigris bronze plate on the chest, a faded dark olive green tunic, dark leather officer's boots, a coiled leather whip on his hip, riding a dark bay horse with a dark olive green saddle blanket, front view, three-quarter view, side view and back view, full body, same outfit in every view, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```

#### REF-36 · Prisionero corpulento · hoja de vistas
- **Fuente:** `biblioteca/personajes/shadow-slave/esclavo-corpulento.md §17 «Hoja de vistas»`
- **Estado:** **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-36-esclavo-corpulento-v5.png`.
- **La usan:** `BL-P2`, `BA-P1`, `BA-P6`, `BA-P7`, `BA-P8` (5 planos)

```
character turnaround sheet, single character only, the burly man: huge broad muscular bald man, bull neck, heavy brows, deep frown, scars on his arms and forehead, fully clothed in a sleeveless dark grey tunic stretched tight across the shoulders, the back of the tunic torn open diagonally with dark stains along the tear, ragged dark grey trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain, a long iron chain running from the shackles, front view, three-quarter view, side view and back view, full body, same outfit in every view, the tear across the back of the tunic clearly visible in the back view, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```

#### REF-37 · Soldados imperiales · hoja de grupo
- **Fuente:** `biblioteca/personajes/shadow-slave/soldados-imperiales.md §17 «Hoja de grupo»`
- **Estado:** **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-37-soldados-imperiales-v1.png`.
- **La usan:** `BL-P3`, `BL-P7`, `BA-P1`, `BD-P1`, `BD-P3` (5 planos)

```
character lineup sheet, three different imperial soldiers side by side, imperial soldiers: weathered grown men with short hair and short beards, some with brown wool hoods, fully clothed in ancient-style hardened brown leather cuirasses with skirts of leather strips over faded dark olive green wool tunics, plain brown leather boots, a small bronze badge on the belt, carrying wooden spears with iron leaf-shaped heads and short swords at the hip, riding dark bay horses with dark olive green saddle blankets, front view, full body, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```

#### REF-38 · Prisioneros de la caravana · hoja de grupo
- **Fuente:** `biblioteca/personajes/shadow-slave/esclavos-caravana.md §17 «Hoja de grupo»`
- **Estado:** **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-38-esclavos-caravana-v1.png`.
- **La usan:** `BL-P3`, `BL-P6`, `BL-P7`, `BA-P1`, `BA-P2`, `BA-P3`, `BA-P5`, `BA-P8` (8 planos)

```
character lineup sheet, five different background figures side by side, a long line of gaunt, weary men and women, fully clothed in ragged faded grey and brown tunics and trousers, some with tattered blankets over their shoulders, feet wrapped in dirty cloth rags, iron shackles on their wrists, each pair of shackles fixed to a long iron chain linking the whole line, heads bowed against the wind, frost in their hair, front view, full body, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```


### 15 · Todo lo demás

#### REF-39 · Policía viejo · hoja de vistas
- **Fuente:** `biblioteca/personajes/shadow-slave/policia-viejo.md §17 «Hoja de vistas»`
- **Estado:** **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-39-policia-viejo-v1.png`.
- **La usan:** `B0-P2`, `B0-P3` (2 planos)

```
character turnaround sheet, single character only, a grey-haired police officer: weathered lined face, stern steel-grey eyes, short grey hair, fully clothed in a dark navy futuristic tactical police jacket with thin armor plates and no readable insignia, black trousers and boots, glancing at a steel wristwatch on his left wrist, front view, three-quarter view, side view and back view, full body, same outfit in every view, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```

#### REF-40 · Caballo blanco de Héroe · hoja de vistas
- **Fuente:** `biblioteca/personajes/shadow-slave/caballo-blanco-heroe.md §17 «Hoja de vistas»`
- **Estado:** **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-40-caballo-blanco-heroe-v1.png`.
- **La usan:** `BL-P3`, `BL-P6` (2 planos)

```
creature turnaround sheet, single animal only, a clean white warhorse with a long white mane, plain brown leather saddle and bridle with a small bronze badge, a dark olive green saddle blanket, breath steaming from its nostrils, front view, three-quarter view, side view and back view, full body, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```

#### REF-41 · Bueyes del carro · hoja de vistas
- **Fuente:** `biblioteca/personajes/shadow-slave/bueyes-carro.md §17 «Hoja de vistas»`
- **Estado:** **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-41-bueyes-carro-v1.png`.
- **La usan:** ningún plano de esta pelea (se genera para que la ficha quede completa; prioridad mínima).

```
creature turnaround sheet, single animal only, a heavy dark brown draft ox with short thick horns and a wooden yoke, front view, three-quarter view, side view and back view, full body, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```

#### REF-42 · Sunny · hoja de vistas, fase 0 mundo real (SUNNY-F0)
- **Fuente:** `biblioteca/personajes/shadow-slave/sunny.md §17 «Hoja de vistas · fase 0»`
- **Estado:** **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-42-sunny-f0-v3.png`.
- **La usan:** `B0-P1`, `B0-P2`, `B0-P4` (3 planos)
- **Nota de la ficha:** vestuario distinto, necesita hoja propia.

```
character turnaround sheet, single character only, Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a faded cheap grey-brown hoodie with the hood down, light grey drawstrings and loose ribbed cuffs gathered at the wrists, loose worn black cloth trousers faded at the knees, low-top grey canvas sneakers with dirty white rubber toe caps and a sole coming loose, front view, three-quarter view, side view and back view, full body, same outfit in every view, hands empty, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```

#### REF-43 · Mundo real · A, parque
- **Fuente:** `biblioteca/escenarios/shadow-slave/mundo-real-sunny.md §9 «Fondo limpio · A · parque»`
- **Estado:** **aprobada** → `biblioteca/escenarios/shadow-slave/referencias/ref-43-mundo-real-sunny-parque-v1.png`.
- **La usan:** `B0-P1` (1 planos)

```
a small empty concrete park in a futuristic city, a rusty peeling green metal bench and a trash bin facing an armored police station, glass towers behind, cold morning light, no people
```

#### REF-44 · Mundo real · C, sala blindada
- **Fuente:** `biblioteca/escenarios/shadow-slave/mundo-real-sunny.md §9 «Fondo limpio · C · sala blindada»`
- **Estado:** **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-44-mundo-real-sunny-sala-blindada-v1.png`.
- **La usan:** `B0-P2`, `B0-P3`, `B0-P4` (3 planos)

```
an empty underground armored room with steel-plated walls and an armored ceiling with beams, a round steel vault door with a central wheel and radial bolts, a bulky reclined restraint chair like a hospital bed with black cracked vinyl padding, black straps with metal buckles and thick cables, a cheap white plastic chair beside it, under one harsh overhead light, the walls in dim shadow, cold steel-blue tones, no red light, no people
```

#### REF-45 · Camino empedrado
- **Fuente:** `biblioteca/escenarios/shadow-slave/camino-empedrado.md §9 «Fondo limpio»`
- **Estado:** **aprobada** → `biblioteca/escenarios/shadow-slave/referencias/ref-45-camino-empedrado-v5.png`.
- **La usan:** `BL-P1`, `BL-P2`, `BL-P3`, `BL-P5` (4 planos)

```
an empty ancient road paved with large irregular worn grey flagstones half covered in snow, climbing a black mountainside at night, seen looking uphill: a sheer black rock wall on the right and a bottomless black abyss on the left, the abyss edge completely open with no railing, no parapet and no low wall, a few plain weathered half-fallen stone markers without carvings at the edge, wind-blown snow, bright moonlight from the abyss side, no people
```

#### REF-46 · Montaña negra
- **Fuente:** `biblioteca/escenarios/shadow-slave/montana-negra.md §9 «Fondo limpio»`
- **Estado:** **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-46-montana-negra-v1.png`.
- **La usan:** `BL-P3`, `BF-P7`, `BJ-P7` (3 planos)

```
a lone jagged black mountain with a sharp crooked peak and three smaller teeth on the right ridge, black basalt and snow, night sky, cold moonlight, no people
```

#### REF-47 · Montaña negra · de día (caps. 8–9)
- **Fuente:** `biblioteca/escenarios/shadow-slave/montana-negra.md §9 «Fondo limpio · de día · caps. 8–9»`
- **Estado:** **aprobada** → `biblioteca/escenarios/shadow-slave/referencias/ref-47-montana-negra-dia-v3.png`.
- **La usan:** `BR-P9`, `BR-P10` (2 planos)

```
the same lone jagged black mountain by day, crooked peak with three smaller teeth on the right ridge, low clouds over the summit, black basalt and snow, flat grey-white daylight with no visible sun, intermittent blowing snow, no people
```

#### REF-48 · Vacío de la evaluación
- **Fuente:** `biblioteca/escenarios/shadow-slave/vacio-evaluacion.md §9 «Fondo limpio»`
- **Estado:** **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-48-vacio-evaluacion-v1.png`.
- **La usan:** `BZ-P1`, `BZ-P2`, `BZ-P3`, `BZ-P4`, `BZ-P5` (5 planos)

```
an endless black void filled with countless stars connected by thin threads of silver light forming a vast celestial web, no people
```

#### REF-49 · Campamento · tras la masacre
- **Fuente:** `biblioteca/escenarios/shadow-slave/campamento-hoguera.md §9 «Fondo limpio · tras la masacre»`
- **Estado:** **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-49-campamento-hoguera-tras-masacre-v6.png`.
- **La usan:** `BF-P10`, `BR-P1`, `BR-P8` (3 planos)

```
the empty mountain camp at night after an attack, the great bonfire still burning, trampled snow kept clean and white with no stains and no red anywhere on the ground or the benches, a dozen long low dark mounds the size of a lying person half buried in the snow, scattered across the whole platform and clustered at the edges of the firelight, each one a clear dark silhouette against the lit snow, shapeless with nothing showing, the high end of the clearing empty where a cart stood, no tents, deep shadows, no people
```

#### REF-50 · Cueva sin fuego · sin visión (negro de Héroe)
- **Fuente:** `biblioteca/escenarios/shadow-slave/cueva-sin-fuego.md §9 «Fondo limpio · sin visión»`
- **Estado:** **aprobada** → `biblioteca/escenarios/shadow-slave/referencias/ref-50-cueva-sin-fuego-negro-v1.png`.
- **La usan:** `BI-P3`, `BI-P8`, `BI-P10` (3 planos)

```
a completely dark small rock cave, only a narrow vertical crack of faint dark blue night visible, no people
```

#### REF-51 · Templo · detalle del altar
- **Fuente:** `biblioteca/escenarios/shadow-slave/templo-cima.md §9 «Detalle · altar»`
- **Estado:** **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-51-templo-cima-altar-v1.png`.
- **La usan:** `BK-P5`, `BK-P6`, `BK-P9`, `BK-P10` (4 planos)

```
a single block of polished black marble as wide as a bed, dry and spotless, worn reliefs on its sides, snow all around it but none on it, a circle of moonlight at its edge
```

#### REF-52 · Ladera del derrumbe · vista desde arriba (cap. 11)
- **Fuente:** `biblioteca/escenarios/shadow-slave/ladera-derrumbe.md §9 «Fondo limpio · vista desde arriba (cap. 11)»`
- **Estado:** **aprobada** → `biblioteca/escenarios/shadow-slave/referencias/ref-52-ladera-derrumbe-desde-arriba-v1.png`.
- **La usan:** `BG-P15` (1 planos)

```
looking down from a narrow carved path at a steep rockslide slope below, a large black boulder at the bottom with dark stains on the nearby rocks and no one there, grey afternoon light
```

#### REF-53 · Objeto · llave de los grilletes
- **Fuente:** `biblioteca/objetos/shadow-slave/llave-grilletes.md §8`
- **Estado:** **aprobada** con nota → `biblioteca/objetos/shadow-slave/referencias/ref-53-llave-grilletes-v1.png`.
- **La usan:** `BC-P7`, `BC-P8`, `BC-P9`, `BE-P3` (4 planos)

```
prop design sheet, a simple old iron key: a short thin round iron rod with a right-angle bent tip and a small ring at the other end, worn shiny tip, front view and side view, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```

#### REF-54 · Objeto · espada corta de Héroe
- **Fuente:** `biblioteca/objetos/shadow-slave/espada-corta-heroe.md §8`
- **Estado:** **aprobada** con nota → `biblioteca/objetos/shadow-slave/referencias/ref-54-espada-corta-heroe-v3.png`.
- **La usan:** `BC-P4`, `BC-P5`, `BC-P6`, `BD-P5`, `BD-P6`, `BR-P8`, `BH-P2`, `BH-P3`, `BH-P4`, `BI-P2`, `BI-P8`, `BJ-P2`, `BJ-P14` (13 planos)

```
prop design sheet, a well-kept imperial short sword: a straight double-edged leaf-shaped blade about half a meter long, with a well-kept, polished edge, a short straight clean bronze crossguard, a new cord-wrapped wooden grip and a round bronze pommel, a plain leather scabbard, front view, side view, sheathed and unsheathed, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```

#### REF-55 · Objeto · espada corta imperial (la de Sunny, caps. 8–9)
- **Fuente:** `biblioteca/objetos/shadow-slave/espada-corta-imperial.md §8`
- **Estado:** **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-55-espada-corta-imperial-v1.png`.
- **La usan:** `BR-P9`, `BR-P10` (2 planos)

```
prop design sheet, a plain imperial short sword: a straight double-edged leaf-shaped blade about half a meter long with small nicks, a short straight bronze crossguard, a cord-wrapped wooden grip and a round bronze pommel, a plain leather scabbard, front view, side view, sheathed and unsheathed, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```

#### REF-56 · Objeto · espada rota del veterano
- **Fuente:** `biblioteca/objetos/shadow-slave/espada-rota.md §8`
- **Estado:** **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-56-espada-rota-v5.png`.
- **La usan:** `BR-P1`, `BR-P2`, `BR-P3` (3 planos)

```
prop design sheet, the same plain imperial short sword as the approved reference, a short straight bronze crossguard, a cord-wrapped wooden grip and a round bronze pommel, snapped a hand's length above the crossguard, jagged bright break edge, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```

#### REF-57 · Objeto · lanza imperial
- **Fuente:** `biblioteca/objetos/shadow-slave/lanza-imperial.md §8`
- **Estado:** **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-57-lanza-imperial-v1.png`.
- **La usan:** `BL-P3`, `BD-P1`, `BD-P3` (3 planos)

```
prop design sheet, a plain military spear: a two-meter ash wood shaft, an iron leaf-shaped spearhead with a socket, an iron butt cap, a strip of dark olive green cloth tied below the head, full length view and head detail, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```

#### REF-58 · Objeto · látigo del veterano
- **Fuente:** `biblioteca/objetos/shadow-slave/latigo-veterano.md §8`
- **Estado:** **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-58-latigo-veterano-v3.png`.
- **La usan:** `BL-P3`, `BL-P5` (2 planos)

```
prop design sheet, a long braided dark leather whip with a leather-wrapped wooden handle and a frayed tip, coiled and uncoiled views, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```

#### REF-59 · Objeto · cantimploras
- **Fuente:** `biblioteca/objetos/shadow-slave/cantimploras.md §8`
- **Estado:** **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-59-cantimploras-v1.png`.
- **La usan:** `BL-P6`, `BR-P7`, `BI-P6`, `BI-P7` (4 planos)

```
prop design sheet, a flattened pear-shaped hardened leather water flask with visible stitching, a wooden stopper on a cord and a leather strap, four identical flasks side by side, one with an extra knot tied in its strap, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```

#### REF-60 · Objeto · las bayas rojas (veneno)
- **Fuente:** `biblioteca/objetos/shadow-slave/bloodbane.md §8`
- **Estado:** **aprobada** con nota → `biblioteca/objetos/shadow-slave/referencias/ref-60-bloodbane-v1.png`.
- **La usan:** `BI-P6` (1 planos)

```
prop design sheet, a low bush of black twisted almost leafless branches growing straight out of the snow, clusters of glossy pea-sized crimson berries with frost on them, close-up of a crushed berry with dark red juice, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```

#### REF-61 · Objeto · anillos de los muertos
- **Fuente:** `biblioteca/objetos/shadow-slave/anillos-muertos.md §8`
- **Estado:** **aprobada** con nota → `biblioteca/objetos/shadow-slave/referencias/ref-61-anillos-muertos-v1.png`.
- **La usan:** `BR-P8`, `BG-P9` (2 planos)

```
prop design sheet, a dozen mismatched dirty rings: bronze signet rings, plain silver bands and one gold ring with a dark stone, most strung on a rough cord necklace, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```

#### REF-62 · Objeto · cuchillo y piedra de afilar de Héroe
- **Fuente:** `biblioteca/objetos/shadow-slave/cuchillo-heroe.md §8`
- **Estado:** **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-62-cuchillo-heroe-v1.png`.
- **La usan:** `BR-P8` (1 planos)

**Prompt original · Rechazado por Higgsfield (2026-11-29).**
```
prop design sheet, a straight single-edged knife with a razor-sharp bright blade, an antler handle with two bronze rivets and a horizontal leather sheath, next to a worn dark grey rectangular whetstone, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```

**Variante vigente para generar**

```
prop design sheet, a small camp utility knife in a leather sheath with an antler handle and two bronze rivets, lying closed in its sheath beside a worn dark grey rectangular whetstone on a folded wool cloth, simple camp tools of a soldier, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```

#### REF-63 · Erudito (Scholar) · hoja de expresiones
- **Fuente:** `biblioteca/personajes/shadow-slave/erudito.md §17 «Hoja de expresiones»`
- **Estado:** **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-63-erudito-expresiones-v1.png`.
- **La usan:** `BH-P1` (1 planos)

```
character expression sheet, single character only, head and shoulders, Scholar: tall, thin, elegant man, the tallest of the group, long neck and long refined hands, unsettlingly handsome long face with high cheekbones and a thin long nose, fine lines around pale grey eyes, a courteous thin half smile, dark brown hair with grey at the temples swept back to the nape, short neatly kept stubble, upright dignified posture, fully clothed in a slate blue-grey tunic, four expressions in a grid: courteous half smile, calculating narrowed eyes, frozen smile with controlled fear, smile wiped away in cold shock, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```

#### REF-64 · Shifty · hoja de expresiones
- **Fuente:** `biblioteca/personajes/shadow-slave/shifty.md §17 «Hoja de expresiones»`
- **Estado:** **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-64-shifty-expresiones-v1.png`.
- **La usan:** ningún plano de esta pelea (se genera para que la ficha quede completa; prioridad mínima).

```
character expression sheet, single character only, head and shoulders, Shifty: wiry, scrawny man of medium height, hunched forward with raised shoulders, long thin arms, narrow bony face with hollow cheeks, a crooked once-broken nose, small quick darting light-brown eyes, crooked teeth, unevenly shaved mousy-brown hair, patchy uneven stubble, a thin scar through his left eyebrow, fully clothed in a sleeveless mud-brown tunic, six expressions in a grid: hostile snarl cursing, wide-eyed panic praying, gleeful open-mouthed joy, disgust and terror covering his mouth, greedy crooked grin, weak shivering with sunken eyes, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```

---

## Parte 2 · Planos, en orden de montaje

Cada plano: etiqueta, hojas que adjuntar, bloques copiados, nota 9:16 si va en vertical, duración, prompt de imagen y, según la etiqueta, prompt de imagen a video o nota de movimiento para el editor.

### Gancho · La comisaría (cap. 1) · 5 planos · 0 [VIDEO] · 5 [IMAGEN FIJA]

### N.º 1 · `sunny-rey-B0-P1` · 3 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-B0-P1-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-42 (Sunny · hoja de vistas, fase 0 mundo real (SUNNY-F0)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-42-sunny-f0-v3.png`.
  - REF-43 (Mundo real · A, parque): **aprobada** → `biblioteca/escenarios/shadow-slave/referencias/ref-43-mundo-real-sunny-parque-v1.png`.
  - REF-20 (Sunny · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-20-sunny-expresiones-v1.png`.
- **Bloques copiados:** fases `SUNNY-F0`; escenario `biblioteca/escenarios/shadow-slave/mundo-real-sunny.md` «Establishing · A · parque».
- **Narración / diálogo (storyboard):** N1.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 3 s.

**Imagen**
```
Medium shot, eye level, static: Sunny sitting hunched on a rusty peeling bench facing an armored police station, holding a real paper cup of expensive coffee in both hands, well-dressed commuters walking past and towering over him. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a faded cheap grey-brown hoodie with the hood down, light grey drawstrings and loose ribbed cuffs gathered at the wrists, loose worn black cloth trousers faded at the knees, low-top grey canvas sneakers with dirty white rubber toe caps and a sole coming loose. Set: a small concrete park in a rich futuristic city in the morning, a rusty peeling green metal bench facing an armored police station across the street, glass towers behind, cold low sunlight and long shadows, well-dressed commuters walking past. Light and color: cold low sunlight between glass towers, long shadows. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Deriva lateral muy lenta (2–3 % en 3 s) para que respire.

### N.º 2 · `sunny-rey-B0-P2` · 4 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-B0-P2-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (4 de 4 aprobadas; máximo 4 imágenes por toma):
  - REF-42 (Sunny · hoja de vistas, fase 0 mundo real (SUNNY-F0)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-42-sunny-f0-v3.png`.
  - REF-44 (Mundo real · C, sala blindada): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-44-mundo-real-sunny-sala-blindada-v1.png`.
  - REF-39 (Policía viejo · hoja de vistas): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-39-policia-viejo-v1.png`.
  - REF-20 (Sunny · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-20-sunny-expresiones-v1.png`.
- **Bloques copiados:** fases `SUNNY-F0`, `POLICIA-F1`; escenario `biblioteca/escenarios/shadow-slave/mundo-real-sunny.md` «Establishing · C · sala blindada».
- **Narración / diálogo (storyboard):** N1 (final).
- **Duración:** 4 s.

**Imagen**
```
Wide high-angle shot from above: Sunny strapped by padded straps on his wrists and chest into the reclined restraint chair in the middle of the room, the round vault door closing, armed police officers with rifles along the walls in shadow. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a faded cheap grey-brown hoodie with the hood down, light grey drawstrings and loose ribbed cuffs gathered at the wrists, loose worn black cloth trousers faded at the knees, low-top grey canvas sneakers with dirty white rubber toe caps and a sole coming loose; a grey-haired police officer: weathered lined face, stern steel-grey eyes, short grey hair, fully clothed in a dark navy futuristic tactical police jacket with thin armor plates and no readable insignia, black trousers and boots, glancing at a steel wristwatch on his left wrist. Set: an underground armored room with steel-plated walls and an armored ceiling with beams, a round steel vault door with a central wheel and radial bolts on the back wall, a bulky reclined chair in the center that looks like a mix of a hospital bed and a restraint device, black cracked vinyl padding, black padded straps with metal buckles and thick cables coming out of the base, a cheap white plastic chair beside it, one harsh overhead light on the chair, armed police officers with rifles held low standing along the walls in shadow, cold steel-blue tones, no red light. Light and color: one harsh overhead light, a red alarm light sweeping the room. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Grúa simulada: escala de 112 % a 100 % con inclinación hacia abajo en 4 s. Destello rojo de la alarma en capa aparte.

### N.º 3 · `sunny-rey-B0-P3` · 8 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-B0-P3-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-39 (Policía viejo · hoja de vistas): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-39-policia-viejo-v1.png`.
  - REF-44 (Mundo real · C, sala blindada): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-44-mundo-real-sunny-sala-blindada-v1.png`.
- **Bloques copiados:** fases `POLICIA-F1`; escenario `biblioteca/escenarios/shadow-slave/mundo-real-sunny.md` «Fondo limpio · C · sala blindada».
- **Narración / diálogo (storyboard):** D1.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 8 s.

**Imagen**
```
Close-up, eye level: the old police officer glancing at the steel wristwatch on his left wrist and leaning toward the restrained figure just out of frame. Characters: a grey-haired police officer: weathered lined face, stern steel-grey eyes, short grey hair, fully clothed in a dark navy futuristic tactical police jacket with thin armor plates and no readable insignia, black trousers and boots, glancing at a steel wristwatch on his left wrist. Set: an empty underground armored room with steel-plated walls and an armored ceiling with beams, a round steel vault door with a central wheel and radial bolts, a bulky reclined restraint chair like a hospital bed with black cracked vinyl padding, black straps with metal buckles and thick cables, a cheap white plastic chair beside it, under one harsh overhead light, the walls in dim shadow, cold steel-blue tones, no red light. Light and color: harsh overhead light, red alarm glow at the edge of the frame. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Empuje lento de 100 % a 110 % en 8 s.

### N.º 4 · `sunny-rey-B0-P4` · 3 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-B0-P4-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-42 (Sunny · hoja de vistas, fase 0 mundo real (SUNNY-F0)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-42-sunny-f0-v3.png`.
  - REF-20 (Sunny · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-20-sunny-expresiones-v1.png`.
  - REF-44 (Mundo real · C, sala blindada): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-44-mundo-real-sunny-sala-blindada-v1.png`.
- **Bloques copiados:** fases `SUNNY-F0`; efectos `FX-09` (Ojos antes del poder); escenario `biblioteca/escenarios/shadow-slave/mundo-real-sunny.md` «Fondo limpio · C · sala blindada».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 3 s.

**Imagen**
```
Close-up, eye level: Sunny strapped into the chair, eyes closed, falling asleep, face slack. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a faded cheap grey-brown hoodie with the hood down, light grey drawstrings and loose ribbed cuffs gathered at the wrists, loose worn black cloth trousers faded at the knees, low-top grey canvas sneakers with dirty white rubber toe caps and a sole coming loose. Set: an empty underground armored room with steel-plated walls and an armored ceiling with beams, a round steel vault door with a central wheel and radial bolts, a bulky reclined restraint chair like a hospital bed with black cracked vinyl padding, black straps with metal buckles and thick cables, a cheap white plastic chair beside it, under one harsh overhead light, the walls in dim shadow, cold steel-blue tones, no red light. Effects: extreme close-up of the eyes, fast push-in. Light and color: the light dimming from the edges of the frame toward black. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Viñeta que se cierra hacia negro desde los bordes en 3 s (FX-09 a la inversa). Corte a negro. Si quieres el parpadeo, genera también una imagen con los ojos abiertos y funde una en otra.

### N.º 5 · `sunny-rey-B0-P5` · 3 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-B0-P5-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar:** ninguna.
- **Bloques copiados:** efectos `SS-FX-03` (Mensaje del Hechizo).
- **Narración / diálogo (storyboard):** H0.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 3 s.

**Imagen**
```
Pure black frame, faint ancient runes barely visible in the center of the darkness. Effects: glowing ancient runes hanging in the air, faint silver light, an unknown alphabet. Light and color: black, the runes at very low brightness. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Negro. Opcional: las runas entran con fundido hasta un 20 % de opacidad mientras habla el Hechizo (H0). Fundido a la pesadilla.


### Llegada · La caravana (caps. 2–3) · 9 planos · 1 [VIDEO] · 8 [IMAGEN FIJA]

### N.º 6 · `sunny-rey-BL-P1` · 4 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BL-P1-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-17 (Objeto · grilletes y cadena): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-17-grilletes-cadena-v1.png`.
  - REF-45 (Camino empedrado): **aprobada** → `biblioteca/escenarios/shadow-slave/referencias/ref-45-camino-empedrado-v5.png`.
- **Bloques copiados:** escenario `biblioteca/escenarios/shadow-slave/camino-empedrado.md` «Fondo limpio · B · marcha (tarde encapotada)»; objetos `biblioteca/objetos/shadow-slave/grilletes-cadena.md` «Fragmento para planos».
- **Narración / diálogo (storyboard):** N2.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 4 s.

**Imagen**
```
Detail shot, high angle, static: dark ink-like droplets falling onto the snow of an ancient cobblestone road, a long iron chain dragging across them, no feet or legs in frame. Set: an empty ancient road paved with large irregular worn grey flagstones half covered in snow, climbing a black mountainside in the late afternoon, seen looking uphill: a sheer black rock wall on the right and a bottomless black abyss on the left, the abyss edge completely open with no railing, no parapet and no low wall, a few plain weathered half-fallen stone markers without carvings at the edge, a trampled grey strip of snow down the middle, wind-blown snow, overcast steel-grey sky, the low sun hidden behind the ridge, cold diffuse light with no hard shadows coming from the abyss side, the rock wall darker, no moon, no stars. Objects: heavy iron shackles on both wrists joined by a short thin iron chain, fixed to a long thick iron chain linking the line. Light and color: cold moonlight from the abyss side, muted grey. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Empuje muy leve (100 % a 104 %). Nieve y gotas en capa de partículas.

### N.º 7 · `sunny-rey-BL-P2` · 7 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BL-P2-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (4 de 4 aprobadas; máximo 4 imágenes por toma):
  - REF-45 (Camino empedrado): **aprobada** → `biblioteca/escenarios/shadow-slave/referencias/ref-45-camino-empedrado-v5.png`.
  - REF-03 (Sunny · hoja de vistas, fase 1 encadenado (SUNNY-F1)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-03-sunny-f1-v1.png`.
  - REF-36 (Prisionero corpulento · hoja de vistas): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-36-esclavo-corpulento-v5.png`.
  - REF-25 (Shifty · hoja de vistas, fase 1 (sirve para F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-25-shifty-f1-v1.png`.
- **No se adjuntan** (máximo 4; van descritas en el texto del prompt): REF-17 (Objeto · grilletes y cadena).
- **Bloques copiados:** fases `SUNNY-F1`, `CORPULENTO-F1`, `SHIFTY-F1`; escenario `biblioteca/escenarios/shadow-slave/camino-empedrado.md` «Fondo limpio · B · marcha (tarde encapotada)»; objetos `biblioteca/objetos/shadow-slave/grilletes-cadena.md` «Fragmento para planos».
- **Narración / diálogo (storyboard):** N3.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 7 s.

**Imagen**
```
Medium shot framed from the knees up, side view: Sunny walking in a chained line between the burly man in front of him and Shifty behind him, the diagonal tear across the back of his tunic visible, breath steaming in the cold. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; the burly man: huge broad muscular bald man, bull neck, heavy brows, deep frown, scars on his arms and forehead, fully clothed in a sleeveless dark grey tunic stretched tight across the shoulders, the back of the tunic torn open diagonally with dark stains along the tear, ragged dark grey trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain, a long iron chain running from the shackles; Shifty: wiry scrawny man, hunched, narrow bony face, crooked nose, small darting light-brown eyes, unevenly shaved mousy-brown hair, patchy stubble, scar through the left eyebrow, fully clothed in a sleeveless mud-brown tunic and ragged dark brown trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain. Set: an empty ancient road paved with large irregular worn grey flagstones half covered in snow, climbing a black mountainside in the late afternoon, seen looking uphill: a sheer black rock wall on the right and a bottomless black abyss on the left, the abyss edge completely open with no railing, no parapet and no low wall, a few plain weathered half-fallen stone markers without carvings at the edge, a trampled grey strip of snow down the middle, wind-blown snow, overcast steel-grey sky, the low sun hidden behind the ridge, cold diffuse light with no hard shadows coming from the abyss side, the rock wall darker, no moon, no stars. Objects: heavy iron shackles on both wrists joined by a short thin iron chain, fixed to a long thick iron chain linking the line. Light and color: moonlight from the abyss side, the rock wall in half shadow. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Travelling lateral simulado: paneo lento de izquierda a derecha sobre una imagen ancha en 7 s. Vaho y nieve en partículas.

### N.º 8 · `sunny-rey-BL-P3` · 6 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BL-P3-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (4 de 4 aprobadas; máximo 4 imágenes por toma):
  - REF-46 (Montaña negra): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-46-montana-negra-v1.png`.
  - REF-07 (Héroe · hoja de vistas, fase 1 (HEROE-F1)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-07-heroe-f1-v1.png`.
  - REF-35 (Veterano del látigo · hoja de vistas): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-35-veterano-latigo-v1.png`.
  - REF-22 (Erudito (Scholar) · hoja de vistas, fase 1 (sirve para F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-22-erudito-f1-v1.png`.
- **No se adjuntan** (máximo 4; van descritas en el texto del prompt): REF-38 (Prisioneros de la caravana · hoja de grupo), REF-37 (Soldados imperiales · hoja de grupo), REF-40 (Caballo blanco de Héroe · hoja de vistas), REF-45 (Camino empedrado), REF-57 (Objeto · lanza imperial), REF-58 (Objeto · látigo del veterano).
- **Bloques copiados:** fases `PRISIONEROS-F1`, `SOLDADOS-F1 · a caballo`, `HEROE-F1`, `CABALLO-F1`, `VETERANO-F1 · a caballo`, `ERUDITO-F1`; escenario `biblioteca/escenarios/shadow-slave/camino-empedrado.md` «Establishing · B · marcha (tarde encapotada)» + `biblioteca/escenarios/shadow-slave/montana-negra.md` «Establishing»; objetos `biblioteca/objetos/shadow-slave/lanza-imperial.md` «Fragmento para planos», `biblioteca/objetos/shadow-slave/latigo-veterano.md` «Fragmento para planos».
- **Narración / diálogo (storyboard):** N4.
- **Duración:** 6 s.

**Imagen**
```
Wide high-angle shot: the caravan climbing the black mountain at night, dozens of prisoners on one long chain, riders in ancient-style armor, Hero on his white horse holding a spear, the veteran officer on horseback, Scholar among the chained. Characters: a long line of gaunt, weary men and women, fully clothed in ragged faded grey and brown tunics and trousers, some with tattered blankets over their shoulders, feet wrapped in dirty cloth rags, iron shackles on their wrists, each pair of shackles fixed to a long iron chain linking the whole line, heads bowed against the wind, frost in their hair; imperial soldiers: weathered grown men with short hair and short beards, some with brown wool hoods, fully clothed in ancient-style hardened brown leather cuirasses with skirts of leather strips over faded dark olive green wool tunics, plain brown leather boots, a small bronze badge on the belt, carrying wooden spears with iron leaf-shaped heads and short swords at the hip, riding dark bay horses with dark olive green saddle blankets; Hero: strikingly handsome young soldier, athletic lean build, perfect symmetrical features, calm amber-brown eyes, short clean light-brown hair swept to one side, fully clothed in a plain hardened brown leather cuirass with no metal plates over a dark olive green wool tunic, dark brown trousers and leather boots, a short sword on the left hip, a water flask on the belt, no cape, spotless; a clean white warhorse with a long white mane, plain brown leather saddle and bridle with a small bronze badge, a dark olive green saddle blanket, breath steaming from its nostrils; the veteran officer: burly weathered soldier, broad square-jawed face with an old scar across the upper lip, small grey eyes, short grey hair and beard, fully clothed in a heavy grey-brown fur cloak, a worn brown leather cuirass with a small verdigris bronze plate on the chest, a faded dark olive green tunic, dark leather officer's boots, a coiled leather whip on his hip, riding a dark bay horse with a dark olive green saddle blanket; Scholar: tall, thin, elegant man, unsettlingly handsome long face, pale grey eyes, courteous half smile, dark brown hair with grey temples swept back, short neat stubble, fully clothed in a knee-length slate blue-grey tunic cinched with a cord, ragged dark grey trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain. Set: an ancient snow-covered road paved with large irregular worn grey flagstones climbing a black mountain in the late afternoon, a sheer black rock wall on one side and a bottomless black abyss on the other with no railing and no parapet, plain weathered half-fallen stone markers without carvings at the edge, a trampled grey strip of snow down the middle, a long column of shackled figures in ragged clothes linked by an iron chain climbing it beside soldiers on horseback with spears and a rider on a white horse, a heavy covered cart pulled by oxen at the head of the column, fierce wind blowing snow sideways, visible breath, overcast steel-grey sky, the low sun hidden behind the ridge, cold diffuse light with no hard shadows coming from the abyss side, the rock wall darker, no moon, no stars; a lone jagged black mountain towering far above a snowy mountain range at night, a sharp crooked main peak with three smaller teeth along the right ridge, black basalt streaked with ice and snow, bright moonlight outlining the ridge, snow blowing from the crests in a fierce wind. Objects: a plain military spear with an ash wood shaft, an iron leaf-shaped head and a strip of dark olive green cloth tied below the head; a long braided dark leather whip with a leather-wrapped wooden handle, coiled on his right hip. Light and color: bright high moon, cold silver, snow flying from the crests. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Grúa simulada: escala de 106 % a 100 % con inclinación hacia arriba en 6 s. Nieve de las crestas en partículas.

### N.º 9 · `sunny-rey-BL-P4` · 4 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BL-P4-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-03 (Sunny · hoja de vistas, fase 1 encadenado (SUNNY-F1)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-03-sunny-f1-v1.png`.
  - REF-20 (Sunny · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-20-sunny-expresiones-v1.png`.
- **Bloques copiados:** fases `SUNNY-F1`; efectos `SS-FX-03` (Mensaje del Hechizo); escenario `biblioteca/escenarios/shadow-slave/camino-empedrado.md` «Fondo limpio · B · marcha (tarde encapotada)».
- **Narración / diálogo (storyboard):** N4 (final).
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 4 s.

**Imagen**
```
Close-up, eye level: Sunny staring at glowing runes hanging in the air in front of his face that only he can see. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles. Set: an empty ancient road paved with large irregular worn grey flagstones half covered in snow, climbing a black mountainside in the late afternoon, seen looking uphill: a sheer black rock wall on the right and a bottomless black abyss on the left, the abyss edge completely open with no railing, no parapet and no low wall, a few plain weathered half-fallen stone markers without carvings at the edge, a trampled grey strip of snow down the middle, wind-blown snow, overcast steel-grey sky, the low sun hidden behind the ridge, cold diffuse light with no hard shadows coming from the abyss side, the rock wall darker, no moon, no stars. Effects: glowing ancient runes hanging in the air, faint silver light, an unknown alphabet. Light and color: faint silver light of the runes on his face, night. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Empuje lento de 100 % a 110 % en 4 s. Brillo de las runas pulsando suave en edición.

### N.º 10 · `sunny-rey-BL-P5` · 3 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BL-P5-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-35 (Veterano del látigo · hoja de vistas): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-35-veterano-latigo-v1.png`.
  - REF-58 (Objeto · látigo del veterano): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-58-latigo-veterano-v3.png`.
  - REF-45 (Camino empedrado): **aprobada** → `biblioteca/escenarios/shadow-slave/referencias/ref-45-camino-empedrado-v5.png`.
- **Bloques copiados:** fases `VETERANO-F1 · a caballo`; efectos `FX-02` (Smear); escenario `biblioteca/escenarios/shadow-slave/camino-empedrado.md` «Fondo limpio · B · marcha (tarde encapotada)»; objetos `biblioteca/objetos/shadow-slave/latigo-veterano.md` «Fragmento para planos».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 3 s en montaje. Genera el clip más corto que dé el modelo y recorta a 3 s.

**Imagen**
```
Medium shot, low angle: the veteran officer on horseback raising his braided leather whip toward the caravan, the lash itself out of frame. Characters: the veteran officer: burly weathered soldier, broad square-jawed face with an old scar across the upper lip, small grey eyes, short grey hair and beard, fully clothed in a heavy grey-brown fur cloak, a worn brown leather cuirass with a small verdigris bronze plate on the chest, a faded dark olive green tunic, dark leather officer's boots, a coiled leather whip on his hip, riding a dark bay horse with a dark olive green saddle blanket. Set: an empty ancient road paved with large irregular worn grey flagstones half covered in snow, climbing a black mountainside in the late afternoon, seen looking uphill: a sheer black rock wall on the right and a bottomless black abyss on the left, the abyss edge completely open with no railing, no parapet and no low wall, a few plain weathered half-fallen stone markers without carvings at the edge, a trampled grey strip of snow down the middle, wind-blown snow, overcast steel-grey sky, the low sun hidden behind the ridge, cold diffuse light with no hard shadows coming from the abyss side, the rock wall darker, no moon, no stars. Objects: a long braided dark leather whip with a leather-wrapped wooden handle, coiled on his right hip. Effects: smear frames, stretched motion blur shapes along the swing. Light and color: moon behind the rider, cold grey. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
The veteran raises the whip high and snaps it down out of frame in one fast motion, a smear along the whip, the horse shifts its weight, snow blowing sideways; static low-angle camera. Keep character designs identical to the reference image.
```

### N.º 11 · `sunny-rey-BL-P6` · 3 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BL-P6-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (4 de 4 aprobadas; máximo 4 imágenes por toma):
  - REF-07 (Héroe · hoja de vistas, fase 1 (HEROE-F1)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-07-heroe-f1-v1.png`.
  - REF-35 (Veterano del látigo · hoja de vistas): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-35-veterano-latigo-v1.png`.
  - REF-40 (Caballo blanco de Héroe · hoja de vistas): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-40-caballo-blanco-heroe-v1.png`.
  - REF-59 (Objeto · cantimploras): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-59-cantimploras-v1.png`.
- **No se adjuntan** (máximo 4; van descritas en el texto del prompt): REF-38 (Prisioneros de la caravana · hoja de grupo).
- **Bloques copiados:** fases `HEROE-F1`, `CABALLO-F1`, `PRISIONEROS-F1`, `VETERANO-F1 · a caballo`; escenario `biblioteca/escenarios/shadow-slave/camino-empedrado.md` «Fondo limpio · B · marcha (tarde encapotada)»; objetos `biblioteca/objetos/shadow-slave/cantimploras.md` «Fragmento para planos».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 3 s.

**Imagen**
```
Medium shot, eye level: Hero on his white horse leaning down to offer his leather water flask to a chained prisoner, the veteran officer scolding him from a distance in the background. Characters: Hero: strikingly handsome young soldier, athletic lean build, perfect symmetrical features, calm amber-brown eyes, short clean light-brown hair swept to one side, fully clothed in a plain hardened brown leather cuirass with no metal plates over a dark olive green wool tunic, dark brown trousers and leather boots, a short sword on the left hip, a water flask on the belt, no cape, spotless; a clean white warhorse with a long white mane, plain brown leather saddle and bridle with a small bronze badge, a dark olive green saddle blanket, breath steaming from its nostrils; a long line of gaunt, weary men and women, fully clothed in ragged faded grey and brown tunics and trousers, some with tattered blankets over their shoulders, feet wrapped in dirty cloth rags, iron shackles on their wrists, each pair of shackles fixed to a long iron chain linking the whole line, heads bowed against the wind, frost in their hair; the veteran officer: burly weathered soldier, broad square-jawed face with an old scar across the upper lip, small grey eyes, short grey hair and beard, fully clothed in a heavy grey-brown fur cloak, a worn brown leather cuirass with a small verdigris bronze plate on the chest, a faded dark olive green tunic, dark leather officer's boots, a coiled leather whip on his hip, riding a dark bay horse with a dark olive green saddle blanket. Set: an empty ancient road paved with large irregular worn grey flagstones half covered in snow, climbing a black mountainside in the late afternoon, seen looking uphill: a sheer black rock wall on the right and a bottomless black abyss on the left, the abyss edge completely open with no railing, no parapet and no low wall, a few plain weathered half-fallen stone markers without carvings at the edge, a trampled grey strip of snow down the middle, wind-blown snow, overcast steel-grey sky, the low sun hidden behind the ridge, cold diffuse light with no hard shadows coming from the abyss side, the rock wall darker, no moon, no stars. Objects: flattened pear-shaped hardened brown leather water flasks with visible stitching and wooden stoppers on cords. Light and color: moonlight, the dark olive green of the Empire. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Empuje muy leve (100 % a 104 % en 3 s).

### N.º 12 · `sunny-rey-BL-P7` · 5 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BL-P7-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 4 aprobadas; máximo 4 imágenes por toma):
  - REF-12 (Campamento de la hoguera): **por regenerar** (prompt nuevo en «Estado de las hojas»; adjuntar ref-12-campamento-hoguera-v2.png solo como planta (no como luz); ver la ficha).
  - REF-03 (Sunny · hoja de vistas, fase 1 encadenado (SUNNY-F1)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-03-sunny-f1-v1.png`.
  - REF-13 (Objeto · el carro y sus cuñas): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-13-carro-cunas-v1.png`.
  - REF-17 (Objeto · grilletes y cadena): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-17-grilletes-cadena-v1.png`.
- **No se adjuntan** (máximo 4; van descritas en el texto del prompt): REF-38 (Prisioneros de la caravana · hoja de grupo), REF-37 (Soldados imperiales · hoja de grupo).
- **Bloques copiados:** fases `SUNNY-F1`, `PRISIONEROS-F1`, `SOLDADOS-F1 · a pie, en el campamento`; escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Establishing»; objetos `biblioteca/objetos/shadow-slave/grilletes-cadena.md` «Fragmento para planos».
- **Narración / diálogo (storyboard):** N5 (inicio).
- **Duración:** 5 s.

**Imagen**
```
Wide shot, eye level: the camp at night under the overhanging rock, a great bonfire, prisoners huddled in a circle around it, Sunny among the weakest at the cold outer edge of the circle on the side facing the rock wall, the heavy cart in the background. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; a long line of gaunt, weary men and women, fully clothed in ragged faded grey and brown tunics and trousers, some with tattered blankets over their shoulders, feet wrapped in dirty cloth rags, iron shackles on their wrists, each pair of shackles fixed to a long iron chain linking the whole line, heads bowed against the wind, frost in their hair; imperial soldiers: weathered grown men with short hair and short beards, some with brown wool hoods, fully clothed in ancient-style hardened brown leather cuirasses with skirts of leather strips over faded dark olive green wool tunics, plain brown leather boots, a small bronze badge on the belt, short swords at the hip, standing on foot and holding wooden spears with iron leaf-shaped heads, dismounted. Set: a night camp on a black mountainside where an ancient snowy road widens into a clearing, sheltered under an overhanging black rock ledge with icicles, a great bonfire in the center, ragged figures huddled in a circle around the fire, a wide strip of open trampled snow between the circle and the rock wall, a heavy wooden cart parked sideways at the high end of the clearing with its back toward a bottomless black abyss, small low bushes with red berries scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, the bonfire the only light, warm orange firelight from below, a faint cold blue-grey glow reflected off the snow at the edges, everything beyond the firelight sinking into black, no moon, no moonlight. Objects: heavy iron shackles on both wrists joined by a short thin iron chain, fixed to a long thick iron chain linking the line. Light and color: the bonfire is the only warm light, faces orange and backs blue, cold moonlight from the abyss side. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Deriva muy lenta hacia la hoguera (100 % a 103 %). Chispas de la hoguera en partículas.

### N.º 13 · `sunny-rey-BL-P8` · 2 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BL-P8-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-03 (Sunny · hoja de vistas, fase 1 encadenado (SUNNY-F1)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-03-sunny-f1-v1.png`.
  - REF-20 (Sunny · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-20-sunny-expresiones-v1.png`.
- **Bloques copiados:** fases `SUNNY-F1`; efectos `FX-09` (Ojos antes del poder); escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente».
- **Narración / diálogo (storyboard):** N5.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 2 s.

**Imagen**
```
Extreme close-up of Sunny's eyes, eye level: a wary, calculating stare, something is about to happen. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Effects: extreme close-up of the eyes, fast push-in. Light and color: orange bonfire light reflected in his eyes. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Empuje rápido de 100 % a 120 % en 2 s (FX-09 hecho en edición).

### N.º 14 · `sunny-rey-BL-P9` · 4 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BL-P9-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (0 de 1 aprobadas; máximo 4 imágenes por toma):
  - REF-12 (Campamento de la hoguera): **por regenerar** (prompt nuevo en «Estado de las hojas»; adjuntar ref-12-campamento-hoguera-v2.png solo como planta (no como luz); ver la ficha).
- **Bloques copiados:** escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Visión de huesos».
- **Narración / diálogo (storyboard):** N5 (final).
- **Duración:** 4 s.

**Imagen**
```
Wide high-angle shot, static: the vision, the same camp clearing seen empty. Set: the same snowy clearing seen cold and desaturated, scattered pale bones half buried in snow, no tents, no fire light, still air. Light and color: cold and desaturated, no fire light, still air. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Fundido cruzado desde BL-P8 con desaturación de 1 s. Sin movimiento.


### Bloque A · El Rey cae (cap. 4) · 10 planos · 6 [VIDEO] · 4 [IMAGEN FIJA]

### N.º 15 · `sunny-rey-BA-P1` · 5 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v17 (artista-prompts) · imagen **v4**, en composición (ficha + pose + fondo, método de Luis) · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BA-P1-v4.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Imágenes que adjuntar, en este orden** (2 de 4 como máximo; 0 aprobadas; las poses y los fondos se generan antes, ver «Orden de generación»):
  - **image 1** · pose recortada **REF-69 · L2-1**: REF-69 (Sunny · hoja de poses L2, encadenado al corpulento (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-03, REF-36 y REF-17 como referencia de imagen).
  - **image 2** · fondo: REF-65 (Campamento de la hoguera · fondo C1, desde la hoguera hacia la pared (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-12 v2 (`ref-12-campamento-hoguera-v2.png`) como referencia de imagen).
- **Bloques copiados:** fases `SUNNY-F1`, `CORPULENTO-F1`, `PRISIONEROS-F1`, `SOLDADOS-F1 · a pie, en el campamento`.
- **Narración / diálogo (storyboard):** N6.
- **Duración:** 5 s.

**Imagen · v4**
```
Generate a single image, not a grid or sheet. Use the attached images: image 1 is the cropped pose REF-69 · L2-1 of Sunny chained to the burly man; image 2 is the empty background plate REF-65 (camera C1: from beside the bonfire toward the black rock wall). Wide shot, eye level, static, the calm before the attack: Sunny and the burly man in the pose of image 1, sitting hunched side by side at the cold outer edge of a tight circle of chained prisoners around the bonfire, on the side facing the rock wall, both facing the camera or in three-quarter view toward it, not seen from behind, their backs to the freezing dark, far from the warmth, their legs hidden in deep shadow and drifted snow; the chained prisoners pressed together around the fire sharing warmth, the stronger ones closest to the flames; two imperial soldiers on foot walking among the prisoners handing out water. Place everything into the empty background of image 2, keeping its camera, its rock ledge, its cart and its bonfire exactly as they are. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; the burly man: huge broad muscular bald man, bull neck, heavy brows, deep frown, scars on his arms and forehead, fully clothed in a sleeveless dark grey tunic stretched tight across the shoulders, the back of the tunic torn open diagonally with dark stains along the tear, ragged dark grey trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain, a long iron chain running from the shackles; a long line of gaunt, weary men and women, fully clothed in ragged faded grey and brown tunics and trousers, some with tattered blankets over their shoulders, feet wrapped in dirty cloth rags, iron shackles on their wrists, each pair of shackles fixed to a long iron chain linking the whole line, heads bowed against the wind, frost in their hair; imperial soldiers: weathered grown men with short hair and short beards, some with brown wool hoods, fully clothed in ancient-style hardened brown leather cuirasses with skirts of leather strips over faded dark olive green wool tunics, plain brown leather boots, a small bronze badge on the belt, short swords at the hip, standing on foot and holding wooden spears with iron leaf-shaped heads, dismounted. Keep each character's outfit and face exactly as in the attached pose images; keep the scale: Sunny short and slight next to the huge burly man, the prisoners and soldiers at the same human scale; keep the direction of movement along the axis: camera from the bonfire toward the rock wall; Sunny on the right of the burly man, the chain running from Sunny to the left toward him. Light and color: calm bonfire light from the front against the black rock wall, the moon behind the camera and out of frame, only a thin cold blue rim of moonlight on the edges of the rocks and the snow. No riders and no horses in the camp. Sunny's feet out of frame. Every prisoner is linked by the long iron chain. Only one young man with messy black hair in the scene: Sunny; the other prisoners are older, grey-haired, bearded or hooded. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Deriva muy lenta (100 % a 102 % en 5 s). Humo y nieve en partículas.

<details><summary>Versión anterior · v3, escena completa (antes del método de Luis). Se conserva; no se usa con el método nuevo.</summary>


- **Archivo que entrega Luis:** `sunny-rey-BA-P1-v3.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (5 de 6 aprobadas):
  - REF-65 (Campamento de la hoguera · fondo C1, desde la hoguera hacia la pared (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-12 v2 (`ref-12-campamento-hoguera-v2.png`) como referencia de imagen).
  - REF-03 (Sunny · hoja de vistas, fase 1 encadenado (SUNNY-F1)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-03-sunny-f1-v1.png`.
  - REF-38 (Prisioneros de la caravana · hoja de grupo): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-38-esclavos-caravana-v1.png`.
  - REF-36 (Prisionero corpulento · hoja de vistas): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-36-esclavo-corpulento-v5.png`.
  - REF-37 (Soldados imperiales · hoja de grupo): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-37-soldados-imperiales-v1.png`.
  - REF-17 (Objeto · grilletes y cadena): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-17-grilletes-cadena-v1.png`.
- **Bloques copiados:** fases `SUNNY-F1`, `PRISIONEROS-F1`, `CORPULENTO-F1`, `SOLDADOS-F1 · a pie, en el campamento`; escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Establishing»; objetos `biblioteca/objetos/shadow-slave/grilletes-cadena.md` «Fragmento para planos».
- **Narración / diálogo (storyboard):** N6.
- **Duración:** 5 s.

**Imagen**
```
Wide shot, eye level, static: calm before the attack, the bonfire, chained prisoners pressed together in a tight circle around the fire sharing warmth, the stronger ones closest to the flames, Sunny and the burly man chained side by side at the cold outer edge of the circle on the side facing the rock wall of the mountain, Sunny on the right of the burly man, both seen from behind, their backs to the freezing dark, far from the warmth, their legs hidden in deep shadow and drifted snow, two imperial soldiers on foot walking among the prisoners handing out water. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; a long line of gaunt, weary men and women, fully clothed in ragged faded grey and brown tunics and trousers, some with tattered blankets over their shoulders, feet wrapped in dirty cloth rags, iron shackles on their wrists, each pair of shackles fixed to a long iron chain linking the whole line, heads bowed against the wind, frost in their hair; the burly man: huge broad muscular bald man, bull neck, heavy brows, deep frown, scars on his arms and forehead, fully clothed in a sleeveless dark grey tunic stretched tight across the shoulders, the back of the tunic torn open diagonally with dark stains along the tear, ragged dark grey trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain, a long iron chain running from the shackles; imperial soldiers: weathered grown men with short hair and short beards, some with brown wool hoods, fully clothed in ancient-style hardened brown leather cuirasses with skirts of leather strips over faded dark olive green wool tunics, plain brown leather boots, a small bronze badge on the belt, short swords at the hip, standing on foot and holding wooden spears with iron leaf-shaped heads, dismounted. Set: a night camp on a black mountainside where an ancient snowy road widens into a clearing, sheltered under an overhanging black rock ledge with icicles, a great bonfire in the center, ragged figures huddled in a circle around the fire, a wide strip of open trampled snow between the circle and the rock wall, a heavy wooden cart parked sideways at the high end of the clearing with its back toward a bottomless black abyss, small low bushes with red berries scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, the bonfire the only light, warm orange firelight from below, a faint cold blue-grey glow reflected off the snow at the edges, everything beyond the firelight sinking into black, no moon, no moonlight. Objects: heavy iron shackles on both wrists joined by a short thin iron chain, fixed to a long thick iron chain linking the line. Light and color: calm bonfire light from the front against the black rock wall, the moon behind the camera and out of frame, only a thin cold blue rim of moonlight on the edges of the rocks and the snow. No riders and no horses in the camp. Sunny's feet out of frame. Every prisoner is linked by the long iron chain. Only one young man with messy black hair in the scene: Sunny; the other prisoners are older, grey-haired, bearded or hooded. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Deriva muy lenta (100 % a 102 % en 5 s). Humo y nieve en partículas.

</details>

### N.º 16 · `sunny-rey-BA-P2` · 2 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v17 (artista-prompts) · imagen **v3**, en composición (ficha + pose + fondo, método de Luis) · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BA-P2-v3.png` y el fotograma final `sunny-rey-BA-P2-v3-final.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Imágenes que adjuntar, en este orden** (2 de 4 como máximo; 0 aprobadas; las poses y los fondos se generan antes, ver «Orden de generación»):
  - **image 1** · pose recortada **REF-70 · L3-1**: REF-70 (Sunny · hoja de poses L3, bajo la lluvia de rocas (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-03 y REF-17 como referencia de imagen).
  - **image 2** · fondo: REF-12 (Campamento de la hoguera): **por regenerar** (prompt nuevo en «Estado de las hojas»; adjuntar ref-12-campamento-hoguera-v2.png solo como planta (no como luz); ver la ficha).
- **Poses (`poses.md`):** fotograma inicial **REF-70 · L3-1**; fotograma final **REF-70 · L3-3** (mismas imágenes, cambiando solo la pose).
- **Bloques copiados:** fases `SUNNY-F1`, `PRISIONEROS-F1`; efectos `FX-06` (Escombros en cubos).
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 2 s en montaje. Genera el clip más corto que dé el modelo y recorta a 2 s.

**Imagen · v3 · fotograma inicial**
```
Generate a single image, not a grid or sheet. Use the attached images: image 1 is the cropped pose REF-70 · L3-1 of Sunny; image 2 is the empty camp REF-12 v2 (camera C3: from the end of the paved road, along the stone platform). Medium shot, low angle: Sunny in the pose of image 1, standing rigid and looking up at the sky, as a shower of rocks and ice crashes down on the camp; behind him the chained prisoners falling and dragging each other down by the heavy chain; no riders, no horses in frame. Place everything into the empty background of image 2, keeping its camera, its rock ledge, its cart and its bonfire exactly as they are. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; a long line of gaunt, weary men and women, fully clothed in ragged faded grey and brown tunics and trousers, some with tattered blankets over their shoulders, feet wrapped in dirty cloth rags, iron shackles on their wrists, each pair of shackles fixed to a long iron chain linking the whole line, heads bowed against the wind, frost in their hair. Effects: debris breaking into angular cube-shaped chunks of ice and rock. Keep each character's outfit and face exactly as in the attached pose images; keep the scale: Sunny at human scale among the prisoners, the chunks of ice and rock up to the size of a torso; keep the direction of movement along the axis: camera along the stone platform; Sunny steps back toward the far end of the frame, the long chain from his shackles running out of the side of the frame toward the burly man. Light and color: moon blue and churning orange firelight. Sunny's feet out of frame. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen · v3 · fotograma final** (archivo `sunny-rey-BA-P2-v3-final.png`; para el modelo de video que admita fotograma final)
```
Generate a single image, not a grid or sheet. Use the attached images: image 1 is the cropped pose REF-70 · L3-3 of Sunny; image 2 is the empty camp REF-12 v2 (camera C3: from the end of the paved road, along the stone platform). Medium shot, low angle: Sunny in the pose of image 1, one step back, covering his face with his forearm as a chunk of ice the size of a torso shatters in front of him; behind him the chained prisoners falling and dragging each other down by the heavy chain; no riders, no horses in frame. Place everything into the empty background of image 2, keeping its camera, its rock ledge, its cart and its bonfire exactly as they are. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; a long line of gaunt, weary men and women, fully clothed in ragged faded grey and brown tunics and trousers, some with tattered blankets over their shoulders, feet wrapped in dirty cloth rags, iron shackles on their wrists, each pair of shackles fixed to a long iron chain linking the whole line, heads bowed against the wind, frost in their hair. Effects: debris breaking into angular cube-shaped chunks of ice and rock. Keep each character's outfit and face exactly as in the attached pose images; keep the scale: Sunny at human scale among the prisoners, the chunks of ice and rock up to the size of a torso; keep the direction of movement along the axis: camera along the stone platform; Sunny steps back toward the far end of the frame, the long chain from his shackles running out of the side of the frame toward the burly man. Light and color: moon blue and churning orange firelight. Sunny's feet out of frame. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
Rocks and blocks of ice rain down from the dark sky and shatter into angular cube-shaped chunks on impact, figures flinch and scatter, the bonfire flares; violent camera shake. Keep character designs identical to the reference image.
```

<details><summary>Versión anterior · v2, escena completa (antes del método de Luis). Se conserva; no se usa con el método nuevo.</summary>


- **Archivo que entrega Luis:** `sunny-rey-BA-P2-v2.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 3 aprobadas):
  - REF-12 (Campamento de la hoguera): **por regenerar** (prompt nuevo en «Estado de las hojas»; adjuntar ref-12-campamento-hoguera-v2.png solo como planta (no como luz); ver la ficha).
  - REF-03 (Sunny · hoja de vistas, fase 1 encadenado (SUNNY-F1)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-03-sunny-f1-v1.png`.
  - REF-38 (Prisioneros de la caravana · hoja de grupo): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-38-esclavos-caravana-v1.png`.
- **Bloques copiados:** fases `SUNNY-F1`, `PRISIONEROS-F1`; efectos `FX-06` (Escombros en cubos), `FX-10` (Sacudida de cámara); escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 2 s en montaje. Genera el clip más corto que dé el modelo y recorta a 2 s.

**Imagen**
```
Medium shot, low angle: a shower of rocks and ice crashing down on the camp, chained prisoners falling and dragging each other down by the heavy chain, imperial soldiers on foot shouting, no riders, no horses in frame, Sunny still standing among them, taking one measured step back as a chunk of ice bursts in front of him. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; a long line of gaunt, weary men and women, fully clothed in ragged faded grey and brown tunics and trousers, some with tattered blankets over their shoulders, feet wrapped in dirty cloth rags, iron shackles on their wrists, each pair of shackles fixed to a long iron chain linking the whole line, heads bowed against the wind, frost in their hair. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Effects: debris breaking into angular cube-shaped chunks of ice and rock; camera shake in the direction of the hit. Light and color: moon blue and churning orange firelight. Sunny's feet out of frame. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
Rocks and blocks of ice rain down from the dark sky and shatter into angular cube-shaped chunks on impact, figures flinch and scatter, the bonfire flares; violent camera shake. Keep character designs identical to the reference image.
```

</details>

### N.º 17 · `sunny-rey-BA-P3` · 3 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v17 (artista-prompts) · imagen **v4**, en composición (ficha + pose + fondo, método de Luis) · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BA-P3-v4.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Imágenes que adjuntar, en este orden** (2 de 4 como máximo; 0 aprobadas; las poses y los fondos se generan antes, ver «Orden de generación»):
  - **image 1** · pose recortada **REF-68 · L1-1**: REF-68 (Rey de la Montaña · hoja de poses L1, se despliega y ataca (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-01 v5 y REF-02 como referencia de imagen).
  - **image 2** · fondo: REF-65 (Campamento de la hoguera · fondo C1, desde la hoguera hacia la pared (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-12 v2 (`ref-12-campamento-hoguera-v2.png`) como referencia de imagen).
- **Bloques copiados:** fases `REY-F1`, `PRISIONEROS-F1`. En `REY-F1` se quita «falling among a shower of rocks and ice»: la pose es un bulto quieto.
- **Duración:** 3 s.

**Imagen · v4**
```
Generate a single image, not a grid or sheet. Use the attached images: image 1 is the cropped pose REF-68 · L1-1 of the Mountain King; image 2 is the empty background plate REF-65 (camera C1: from beside the bonfire toward the black rock wall). Wide shot, low angle, single still frame: the folded mound of image 1, resting motionless at the foot of the rock wall under the overhanging ledge, in the strip of open snow between the wall and the outer edge of the circle of chained prisoners, the bonfire and the cart to one side; the chained prisoners frozen in fear at the edge of the firelight, the closest of them only a few steps from the mound; the body fully folded, no unfolding or standing pose. Place everything into the empty background of image 2, keeping its camera, its rock ledge, its cart and its bonfire exactly as they are. Characters: a huge folded mound of dirty snow-covered fur the size of a rider on horseback, crusted with ice, the tip of one long bone claw showing; a long line of gaunt, weary men and women, fully clothed in ragged faded grey and brown tunics and trousers, some with tattered blankets over their shoulders, feet wrapped in dirty cloth rags, iron shackles on their wrists, each pair of shackles fixed to a long iron chain linking the whole line, heads bowed against the wind, frost in their hair. Keep each character's outfit and face exactly as in the attached pose images; keep the scale: the mound as tall as a rider on horseback, about one and a half times the height of the prisoners; keep the direction of movement along the axis: camera from the bonfire toward the rock wall; the mound fills the foot of the wall, the rock wall fills the background. Light and color: churned bonfire light from the front and from below against the black rock wall, the moon behind the camera and out of frame, only a thin cold blue rim of moonlight on the edges of the rocks and the snow, smoke. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija, en silencio. Empuje imperceptible (100 % a 103 % en 3 s).

<details><summary>Versión anterior · v3, escena completa (antes del método de Luis). Se conserva; no se usa con el método nuevo.</summary>


- **Archivo que entrega Luis:** `sunny-rey-BA-P3-v3.png` (o `sunny-rey-BA-P3-v3b.png` si usa la variante) (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 3 aprobadas):
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
  - REF-65 (Campamento de la hoguera · fondo C1, desde la hoguera hacia la pared (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-12 v2 (`ref-12-campamento-hoguera-v2.png`) como referencia de imagen).
  - REF-38 (Prisioneros de la caravana · hoja de grupo): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-38-esclavos-caravana-v1.png`.
- **Bloques copiados:** fases `REY-F1`, `PRISIONEROS-F1`; golpes/poderes `REY-G04`; escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente».
- **Duración:** 3 s.

**Imagen** · v3 (al pie de la pared, entre la pared y el borde del círculo; prompt del supervisor, revisión 2 · piloto). Es la vigente.
```
Wide shot, low angle, static, looking toward the rock wall of the mountain: a hunched mound of dirty snow-covered fur, as tall as a rider on horseback, sitting perfectly still at the foot of the rock wall under the overhanging ledge, in the strip of ground between the wall and the outer edge of the circle of chained prisoners, the bonfire and the cart to one side, prisoners frozen in fear at the edge of the firelight, the closest of them only a few steps from the mound. Characters: a huge folded mound of dirty snow-covered fur the size of a rider on horseback, crusted with ice, the tip of one long bone claw showing, falling among a shower of rocks and ice; a long line of gaunt, weary men and women, fully clothed in ragged faded grey and brown tunics and trousers, some with tattered blankets over their shoulders, feet wrapped in dirty cloth rags, iron shackles on their wrists, each pair of shackles fixed to a long iron chain linking the whole line, heads bowed against the wind, frost in their hair. Action: a hunched mound like dirty snow, the size of a mounted rider, crashes down from the night sky between a column of chained prisoners and the black mountain rock wall, amid falling rocks and ice, then unfolds into a towering four-armed furred monster. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Light and color: churned bonfire light from the front and from below against the black rock wall, the moon behind the camera and out of frame, only a thin cold blue rim of moonlight on the edges of the rocks and the snow, smoke. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen · variante v3b, un solo estado** (archivo `sunny-rey-BA-P3-v3b.png`). Base: la variante de Luis en `produccion/contextos/piloto-bloque-a.md` (rama `mejora/agentes-contexto-calidad-v2`, «BA-P3 · Un solo estado de imagen» [◇]), con el sitio de la v3 y el bloque actual del campamento. Quita la caída y el despliegue de `REY-G04` y `REY-F1`: el bulto plegado, quieto. Pendiente de storyboard y director de arte; úsala si la v3 sale con el monstruo desplegado o en varias poses.
```
Wide shot, low angle, single still frame: a huge folded mound of dirty snow-covered fur, the size of a rider on horseback, resting motionless at the foot of the rock wall under the overhanging ledge, in the strip of ground between the wall and the outer edge of the circle of chained prisoners, looking toward the rock wall of the mountain, the bonfire and the cart to one side, prisoners frozen in fear at the edge of the firelight, the closest of them only a few steps from the mound. Characters: the mound: the body remains fully folded, crusted with ice, with the tip of one long bone claw showing; the fall has finished; no unfolding or standing pose; a long line of gaunt, weary men and women, fully clothed in ragged faded grey and brown tunics and trousers, some with tattered blankets over their shoulders, feet wrapped in dirty cloth rags, iron shackles on their wrists, each pair of shackles fixed to a long iron chain linking the whole line, heads bowed against the wind, frost in their hair. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Light and color: churned bonfire light from the front and from below against the black rock wall, the moon behind the camera and out of frame, only a thin cold blue rim of moonlight on the edges of the rocks and the snow, smoke. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija, en silencio. Empuje imperceptible (100 % a 103 % en 3 s).

</details>

### N.º 18 · `sunny-rey-BA-P4` · 2 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BA-P4-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-02 (Rey de la Montaña · hoja de detalle de cabeza): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-02-rey-de-la-montana-cabeza-v1.png`.
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
  - REF-65 (Campamento de la hoguera · fondo C1, desde la hoguera hacia la pared (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-12 v2 (`ref-12-campamento-hoguera-v2.png`) como referencia de imagen).
- **Bloques copiados:** fases `REY-F1` → `REY-F2`; golpes/poderes `REY-G04`; efectos `SS-FX-02` (Ojos del Rey en la oscuridad); escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente».
- **Cambio de fase dentro del plano** (REY-F1 → REY-F2): la imagen usa la primera fase. Si el modelo de video admite fotograma final, genera otra imagen con el mismo prompt cambiando el bloque por el de la última fase y úsala como final.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 2 s en montaje. Genera el clip más corto que dé el modelo y recorta a 2 s.

**Imagen**
```
Close-up, low angle: five milky white pupil-less eyes opening in the snow-covered mound of fur. Characters: a huge folded mound of dirty snow-covered fur the size of a rider on horseback, crusted with ice, the tip of one long bone claw showing, falling among a shower of rocks and ice. Action: a hunched mound like dirty snow, the size of a mounted rider, crashes down from the night sky between a column of chained prisoners and the black mountain rock wall, amid falling rocks and ice, then unfolds into a towering four-armed furred monster. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Effects: five milky pupil-less eyes glowing pale in the darkness. Light and color: bone white on black, bonfire light from the front, the moon behind the camera and out of frame, only a thin cold blue rim of moonlight on the edges of the rocks and the snow. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
Five milky eyes open one after another in the mound, snow crumbling off the fur around them; fast push-in. Keep character designs identical to the reference image.
```

### N.º 19 · `sunny-rey-BA-P5` · 4 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v17 (artista-prompts) · imagen **v3**, en composición (ficha + pose + fondo, método de Luis) · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BA-P5-v3.png` y el fotograma final `sunny-rey-BA-P5-v3-final.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Imágenes que adjuntar, en este orden** (2 de 4 como máximo; 0 aprobadas; las poses y los fondos se generan antes, ver «Orden de generación»):
  - **image 1** · pose recortada **REF-68 · L1-3**: REF-68 (Rey de la Montaña · hoja de poses L1, se despliega y ataca (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-01 v5 y REF-02 como referencia de imagen).
  - **image 2** · fondo: REF-65 (Campamento de la hoguera · fondo C1, desde la hoguera hacia la pared (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-12 v2 (`ref-12-campamento-hoguera-v2.png`) como referencia de imagen).
- **Poses (`poses.md`):** fotograma inicial **REF-68 · L1-3**; fotograma final **REF-68 · L1-4** (mismas imágenes, cambiando solo la pose).
- **Clip:** En el clip C02 (con `BA-P4`) el fotograma inicial es la imagen de `BA-P4` v1 (L1-2) y el final, este fotograma final (L1-4).
- **Bloques copiados:** fases `REY-F2`, `PRISIONEROS-F1`.
- **Duración:** 4 s en montaje. Genera el clip más corto que dé el modelo y recorta a 4 s.

**Imagen · v3 · fotograma inicial**
```
Generate a single image, not a grid or sheet. Use the attached images: image 1 is the cropped pose REF-68 · L1-3 of the Mountain King; image 2 is the empty background plate REF-65 (camera C1: from beside the bonfire toward the black rock wall). Wide shot, low angle: at the foot of the rock wall, the Mountain King in the pose of image 1, half unfolded, the long limbs opening, snow sliding off the fur, the torso still folded; in the foreground the chained prisoners fallen and scattered in panic, falling over one another, dragged by the chain, not in an orderly line; imperial soldiers on foot, no riders, no horses in frame. Place everything into the empty background of image 2, keeping its camera, its rock ledge, its cart and its bonfire exactly as they are. Characters: the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin; a long line of gaunt, weary men and women, fully clothed in ragged faded grey and brown tunics and trousers, some with tattered blankets over their shoulders, feet wrapped in dirty cloth rags, iron shackles on their wrists, each pair of shackles fixed to a long iron chain linking the whole line, heads bowed against the wind, frost in their hair. Keep each character's outfit and face exactly as in the attached pose images; keep the scale: standing, the monster is about two and a half times the height of the prisoners near it; keep the direction of movement along the axis: camera from the bonfire toward the rock wall; the monster rises vertically from the foot of the wall. Light and color: bonfire light from the front and from below on the monster, against the black rock wall, a thin cold blue rim of moonlight on its fur, the moon behind the camera and out of frame. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen · v3 · fotograma final** (archivo `sunny-rey-BA-P5-v3-final.png`; para el modelo de video que admita fotograma final)
```
Generate a single image, not a grid or sheet. Use the attached images: image 1 is the cropped pose REF-68 · L1-4 of the Mountain King; image 2 is the empty background plate REF-65 (camera C1: from beside the bonfire toward the black rock wall). Wide shot, low angle: at the foot of the rock wall, the Mountain King in the pose of image 1, standing at full height, hunched on short thick legs, the long arms hanging, blotting out the rock and the night sky; in the foreground the chained prisoners fallen and scattered in panic, falling over one another, dragged by the chain, not in an orderly line; imperial soldiers on foot, no riders, no horses in frame. Place everything into the empty background of image 2, keeping its camera, its rock ledge, its cart and its bonfire exactly as they are. Characters: the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin; a long line of gaunt, weary men and women, fully clothed in ragged faded grey and brown tunics and trousers, some with tattered blankets over their shoulders, feet wrapped in dirty cloth rags, iron shackles on their wrists, each pair of shackles fixed to a long iron chain linking the whole line, heads bowed against the wind, frost in their hair. Keep each character's outfit and face exactly as in the attached pose images; keep the scale: standing, the monster is about two and a half times the height of the prisoners near it; keep the direction of movement along the axis: camera from the bonfire toward the rock wall; the monster rises vertically from the foot of the wall. Light and color: bonfire light from the front and from below on the monster, against the black rock wall, a thin cold blue rim of moonlight on its fur, the moon behind the camera and out of frame. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
The mound unfolds and rises to full height, four arms spreading, joints cracking, snow sliding off the fur; slow tilt up from the legs to the head as it blots out the night sky. Keep character designs identical to the reference image.
```

<details><summary>Versión anterior · v2, escena completa (antes del método de Luis). Se conserva; no se usa con el método nuevo.</summary>


- **Archivo que entrega Luis:** `sunny-rey-BA-P5-v2.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 3 aprobadas):
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
  - REF-65 (Campamento de la hoguera · fondo C1, desde la hoguera hacia la pared (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-12 v2 (`ref-12-campamento-hoguera-v2.png`) como referencia de imagen).
  - REF-38 (Prisioneros de la caravana · hoja de grupo): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-38-esclavos-caravana-v1.png`.
- **Bloques copiados:** fases `REY-F2`, `PRISIONEROS-F1`; golpes/poderes `REY-G04`; escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente».
- **Duración:** 4 s en montaje. Genera el clip más corto que dé el modelo y recorta a 4 s.

**Imagen**
```
Wide shot, low angle: at the foot of the rock wall, the mound unfolds into the full monster, about two and a half times the height of the soldiers and prisoners near it, short thick legs, hunched torso, four arms, blotting out the rock and the night sky, chained prisoners fallen and scattered in panic in the foreground, imperial soldiers on foot, no riders, no horses in frame. Characters: the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin; a long line of gaunt, weary men and women, fully clothed in ragged faded grey and brown tunics and trousers, some with tattered blankets over their shoulders, feet wrapped in dirty cloth rags, iron shackles on their wrists, each pair of shackles fixed to a long iron chain linking the whole line, heads bowed against the wind, frost in their hair. Action: a hunched mound like dirty snow, the size of a mounted rider, crashes down from the night sky between a column of chained prisoners and the black mountain rock wall, amid falling rocks and ice, then unfolds into a towering four-armed furred monster. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Light and color: bonfire light from the front and from below on the monster, against the black rock wall, a thin cold blue rim of moonlight on its fur, the moon behind the camera and out of frame. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
The mound unfolds and rises to full height, four arms spreading, joints cracking, snow sliding off the fur; slow tilt up from the legs to the head as it blots out the night sky. Keep character designs identical to the reference image.
```

</details>

### N.º 20 · `sunny-rey-BA-P6` · 2 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v17 (artista-prompts) · imagen **v4**, en composición (ficha + pose + fondo, método de Luis) · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BA-P6-v4.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Imágenes que adjuntar, en este orden** (3 de 4 como máximo; 0 aprobadas; las poses y los fondos se generan antes, ver «Orden de generación»):
  - **image 1** · pose recortada **REF-68 · L1-5**: REF-68 (Rey de la Montaña · hoja de poses L1, se despliega y ataca (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-01 v5 y REF-02 como referencia de imagen).
  - **image 2** · pose recortada **REF-69 · L2-2**: REF-69 (Sunny · hoja de poses L2, encadenado al corpulento (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-03, REF-36 y REF-17 como referencia de imagen).
  - **image 3** · fondo: REF-65 (Campamento de la hoguera · fondo C1, desde la hoguera hacia la pared (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-12 v2 (`ref-12-campamento-hoguera-v2.png`) como referencia de imagen).
- **Clip:** Fotograma inicial del clip C03 (con `BA-P7`); el final del clip es la imagen de `BA-P7` (L1-6 + L2-3).
- **Bloques copiados:** fases `REY-F2`, `SUNNY-F1`, `CORPULENTO-F1`.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 2 s en montaje. Genera el clip más corto que dé el modelo y recorta a 2 s.

**Imagen · v4**
```
Generate a single image, not a grid or sheet. Use the attached images: image 1 is the cropped pose REF-68 · L1-5 of the Mountain King; image 2 is the cropped pose REF-69 · L2-2 of Sunny chained to the burly man; image 3 is the empty background plate REF-65 (camera C1: from beside the bonfire toward the black rock wall). Medium shot framed from the knees up, low angle: in the background the Mountain King in the pose of image 1, at the foot of the rock wall, one long many-jointed arm raised high above its head, the long bone claw held up at the upper left in silhouette against the night sky, the blow not yet falling; in the foreground Sunny and the burly man in the pose of image 2, Sunny crouched with his head raised toward the monster, his weight on his right leg, about to jump, the burly man beside him; their feet out of frame. Place everything into the empty background of image 3, keeping its camera, its rock ledge, its cart and its bonfire exactly as they are. Characters: the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin; Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; the burly man: huge broad muscular bald man, bull neck, heavy brows, deep frown, scars on his arms and forehead, fully clothed in a sleeveless dark grey tunic stretched tight across the shoulders, the back of the tunic torn open diagonally with dark stains along the tear, ragged dark grey trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain, a long iron chain running from the shackles. Keep each character's outfit and face exactly as in the attached pose images; keep the scale: the monster two and a half times the height of Sunny and the burly man; keep the direction of movement along the axis: camera from the bonfire toward the rock wall; Sunny on the right of the burly man; the claw will come down diagonally from the upper left toward the burly man, and Sunny will jump to the right and toward the camera. Light and color: bonfire light from the front and from below, the black rock wall behind, the moon behind the camera and out of frame, only a thin cold blue rim of moonlight on the edges of the rocks and the snow. The stains along the tear of the burly man's tunic almost black, no red. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
The long arm rises slowly above the camp, joints unfolding one by one, the claw catching the firelight; Sunny looks up; static camera, hold half a second at the top. Keep character designs identical to the reference image.
```

<details><summary>Versión anterior · v3, escena completa (antes del método de Luis). Se conserva; no se usa con el método nuevo.</summary>


- **Archivo que entrega Luis:** `sunny-rey-BA-P6-v3.png` (o `sunny-rey-BA-P6-v3b.png` si usa la variante) (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (4 de 5 aprobadas):
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
  - REF-03 (Sunny · hoja de vistas, fase 1 encadenado (SUNNY-F1)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-03-sunny-f1-v1.png`.
  - REF-36 (Prisionero corpulento · hoja de vistas): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-36-esclavo-corpulento-v5.png`.
  - REF-17 (Objeto · grilletes y cadena): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-17-grilletes-cadena-v1.png`.
  - REF-65 (Campamento de la hoguera · fondo C1, desde la hoguera hacia la pared (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-12 v2 (`ref-12-campamento-hoguera-v2.png`) como referencia de imagen).
- **Bloques copiados:** fases `REY-F2`, `SUNNY-F1`, `CORPULENTO-F1`; golpes/poderes `REY-G01`; escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente»; objetos `biblioteca/objetos/shadow-slave/grilletes-cadena.md` «Fragmento para planos».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 2 s en montaje. Genera el clip más corto que dé el modelo y recorta a 2 s.

**Imagen** · v3 · **Posible rechazo del filtro (2026-11-29).** Se deja como está; si Higgsfield lo bloquea, usa la variante segura v3b de debajo.
```
Medium shot framed from the knees up, low angle: the Mountain King towering over Sunny and the burly man, two and a half times their height, one long many-jointed arm rising high with a bone claw as long as a sword, Sunny on the right of the burly man as in the previous shot, both facing the monster and looking up at the claw, the rock wall of the mountain behind the monster, their feet out of frame. Characters: the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin; Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; the burly man: huge broad muscular bald man, bull neck, heavy brows, deep frown, scars on his arms and forehead, fully clothed in a sleeveless dark grey tunic stretched tight across the shoulders, the back of the tunic torn open diagonally with dark stains along the tear, ragged dark grey trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain, a long iron chain running from the shackles. Action: the Mountain King slowly raises one long many-jointed arm high, the bone claw poised above them, lit from the front by the campfire, the blow not yet falling. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: heavy iron shackles on both wrists joined by a short thin iron chain, fixed to a long thick iron chain linking the line. Light and color: bonfire light from the front and from below, the black rock wall behind, the moon behind the camera and out of frame, only a thin cold blue rim of moonlight on the edges of the rocks and the snow. The stains along the tear of the burly man's tunic almost black, no red. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen · variante segura v3b** (archivo `sunny-rey-BA-P6-v3b.png`): la misma escena, con el lenguaje suavizado. Violencia sugerida, nunca explícita.
```
Medium shot framed from the knees up, low angle: the Mountain King towering over Sunny and the burly man, two and a half times their height, one long many-jointed arm raised high, a long bone claw in silhouette held up against the night sky, Sunny on the right of the burly man as in the previous shot, both facing the monster and looking up, the rock wall of the mountain behind the monster, their feet out of frame. Characters: the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin; Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; the burly man: huge broad muscular bald man, bull neck, heavy brows, deep frown, scars on his arms and forehead, fully clothed in a sleeveless dark grey tunic stretched tight across the shoulders, the back of the tunic torn open diagonally, ragged dark grey trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain, a long iron chain running from the shackles. Action: the Mountain King slowly raises one long many-jointed arm high, a long bone claw in silhouette held up in the air, lit from the front by the campfire, nothing falling yet. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: heavy iron shackles on both wrists joined by a short thin iron chain, fixed to a long thick iron chain linking the line. Light and color: bonfire light from the front and from below, the black rock wall behind, the moon behind the camera and out of frame, only a thin cold blue rim of moonlight on the edges of the rocks and the snow. The stains along the tear of the burly man's tunic almost black, no red. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
The long arm rises slowly above the camp, joints unfolding one by one, the claw catching the firelight; Sunny looks up; static camera, hold half a second at the top. Keep character designs identical to the reference image.
```

</details>

### N.º 21 · `sunny-rey-BA-P7` · 1 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v17 (artista-prompts) · imagen **v3**, en composición (ficha + pose + fondo, método de Luis) · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BA-P7-v3.png` (PNG suelto, a resolución completa, sin rótulos ni recortes). La v1 en blanco y negro también se entrega suelta (`sunny-rey-BA-P7-v1.png`): el editor la usa como los 2 fotogramas del FX-01.
- **Imágenes que adjuntar, en este orden** (3 de 4 como máximo; 0 aprobadas; las poses y los fondos se generan antes, ver «Orden de generación»):
  - **image 1** · pose recortada **REF-68 · L1-6**: REF-68 (Rey de la Montaña · hoja de poses L1, se despliega y ataca (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-01 v5 y REF-02 como referencia de imagen).
  - **image 2** · pose recortada **REF-69 · L2-3**: REF-69 (Sunny · hoja de poses L2, encadenado al corpulento (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-03, REF-36 y REF-17 como referencia de imagen).
  - **image 3** · fondo: REF-65 (Campamento de la hoguera · fondo C1, desde la hoguera hacia la pared (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-12 v2 (`ref-12-campamento-hoguera-v2.png`) como referencia de imagen).
- **Clip:** Fotograma final del clip C03: el cuadro de contacto. El inicio del clip es la imagen de `BA-P6` (L1-5 + L2-2).
- **Bloques copiados:** fases `SUNNY-F1`, `CORPULENTO-F1`, `REY-F2`; efectos `FX-02` (Smear), `FX-10` (Sacudida de cámara), `FX-01` (Impact frame) **en edición, no va en el prompt**.
- **FX-01:** la imagen y el video van **en color**. El impact frame en blanco y negro lo pone el editor sobre el cuadro de contacto.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 1 s en montaje. Genera el clip más corto que dé el modelo y recorta a 1 s.

**Imagen · v3**
```
Generate a single image, not a grid or sheet. Use the attached images: image 1 is the cropped pose REF-68 · L1-6 of the Mountain King; image 2 is the cropped pose REF-69 · L2-3 of Sunny chained to the burly man; image 3 is the empty background plate REF-65 (camera C1: from beside the bonfire toward the black rock wall). Medium shot, eye level, framed from the waist up, full color: Sunny and the burly man in the pose of image 2, Sunny in mid-air thrown sideways to the right, pulling the chain with both hands, the burly man as a dark silhouette crossing between him and the monster; behind them the Mountain King in the pose of image 1, its long bone claw in silhouette already swept down past the burly man, the torso turned with the swing; a burst of snow powder hides the moment, the claw never touching anyone in frame. Place everything into the empty background of image 3, keeping its camera, its rock ledge, its cart and its bonfire exactly as they are. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; the burly man: huge broad muscular bald man, bull neck, heavy brows, deep frown, scars on his arms and forehead, fully clothed in a sleeveless dark grey tunic stretched tight across the shoulders, the back of the tunic torn open diagonally with dark stains along the tear, ragged dark grey trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain, a long iron chain running from the shackles; the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin. Effects: smear frames, stretched motion blur shapes along the swing; camera shake in the direction of the hit. Keep each character's outfit and face exactly as in the attached pose images; keep the scale: the monster two and a half times the height of Sunny and the burly man; keep the direction of movement along the axis: camera from the bonfire toward the rock wall; the claw sweeps diagonally from the upper left down to the right; Sunny on the right of the burly man, jumping to the right and toward the camera. Light and color: full color, churned orange bonfire light from the front against the black rock wall, the moon behind the camera and out of frame, only a thin cold blue rim of moonlight on the edges of the rocks and the snow. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
Sunny dives sideways, the claw falls in a single frame with a smear, full color throughout, the burly man's figure in dark silhouette at the moment of the hit; camera shake in the direction of the hit. Keep character designs identical to the reference image.
```

<details><summary>Versión anterior · v2, escena completa (antes del método de Luis). Se conserva; no se usa con el método nuevo.</summary>


- **Archivo que entrega Luis:** `sunny-rey-BA-P7-v2.png` (o `sunny-rey-BA-P7-v2b.png` si usa la variante) (PNG suelto, a resolución completa, sin rótulos ni recortes). La v1 en blanco y negro también se entrega suelta (`sunny-rey-BA-P7-v1.png`): el editor la usa como los 2 fotogramas del FX-01.
- **Referencias que adjuntar** (4 de 5 aprobadas):
  - REF-03 (Sunny · hoja de vistas, fase 1 encadenado (SUNNY-F1)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-03-sunny-f1-v1.png`.
  - REF-36 (Prisionero corpulento · hoja de vistas): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-36-esclavo-corpulento-v5.png`.
  - REF-17 (Objeto · grilletes y cadena): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-17-grilletes-cadena-v1.png`.
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
  - REF-65 (Campamento de la hoguera · fondo C1, desde la hoguera hacia la pared (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-12 v2 (`ref-12-campamento-hoguera-v2.png`) como referencia de imagen).
- **Bloques copiados:** fases `SUNNY-F1`, `CORPULENTO-F1`; golpes/poderes `SUNNY-G06`, `REY-G01`; efectos `FX-01` (Impact frame) **en edición, no va en el prompt**, `FX-02` (Smear), `FX-10` (Sacudida de cámara); escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente»; objetos `biblioteca/objetos/shadow-slave/grilletes-cadena.md` «Fragmento para planos».
- **FX-01:** la imagen y el video van **en color**. El impact frame en blanco y negro lo pone el editor sobre el cuadro de contacto.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 1 s en montaje. Genera el clip más corto que dé el modelo y recorta a 1 s.

**Imagen** · v2 · **Posible rechazo del filtro (2026-11-29).** Se deja como está; si Higgsfield lo bloquea, usa la variante segura v2b de debajo.
```
Medium shot, eye level, framed from the waist up: Sunny throws himself sideways yanking the chain, the burly man left between him and the falling claw, the blow hidden in silhouette, full color. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; the burly man: huge broad muscular bald man, bull neck, heavy brows, deep frown, scars on his arms and forehead, fully clothed in a sleeveless dark grey tunic stretched tight across the shoulders, the back of the tunic torn open diagonally with dark stains along the tear, ragged dark grey trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain, a long iron chain running from the shackles. Action: Sunny throws himself sideways out of the path of a huge descending bone claw, a burly chained man left between him and the blow, framed from the waist up, campfire backlight, the impact hidden in silhouette; the Mountain King raises one long many-jointed arm and brings a sabre-long bone claw down in a single frame, campfire backlight, the target hidden in silhouette. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: heavy iron shackles on both wrists joined by a short thin iron chain, fixed to a long thick iron chain linking the line. Effects: smear frames, stretched motion blur shapes along the swing; camera shake in the direction of the hit. Light and color: full color, churned orange bonfire light from the front against the black rock wall, the moon behind the camera and out of frame, only a thin cold blue rim of moonlight on the edges of the rocks and the snow. Camera from the bonfire toward the rock wall of the mountain; Sunny on the right of the burly man. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen · variante segura v2b** (archivo `sunny-rey-BA-P7-v2b.png`): la misma escena, con el lenguaje suavizado. Violencia sugerida, nunca explícita.
```
Medium shot, eye level, framed from the waist up: Sunny throws himself sideways yanking the chain, a huge bone claw in silhouette sweeping down past the burly man beside him, a burst of snow powder hiding the moment, full color. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; the burly man: huge broad muscular bald man, bull neck, heavy brows, deep frown, scars on his arms and forehead, fully clothed in a sleeveless dark grey tunic stretched tight across the shoulders, the back of the tunic torn open diagonally, ragged dark grey trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain, a long iron chain running from the shackles. Action: Sunny dives sideways out of the path of a huge descending bone claw in silhouette, the claw never touching anyone in frame, a burst of snow powder and the jerk of the chain showing the force of the blow, lit from the front by the campfire. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: heavy iron shackles on both wrists joined by a short thin iron chain, fixed to a long thick iron chain linking the line. Effects: smear frames, stretched motion blur shapes along the swing; camera shake in the direction of the hit. Light and color: full color, churned orange bonfire light from the front against the black rock wall, the moon behind the camera and out of frame, only a thin cold blue rim of moonlight on the edges of the rocks and the snow. Camera from the bonfire toward the rock wall of the mountain; Sunny on the right of the burly man. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
Sunny dives sideways, the claw falls in a single frame with a smear, full color throughout, the burly man's figure in dark silhouette at the moment of the hit; camera shake in the direction of the hit. Keep character designs identical to the reference image.
```

**Imagen a video · variante segura v2b** (con la imagen v2b)
```
Sunny dives sideways, a long bone claw in silhouette sweeps down in a single frame with a smear and a burst of snow powder fills the space beside him, the chain jerks taut; full color throughout; camera shake in the direction of the blow. Keep character designs identical to the reference image.
```

</details>

### N.º 22 · `sunny-rey-BA-P8` · 4 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v17 (artista-prompts) · imagen **v3**, en composición (ficha + pose + fondo, método de Luis) · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BA-P8-v3.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Imágenes que adjuntar, en este orden** (3 de 4 como máximo; 0 aprobadas; las poses y los fondos se generan antes, ver «Orden de generación»):
  - **image 1** · pose recortada **REF-69 · L2-5**: REF-69 (Sunny · hoja de poses L2, encadenado al corpulento (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-03, REF-36 y REF-17 como referencia de imagen).
  - **image 2** · pose recortada **REF-68 · L1-6**: REF-68 (Rey de la Montaña · hoja de poses L1, se despliega y ataca (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-01 v5 y REF-02 como referencia de imagen).
  - **image 3** · fondo: REF-65 (Campamento de la hoguera · fondo C1, desde la hoguera hacia la pared (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-12 v2 (`ref-12-campamento-hoguera-v2.png`) como referencia de imagen).
- **Bloques copiados:** fases `SUNNY-F1`, `CORPULENTO-F1`, `REY-F2`, `PRISIONEROS-F1`.
- **Duración:** 4 s.

**Imagen · v3**
```
Generate a single image, not a grid or sheet. Use the attached images: image 1 is the cropped pose REF-69 · L2-5 of Sunny chained to the burly man; image 2 is the cropped pose REF-68 · L1-6 of the Mountain King; image 3 is the empty background plate REF-65 (camera C1: from beside the bonfire toward the black rock wall). Wide shot, eye level, static: the camp in chaos after the attack; in the foreground Sunny and the burly man in the pose of image 1, Sunny on the ground on his elbows, chained, dragging himself to the right, about one and a half meters away from the burly man lying motionless, face down, in deep shadow on his left, recognizable by his bald head and broad back, the chain between them slack and tangled in the snow, Sunny's legs hidden in churned snow; in the background the Mountain King in the pose of image 2, small against the black rock at the foot of the wall, among the fleeing chained prisoners. Place everything into the empty background of image 3, keeping its camera, its rock ledge, its cart and its bonfire exactly as they are. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; the burly man: huge broad muscular bald man, bull neck, heavy brows, deep frown, scars on his arms and forehead, fully clothed in a sleeveless dark grey tunic stretched tight across the shoulders, the back of the tunic torn open diagonally with dark stains along the tear, ragged dark grey trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain, a long iron chain running from the shackles, lying motionless, face down, seen as a dark shape in shadow; the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin; a long line of gaunt, weary men and women, fully clothed in ragged faded grey and brown tunics and trousers, some with tattered blankets over their shoulders, feet wrapped in dirty cloth rags, iron shackles on their wrists, each pair of shackles fixed to a long iron chain linking the whole line, heads bowed against the wind, frost in their hair. Keep each character's outfit and face exactly as in the attached pose images; keep the scale: the monster in the background still two and a half times the height of the prisoners around it; keep the direction of movement along the axis: camera from the bonfire toward the rock wall; Sunny on the right of the burly man's body, the monster at the foot of the wall. Light and color: churned bonfire light lighting the monster from the front against the black rock wall, the moon behind the camera and out of frame, only a thin cold blue rim of moonlight on the edges of the rocks and the snow. The only bald man in the scene is the one lying motionless; every other prisoner has hair. The snow clean, white and trampled, with no red anywhere. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Entra con una sacudida residual de 4 fotogramas y queda quieta. Humo y nieve en partículas.

<details><summary>Versión anterior · v2, escena completa (antes del método de Luis). Se conserva; no se usa con el método nuevo.</summary>


- **Archivo que entrega Luis:** `sunny-rey-BA-P8-v2.png` (o `sunny-rey-BA-P8-v2b.png` si usa la variante) (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (4 de 5 aprobadas):
  - REF-65 (Campamento de la hoguera · fondo C1, desde la hoguera hacia la pared (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-12 v2 (`ref-12-campamento-hoguera-v2.png`) como referencia de imagen).
  - REF-03 (Sunny · hoja de vistas, fase 1 encadenado (SUNNY-F1)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-03-sunny-f1-v1.png`.
  - REF-36 (Prisionero corpulento · hoja de vistas): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-36-esclavo-corpulento-v5.png`.
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
  - REF-38 (Prisioneros de la caravana · hoja de grupo): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-38-esclavos-caravana-v1.png`.
- **Bloques copiados:** fases `SUNNY-F1`, `CORPULENTO-F1`, `REY-F2`, `PRISIONEROS-F1`; escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente»; objetos `biblioteca/objetos/shadow-slave/grilletes-cadena.md` «Fragmento para planos».
- **Duración:** 4 s.

**Imagen** · v2 · **Posible rechazo del filtro (2026-11-29).** Se deja como está; si Higgsfield lo bloquea, usa la variante segura v2b de debajo.
```
Wide shot, eye level, static: the camp in chaos after the strike, in the foreground Sunny on the ground on his elbows, chained, dragging himself back from the heavy body of the huge bald burly man lying face down in deep shadow about one and a half meters from him, the bald head and broad shoulders clearly recognizable, the chain between them slack and tangled in the snow, Sunny's legs hidden in churned snow, the monster at the foot of the rock wall in the background among fleeing prisoners, lit from the front by the bonfire against the black rock. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; the burly man: huge broad muscular bald man, bull neck, heavy brows, deep frown, scars on his arms and forehead, fully clothed in a sleeveless dark grey tunic stretched tight across the shoulders, the back of the tunic torn open diagonally with dark stains along the tear, ragged dark grey trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain, a long iron chain running from the shackles, lying still, face down, seen as a dark shape in shadow; the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin; a long line of gaunt, weary men and women, fully clothed in ragged faded grey and brown tunics and trousers, some with tattered blankets over their shoulders, feet wrapped in dirty cloth rags, iron shackles on their wrists, each pair of shackles fixed to a long iron chain linking the whole line, heads bowed against the wind, frost in their hair. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: heavy iron shackles on both wrists joined by a short thin iron chain, fixed to a long thick iron chain linking the line. Light and color: churned bonfire light lighting the monster from the front against the black rock wall, the moon behind the camera and out of frame, only a thin cold blue rim of moonlight on the edges of the rocks and the snow. Camera from the bonfire toward the rock wall of the mountain; Sunny on the right of the burly man's body. The only bald man in the scene is the one lying still; every other prisoner has hair. The snow clean and trampled, with no stains and no red anywhere. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen · variante segura v2b** (archivo `sunny-rey-BA-P8-v2b.png`): la misma escena, con el lenguaje suavizado. Violencia sugerida, nunca explícita.
```
Wide shot, eye level, static: the camp in chaos after the attack, in the foreground Sunny on the ground on his elbows, chained, dragging himself back from the burly man lying motionless, face down, half in shadow, about one and a half meters from him, recognizable by his bald head and broad back, the chain between them slack and tangled in the snow, Sunny's legs hidden in churned snow, the monster at the foot of the rock wall in the background among fleeing prisoners, lit from the front by the bonfire against the black rock. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; the burly man: huge broad muscular bald man, bull neck, heavy brows, deep frown, scars on his arms and forehead, fully clothed in a sleeveless dark grey tunic stretched tight across the shoulders, the back of the tunic torn open diagonally, ragged dark grey trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain, a long iron chain running from the shackles, lying motionless, face down, half in shadow; the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin; a long line of gaunt, weary men and women, fully clothed in ragged faded grey and brown tunics and trousers, some with tattered blankets over their shoulders, feet wrapped in dirty cloth rags, iron shackles on their wrists, each pair of shackles fixed to a long iron chain linking the whole line, heads bowed against the wind, frost in their hair. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: heavy iron shackles on both wrists joined by a short thin iron chain, fixed to a long thick iron chain linking the line. Light and color: churned bonfire light lighting the monster from the front against the black rock wall, the moon behind the camera and out of frame, only a thin cold blue rim of moonlight on the edges of the rocks and the snow. Camera from the bonfire toward the rock wall of the mountain; Sunny on the right of the burly man's body. The only bald man in the scene is the one lying motionless; every other prisoner has hair. The snow clean, white and trampled. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Entra con una sacudida residual de 4 fotogramas y queda quieta. Humo y nieve en partículas.

</details>

### N.º 23 · `sunny-rey-BA-P9` · 4 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v17 (artista-prompts) · imagen **v3**, en composición (ficha + pose + fondo, método de Luis) · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BA-P9-v3.png` y el fotograma final `sunny-rey-BA-P9-v3-final.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Imágenes que adjuntar, en este orden** (2 de 4 como máximo; 0 aprobadas; las poses y los fondos se generan antes, ver «Orden de generación»):
  - **image 1** · pose recortada **REF-71 · L4-1**: REF-71 (Larva · hoja de poses L4, el cadáver se vuelve larva (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-36 y REF-15 v5 como referencia de imagen).
  - **image 2** · fondo: REF-66 (Campamento de la hoguera · fondo C2, contraplano hacia el abismo (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-12 v2 (`ref-12-campamento-hoguera-v2.png`) como referencia de imagen).
- **Poses (`poses.md`):** fotograma inicial **REF-71 · L4-1**; fotograma final **REF-71 · L4-5** (mismas imágenes, cambiando solo la pose).
- **Bloques copiados:** fases `CORPULENTO-F1`, `LARVA-F1`. El corpulento va sin manchas, según §17 de la ficha de la larva; `LARVA-F1`, tal cual.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 4 s en montaje. Genera el clip más corto que dé el modelo y recorta a 4 s.

**Imagen · v3 · fotograma inicial**
```
Generate a single image, not a grid or sheet. Use the attached images: image 1 is the cropped pose REF-71 · L4-1 of the fallen figure; image 2 is the empty background plate REF-66 (camera C2: the reverse view, from the foot of the rock wall toward the bonfire and the abyss). Medium shot, high angle looking down: a fallen figure in the pose of image 1, lying still face down as a dark silhouette on the trampled snow on the right of the frame, always backlit by the moon; dark blurred figures fleeing in the background; nothing graphic. Place everything into the empty background of image 2, keeping its camera, its rock ledge, its cart and its bonfire exactly as they are. Characters: the burly man: huge broad muscular bald man, bull neck, heavy brows, deep frown, scars on his arms and forehead, fully clothed in a sleeveless dark grey tunic stretched tight across the shoulders, the back of the tunic torn open diagonally, ragged dark grey trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain, a long iron chain running from the shackles, lying still, face down. Keep each character's outfit and face exactly as in the attached pose images; keep the scale: the figure at the size of the burly man, slightly larger once half risen; keep the direction of movement along the axis: reverse view from the foot of the rock wall toward the bonfire and the abyss; the figure on the right of the frame, Sunny out of frame on the left; it rises slowly and vertically. Light and color: cold moon backlight from the abyss and campfire light, a sickly bile-yellow rim light on the silhouette. The bald head, the ragged grey tunic and the iron shackles with the chain stay the same from the first frame to the last. No liquids, no marks. No riders, no horses, no calm soldiers watching. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen · v3 · fotograma final** (archivo `sunny-rey-BA-P9-v3-final.png`; para el modelo de video que admita fotograma final)
```
Generate a single image, not a grid or sheet. Use the attached images: image 1 is the cropped pose REF-71 · L4-5 of the fallen figure; image 2 is the empty background plate REF-66 (camera C2: the reverse view, from the foot of the rock wall toward the bonfire and the abyss). Medium shot, high angle looking down: the same figure in the pose of image 1, half risen, slow and dazed, head tilted, as a dark silhouette on the right of the frame, becoming a humanoid larval creature, unsettling but not graphic, bone spikes rising along the spine as clear dark shapes, long claws as clear dark shapes, always backlit by the moon; dark blurred figures fleeing in the background; nothing graphic. Place everything into the empty background of image 2, keeping its camera, its rock ledge, its cart and its bonfire exactly as they are. Characters: a humanoid larval creature, unsettling but not graphic: hulking human-shaped figure, bald head, unevenly swollen muscles, crest of bone spikes along the spine, long curved jet-black claws, ash-grey skin with a faint yellowish tint and no purple or mauve tones, worm-like shapes beneath, its face formed by a tall vertical jagged mouth lined with needle-like fangs, wearing a ragged grey tunic stretched tight and hanging in tatters, iron shackles on its wrists trailing a long chain, sluggish, head hanging. Keep each character's outfit and face exactly as in the attached pose images; keep the scale: the figure at the size of the burly man, slightly larger once half risen; keep the direction of movement along the axis: reverse view from the foot of the rock wall toward the bonfire and the abyss; the figure on the right of the frame, Sunny out of frame on the left; it rises slowly and vertically. Light and color: cold moon backlight from the abyss and campfire light, a sickly bile-yellow rim light on the silhouette. The bald head, the ragged grey tunic and the iron shackles with the chain stay the same from the first frame to the last. No liquids, no marks. No riders, no horses, no calm soldiers watching. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
The fallen figure stirs in silhouette, its back arches, a crest of bone spikes rises along the spine as clear dark shapes, the hands lengthen into claws, and it slowly half rises, head tilted, nothing graphic; static camera, firelight flickering behind it. Keep character designs identical to the reference image.
```

<details><summary>Versión anterior · v2, escena completa (antes del método de Luis). Se conserva; no se usa con el método nuevo.</summary>


- **Archivo que entrega Luis:** `sunny-rey-BA-P9-v2.png` (o `sunny-rey-BA-P9-v2b.png` si usa la variante) (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (1 de 2 aprobadas):
  - REF-15 (Larva · hoja de vistas (LARVA-F1; sirve para LARVA-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-15-larva-rey-montana-v5.png`.
  - REF-66 (Campamento de la hoguera · fondo C2, contraplano hacia el abismo (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-12 v2 (`ref-12-campamento-hoguera-v2.png`) como referencia de imagen).
- **Bloques copiados:** fases `LARVA-F1`; golpes/poderes `REY-P01`; escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 4 s en montaje. Genera el clip más corto que dé el modelo y recorta a 4 s.

**Imagen** · v2 · **Posible rechazo del filtro (2026-11-29).** Se deja como está; si Higgsfield lo bloquea, usa la variante segura v2b de debajo.
```
Medium shot, high angle looking down: the fallen body twisting in silhouette, bone spikes, claws, its face splitting open into a mouth of needle fangs, always backlit. Characters: a humanoid larval creature, unsettling but not graphic: hulking human-shaped figure, bald head, unevenly swollen muscles, crest of bone spikes along the spine, long curved jet-black claws, ash-grey skin with a faint yellowish tint and no purple or mauve tones, worm-like shapes beneath, its face formed by a tall vertical jagged mouth lined with needle-like fangs, wearing a ragged grey tunic stretched tight and hanging in tatters, iron shackles on its wrists trailing a long chain, sluggish, head hanging, no hair. Action: the body of a fallen man in a ragged tunic twisting in silhouette against a campfire, bone spikes pushing up along the spine, transforming into a larva creature, nothing graphic. Set: a night camp in chaos, trampled snow, the bonfire flaring and scattered, dark blurred figures fleeing in the background, in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Light and color: cold moon backlight from the abyss and campfire light, a sickly bile-yellow rim light on the silhouette. No riders, no horses, no calm soldiers watching. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen · variante segura v2b** (archivo `sunny-rey-BA-P9-v2b.png`): la misma escena, con el lenguaje suavizado. Violencia sugerida, nunca explícita.
```
Medium shot, high angle looking down: a fallen figure in a ragged tunic rising in silhouette against the firelight, becoming a humanoid larval creature, unsettling but not graphic, a crest of bone spikes and long claws as clear dark shapes, always backlit. Characters: a humanoid larval creature, unsettling but not graphic: hulking human-shaped figure, bald head, unevenly swollen muscles, crest of bone spikes along the spine, long curved jet-black claws, ash-grey skin with a faint yellowish tint and no purple or mauve tones, worm-like shapes beneath, its face formed by a tall vertical jagged mouth lined with needle-like fangs, wearing a ragged grey tunic stretched tight and hanging in tatters, iron shackles on its wrists trailing a long chain, sluggish, head hanging, no hair. Action: a dark figure in a ragged tunic slowly changing shape in silhouette against a campfire, a crest of bone spikes rising along the spine, becoming a humanoid larval creature, nothing graphic. Set: a night camp in chaos, trampled snow, the bonfire flaring and scattered, dark blurred figures fleeing in the background, in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Light and color: cold moon backlight from the abyss and campfire light, a sickly bile-yellow rim light on the silhouette. No riders, no horses, no calm soldiers watching. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
The dark figure convulses and swells in silhouette, bone spikes push up along the spine, claws extend; static camera, firelight flickering behind it. Keep character designs identical to the reference image.
```

**Imagen a video · variante segura v2b** (con la imagen v2b)
```
The dark figure stirs and slowly grows larger in silhouette, a crest of bone spikes rises along the spine, the long claws take shape; static camera, firelight flickering behind it. Keep character designs identical to the reference image.
```

</details>

### N.º 24 · `sunny-rey-BA-P10` · 5 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v17 (artista-prompts) · imagen **v3**, en composición (ficha + pose + fondo, método de Luis) · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BA-P10-v3.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Imágenes que adjuntar, en este orden** (4 de 4 como máximo; 2 aprobadas; las poses y los fondos se generan antes, ver «Orden de generación»):
  - **image 1** · ficha: REF-03 (Sunny · hoja de vistas, fase 1 encadenado (SUNNY-F1)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-03-sunny-f1-v1.png`.
  - **image 2** · ficha: REF-20 (Sunny · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-20-sunny-expresiones-v1.png`.
  - **image 3** · pose recortada **REF-68 · L1-4**: REF-68 (Rey de la Montaña · hoja de poses L1, se despliega y ataca (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-01 v5 y REF-02 como referencia de imagen).
  - **image 4** · fondo: REF-66 (Campamento de la hoguera · fondo C2, contraplano hacia el abismo (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-12 v2 (`ref-12-campamento-hoguera-v2.png`) como referencia de imagen).
- **Bloques copiados:** fases `SUNNY-F1`, `REY-F2`.
- **Narración / diálogo (storyboard):** N7.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 5 s.

**Imagen · v3**
```
Generate a single image, not a grid or sheet. Use the attached images: image 1 is the character sheet of Sunny (REF-03); image 2 is the expression sheet of Sunny (use the cold calculating expression) (REF-20); image 3 is the cropped pose REF-68 · L1-4 of the Mountain King; image 4 is the empty background plate REF-66 (camera C2: the reverse view, from the foot of the rock wall toward the bonfire and the abyss). Close-up, eye level: Sunny from image 1 with the cold calculating expression of image 2, on the left of the frame, not frozen, coldly studying the larva just out of frame to the right, the larva never in frame; far in the background, out of focus, the Mountain King in the pose of image 3 as a dark silhouette wrecking the far end of the stone platform. Place everything into the empty background of image 4, keeping its camera, its rock ledge, its cart and its bonfire exactly as they are. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin. Keep each character's outfit and face exactly as in the attached pose and character images; keep the scale: the monster small in the far background but clearly huge against the bonfire; keep the direction of movement along the axis: reverse view from the foot of the rock wall toward the bonfire and the abyss; Sunny on the left of the frame, on the left of the burly man's body out of frame. Light and color: orange bonfire light on his face, cold moon backlight from the abyss behind him. The snow behind him clean, white and trampled, with no red anywhere on the ground. No cuts on his face, only soot on his cheek. The monster in the background out of focus but solid, not transparent, clearly the Mountain King: four arms, two long arms with long bone claws. No tents in the camp. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Empuje lento de 100 % a 112 % en 5 s.

<details><summary>Versión anterior · v2, escena completa (antes del método de Luis). Se conserva; no se usa con el método nuevo.</summary>


- **Archivo que entrega Luis:** `sunny-rey-BA-P10-v2.png` (o `sunny-rey-BA-P10-v2b.png` si usa la variante) (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 4 aprobadas):
  - REF-03 (Sunny · hoja de vistas, fase 1 encadenado (SUNNY-F1)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-03-sunny-f1-v1.png`.
  - REF-20 (Sunny · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-20-sunny-expresiones-v1.png`.
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
  - REF-66 (Campamento de la hoguera · fondo C2, contraplano hacia el abismo (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-12 v2 (`ref-12-campamento-hoguera-v2.png`) como referencia de imagen).
- **Bloques copiados:** fases `SUNNY-F1`, `REY-F2`; golpes/poderes `SUNNY-G03`; efectos `FX-09` (Ojos antes del poder); escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente».
- **Narración / diálogo (storyboard):** N7.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 5 s.

**Imagen** · v2 · **Posible rechazo del filtro (2026-11-29).** Se deja como está; si Higgsfield lo bloquea, usa la variante segura v2b de debajo.
```
Close-up, eye level: Sunny not frozen, coldly reading the stunned larva just out of frame in front of him, the monster wrecking the camp out of focus in the background. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin. Action: extreme close-up of Sunny's very dark grey eyes, perfectly still and unblinking, reading the scene, slow push-in. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Effects: extreme close-up of the eyes, fast push-in. Light and color: orange bonfire light on his face, cold moon backlight from the abyss behind him. The snow behind him clean, white and trampled, with no stains and no red anywhere on the ground. No cuts on his face, only soot on his cheek. The monster in the background out of focus but solid, not transparent, clearly the Mountain King: four arms, two long arms with bone claws, five milky eyes, at the far end of the stone platform. No tents in the camp. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen · variante segura v2b** (archivo `sunny-rey-BA-P10-v2b.png`): la misma escena, con el lenguaje suavizado. Violencia sugerida, nunca explícita.
```
Close-up, eye level: Sunny not frozen, coldly studying something just out of frame in front of him, the monster looming out of focus in the far background. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin. Action: extreme close-up of Sunny's very dark grey eyes, perfectly still and unblinking, reading the scene, slow push-in. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Effects: extreme close-up of the eyes, fast push-in. Light and color: orange bonfire light on his face, cold moon backlight from the abyss behind him. The snow behind him clean, white and trampled. No marks on his face, only soot on his cheek. The monster in the background out of focus but solid, not transparent, clearly the Mountain King: four arms, two long arms with long bone claws in silhouette, five milky eyes, at the far end of the stone platform. No tents in the camp. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Empuje lento de 100 % a 112 % en 5 s.

</details>


### Bloque B · La larva (cap. 4) · 7 planos · 5 [VIDEO] · 2 [IMAGEN FIJA]

### N.º 25 · `sunny-rey-BB-P1` · 4 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BB-P1-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-15 (Larva · hoja de vistas (LARVA-F1; sirve para LARVA-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-15-larva-rey-montana-v5.png`.
  - REF-03 (Sunny · hoja de vistas, fase 1 encadenado (SUNNY-F1)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-03-sunny-f1-v1.png`.
  - REF-17 (Objeto · grilletes y cadena): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-17-grilletes-cadena-v1.png`.
- **Bloques copiados:** fases `LARVA-F1`, `SUNNY-F1`; golpes/poderes `LARVA-G02`; escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente»; objetos `biblioteca/objetos/shadow-slave/grilletes-cadena.md` «Fragmento para planos».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 4 s en montaje. Genera el clip más corto que dé el modelo y recorta a 4 s.

**Imagen** · v1. Desde la v14 el bloque de la larva de la ficha ya es seguro: es el prompt que se usa.
```
Medium shot framed from the knees up, eye level: the larva rising slowly, clicking, the caravan chain still linking it to Sunny. Characters: a humanoid larval creature, unsettling but not graphic: hulking human-shaped figure, bald head, unevenly swollen muscles, crest of bone spikes along the spine, long curved jet-black claws, ash-grey skin with a faint yellowish tint and no purple or mauve tones, worm-like shapes beneath, its face formed by a tall vertical jagged mouth lined with needle-like fangs, wearing a ragged grey tunic stretched tight and hanging in tatters, iron shackles on its wrists trailing a long chain, sluggish, head hanging; Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles. Action: a larva creature rising slowly from the snow, head hanging, sluggish, a long iron chain trailing from its wrists, silhouette against a campfire. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: heavy iron shackles on both wrists joined by a short thin iron chain, fixed to a long thick iron chain linking the line. Light and color: firelight backlight. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen · variante segura v1b · Sobra desde la v14 (2026-11-29):** el prompt de arriba ya lleva el bloque seguro de la larva, así que esta variante no hace falta generarla. Se deja solo como historial.
```
Medium shot framed from the knees up, eye level: the larva rising slowly, clicking, the caravan chain still linking it to Sunny. Characters: a humanoid larval creature, unsettling but not graphic: hulking human-shaped figure, bald head, unevenly swollen muscles, crest of bone spikes along the spine, long curved jet-black claws, ash-grey skin with a faint yellowish tint and no purple or mauve tones, worm-like shapes beneath, its face formed by a tall vertical jagged mouth lined with needle-like fangs, wearing a ragged grey tunic stretched tight and hanging in tatters, iron shackles on its wrists trailing a long chain, sluggish, head hanging; Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles. Action: a larva creature rising slowly from the snow, head hanging, sluggish, a long iron chain trailing from its wrists, silhouette against a campfire. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: heavy iron shackles on both wrists joined by a short thin iron chain, fixed to a long thick iron chain linking the line. Light and color: firelight backlight. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
The larva rises slowly from the snow, head hanging, joints clicking, the chain between them pulling taut; handheld camera. Keep character designs identical to the reference image.
```

### N.º 26 · `sunny-rey-BB-P2` · 3 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BB-P2-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-03 (Sunny · hoja de vistas, fase 1 encadenado (SUNNY-F1)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-03-sunny-f1-v1.png`.
  - REF-15 (Larva · hoja de vistas (LARVA-F1; sirve para LARVA-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-15-larva-rey-montana-v5.png`.
  - REF-17 (Objeto · grilletes y cadena): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-17-grilletes-cadena-v1.png`.
- **Bloques copiados:** fases `SUNNY-F1`, `LARVA-F1`; golpes/poderes `SUNNY-G01`; efectos `FX-03` (Líneas de velocidad); escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente»; objetos `biblioteca/objetos/shadow-slave/grilletes-cadena.md` «Fragmento para planos».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 3 s en montaje. Genera el clip más corto que dé el modelo y recorta a 3 s.

**Imagen** · v1. Desde la v14 el bloque de la larva de la ficha ya es seguro: es el prompt que se usa.
```
Medium shot, high angle: Sunny circling crouched around the larva, wrapping the long chain around it and pinning its arms to its body. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; a humanoid larval creature, unsettling but not graphic: hulking human-shaped figure, bald head, unevenly swollen muscles, crest of bone spikes along the spine, long curved jet-black claws, ash-grey skin with a faint yellowish tint and no purple or mauve tones, worm-like shapes beneath, its face formed by a tall vertical jagged mouth lined with needle-like fangs, wearing a ragged grey tunic stretched tight and hanging in tatters, iron shackles on its wrists trailing a long chain, sluggish, head hanging. Action: Sunny wraps a long iron chain around a hulking larva creature, pinning its arms to its body, then loops the short chain between his iron shackles around its neck, turns back to back with it and bends forward, using his back as a lever, the creature arched over his back, night, campfire backlight, framed from the knees up. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: heavy iron shackles on both wrists joined by a short thin iron chain, fixed to a long thick iron chain linking the line. Effects: anime speed lines streaking past the subject. Light and color: orange and black. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen · variante segura v1b · Sobra desde la v14 (2026-11-29):** el prompt de arriba ya lleva el bloque seguro de la larva, así que esta variante no hace falta generarla. Se deja solo como historial.
```
Medium shot, high angle: Sunny circling crouched around the larva, wrapping the long chain around it and pinning its arms to its body. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; a humanoid larval creature, unsettling but not graphic: hulking human-shaped figure, bald head, unevenly swollen muscles, crest of bone spikes along the spine, long curved jet-black claws, ash-grey skin with a faint yellowish tint and no purple or mauve tones, worm-like shapes beneath, its face formed by a tall vertical jagged mouth lined with needle-like fangs, wearing a ragged grey tunic stretched tight and hanging in tatters, iron shackles on its wrists trailing a long chain, sluggish, head hanging. Action: Sunny wraps a long iron chain around a hulking larva creature, pinning its arms to its body, then loops the short chain between his iron shackles around its neck, turns back to back with it and bends forward, using his back as a lever, the creature arched over his back, night, campfire backlight, framed from the knees up. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: heavy iron shackles on both wrists joined by a short thin iron chain, fixed to a long thick iron chain linking the line. Effects: anime speed lines streaking past the subject. Light and color: orange and black. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
Sunny circles the larva fast and low, the chain whipping around its body in loops; fast tracking camera following him, speed lines. Keep character designs identical to the reference image.
```

### N.º 27 · `sunny-rey-BB-P3` · 3 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BB-P3-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-03 (Sunny · hoja de vistas, fase 1 encadenado (SUNNY-F1)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-03-sunny-f1-v1.png`.
  - REF-15 (Larva · hoja de vistas (LARVA-F1; sirve para LARVA-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-15-larva-rey-montana-v5.png`.
  - REF-17 (Objeto · grilletes y cadena): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-17-grilletes-cadena-v1.png`.
- **Bloques copiados:** fases `SUNNY-F1`, `LARVA-F1`; golpes/poderes `SUNNY-G01`; escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente»; objetos `biblioteca/objetos/shadow-slave/grilletes-cadena.md` «Fragmento para planos».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 3 s en montaje. Genera el clip más corto que dé el modelo y recorta a 3 s.

**Imagen** · v1. Desde la v14 el bloque de la larva de la ficha ya es seguro: es el prompt que se usa.
```
Medium shot, low angle: Sunny passing the short chain between his shackles over the larva's neck and turning back to back with it. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; a humanoid larval creature, unsettling but not graphic: hulking human-shaped figure, bald head, unevenly swollen muscles, crest of bone spikes along the spine, long curved jet-black claws, ash-grey skin with a faint yellowish tint and no purple or mauve tones, worm-like shapes beneath, its face formed by a tall vertical jagged mouth lined with needle-like fangs, wearing a ragged grey tunic stretched tight and hanging in tatters, iron shackles on its wrists trailing a long chain, sluggish, head hanging. Action: Sunny wraps a long iron chain around a hulking larva creature, pinning its arms to its body, then loops the short chain between his iron shackles around its neck, turns back to back with it and bends forward, using his back as a lever, the creature arched over his back, night, campfire backlight, framed from the knees up. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: heavy iron shackles on both wrists joined by a short thin iron chain, fixed to a long thick iron chain linking the line. Light and color: firelight backlight. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen · variante segura v1b · Sobra desde la v14 (2026-11-29):** el prompt de arriba ya lleva el bloque seguro de la larva, así que esta variante no hace falta generarla. Se deja solo como historial.
```
Medium shot, low angle: Sunny passing the short chain between his shackles over the larva's neck and turning back to back with it. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; a humanoid larval creature, unsettling but not graphic: hulking human-shaped figure, bald head, unevenly swollen muscles, crest of bone spikes along the spine, long curved jet-black claws, ash-grey skin with a faint yellowish tint and no purple or mauve tones, worm-like shapes beneath, its face formed by a tall vertical jagged mouth lined with needle-like fangs, wearing a ragged grey tunic stretched tight and hanging in tatters, iron shackles on its wrists trailing a long chain, sluggish, head hanging. Action: Sunny wraps a long iron chain around a hulking larva creature, pinning its arms to its body, then loops the short chain between his iron shackles around its neck, turns back to back with it and bends forward, using his back as a lever, the creature arched over his back, night, campfire backlight, framed from the knees up. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: heavy iron shackles on both wrists joined by a short thin iron chain, fixed to a long thick iron chain linking the line. Light and color: firelight backlight. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
Sunny loops the short chain over the larva's head and spins to put his back against its back; static low camera, ends on a held beat. Keep character designs identical to the reference image.
```

### N.º 28 · `sunny-rey-BB-P4` · 1 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BB-P4-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-03 (Sunny · hoja de vistas, fase 1 encadenado (SUNNY-F1)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-03-sunny-f1-v1.png`.
  - REF-15 (Larva · hoja de vistas (LARVA-F1; sirve para LARVA-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-15-larva-rey-montana-v5.png`.
  - REF-17 (Objeto · grilletes y cadena): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-17-grilletes-cadena-v1.png`.
- **Bloques copiados:** fases `SUNNY-F1`, `LARVA-F1`; golpes/poderes `SUNNY-G01`; efectos `FX-01` (Impact frame) **en edición, no va en el prompt**, `FX-12` (Cadena que se tensa); escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente»; objetos `biblioteca/objetos/shadow-slave/grilletes-cadena.md` «Fragmento para planos».
- **FX-01:** la imagen y el video van **en color**. El impact frame en blanco y negro lo pone el editor sobre el cuadro de contacto.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 1 s en montaje. Genera el clip más corto que dé el modelo y recorta a 1 s.

**Imagen** · v1. Desde la v14 el bloque de la larva de la ficha ya es seguro: es el prompt que se usa.
```
Medium shot, low angle: Sunny bending sharply forward, the larva arched over his back in silhouette, the chain pulled tight. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; a humanoid larval creature, unsettling but not graphic: hulking human-shaped figure, bald head, unevenly swollen muscles, crest of bone spikes along the spine, long curved jet-black claws, ash-grey skin with a faint yellowish tint and no purple or mauve tones, worm-like shapes beneath, its face formed by a tall vertical jagged mouth lined with needle-like fangs, wearing a ragged grey tunic stretched tight and hanging in tatters, iron shackles on its wrists trailing a long chain, sluggish, head hanging. Action: Sunny wraps a long iron chain around a hulking larva creature, pinning its arms to its body, then loops the short chain between his iron shackles around its neck, turns back to back with it and bends forward, using his back as a lever, the creature arched over his back, night, campfire backlight, framed from the knees up. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: heavy iron shackles on both wrists joined by a short thin iron chain, fixed to a long thick iron chain linking the line. Effects: a heavy iron chain snapping taut, links vibrating, frost shaking off them. Light and color: full color, orange firelight backlight against cold blue moonlit snow. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen · variante segura v1b · Sobra desde la v14 (2026-11-29):** el prompt de arriba ya lleva el bloque seguro de la larva, así que esta variante no hace falta generarla. Se deja solo como historial.
```
Medium shot, low angle: Sunny bending sharply forward, the larva arched over his back in silhouette, the chain pulled tight. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; a humanoid larval creature, unsettling but not graphic: hulking human-shaped figure, bald head, unevenly swollen muscles, crest of bone spikes along the spine, long curved jet-black claws, ash-grey skin with a faint yellowish tint and no purple or mauve tones, worm-like shapes beneath, its face formed by a tall vertical jagged mouth lined with needle-like fangs, wearing a ragged grey tunic stretched tight and hanging in tatters, iron shackles on its wrists trailing a long chain, sluggish, head hanging. Action: Sunny wraps a long iron chain around a hulking larva creature, pinning its arms to its body, then loops the short chain between his iron shackles around its neck, turns back to back with it and bends forward, using his back as a lever, the creature arched over his back, night, campfire backlight, framed from the knees up. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: heavy iron shackles on both wrists joined by a short thin iron chain, fixed to a long thick iron chain linking the line. Effects: a heavy iron chain snapping taut, links vibrating, frost shaking off them. Light and color: full color, orange firelight backlight against cold blue moonlit snow. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
Sunny bends sharply forward, the larva arches over his back, the chain snaps taut and vibrates, full color throughout; sharp jolt of the camera. Keep character designs identical to the reference image.
```

### N.º 29 · `sunny-rey-BB-P5` · 3 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BB-P5-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-03 (Sunny · hoja de vistas, fase 1 encadenado (SUNNY-F1)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-03-sunny-f1-v1.png`.
  - REF-20 (Sunny · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-20-sunny-expresiones-v1.png`.
  - REF-15 (Larva · hoja de vistas (LARVA-F1; sirve para LARVA-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-15-larva-rey-montana-v5.png`.
- **Bloques copiados:** fases `SUNNY-F1`, `LARVA-F1`; escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente»; objetos `biblioteca/objetos/shadow-slave/grilletes-cadena.md` «Fragmento para planos».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 3 s en montaje. Genera el clip más corto que dé el modelo y recorta a 3 s.

**Imagen** · v1. Desde la v14 el bloque de la larva de la ficha ya es seguro: es el prompt que se usa.
```
Close-up, eye level: Sunny's face straining, teeth clenched, neck tense; behind him and out of focus, spikes and claws scraping the air. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; a humanoid larval creature, unsettling but not graphic: hulking human-shaped figure, bald head, unevenly swollen muscles, crest of bone spikes along the spine, long curved jet-black claws, ash-grey skin with a faint yellowish tint and no purple or mauve tones, worm-like shapes beneath, its face formed by a tall vertical jagged mouth lined with needle-like fangs, wearing a ragged grey tunic stretched tight and hanging in tatters, iron shackles on its wrists trailing a long chain, sluggish, head hanging. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: heavy iron shackles on both wrists joined by a short thin iron chain, fixed to a long thick iron chain linking the line. Light and color: orange light on his face. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen · variante segura v1b · Sobra desde la v14 (2026-11-29):** el prompt de arriba ya lleva el bloque seguro de la larva, así que esta variante no hace falta generarla. Se deja solo como historial.
```
Close-up, eye level: Sunny's face straining, teeth clenched, neck tense; behind him and out of focus, spikes and claws scraping the air. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; a humanoid larval creature, unsettling but not graphic: hulking human-shaped figure, bald head, unevenly swollen muscles, crest of bone spikes along the spine, long curved jet-black claws, ash-grey skin with a faint yellowish tint and no purple or mauve tones, worm-like shapes beneath, its face formed by a tall vertical jagged mouth lined with needle-like fangs, wearing a ragged grey tunic stretched tight and hanging in tatters, iron shackles on its wrists trailing a long chain, sluggish, head hanging. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: heavy iron shackles on both wrists joined by a short thin iron chain, fixed to a long thick iron chain linking the line. Light and color: orange light on his face. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
Sunny holds still with clenched teeth, trembling with effort; out of focus behind him the claws scrape the air, slow down and stop; static camera. Keep character designs identical to the reference image.
```

### N.º 30 · `sunny-rey-BB-P6` · 5 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BB-P6-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-03 (Sunny · hoja de vistas, fase 1 encadenado (SUNNY-F1)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-03-sunny-f1-v1.png`.
  - REF-15 (Larva · hoja de vistas (LARVA-F1; sirve para LARVA-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-15-larva-rey-montana-v5.png`.
- **Bloques copiados:** fases `SUNNY-F1`, `LARVA-F1`; efectos `SS-FX-03` (Mensaje del Hechizo); escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente»; objetos `biblioteca/objetos/shadow-slave/grilletes-cadena.md` «Fragmento para planos».
- **Narración / diálogo (storyboard):** H5.
- **Duración:** 5 s.

**Imagen** · v1. Desde la v14 el bloque de la larva de la ficha ya es seguro: es el prompt que se usa.
```
Wide shot, eye level, static: Sunny on his knees, the larva motionless in shadow beside him, glowing runes hanging in the air. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; a humanoid larval creature, unsettling but not graphic: hulking human-shaped figure, bald head, unevenly swollen muscles, crest of bone spikes along the spine, long curved jet-black claws, ash-grey skin with a faint yellowish tint and no purple or mauve tones, worm-like shapes beneath, its face formed by a tall vertical jagged mouth lined with needle-like fangs, wearing a ragged grey tunic stretched tight and hanging in tatters, iron shackles on its wrists trailing a long chain, sluggish, head hanging. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: heavy iron shackles on both wrists joined by a short thin iron chain, fixed to a long thick iron chain linking the line. Effects: glowing ancient runes hanging in the air, faint silver light, an unknown alphabet. Light and color: bonfire light and the silver of the runes. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen · variante segura v1b · Sobra desde la v14 (2026-11-29):** el prompt de arriba ya lleva el bloque seguro de la larva, así que esta variante no hace falta generarla. Se deja solo como historial.
```
Wide shot, eye level, static: Sunny on his knees, the larva motionless in shadow beside him, glowing runes hanging in the air. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; a humanoid larval creature, unsettling but not graphic: hulking human-shaped figure, bald head, unevenly swollen muscles, crest of bone spikes along the spine, long curved jet-black claws, ash-grey skin with a faint yellowish tint and no purple or mauve tones, worm-like shapes beneath, its face formed by a tall vertical jagged mouth lined with needle-like fangs, wearing a ragged grey tunic stretched tight and hanging in tatters, iron shackles on its wrists trailing a long chain, sluggish, head hanging. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: heavy iron shackles on both wrists joined by a short thin iron chain, fixed to a long thick iron chain linking the line. Effects: glowing ancient runes hanging in the air, faint silver light, an unknown alphabet. Light and color: bonfire light and the silver of the runes. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Las runas entran con fundido de 1 s; empuje leve (100 % a 104 %). El texto en pantalla, en edición.

### N.º 31 · `sunny-rey-BB-P7` · 5 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BB-P7-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-03 (Sunny · hoja de vistas, fase 1 encadenado (SUNNY-F1)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-03-sunny-f1-v1.png`.
  - REF-17 (Objeto · grilletes y cadena): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-17-grilletes-cadena-v1.png`.
- **Bloques copiados:** fases `SUNNY-F1`; escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente»; objetos `biblioteca/objetos/shadow-slave/grilletes-cadena.md` «Fragmento para planos».
- **Narración / diálogo (storyboard):** N8.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 5 s.

**Imagen**
```
Detail shot, high angle: only Sunny's hands trembling in the iron shackles, knuckles white. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: heavy iron shackles on both wrists joined by a short thin iron chain, fixed to a long thick iron chain linking the line. Light and color: dim orange. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Temblor sutil de 1–2 px en edición; la respiración la pone sonido.


### Bloque C · Las cuatro larvas y la llave (cap. 5) · 9 planos · 8 [VIDEO] · 1 [IMAGEN FIJA]

### N.º 32 · `sunny-rey-BC-P1` · 3 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BC-P1-v1.png` (o `sunny-rey-BC-P1-v1b.png` si usa la variante) (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (1 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-15 (Larva · hoja de vistas (LARVA-F1; sirve para LARVA-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-15-larva-rey-montana-v5.png`.
  - REF-12 (Campamento de la hoguera): **por regenerar** (prompt nuevo en «Estado de las hojas»; adjuntar ref-12-campamento-hoguera-v2.png solo como planta (no como luz); ver la ficha).
- **Bloques copiados:** fases `LARVA-F2`; golpes/poderes `REY-P01`; escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 3 s en montaje. Genera el clip más corto que dé el modelo y recorta a 3 s.

**Imagen** · v1 · **Posible rechazo del filtro (2026-11-29).** Se deja como está; si Higgsfield lo bloquea, usa la variante segura v1b de debajo.
```
Medium shot, high angle: four more fallen bodies twisting in silhouette against the bonfire. Characters: a humanoid larval creature, unsettling but not graphic: hulking human-shaped figure, unevenly swollen muscles, crest of bone spikes along the spine, long curved jet-black claws, ash-grey skin with a faint yellowish tint and no purple or mauve tones, worm-like shapes beneath, its face formed by a tall vertical jagged mouth lined with needle-like fangs, wearing tattered clothing, crouched low on all fours, fast and tense. Action: the body of a fallen man in a ragged tunic twisting in silhouette against a campfire, bone spikes pushing up along the spine, transforming into a larva creature, nothing graphic. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Light and color: campfire backlight, bile yellow. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen · variante segura v1b** (archivo `sunny-rey-BC-P1-v1b.png`): la misma escena, con el lenguaje suavizado. Violencia sugerida, nunca explícita.
```
Medium shot, high angle: four more dark figures rising in silhouette against the bonfire, becoming humanoid larval creatures. Characters: a humanoid larval creature, unsettling but not graphic: hulking human-shaped figure, unevenly swollen muscles, crest of bone spikes along the spine, long curved jet-black claws, ash-grey skin with a faint yellowish tint and no purple or mauve tones, worm-like shapes beneath, its face formed by a tall vertical jagged mouth lined with needle-like fangs, wearing tattered clothing, crouched low on all fours, fast and tense. Action: dark figures in ragged clothing slowly changing shape in silhouette against a campfire, crests of bone spikes rising along their spines, becoming humanoid larval creatures, nothing graphic. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Light and color: campfire backlight, bile yellow. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
Four dark shapes twist and rise in silhouette against the fire, spikes and claws growing; static camera, flickering firelight. Keep character designs identical to the reference image.
```

**Imagen a video · variante segura v1b** (con la imagen v1b)
```
Four dark shapes stir and rise in silhouette against the fire, bone spikes and claws taking shape; static camera, flickering firelight. Keep character designs identical to the reference image.
```

### N.º 33 · `sunny-rey-BC-P2` · 3 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BC-P2-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-25 (Shifty · hoja de vistas, fase 1 (sirve para F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-25-shifty-f1-v1.png`.
  - REF-15 (Larva · hoja de vistas (LARVA-F1; sirve para LARVA-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-15-larva-rey-montana-v5.png`.
  - REF-17 (Objeto · grilletes y cadena): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-17-grilletes-cadena-v1.png`.
- **Bloques copiados:** fases `SHIFTY-F1`, `LARVA-F2`; escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente»; objetos `biblioteca/objetos/shadow-slave/grilletes-cadena.md` «Fragmento para planos».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 3 s en montaje. Genera el clip más corto que dé el modelo y recorta a 3 s.

**Imagen** · v1. Desde la v14 el bloque de la larva de la ficha ya es seguro: es el prompt que se usa.
```
Medium shot, eye level: Shifty praying in panic and falling on his backside in front of a crouching larva. Characters: Shifty: wiry scrawny man, hunched, narrow bony face, crooked nose, small darting light-brown eyes, unevenly shaved mousy-brown hair, patchy stubble, scar through the left eyebrow, fully clothed in a sleeveless mud-brown tunic and ragged dark brown trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain; a humanoid larval creature, unsettling but not graphic: hulking human-shaped figure, unevenly swollen muscles, crest of bone spikes along the spine, long curved jet-black claws, ash-grey skin with a faint yellowish tint and no purple or mauve tones, worm-like shapes beneath, its face formed by a tall vertical jagged mouth lined with needle-like fangs, wearing tattered clothing, crouched low on all fours, fast and tense. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: heavy iron shackles on both wrists joined by a short thin iron chain, fixed to a long thick iron chain linking the line. Light and color: churning orange firelight. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen · variante segura v1b · Sobra desde la v14 (2026-11-29):** el prompt de arriba ya lleva el bloque seguro de la larva, así que esta variante no hace falta generarla. Se deja solo como historial.
```
Medium shot, eye level: Shifty praying in panic and falling on his backside in front of a crouching larva. Characters: Shifty: wiry scrawny man, hunched, narrow bony face, crooked nose, small darting light-brown eyes, unevenly shaved mousy-brown hair, patchy stubble, scar through the left eyebrow, fully clothed in a sleeveless mud-brown tunic and ragged dark brown trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain; a humanoid larval creature, unsettling but not graphic: hulking human-shaped figure, unevenly swollen muscles, crest of bone spikes along the spine, long curved jet-black claws, ash-grey skin with a faint yellowish tint and no purple or mauve tones, worm-like shapes beneath, its face formed by a tall vertical jagged mouth lined with needle-like fangs, wearing tattered clothing, crouched low on all fours, fast and tense. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: heavy iron shackles on both wrists joined by a short thin iron chain, fixed to a long thick iron chain linking the line. Light and color: churning orange firelight. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
Shifty mutters a frantic prayer and stumbles back onto his backside, the larva crouched in front of him; handheld camera. Keep character designs identical to the reference image.
```

### N.º 34 · `sunny-rey-BC-P3` · 1 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BC-P3-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (1 de 1 aprobadas; máximo 4 imágenes por toma):
  - REF-15 (Larva · hoja de vistas (LARVA-F1; sirve para LARVA-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-15-larva-rey-montana-v5.png`.
- **Bloques copiados:** fases `LARVA-F2`; golpes/poderes `LARVA-G01`; efectos `FX-02` (Smear), `FX-03` (Líneas de velocidad); escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 1 s en montaje. Genera el clip más corto que dé el modelo y recorta a 1 s.

**Imagen** · v1. Desde la v14 el bloque de la larva de la ficha ya es seguro: es el prompt que se usa.
```
Medium shot, low angle: a larva leaping at the chained prisoners, claws first. Characters: a humanoid larval creature, unsettling but not graphic: hulking human-shaped figure, unevenly swollen muscles, crest of bone spikes along the spine, long curved jet-black claws, ash-grey skin with a faint yellowish tint and no purple or mauve tones, worm-like shapes beneath, its face formed by a tall vertical jagged mouth lined with needle-like fangs, wearing tattered clothing, crouched low on all fours, fast and tense. Action: a larva creature crouched low on all fours springs forward claws first, speed lines, campfire backlight. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Effects: smear frames, stretched motion blur shapes along the swing; anime speed lines streaking past the subject. Light and color: backlit. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen · variante segura v1b · Sobra desde la v14 (2026-11-29):** el prompt de arriba ya lleva el bloque seguro de la larva, así que esta variante no hace falta generarla. Se deja solo como historial.
```
Medium shot, low angle: a larva leaping at the chained prisoners, claws first. Characters: a humanoid larval creature, unsettling but not graphic: hulking human-shaped figure, unevenly swollen muscles, crest of bone spikes along the spine, long curved jet-black claws, ash-grey skin with a faint yellowish tint and no purple or mauve tones, worm-like shapes beneath, its face formed by a tall vertical jagged mouth lined with needle-like fangs, wearing tattered clothing, crouched low on all fours, fast and tense. Action: a larva creature crouched low on all fours springs forward claws first, speed lines, campfire backlight. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Effects: smear frames, stretched motion blur shapes along the swing; anime speed lines streaking past the subject. Light and color: backlit. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
The larva springs forward claws first toward the camera, smear and speed lines; the camera jolts. Keep character designs identical to the reference image.
```

### N.º 35 · `sunny-rey-BC-P4` · 1 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BC-P4-v1.png` (o `sunny-rey-BC-P4-v1b.png` si usa la variante) (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-07 (Héroe · hoja de vistas, fase 1 (HEROE-F1)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-07-heroe-f1-v1.png`.
  - REF-15 (Larva · hoja de vistas (LARVA-F1; sirve para LARVA-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-15-larva-rey-montana-v5.png`.
  - REF-54 (Objeto · espada corta de Héroe): **aprobada** con nota → `biblioteca/objetos/shadow-slave/referencias/ref-54-espada-corta-heroe-v3.png`.
- **Bloques copiados:** fases `HEROE-F1`, `LARVA-F2`; golpes/poderes `HEROE-G04`, `HEROE-P03`; efectos `FX-01` (Impact frame) **en edición, no va en el prompt**, `FX-02` (Smear); escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente»; objetos `biblioteca/objetos/shadow-slave/espada-corta-heroe.md` «Fragmento para planos».
- **FX-01:** la imagen y el video van **en color**. El impact frame en blanco y negro lo pone el editor sobre el cuadro de contacto.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 1 s en montaje. Genera el clip más corto que dé el modelo y recorta a 1 s.

**Imagen** · v1 · **Posible rechazo del filtro (2026-11-29).** Se deja como está; si Higgsfield lo bloquea, usa la variante segura v1b de debajo.
```
Medium shot, low angle: Hero bursting into frame and cutting down the leaping larva with one stroke, both in silhouette against the bonfire, the head out of frame. Characters: Hero: strikingly handsome young soldier, athletic lean build, perfect symmetrical features, calm amber-brown eyes, short clean light-brown hair swept to one side, fully clothed in a plain hardened brown leather cuirass with no metal plates over a dark olive green wool tunic, dark brown trousers and leather boots, a short sword on the left hip, a water flask on the belt, no cape, spotless; a humanoid larval creature, unsettling but not graphic: hulking human-shaped figure, unevenly swollen muscles, crest of bone spikes along the spine, long curved jet-black claws, ash-grey skin with a faint yellowish tint and no purple or mauve tones, worm-like shapes beneath, its face formed by a tall vertical jagged mouth lined with needle-like fangs, wearing tattered clothing, crouched low on all fours, fast and tense. Action: Hero, a blur of motion, cuts down a leaping larva creature with a single stroke of his short sword, both in silhouette against a large campfire, the hit hidden in black ink; Hero dashing forward as a blur, speed lines, short sword low. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: a well-kept imperial short sword with a polished bright edge, a clean straight bronze crossguard, a new cord-wrapped grip and a round bronze pommel. Effects: smear frames, stretched motion blur shapes along the swing. Light and color: full color, bonfire backlight, warm orange against the cold blue night. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen · variante segura v1b** (archivo `sunny-rey-BC-P4-v1b.png`): la misma escena, con el lenguaje suavizado. Violencia sugerida, nunca explícita.
```
Medium shot, low angle: Hero bursting into frame and cutting down the leaping larva with one stroke, both in silhouette against the bonfire, the stroke hidden in a flash of black ink, the creature dropping out of frame. Characters: Hero: strikingly handsome young soldier, athletic lean build, perfect symmetrical features, calm amber-brown eyes, short clean light-brown hair swept to one side, fully clothed in a plain hardened brown leather cuirass with no metal plates over a dark olive green wool tunic, dark brown trousers and leather boots, a short sword on the left hip, a water flask on the belt, no cape, spotless; a humanoid larval creature, unsettling but not graphic: hulking human-shaped figure, unevenly swollen muscles, crest of bone spikes along the spine, long curved jet-black claws, ash-grey skin with a faint yellowish tint and no purple or mauve tones, worm-like shapes beneath, its face formed by a tall vertical jagged mouth lined with needle-like fangs, wearing tattered clothing, crouched low on all fours, fast and tense. Action: Hero, a blur of motion, cuts down a leaping larva creature with a single stroke of his short sword, both in silhouette against a large campfire, the stroke hidden in black ink; Hero dashing forward as a blur, speed lines, short sword low. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: a well-kept imperial short sword with a polished bright edge, a clean straight bronze crossguard, a new cord-wrapped grip and a round bronze pommel. Effects: smear frames, stretched motion blur shapes along the swing. Light and color: full color, bonfire backlight, warm orange against the cold blue night. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
Hero blurs into frame and cuts once, a smear along the blade, full color throughout, the creature drops out of frame; sharp camera jolt. Keep character designs identical to the reference image.
```

### N.º 36 · `sunny-rey-BC-P5` · 3 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BC-P5-v1.png` (o `sunny-rey-BC-P5-v1b.png` si usa la variante) (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-07 (Héroe · hoja de vistas, fase 1 (HEROE-F1)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-07-heroe-f1-v1.png`.
  - REF-15 (Larva · hoja de vistas (LARVA-F1; sirve para LARVA-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-15-larva-rey-montana-v5.png`.
  - REF-54 (Objeto · espada corta de Héroe): **aprobada** con nota → `biblioteca/objetos/shadow-slave/referencias/ref-54-espada-corta-heroe-v3.png`.
- **Bloques copiados:** fases `HEROE-F1`, `LARVA-F2`; golpes/poderes `HEROE-G04`; efectos `FX-02` (Smear); escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente»; objetos `biblioteca/objetos/shadow-slave/espada-corta-heroe.md` «Fragmento para planos».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 3 s en montaje. Genera el clip más corto que dé el modelo y recorta a 3 s.

**Imagen** · v1 · **Posible rechazo del filtro (2026-11-29).** Se deja como está; si Higgsfield lo bloquea, usa la variante segura v1b de debajo.
```
Medium shot, low angle: Hero moving fluidly like a dance through the other larvae, silhouettes only, no cut visible. Characters: Hero: strikingly handsome young soldier, athletic lean build, perfect symmetrical features, calm amber-brown eyes, short clean light-brown hair swept to one side, fully clothed in a plain hardened brown leather cuirass with no metal plates over a dark olive green wool tunic, dark brown trousers and leather boots, a short sword on the left hip, a water flask on the belt, no cape, spotless; a humanoid larval creature, unsettling but not graphic: hulking human-shaped figure, unevenly swollen muscles, crest of bone spikes along the spine, long curved jet-black claws, ash-grey skin with a faint yellowish tint and no purple or mauve tones, worm-like shapes beneath, its face formed by a tall vertical jagged mouth lined with needle-like fangs, wearing tattered clothing, crouched low on all fours, fast and tense. Action: Hero, a blur of motion, cuts down a leaping larva creature with a single stroke of his short sword, both in silhouette against a large campfire, the hit hidden in black ink. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: a well-kept imperial short sword with a polished bright edge, a clean straight bronze crossguard, a new cord-wrapped grip and a round bronze pommel. Effects: smear frames, stretched motion blur shapes along the swing. Light and color: firelight backlight. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen · variante segura v1b** (archivo `sunny-rey-BC-P5-v1b.png`): la misma escena, con el lenguaje suavizado. Violencia sugerida, nunca explícita.
```
Medium shot, low angle: Hero moving fluidly like a dance through the other larvae, silhouettes only, no cut visible. Characters: Hero: strikingly handsome young soldier, athletic lean build, perfect symmetrical features, calm amber-brown eyes, short clean light-brown hair swept to one side, fully clothed in a plain hardened brown leather cuirass with no metal plates over a dark olive green wool tunic, dark brown trousers and leather boots, a short sword on the left hip, a water flask on the belt, no cape, spotless; a humanoid larval creature, unsettling but not graphic: hulking human-shaped figure, unevenly swollen muscles, crest of bone spikes along the spine, long curved jet-black claws, ash-grey skin with a faint yellowish tint and no purple or mauve tones, worm-like shapes beneath, its face formed by a tall vertical jagged mouth lined with needle-like fangs, wearing tattered clothing, crouched low on all fours, fast and tense. Action: Hero, a blur of motion, cuts down a leaping larva creature with a single stroke of his short sword, both in silhouette against a large campfire, the stroke hidden in black ink. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: a well-kept imperial short sword with a polished bright edge, a clean straight bronze crossguard, a new cord-wrapped grip and a round bronze pommel. Effects: smear frames, stretched motion blur shapes along the swing. Light and color: firelight backlight. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
Hero flows through the larvae like a dance, three fast strokes in silhouette against the fire, shapes dropping out of frame; the camera tracks with him. Keep character designs identical to the reference image.
```

### N.º 37 · `sunny-rey-BC-P6` · 4 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BC-P6-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (4 de 4 aprobadas; máximo 4 imágenes por toma):
  - REF-03 (Sunny · hoja de vistas, fase 1 encadenado (SUNNY-F1)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-03-sunny-f1-v1.png`.
  - REF-07 (Héroe · hoja de vistas, fase 1 (HEROE-F1)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-07-heroe-f1-v1.png`.
  - REF-25 (Shifty · hoja de vistas, fase 1 (sirve para F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-25-shifty-f1-v1.png`.
  - REF-22 (Erudito (Scholar) · hoja de vistas, fase 1 (sirve para F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-22-erudito-f1-v1.png`.
- **No se adjuntan** (máximo 4; van descritas en el texto del prompt): REF-54 (Objeto · espada corta de Héroe), REF-17 (Objeto · grilletes y cadena).
- **Bloques copiados:** fases `HEROE-F1`, `SUNNY-F1`, `SHIFTY-F1`, `ERUDITO-F1`; escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente»; objetos `biblioteca/objetos/shadow-slave/espada-corta-heroe.md` «Fragmento para planos», `biblioteca/objetos/shadow-slave/grilletes-cadena.md` «Fragmento para planos».
- **Duración:** 4 s.

**Imagen**
```
Wide shot, slight low angle, static: Hero standing among fallen larvae lying in shadow, his armor without a single stain, the chained prisoners staring at him. Characters: Hero: strikingly handsome young soldier, athletic lean build, perfect symmetrical features, calm amber-brown eyes, short clean light-brown hair swept to one side, fully clothed in a plain hardened brown leather cuirass with no metal plates over a dark olive green wool tunic, dark brown trousers and leather boots, a short sword on the left hip, a water flask on the belt, no cape, spotless; Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; Shifty: wiry scrawny man, hunched, narrow bony face, crooked nose, small darting light-brown eyes, unevenly shaved mousy-brown hair, patchy stubble, scar through the left eyebrow, fully clothed in a sleeveless mud-brown tunic and ragged dark brown trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain; Scholar: tall, thin, elegant man, unsettlingly handsome long face, pale grey eyes, courteous half smile, dark brown hair with grey temples swept back, short neat stubble, fully clothed in a knee-length slate blue-grey tunic cinched with a cord, ragged dark grey trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: a well-kept imperial short sword with a polished bright edge, a clean straight bronze crossguard, a new cord-wrapped grip and a round bronze pommel; heavy iron shackles on both wrists joined by a short thin iron chain, fixed to a long thick iron chain linking the line. Light and color: bonfire behind Hero. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Empuje lento de 100 % a 105 % en 4 s.

### N.º 38 · `sunny-rey-BC-P7` · 2 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BC-P7-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-53 (Objeto · llave de los grilletes): **aprobada** con nota → `biblioteca/objetos/shadow-slave/referencias/ref-53-llave-grilletes-v1.png`.
  - REF-03 (Sunny · hoja de vistas, fase 1 encadenado (SUNNY-F1)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-03-sunny-f1-v1.png`.
- **Bloques copiados:** fases `SUNNY-F1`; escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente»; objetos `biblioteca/objetos/shadow-slave/llave-grilletes.md` «Fragmento para planos».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 2 s en montaje. Genera el clip más corto que dé el modelo y recorta a 2 s.

**Imagen**
```
Detail shot, eye level: a short iron rod key with a bent tip flying through the air and Sunny's hand catching it. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: a short thin black iron rod with a right-angle bent tip and a small ring at the end, used as a key in an iron shackle. Light and color: a flash of firelight on the iron. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
The small iron key spins through the air and Sunny's hand snaps shut around it; the camera follows the key. Keep character designs identical to the reference image.
```

### N.º 39 · `sunny-rey-BC-P8` · 4 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BC-P8-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (4 de 4 aprobadas; máximo 4 imágenes por toma):
  - REF-53 (Objeto · llave de los grilletes): **aprobada** con nota → `biblioteca/objetos/shadow-slave/referencias/ref-53-llave-grilletes-v1.png`.
  - REF-17 (Objeto · grilletes y cadena): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-17-grilletes-cadena-v1.png`.
  - REF-03 (Sunny · hoja de vistas, fase 1 encadenado (SUNNY-F1)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-03-sunny-f1-v1.png`.
  - REF-04 (Sunny · hoja de vistas, fase 2 sin grilletes (SUNNY-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-04-sunny-f2-v3.png`.
- **Bloques copiados:** fases `SUNNY-F1` → `SUNNY-F2`; escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente»; objetos `biblioteca/objetos/shadow-slave/llave-grilletes.md` «Fragmento para planos», `biblioteca/objetos/shadow-slave/grilletes-cadena.md` «Fragmento para planos».
- **Cambio de fase dentro del plano** (SUNNY-F1 → SUNNY-F2): la imagen usa la primera fase. Si el modelo de video admite fotograma final, genera otra imagen con el mismo prompt cambiando el bloque por el de la última fase y úsala como final.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 4 s en montaje. Genera el clip más corto que dé el modelo y recorta a 4 s.

**Imagen**
```
Detail shot, high angle: Sunny's fingers fumbling the key at the shackle lock, the shackle springing open, his wrists wrapped in cloth strips underneath. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: a short thin black iron rod with a right-angle bent tip and a small ring at the end, used as a key in an iron shackle; heavy iron shackles on both wrists joined by a short thin iron chain, fixed to a long thick iron chain linking the line. Light and color: orange firelight. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
His shaking fingers miss the keyhole twice, then the key turns and the shackle springs open; static camera. Keep character designs identical to the reference image.
```

### N.º 40 · `sunny-rey-BC-P9` · 3 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BC-P9-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (4 de 4 aprobadas; máximo 4 imágenes por toma):
  - REF-04 (Sunny · hoja de vistas, fase 2 sin grilletes (SUNNY-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-04-sunny-f2-v3.png`.
  - REF-26 (Shifty · hoja de vistas, fase 2 liberado (SHIFTY-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-26-shifty-f2-v3.png`.
  - REF-23 (Erudito (Scholar) · hoja de vistas, fase 2 liberado (ERUDITO-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-23-erudito-f2-v3.png`.
  - REF-53 (Objeto · llave de los grilletes): **aprobada** con nota → `biblioteca/objetos/shadow-slave/referencias/ref-53-llave-grilletes-v1.png`.
- **Bloques copiados:** fases `SUNNY-F2`, `SHIFTY-F2`, `ERUDITO-F2`; escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente»; objetos `biblioteca/objetos/shadow-slave/llave-grilletes.md` «Fragmento para planos».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 3 s en montaje. Genera el clip más corto que dé el modelo y recorta a 3 s.

**Imagen**
```
Medium shot, eye level: Sunny unlocking the shackles of Shifty and Scholar, Shifty dancing with joy. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, wrists wrapped in dirty cloth strips, soot on his hands and knees; Shifty: wiry scrawny man, hunched, narrow bony face, crooked nose, small darting light-brown eyes, unevenly shaved mousy-brown hair, patchy stubble, scar through the left eyebrow, fully clothed in a sleeveless mud-brown tunic and ragged dark brown trousers, feet wrapped in cloth rags, wrists wrapped in cloth strips; Scholar: tall, thin, elegant man, unsettlingly handsome long face, pale grey eyes, courteous half smile, dark brown hair with grey temples swept back, short neat stubble, fully clothed in a knee-length slate blue-grey tunic cinched with a cord, ragged dark grey trousers, feet wrapped in cloth rags, wrists wrapped in cloth strips. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: a short thin black iron rod with a right-angle bent tip and a small ring at the end, used as a key in an iron shackle. Light and color: bonfire. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
Sunny turns the key in the other two pairs of shackles, the iron falls away, Shifty hops and dances with nervous joy; static camera. Keep character designs identical to the reference image.
```


### Bloque D · El acero no sirve (cap. 6) · 9 planos · 5 [VIDEO] · 4 [IMAGEN FIJA]

### N.º 41 · `sunny-rey-BD-P1` · 4 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BD-P1-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 4 aprobadas; máximo 4 imágenes por toma):
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
  - REF-37 (Soldados imperiales · hoja de grupo): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-37-soldados-imperiales-v1.png`.
  - REF-57 (Objeto · lanza imperial): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-57-lanza-imperial-v1.png`.
  - REF-12 (Campamento de la hoguera): **por regenerar** (prompt nuevo en «Estado de las hojas»; adjuntar ref-12-campamento-hoguera-v2.png solo como planta (no como luz); ver la ficha).
- **Bloques copiados:** fases `REY-F2`, `SOLDADOS-F1 · a pie, en el campamento`; golpes/poderes `SOLDADOS-G01`, `REY-P02`; escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente»; objetos `biblioteca/objetos/shadow-slave/lanza-imperial.md` «Fragmento para planos».
- **Duración:** 4 s en montaje. Genera el clip más corto que dé el modelo y recorta a 4 s.

**Imagen**
```
Wide shot, low angle: the monster tearing through the soldiers, arrows and spears glancing off its fur. Characters: the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin; imperial soldiers: weathered grown men with short hair and short beards, some with brown wool hoods, fully clothed in ancient-style hardened brown leather cuirasses with skirts of leather strips over faded dark olive green wool tunics, plain brown leather boots, a small bronze badge on the belt, short swords at the hip, standing on foot and holding wooden spears with iron leaf-shaped heads, dismounted. Action: imperial soldiers thrust spears and loose arrows at a huge furred monster in the firelight, the points glancing off its thick matted fur, silhouettes; arrows and blades glancing off the thick matted dirty yellowish-grey fur of a huge monster, no sparks. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: a plain military spear with an ash wood shaft, an iron leaf-shaped head and a strip of dark olive green cloth tied below the head. Light and color: firelight on the front of the monster, black abyss behind it. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
Arrows and spear points glance off the monster's fur as it sweeps through the soldiers; static wide camera, firelight flickering. Keep character designs identical to the reference image.
```

### N.º 42 · `sunny-rey-BD-P2` · 2 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BD-P2-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-02 (Rey de la Montaña · hoja de detalle de cabeza): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-02-rey-de-la-montana-cabeza-v1.png`.
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
- **Bloques copiados:** fases `REY-F2`; golpes/poderes `REY-G05`; escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 2 s en montaje. Genera el clip más corto que dé el modelo y recorta a 2 s.

**Imagen**
```
Close-up, low angle: the huge head lowering, the very wide mouth dripping drool, the moment before the bite. Characters: the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin. Action: the Mountain King lowers its huge head, its very wide mouth of long jagged teeth dripping drool, the moment before it bites, the victim out of frame. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Light and color: firelight from the front. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
The huge head lowers toward the camera, drool stretching in strings, the mouth opening; slow push-in; cut before contact. Keep character designs identical to the reference image.
```

### N.º 43 · `sunny-rey-BD-P3` · 2 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BD-P3-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
  - REF-37 (Soldados imperiales · hoja de grupo): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-37-soldados-imperiales-v1.png`.
  - REF-57 (Objeto · lanza imperial): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-57-lanza-imperial-v1.png`.
- **Bloques copiados:** fases `REY-F2`, `SOLDADOS-F1 · el lancero`; golpes/poderes `REY-G06`; efectos `FX-10` (Sacudida de cámara); escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente»; objetos `biblioteca/objetos/shadow-slave/lanza-imperial.md` «Fragmento para planos».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 2 s en montaje. Genera el clip más corto que dé el modelo y recorta a 2 s.

**Imagen**
```
Medium shot, low angle: a short grey hand closing on a spearman in silhouette and flinging him over the edge. Characters: the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin; an imperial spearman: weathered soldier in a plain brown leather cuirass over a faded dark olive green tunic, gripping a wooden spear with an iron leaf-shaped head. Action: in silhouette against the firelight, one of the Mountain King's short lower arms with grey almost human fingers grabbing an imperial spearman and flinging the figure over a cliff edge into darkness. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: a plain military spear with an ash wood shaft, an iron leaf-shaped head and a strip of dark olive green cloth tied below the head. Effects: camera shake in the direction of the hit. Light and color: silhouette against the abyss. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
The short grey hand closes on the spearman and flings him over the cliff edge into darkness, silhouette only; camera shake. Keep character designs identical to the reference image.
```

### N.º 44 · `sunny-rey-BD-P4` · 3 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BD-P4-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 4 aprobadas; máximo 4 imágenes por toma):
  - REF-12 (Campamento de la hoguera): **por regenerar** (prompt nuevo en «Estado de las hojas»; adjuntar ref-12-campamento-hoguera-v2.png solo como planta (no como luz); ver la ficha).
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
  - REF-08 (Héroe · hoja de vistas, fase 2 sucio y rayado (HEROE-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-08-heroe-f2-v3.png`.
  - REF-13 (Objeto · el carro y sus cuñas): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-13-carro-cunas-v1.png`.
- **Bloques copiados:** fases `REY-F2`, `HEROE-F2`; escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente».
- **Duración:** 3 s.

**Imagen**
```
Wide shot, eye level, static: the platform with fallen figures in shadow, the monster standing at the edge against the abyss, Hero facing it, the cart in the background. Characters: the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin; Hero: strikingly handsome young soldier, athletic lean build, perfect symmetrical features, calm amber-brown eyes, short light-brown hair swept to one side, soot on his right cheek, fully clothed in a plain brown leather cuirass scratched with three parallel gouges and smeared with mud over an ash-stained dark olive green wool tunic, dark brown trousers and leather boots, a short sword on the left hip, no cape. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Light and color: firelight from the front, black behind. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Deriva lenta hacia el Rey (100 % a 103 %).

### N.º 45 · `sunny-rey-BD-P5` · 2 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BD-P5-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (4 de 4 aprobadas; máximo 4 imágenes por toma):
  - REF-08 (Héroe · hoja de vistas, fase 2 sucio y rayado (HEROE-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-08-heroe-f2-v3.png`.
  - REF-21 (Héroe · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-21-heroe-expresiones-v1.png`.
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
  - REF-54 (Objeto · espada corta de Héroe): **aprobada** con nota → `biblioteca/objetos/shadow-slave/referencias/ref-54-espada-corta-heroe-v3.png`.
- **Bloques copiados:** fases `HEROE-F2`, `REY-F2`; golpes/poderes `HEROE-G11`; efectos `FX-02` (Smear); escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente»; objetos `biblioteca/objetos/shadow-slave/espada-corta-heroe.md` «Fragmento para planos».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 2 s en montaje. Genera el clip más corto que dé el modelo y recorta a 2 s.

**Imagen**
```
Medium shot, eye level: Hero slashing at the monster with his short sword. Characters: Hero: strikingly handsome young soldier, athletic lean build, perfect symmetrical features, calm amber-brown eyes, short light-brown hair swept to one side, soot on his right cheek, fully clothed in a plain brown leather cuirass scratched with three parallel gouges and smeared with mud over an ash-stained dark olive green wool tunic, dark brown trousers and leather boots, a short sword on the left hip, no cape; the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin. Action: Hero slashes at a huge monster with his short sword and the blade skids harmlessly across its thick matted yellowish-grey fur, no sparks, not a scratch. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: a well-kept imperial short sword with a polished bright edge, a clean straight bronze crossguard, a new cord-wrapped grip and a round bronze pommel. Effects: smear frames, stretched motion blur shapes along the swing. Light and color: firelight. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
Hero runs in and slashes at the monster, a smear along the blade; the camera tracks with him. Keep character designs identical to the reference image.
```

### N.º 46 · `sunny-rey-BD-P6` · 2 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BD-P6-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
  - REF-54 (Objeto · espada corta de Héroe): **aprobada** con nota → `biblioteca/objetos/shadow-slave/referencias/ref-54-espada-corta-heroe-v3.png`.
  - REF-08 (Héroe · hoja de vistas, fase 2 sucio y rayado (HEROE-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-08-heroe-f2-v3.png`.
- **Bloques copiados:** fases `REY-F2`, `HEROE-F2`; golpes/poderes `REY-P02`, `HEROE-G11`; escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente»; objetos `biblioteca/objetos/shadow-slave/espada-corta-heroe.md` «Fragmento para planos».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 2 s en montaje. Genera el clip más corto que dé el modelo y recorta a 2 s.

**Imagen**
```
Detail shot, eye level: the blade skidding across the dirty yellowish-grey fur without a scratch. Characters: the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin; Hero: strikingly handsome young soldier, athletic lean build, perfect symmetrical features, calm amber-brown eyes, short light-brown hair swept to one side, soot on his right cheek, fully clothed in a plain brown leather cuirass scratched with three parallel gouges and smeared with mud over an ash-stained dark olive green wool tunic, dark brown trousers and leather boots, a short sword on the left hip, no cape. Action: arrows and blades glancing off the thick matted dirty yellowish-grey fur of a huge monster, no sparks; Hero slashes at a huge monster with his short sword and the blade skids harmlessly across its thick matted yellowish-grey fur, no sparks, not a scratch. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: a well-kept imperial short sword with a polished bright edge, a clean straight bronze crossguard, a new cord-wrapped grip and a round bronze pommel. Light and color: dirty ochre. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
The blade skids along the matted fur and slides off without a scratch, no sparks; static close camera. Keep character designs identical to the reference image.
```

### N.º 47 · `sunny-rey-BD-P7` · 2 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BD-P7-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-04 (Sunny · hoja de vistas, fase 2 sin grilletes (SUNNY-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-04-sunny-f2-v3.png`.
  - REF-20 (Sunny · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-20-sunny-expresiones-v1.png`.
- **Bloques copiados:** fases `SUNNY-F2`; golpes/poderes `SUNNY-G03`; efectos `FX-09` (Ojos antes del poder); escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente».
- **Narración / diálogo (storyboard):** N9 (inicio).
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 2 s.

**Imagen**
```
Extreme close-up of Sunny's eyes, eye level: searching for another way out. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, wrists wrapped in dirty cloth strips, soot on his hands and knees. Action: extreme close-up of Sunny's very dark grey eyes, perfectly still and unblinking, reading the scene, slow push-in. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Effects: extreme close-up of the eyes, fast push-in. Light and color: firelight in his eyes. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Empuje rápido de 100 % a 120 % en 2 s.

### N.º 48 · `sunny-rey-BD-P8` · 4 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BD-P8-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (1 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-13 (Objeto · el carro y sus cuñas): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-13-carro-cunas-v1.png`.
  - REF-12 (Campamento de la hoguera): **por regenerar** (prompt nuevo en «Estado de las hojas»; adjuntar ref-12-campamento-hoguera-v2.png solo como planta (no como luz); ver la ficha).
- **Bloques copiados:** escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Fondo limpio».
- **Narración / diálogo (storyboard):** N9.
- **Duración:** 4 s.

**Imagen**
```
Wide point-of-view shot, eye level: the heavy cart parked sideways at the high end of the platform, the main chain tied to it, its rear toward the abyss, two wedges under the rear wheels. Set: an empty night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire, the rock wall bare of plants, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Light and color: firelight behind the cart. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Paneo lento de izquierda a derecha sobre una imagen ancha en 4 s (punto de vista de Sunny).

### N.º 49 · `sunny-rey-BD-P9` · 3 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BD-P9-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (4 de 4 aprobadas; máximo 4 imágenes por toma):
  - REF-08 (Héroe · hoja de vistas, fase 2 sucio y rayado (HEROE-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-08-heroe-f2-v3.png`.
  - REF-21 (Héroe · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-21-heroe-expresiones-v1.png`.
  - REF-04 (Sunny · hoja de vistas, fase 2 sin grilletes (SUNNY-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-04-sunny-f2-v3.png`.
  - REF-20 (Sunny · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-20-sunny-expresiones-v1.png`.
- **Bloques copiados:** fases `HEROE-F2`, `SUNNY-F2`; escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente».
- **Narración / diálogo (storyboard):** N9 (final).
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 3 s.

**Imagen**
```
Medium shot and reverse shot, eye level: Hero meeting Sunny's eyes across the fire and understanding the plan (generate two images: Hero; Sunny). Characters: Hero: strikingly handsome young soldier, athletic lean build, perfect symmetrical features, calm amber-brown eyes, short light-brown hair swept to one side, soot on his right cheek, fully clothed in a plain brown leather cuirass scratched with three parallel gouges and smeared with mud over an ash-stained dark olive green wool tunic, dark brown trousers and leather boots, a short sword on the left hip, no cape; Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, wrists wrapped in dirty cloth strips, soot on his hands and knees. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Light and color: firelight from the side. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Dos imágenes fijas (plano y contraplano), 1,5 s cada una, corte seco entre ellas.


### Bloque E · El lazo (cap. 6) · 12 planos · 12 [VIDEO] · 0 [IMAGEN FIJA]

### N.º 50 · `sunny-rey-BE-P1` · 3 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BE-P1-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-13 (Objeto · el carro y sus cuñas): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-13-carro-cunas-v1.png`.
  - REF-26 (Shifty · hoja de vistas, fase 2 liberado (SHIFTY-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-26-shifty-f2-v3.png`.
  - REF-23 (Erudito (Scholar) · hoja de vistas, fase 2 liberado (ERUDITO-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-23-erudito-f2-v3.png`.
- **Bloques copiados:** fases `SHIFTY-F2`, `ERUDITO-F2`; golpes/poderes `SHIFTY-G01`, `ERUDITO-G01`; escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 3 s en montaje. Genera el clip más corto que dé el modelo y recorta a 3 s.

**Imagen**
```
Detail shot, high angle: only the hands of Shifty and Scholar wrenching the two wooden wedges out from under the rear wheels, no feet in frame. Characters: Shifty: wiry scrawny man, hunched, narrow bony face, crooked nose, small darting light-brown eyes, unevenly shaved mousy-brown hair, patchy stubble, scar through the left eyebrow, fully clothed in a sleeveless mud-brown tunic and ragged dark brown trousers, feet wrapped in cloth rags, wrists wrapped in cloth strips; Scholar: tall, thin, elegant man, unsettlingly handsome long face, pale grey eyes, courteous half smile, dark brown hair with grey temples swept back, short neat stubble, fully clothed in a knee-length slate blue-grey tunic cinched with a cord, ragged dark grey trousers, feet wrapped in cloth rags, wrists wrapped in cloth strips. Action: Shifty and Scholar pull the wooden wedges from under the rear wheels of a heavy cart and shove it with their shoulders, framed from the waist up, firelight; Scholar, a tall thin elegant man, shoves the wooden side of a heavy cart with his shoulder beside a wiry man, framed from the waist up, firelight. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Light and color: orange firelight. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
Two pairs of hands grip the rope handles and wrench the wooden wedges out from under the rear wheels; static camera. Keep character designs identical to the reference image.
```

### N.º 51 · `sunny-rey-BE-P2` · 3 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BE-P2-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-26 (Shifty · hoja de vistas, fase 2 liberado (SHIFTY-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-26-shifty-f2-v3.png`.
  - REF-23 (Erudito (Scholar) · hoja de vistas, fase 2 liberado (ERUDITO-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-23-erudito-f2-v3.png`.
  - REF-13 (Objeto · el carro y sus cuñas): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-13-carro-cunas-v1.png`.
- **Bloques copiados:** fases `SHIFTY-F2`, `ERUDITO-F2`; golpes/poderes `SHIFTY-G01`, `ERUDITO-G01`; escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente».
- **Duración:** 3 s en montaje. Genera el clip más corto que dé el modelo y recorta a 3 s.

**Imagen**
```
Medium shot framed from the waist up, eye level: Shifty and Scholar pushing the heavy cart with their shoulders, it barely moves. Characters: Shifty: wiry scrawny man, hunched, narrow bony face, crooked nose, small darting light-brown eyes, unevenly shaved mousy-brown hair, patchy stubble, scar through the left eyebrow, fully clothed in a sleeveless mud-brown tunic and ragged dark brown trousers, feet wrapped in cloth rags, wrists wrapped in cloth strips; Scholar: tall, thin, elegant man, unsettlingly handsome long face, pale grey eyes, courteous half smile, dark brown hair with grey temples swept back, short neat stubble, fully clothed in a knee-length slate blue-grey tunic cinched with a cord, ragged dark grey trousers, feet wrapped in cloth rags, wrists wrapped in cloth strips. Action: Shifty and Scholar pull the wooden wedges from under the rear wheels of a heavy cart and shove it with their shoulders, framed from the waist up, firelight; Scholar, a tall thin elegant man, shoves the wooden side of a heavy cart with his shoulder beside a wiry man, framed from the waist up, firelight. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Light and color: firelight from the side. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
Both men strain against the cart, it creaks and barely moves; static camera. Keep character designs identical to the reference image.
```

### N.º 52 · `sunny-rey-BE-P3` · 3 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BE-P3-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-53 (Objeto · llave de los grilletes): **aprobada** con nota → `biblioteca/objetos/shadow-slave/referencias/ref-53-llave-grilletes-v1.png`.
  - REF-17 (Objeto · grilletes y cadena): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-17-grilletes-cadena-v1.png`.
  - REF-04 (Sunny · hoja de vistas, fase 2 sin grilletes (SUNNY-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-04-sunny-f2-v3.png`.
- **Bloques copiados:** fases `SUNNY-F2`; escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente»; objetos `biblioteca/objetos/shadow-slave/llave-grilletes.md` «Fragmento para planos», `biblioteca/objetos/shadow-slave/grilletes-cadena.md` «Fragmento para planos».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 3 s en montaje. Genera el clip más corto que dé el modelo y recorta a 3 s.

**Imagen**
```
Detail shot, high angle: Sunny's hands unlocking the shackles on a single motionless wrist lying in shadow. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, wrists wrapped in dirty cloth strips, soot on his hands and knees. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: a short thin black iron rod with a right-angle bent tip and a small ring at the end, used as a key in an iron shackle; heavy iron shackles on both wrists joined by a short thin iron chain, fixed to a long thick iron chain linking the line. Light and color: shadow and firelight. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
Sunny's hands turn the key in a shackle on a motionless wrist in shadow and the shackle opens; static camera. Keep character designs identical to the reference image.
```

### N.º 53 · `sunny-rey-BE-P4` · 3 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BE-P4-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-18 (Objeto · lazo de cadena): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-18-lazo-cadena-v1.png`.
  - REF-17 (Objeto · grilletes y cadena): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-17-grilletes-cadena-v1.png`.
  - REF-04 (Sunny · hoja de vistas, fase 2 sin grilletes (SUNNY-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-04-sunny-f2-v3.png`.
- **Bloques copiados:** fases `SUNNY-F2`; escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente»; objetos `biblioteca/objetos/shadow-slave/lazo-cadena.md` «Fragmento para planos».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 3 s en montaje. Genera el clip más corto que dé el modelo y recorta a 3 s.

**Imagen**
```
Detail shot, eye level: Sunny's hands locking the two shackles around the broken end of the long chain, making a noose. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, wrists wrapped in dirty cloth strips, soot on his hands and knees. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: an iron chain noose locked with two iron shackles, the chain trailing back across the snow to a heavy wooden cart. Light and color: cold iron and firelight. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
He snaps the two shackles shut around the links of the broken chain end, forming a sliding loop; static camera. Keep character designs identical to the reference image.
```

### N.º 54 · `sunny-rey-BE-P5` · 2 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BE-P5-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-08 (Héroe · hoja de vistas, fase 2 sucio y rayado (HEROE-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-08-heroe-f2-v3.png`.
  - REF-21 (Héroe · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-21-heroe-expresiones-v1.png`.
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
- **Bloques copiados:** fases `HEROE-F2`, `REY-F2`; golpes/poderes `HEROE-G05`; efectos `FX-02` (Smear), `FX-03` (Líneas de velocidad); escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente»; objetos `biblioteca/objetos/shadow-slave/espada-corta-heroe.md` «Fragmento para planos».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 2 s en montaje. Genera el clip más corto que dé el modelo y recorta a 2 s.

**Imagen**
```
Medium shot, eye level: Hero slipping between the four arms of the monster and rolling across the snow. Characters: Hero: strikingly handsome young soldier, athletic lean build, perfect symmetrical features, calm amber-brown eyes, short light-brown hair swept to one side, soot on his right cheek, fully clothed in a plain brown leather cuirass scratched with three parallel gouges and smeared with mud over an ash-stained dark olive green wool tunic, dark brown trousers and leather boots, a short sword on the left hip, no cape; the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin. Action: Hero slips between the four swinging arms of a huge furred monster, rolls across the snow and lands back on his feet, short sword in hand, speed lines. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: a well-kept imperial short sword with a polished bright edge, a clean straight bronze crossguard, a new cord-wrapped grip and a round bronze pommel. Effects: smear frames, stretched motion blur shapes along the swing; anime speed lines streaking past the subject. Light and color: firelight. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
Hero ducks between the swinging arms and rolls across the snow, claws slicing the air above him, smear and speed lines; the camera follows him. Keep character designs identical to the reference image.
```

### N.º 55 · `sunny-rey-BE-P6` · 2 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BE-P6-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-08 (Héroe · hoja de vistas, fase 2 sucio y rayado (HEROE-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-08-heroe-f2-v3.png`.
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
- **Bloques copiados:** fases `HEROE-F2`, `REY-F2`; golpes/poderes `HEROE-G05`; efectos `FX-10` (Sacudida de cámara); escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente».
- **Duración:** 2 s en montaje. Genera el clip más corto que dé el modelo y recorta a 2 s.

**Imagen**
```
Wide shot, eye level: Hero knocked flying by a blow and landing back on his feet. Characters: Hero: strikingly handsome young soldier, athletic lean build, perfect symmetrical features, calm amber-brown eyes, short light-brown hair swept to one side, soot on his right cheek, fully clothed in a plain brown leather cuirass scratched with three parallel gouges and smeared with mud over an ash-stained dark olive green wool tunic, dark brown trousers and leather boots, a short sword on the left hip, no cape; the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin. Action: Hero slips between the four swinging arms of a huge furred monster, rolls across the snow and lands back on his feet, short sword in hand, speed lines. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Effects: camera shake in the direction of the hit. Light and color: firelight. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
A sweeping arm knocks Hero through the air, he twists and lands on his feet in a spray of snow; camera shake on the hit. Keep character designs identical to the reference image.
```

### N.º 56 · `sunny-rey-BE-P7` · 2 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BE-P7-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-08 (Héroe · hoja de vistas, fase 2 sucio y rayado (HEROE-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-08-heroe-f2-v3.png`.
  - REF-21 (Héroe · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-21-heroe-expresiones-v1.png`.
  - REF-12 (Campamento de la hoguera): **por regenerar** (prompt nuevo en «Estado de las hojas»; adjuntar ref-12-campamento-hoguera-v2.png solo como planta (no como luz); ver la ficha).
- **Bloques copiados:** fases `HEROE-F2`; golpes/poderes `HEROE-G06`; efectos `FX-11` (Estela de brasas); escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente» + `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Tizón»; objetos `biblioteca/objetos/shadow-slave/espada-corta-heroe.md` «Fragmento para planos».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 2 s en montaje. Genera el clip más corto que dé el modelo y recorta a 2 s.

**Imagen**
```
Medium shot, eye level: Hero pulling a burning brand from the bonfire and hurling it at the monster, shouting at it to face him. Characters: Hero: strikingly handsome young soldier, athletic lean build, perfect symmetrical features, calm amber-brown eyes, short light-brown hair swept to one side, soot on his right cheek, fully clothed in a plain brown leather cuirass scratched with three parallel gouges and smeared with mud over an ash-stained dark olive green wool tunic, dark brown trousers and leather boots, a short sword on the left hip, no cape. Action: Hero hurls a burning brand from the campfire at a huge furred monster, shouting, the brand spinning through the air with a trail of glowing embers. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight; a thick burning branch pulled from a bonfire, glowing embers and a short flame at its tip. Objects: a well-kept imperial short sword with a polished bright edge, a clean straight bronze crossguard, a new cord-wrapped grip and a round bronze pommel. Effects: a burning brand spinning through the air, leaving a trail of glowing embers. Light and color: orange embers. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
Hero yanks the burning brand from the fire and hurls it, shouting, the brand spinning away with a trail of embers; the camera tracks the throw. Keep character designs identical to the reference image.
```

### N.º 57 · `sunny-rey-BE-P8` · 2 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BE-P8-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-02 (Rey de la Montaña · hoja de detalle de cabeza): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-02-rey-de-la-montana-cabeza-v1.png`.
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
- **Bloques copiados:** fases `REY-F2`; golpes/poderes `REY-G02`; efectos `SS-FX-02` (Ojos del Rey en la oscuridad); escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 2 s en montaje. Genera el clip más corto que dé el modelo y recorta a 2 s.

**Imagen**
```
Close-up, low angle: the monster snapping its head toward the shout, the five eyes not moving. Characters: the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin. Action: the blind Mountain King snapping its head toward a sound, five milky white eyes unfocused and unmoving. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Effects: five milky pupil-less eyes glowing pale in the darkness. Light and color: embers in the fur. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
The head snaps toward the sound before the body moves, the five milky eyes stay fixed and unfocused; quick reframe with the turn. Keep character designs identical to the reference image.
```

### N.º 58 · `sunny-rey-BE-P9` · 3 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BE-P9-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-04 (Sunny · hoja de vistas, fase 2 sin grilletes (SUNNY-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-04-sunny-f2-v3.png`.
  - REF-20 (Sunny · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-20-sunny-expresiones-v1.png`.
  - REF-18 (Objeto · lazo de cadena): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-18-lazo-cadena-v1.png`.
- **Bloques copiados:** fases `SUNNY-F2`; golpes/poderes `SUNNY-G07`; efectos `FX-03` (Líneas de velocidad); escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente»; objetos `biblioteca/objetos/shadow-slave/lazo-cadena.md` «Fragmento para planos».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 3 s en montaje. Genera el clip más corto que dé el modelo y recorta a 3 s.

**Imagen**
```
Medium shot framed from the knees up, low angle: from a distance, Sunny swinging the chain noose over his head. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, wrists wrapped in dirty cloth strips, soot on his hands and knees. Action: Sunny swings a heavy iron chain loop and casts it like a fisherman casting a net toward a huge furred monster, the loop falling over the monster's neck, framed from the knees up, campfire and snow. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: an iron chain noose locked with two iron shackles, the chain trailing back across the snow to a heavy wooden cart. Effects: anime speed lines streaking past the subject. Light and color: fire behind him. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
Sunny whirls the chain noose over his head faster and faster, the links whistling, speed lines; the camera follows him slightly. Keep character designs identical to the reference image.
```

### N.º 59 · `sunny-rey-BE-P10` · 2 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BE-P10-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-18 (Objeto · lazo de cadena): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-18-lazo-cadena-v1.png`.
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
  - REF-04 (Sunny · hoja de vistas, fase 2 sin grilletes (SUNNY-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-04-sunny-f2-v3.png`.
- **Bloques copiados:** fases `REY-F2`, `SUNNY-F2`; golpes/poderes `SUNNY-G07`, `REY-G09`; efectos `FX-03` (Líneas de velocidad); escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente»; objetos `biblioteca/objetos/shadow-slave/lazo-cadena.md` «Fragmento para planos».
- **Duración:** 2 s en montaje. Genera el clip más corto que dé el modelo y recorta a 2 s.

**Imagen**
```
Wide shot, eye level: the chain noose flying in an arc like a fisherman's net toward the monster's ankle, the monster jerking back at the last moment, Sunny small in the distance. Characters: the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin; Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, wrists wrapped in dirty cloth strips, soot on his hands and knees. Action: Sunny swings a heavy iron chain loop and casts it like a fisherman casting a net toward a huge furred monster, the loop falling over the monster's neck, framed from the knees up, campfire and snow; the Mountain King jerks back at the last moment and a thrown iron chain loop drops over its neck instead of its ankle. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: an iron chain noose locked with two iron shackles, the chain trailing back across the snow to a heavy wooden cart. Effects: anime speed lines streaking past the subject. Light and color: firelight. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
The noose sails through the air in a long arc, the monster steps back at the last instant; the camera follows the noose. Keep character designs identical to the reference image.
```

### N.º 60 · `sunny-rey-BE-P11` · 1 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BE-P11-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
  - REF-18 (Objeto · lazo de cadena): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-18-lazo-cadena-v1.png`.
- **Bloques copiados:** fases `REY-F2 + lazo y quemadura (desde el lazo, cap. 6)`; golpes/poderes `SUNNY-G07`; efectos `FX-01` (Impact frame) **en edición, no va en el prompt**, `FX-12` (Cadena que se tensa); escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente»; objetos `biblioteca/objetos/shadow-slave/lazo-cadena.md` «Fragmento para planos».
- **FX-01:** la imagen y el video van **en color**. El impact frame en blanco y negro lo pone el editor sobre el cuadro de contacto.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 1 s en montaje. Genera el clip más corto que dé el modelo y recorta a 1 s.

**Imagen**
```
Medium shot, low angle: the chain noose dropping over the monster's neck and pulling tight. Characters: the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin, an iron chain loop with closed iron shackles tight around its neck, a scorched patch in the fur of its chest. Action: Sunny swings a heavy iron chain loop and casts it like a fisherman casting a net toward a huge furred monster, the loop falling over the monster's neck, framed from the knees up, campfire and snow. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: an iron chain noose locked with two iron shackles, the chain trailing back across the snow to a heavy wooden cart. Effects: a heavy iron chain snapping taut, links vibrating, frost shaking off them. Light and color: full color, firelight from below against the black abyss. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
The loop drops over the neck and cinches tight, the chain snaps taut and vibrates, full color throughout; sharp camera jolt. Keep character designs identical to the reference image.
```

### N.º 61 · `sunny-rey-BE-P12` · 4 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BE-P12-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (4 de 4 aprobadas; máximo 4 imágenes por toma):
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
  - REF-26 (Shifty · hoja de vistas, fase 2 liberado (SHIFTY-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-26-shifty-f2-v3.png`.
  - REF-23 (Erudito (Scholar) · hoja de vistas, fase 2 liberado (ERUDITO-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-23-erudito-f2-v3.png`.
  - REF-18 (Objeto · lazo de cadena): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-18-lazo-cadena-v1.png`.
- **No se adjuntan** (máximo 4; van descritas en el texto del prompt): REF-13 (Objeto · el carro y sus cuñas).
- **Bloques copiados:** fases `REY-F2 + lazo y quemadura (desde el lazo, cap. 6)`, `SHIFTY-F2`, `ERUDITO-F2`; golpes/poderes `REY-G10`; escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente»; objetos `biblioteca/objetos/shadow-slave/lazo-cadena.md` «Fragmento para planos».
- **Duración:** 4 s en montaje. Genera el clip más corto que dé el modelo y recorta a 4 s.

**Imagen**
```
Wide shot, eye level: the monster clawing clumsily at the chain around its neck, Shifty and Scholar straining at the cart, which barely moves. Characters: the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin, an iron chain loop with closed iron shackles tight around its neck, a scorched patch in the fur of its chest; Shifty: wiry scrawny man, hunched, narrow bony face, crooked nose, small darting light-brown eyes, unevenly shaved mousy-brown hair, patchy stubble, scar through the left eyebrow, fully clothed in a sleeveless mud-brown tunic and ragged dark brown trousers, feet wrapped in cloth rags, wrists wrapped in cloth strips; Scholar: tall, thin, elegant man, unsettlingly handsome long face, pale grey eyes, courteous half smile, dark brown hair with grey temples swept back, short neat stubble, fully clothed in a knee-length slate blue-grey tunic cinched with a cord, ragged dark grey trousers, feet wrapped in cloth rags, wrists wrapped in cloth strips. Action: the Mountain King clawing clumsily at an iron chain tight around its neck, its long bone claws too crude to grip the links, then dragged over a cliff edge like a rag doll. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: an iron chain noose locked with two iron shackles, the chain trailing back across the snow to a heavy wooden cart. Light and color: firelight from the front, abyss behind. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
The monster scrapes at the chain with its long claws and cannot grip it, the cart behind creaks an inch forward; static wide camera. Keep character designs identical to the reference image.
```


### Bloque F · El carro (cap. 7) · 11 planos · 8 [VIDEO] · 3 [IMAGEN FIJA]

### N.º 62 · `sunny-rey-BF-P1` · 3 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BF-P1-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (1 de 1 aprobadas; máximo 4 imágenes por toma):
  - REF-13 (Objeto · el carro y sus cuñas): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-13-carro-cunas-v1.png`.
- **Bloques copiados:** escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Fondo limpio».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 3 s en montaje. Genera el clip más corto que dé el modelo y recorta a 3 s.

**Imagen**
```
Detail shot, eye level: the iron-rimmed cart wheels creaking and turning very slowly in the snow. Set: an empty night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire, the rock wall bare of plants, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Light and color: firelight. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
The heavy wheels creak and turn a few centimeters at a time, snow packing under the rims; static camera. Keep character designs identical to the reference image.
```

### N.º 63 · `sunny-rey-BF-P2` · 2 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BF-P2-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-08 (Héroe · hoja de vistas, fase 2 sucio y rayado (HEROE-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-08-heroe-f2-v3.png`.
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
- **Bloques copiados:** fases `HEROE-F2`, `REY-F2 + lazo y quemadura (desde el lazo, cap. 6)`; golpes/poderes `HEROE-G07`; efectos `FX-03` (Líneas de velocidad), `FX-10` (Sacudida de cámara); escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 2 s en montaje. Genera el clip más corto que dé el modelo y recorta a 2 s.

**Imagen**
```
Medium shot, low angle: Hero slamming his shoulder into one short leg of the monster, it staggers but does not fall. Characters: Hero: strikingly handsome young soldier, athletic lean build, perfect symmetrical features, calm amber-brown eyes, short light-brown hair swept to one side, soot on his right cheek, fully clothed in a plain brown leather cuirass scratched with three parallel gouges and smeared with mud over an ash-stained dark olive green wool tunic, dark brown trousers and leather boots, a short sword on the left hip, no cape; the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin, an iron chain loop with closed iron shackles tight around its neck, a scorched patch in the fur of its chest. Action: Hero slams his shoulder into one short thick leg of a huge furred monster to knock it off balance, snow bursting, speed lines. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Effects: anime speed lines streaking past the subject; camera shake in the direction of the hit. Light and color: firelight. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
Hero charges and slams into the leg, snow bursts, the monster staggers; speed lines and camera shake on impact. Keep character designs identical to the reference image.
```

### N.º 64 · `sunny-rey-BF-P3` · 3 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BF-P3-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (1 de 1 aprobadas; máximo 4 imágenes por toma):
  - REF-13 (Objeto · el carro y sus cuñas): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-13-carro-cunas-v1.png`.
- **Bloques copiados:** escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Fondo limpio»; objetos `biblioteca/objetos/shadow-slave/carro-cunas.md` «Fragmento · balanceado».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 3 s en montaje. Genera el clip más corto que dé el modelo y recorta a 3 s.

**Imagen**
```
Detail shot, eye level: the rear wheels rolling off the edge, the cart left teetering over the abyss. Set: an empty night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire, the rock wall bare of plants, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: the heavy wooden cart tipping backward over the edge of a black abyss, its rear wheels hanging in the void. Light and color: black of the abyss. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
The rear wheels slip over the edge and the cart tips back and rocks, balanced over the void; static camera. Keep character designs identical to the reference image.
```

### N.º 65 · `sunny-rey-BF-P4` · 2 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BF-P4-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-26 (Shifty · hoja de vistas, fase 2 liberado (SHIFTY-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-26-shifty-f2-v3.png`.
  - REF-23 (Erudito (Scholar) · hoja de vistas, fase 2 liberado (ERUDITO-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-23-erudito-f2-v3.png`.
  - REF-13 (Objeto · el carro y sus cuñas): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-13-carro-cunas-v1.png`.
- **Bloques copiados:** fases `SHIFTY-F2`, `ERUDITO-F2`; escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente».
- **Duración:** 2 s en montaje. Genera el clip más corto que dé el modelo y recorta a 2 s.

**Imagen**
```
Medium shot, eye level: Shifty and Scholar falling to the ground beside the cart. Characters: Shifty: wiry scrawny man, hunched, narrow bony face, crooked nose, small darting light-brown eyes, unevenly shaved mousy-brown hair, patchy stubble, scar through the left eyebrow, fully clothed in a sleeveless mud-brown tunic and ragged dark brown trousers, feet wrapped in cloth rags, wrists wrapped in cloth strips; Scholar: tall, thin, elegant man, unsettlingly handsome long face, pale grey eyes, courteous half smile, dark brown hair with grey temples swept back, short neat stubble, fully clothed in a knee-length slate blue-grey tunic cinched with a cord, ragged dark grey trousers, feet wrapped in cloth rags, wrists wrapped in cloth strips. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Light and color: firelight. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
The cart lurches and both men lose their footing and fall into the snow beside it; handheld camera. Keep character designs identical to the reference image.
```

### N.º 66 · `sunny-rey-BF-P5` · 3 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BF-P5-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-04 (Sunny · hoja de vistas, fase 2 sin grilletes (SUNNY-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-04-sunny-f2-v3.png`.
  - REF-20 (Sunny · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-20-sunny-expresiones-v1.png`.
  - REF-13 (Objeto · el carro y sus cuñas): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-13-carro-cunas-v1.png`.
- **Bloques copiados:** fases `SUNNY-F2`; golpes/poderes `SUNNY-G08`; escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Con gente».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 3 s.

**Imagen**
```
Close-up, low angle: Sunny alone pressing his shoulder against the wood of the cart, face clenched. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, wrists wrapped in dirty cloth strips, soot on his hands and knees. Action: close-up of Sunny pressing his shoulder against the wooden side of a heavy cart teetering on a cliff edge, teeth clenched, the rear wheel turning over empty darkness, no feet in frame. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Light and color: firelight from the side. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija, medio segundo de silencio. Empuje imperceptible (100 % a 103 %).

### N.º 67 · `sunny-rey-BF-P6` · 1 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BF-P6-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (1 de 1 aprobadas; máximo 4 imágenes por toma):
  - REF-13 (Objeto · el carro y sus cuñas): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-13-carro-cunas-v1.png`.
- **Bloques copiados:** golpes/poderes `SUNNY-G08`; efectos `FX-01` (Impact frame) **en edición, no va en el prompt**; escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Fondo limpio»; objetos `biblioteca/objetos/shadow-slave/carro-cunas.md` «Fragmento · balanceado».
- **FX-01:** la imagen y el video van **en color**. El impact frame en blanco y negro lo pone el editor sobre el cuadro de contacto.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 1 s en montaje. Genera el clip más corto que dé el modelo y recorta a 1 s.

**Imagen**
```
Detail shot, eye level: the rear wheel turning over the edge, the cart giving way. Action: close-up of Sunny pressing his shoulder against the wooden side of a heavy cart teetering on a cliff edge, teeth clenched, the rear wheel turning over empty darkness, no feet in frame. Set: an empty night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire, the rock wall bare of plants, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight. Objects: the heavy wooden cart tipping backward over the edge of a black abyss, its rear wheels hanging in the void. Light and color: full color, firelight on the wheel against the black of the abyss. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
The rear wheel rolls over the edge and the whole cart tips past the point of balance, full color throughout; sharp camera jolt. Keep character designs identical to the reference image.
```

### N.º 68 · `sunny-rey-BF-P7` · 3 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BF-P7-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-13 (Objeto · el carro y sus cuñas): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-13-carro-cunas-v1.png`.
  - REF-46 (Montaña negra): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-46-montana-negra-v1.png`.
- **Bloques copiados:** efectos `FX-03` (Líneas de velocidad), `FX-06` (Escombros en cubos); escenario `biblioteca/escenarios/shadow-slave/montana-negra.md` «Fondo limpio»; objetos `biblioteca/objetos/shadow-slave/carro-cunas.md` «Fragmento · balanceado».
- **Duración:** 3 s en montaje. Genera el clip más corto que dé el modelo y recorta a 3 s.

**Imagen**
```
Wide shot, high angle: the cart falling into the void dragging the chain behind it. Set: a lone jagged black mountain with a sharp crooked peak and three smaller teeth on the right ridge, black basalt and snow, night sky, cold moonlight. Objects: the heavy wooden cart tipping backward over the edge of a black abyss, its rear wheels hanging in the void. Effects: anime speed lines streaking past the subject; debris breaking into angular cube-shaped chunks of ice and rock. Light and color: black and moonlight. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
The cart tumbles into the dark void, the chain whipping after it, splinters breaking into cube-shaped chunks; the camera drops with it. Keep character designs identical to the reference image.
```

### N.º 69 · `sunny-rey-BF-P8` · 2 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BF-P8-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-02 (Rey de la Montaña · hoja de detalle de cabeza): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-02-rey-de-la-montana-cabeza-v1.png`.
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
- **Bloques copiados:** fases `REY-F2 + lazo y quemadura (desde el lazo, cap. 6)`; golpes/poderes `REY-G02`; efectos `SS-FX-02` (Ojos del Rey en la oscuridad); escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Fondo limpio · tras la masacre».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 2 s en montaje. Genera el clip más corto que dé el modelo y recorta a 2 s.

**Imagen**
```
Close-up, eye level: the monster turning its head toward the noise of the falling cart. Characters: the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin, an iron chain loop with closed iron shackles tight around its neck, a scorched patch in the fur of its chest. Action: the blind Mountain King snapping its head toward a sound, five milky white eyes unfocused and unmoving. Set: the empty mountain camp at night after an attack, the great bonfire still burning, trampled snow kept clean and white with no stains and no red anywhere on the ground or the benches, a dozen long low dark mounds the size of a lying person half buried in the snow, scattered across the whole platform and clustered at the edges of the firelight, each one a clear dark silhouette against the lit snow, shapeless with nothing showing, the high end of the clearing empty where a cart stood, no tents, deep shadows. Effects: five milky pupil-less eyes glowing pale in the darkness. Light and color: firelight from the front. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
The head snaps toward the sound, the five milky eyes stay fixed; quick reframe with the turn. Keep character designs identical to the reference image.
```

### N.º 70 · `sunny-rey-BF-P9` · 2 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BF-P9-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
  - REF-18 (Objeto · lazo de cadena): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-18-lazo-cadena-v1.png`.
- **Bloques copiados:** fases `REY-F2 + lazo y quemadura (desde el lazo, cap. 6)`; golpes/poderes `REY-G10`; efectos `FX-12` (Cadena que se tensa), `FX-03` (Líneas de velocidad), `FX-06` (Escombros en cubos), `FX-10` (Sacudida de cámara); escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Fondo limpio · tras la masacre»; objetos `biblioteca/objetos/shadow-slave/lazo-cadena.md` «Fragmento para planos».
- **Duración:** 2 s en montaje. Genera el clip más corto que dé el modelo y recorta a 2 s.

**Imagen**
```
Wide shot, eye level: the chain snapping tight and dragging the monster over the edge like a rag doll, silhouette against the abyss. Characters: the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin, an iron chain loop with closed iron shackles tight around its neck, a scorched patch in the fur of its chest. Action: the Mountain King clawing clumsily at an iron chain tight around its neck, its long bone claws too crude to grip the links, then dragged over a cliff edge like a rag doll. Set: the empty mountain camp at night after an attack, the great bonfire still burning, trampled snow kept clean and white with no stains and no red anywhere on the ground or the benches, a dozen long low dark mounds the size of a lying person half buried in the snow, scattered across the whole platform and clustered at the edges of the firelight, each one a clear dark silhouette against the lit snow, shapeless with nothing showing, the high end of the clearing empty where a cart stood, no tents, deep shadows. Objects: an iron chain noose locked with two iron shackles, the chain trailing back across the snow to a heavy wooden cart. Effects: a heavy iron chain snapping taut, links vibrating, frost shaking off them; anime speed lines streaking past the subject; debris breaking into angular cube-shaped chunks of ice and rock; camera shake in the direction of the hit. Light and color: silhouette against the abyss. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
The chain snaps taut and yanks the monster off its feet and over the edge, rock and ice breaking into cubes; speed lines and camera shake. Keep character designs identical to the reference image.
```

### N.º 71 · `sunny-rey-BF-P10` · 4 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BF-P10-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (4 de 4 aprobadas; máximo 4 imágenes por toma):
  - REF-49 (Campamento · tras la masacre): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-49-campamento-hoguera-tras-masacre-v6.png`.
  - REF-04 (Sunny · hoja de vistas, fase 2 sin grilletes (SUNNY-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-04-sunny-f2-v3.png`.
  - REF-08 (Héroe · hoja de vistas, fase 2 sucio y rayado (HEROE-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-08-heroe-f2-v3.png`.
  - REF-26 (Shifty · hoja de vistas, fase 2 liberado (SHIFTY-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-26-shifty-f2-v3.png`.
- **No se adjuntan** (máximo 4; van descritas en el texto del prompt): REF-23 (Erudito (Scholar) · hoja de vistas, fase 2 liberado (ERUDITO-F2)).
- **No cabe:** REF-23 es un personaje con nombre que se queda sin ficha adjunta. Propuesta pendiente de consulta: una lámina combinada (ver «Pendientes que no son de este puesto»). No se ha añadido.
- **Bloques copiados:** fases `SUNNY-F2`, `HEROE-F2`, `SHIFTY-F2`, `ERUDITO-F2`; escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Fondo limpio · tras la masacre».
- **Narración / diálogo (storyboard):** H1, N10 (inicio).
- **Duración:** 4 s.

**Imagen**
```
Wide shot, eye level, static: the four survivors at the edge, framed from the knees up, silhouetted against the abyss, Hero's armor dirty and scratched. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, wrists wrapped in dirty cloth strips, soot on his hands and knees; Hero: strikingly handsome young soldier, athletic lean build, perfect symmetrical features, calm amber-brown eyes, short light-brown hair swept to one side, soot on his right cheek, fully clothed in a plain brown leather cuirass scratched with three parallel gouges and smeared with mud over an ash-stained dark olive green wool tunic, dark brown trousers and leather boots, a short sword on the left hip, no cape; Shifty: wiry scrawny man, hunched, narrow bony face, crooked nose, small darting light-brown eyes, unevenly shaved mousy-brown hair, patchy stubble, scar through the left eyebrow, fully clothed in a sleeveless mud-brown tunic and ragged dark brown trousers, feet wrapped in cloth rags, wrists wrapped in cloth strips; Scholar: tall, thin, elegant man, unsettlingly handsome long face, pale grey eyes, courteous half smile, dark brown hair with grey temples swept back, short neat stubble, fully clothed in a knee-length slate blue-grey tunic cinched with a cord, ragged dark grey trousers, feet wrapped in cloth rags, wrists wrapped in cloth strips. Set: the empty mountain camp at night after an attack, the great bonfire still burning, trampled snow kept clean and white with no stains and no red anywhere on the ground or the benches, a dozen long low dark mounds the size of a lying person half buried in the snow, scattered across the whole platform and clustered at the edges of the firelight, each one a clear dark silhouette against the lit snow, shapeless with nothing showing, the high end of the clearing empty where a cart stood, no tents, deep shadows. Light and color: bonfire behind them, black abyss in front. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Deriva lenta hacia el borde (100 % a 103 %).

### N.º 72 · `sunny-rey-BF-P11` · 3 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BF-P11-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-04 (Sunny · hoja de vistas, fase 2 sin grilletes (SUNNY-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-04-sunny-f2-v3.png`.
  - REF-20 (Sunny · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-20-sunny-expresiones-v1.png`.
- **Bloques copiados:** fases `SUNNY-F2`; escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Fondo limpio · tras la masacre».
- **Narración / diálogo (storyboard):** N10.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 3 s.

**Imagen**
```
Close-up, eye level: Sunny waiting for a message that does not come, empty air in front of him, no runes. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, wrists wrapped in dirty cloth strips, soot on his hands and knees. Set: the empty mountain camp at night after an attack, the great bonfire still burning, trampled snow kept clean and white with no stains and no red anywhere on the ground or the benches, a dozen long low dark mounds the size of a lying person half buried in the snow, scattered across the whole platform and clustered at the edges of the firelight, each one a clear dark silhouette against the lit snow, shapeless with nothing showing, the high end of the clearing empty where a cart stood, no tents, deep shadows. Light and color: low firelight. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Empuje lento de 100 % a 108 % en 3 s. Fundido de salida.


### Respiro · Después de la caída (caps. 8–9) · 10 planos · 2 [VIDEO] · 8 [IMAGEN FIJA]

### N.º 73 · `sunny-rey-BR-P1` · 4 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BR-P1-v1.png` (o `sunny-rey-BR-P1-v1b.png` si usa la variante) (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-49 (Campamento · tras la masacre): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-49-campamento-hoguera-tras-masacre-v6.png`.
  - REF-35 (Veterano del látigo · hoja de vistas): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-35-veterano-latigo-v1.png`.
  - REF-56 (Objeto · espada rota del veterano): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-56-espada-rota-v5.png`.
- **Bloques copiados:** fases `VETERANO-F2`; escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Fondo limpio · tras la masacre»; objetos `biblioteca/objetos/shadow-slave/espada-rota.md` «Fragmento para planos».
- **Duración:** 4 s.

**Imagen** · v1 · **Posible rechazo del filtro (2026-11-29).** Se deja como está; si Higgsfield lo bloquea, usa la variante segura v1b de debajo.
```
Wide shot, eye level, static: the platform after the attack, still shapes out of focus in deep shadow or under snow, the dying veteran officer lying in silhouette beside his broken sword. Characters: the dark silhouette of a burly grey-haired soldier lying motionless on his side in the trampled snow at night, fully clothed in a worn brown leather cuirass and a faded dark olive green tunic, no cloak, his face turned away from camera, his legs out of frame, backlit only by a distant campfire, nothing graphic. Set: the empty mountain camp at night after an attack, the great bonfire still burning, trampled snow kept clean and white with no stains and no red anywhere on the ground or the benches, a dozen long low dark mounds the size of a lying person half buried in the snow, scattered across the whole platform and clustered at the edges of the firelight, each one a clear dark silhouette against the lit snow, shapeless with nothing showing, the high end of the clearing empty where a cart stood, no tents, deep shadows. Objects: a broken imperial short sword snapped a hand's length above the bronze crossguard, a jagged bright break edge, lying in the trampled snow. Light and color: bonfire light, dancing shadows. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen · variante segura v1b** (archivo `sunny-rey-BR-P1-v1b.png`): la misma escena, con el lenguaje suavizado. Violencia sugerida, nunca explícita.
```
Wide shot, eye level, static: the platform after the attack, still shapes out of focus in deep shadow or under snow, the veteran officer lying motionless in silhouette beside his broken sword. Characters: the dark silhouette of a burly grey-haired soldier lying motionless on his side in the trampled snow at night, fully clothed in a worn brown leather cuirass and a faded dark olive green tunic, no cloak, his face turned away from camera, his legs out of frame, backlit only by a distant campfire, nothing graphic. Set: the empty mountain camp at night after an attack, the great bonfire still burning, trampled snow kept clean and white with no stains and no red anywhere on the ground or the benches, a dozen long low dark mounds the size of a lying person half buried in the snow, scattered across the whole platform and clustered at the edges of the firelight, each one a clear dark silhouette against the lit snow, shapeless with nothing showing, the high end of the clearing empty where a cart stood, no tents, deep shadows. Objects: a broken imperial short sword snapped a hand's length above the bronze crossguard, a jagged bright break edge, lying in the trampled snow. Light and color: bonfire light, dancing shadows. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Parpadeo de la hoguera y sombras que bailan en edición.

### N.º 74 · `sunny-rey-BR-P2` · 3 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BR-P2-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-04 (Sunny · hoja de vistas, fase 2 sin grilletes (SUNNY-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-04-sunny-f2-v3.png`.
  - REF-20 (Sunny · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-20-sunny-expresiones-v1.png`.
  - REF-56 (Objeto · espada rota del veterano): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-56-espada-rota-v5.png`.
- **Bloques copiados:** fases `SUNNY-F2`; golpes/poderes `SUNNY-G09`; escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Fondo limpio · tras la masacre»; objetos `biblioteca/objetos/shadow-slave/espada-rota.md` «Variante · en la mano de Sunny».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 3 s.

**Imagen**
```
Close-up, eye level: Sunny holding the broken sword fragment, deciding. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, wrists wrapped in dirty cloth strips, soot on his hands and knees. Action: Sunny's cold, empty face lit by a campfire, a broken sword fragment dropping from his hand into the snow, the man beside him out of frame. Set: the empty mountain camp at night after an attack, the great bonfire still burning, trampled snow kept clean and white with no stains and no red anywhere on the ground or the benches, a dozen long low dark mounds the size of a lying person half buried in the snow, scattered across the whole platform and clustered at the edges of the firelight, each one a clear dark silhouette against the lit snow, shapeless with nothing showing, the high end of the clearing empty where a cart stood, no tents, deep shadows. Objects: a broken imperial short sword snapped a hand's length above the bronze crossguard, a jagged bright break edge, gripped low at his side in a thin hand. Light and color: firelight from the side. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Empuje lento de 100 % a 106 % en 3 s.

### N.º 75 · `sunny-rey-BR-P3` · 2 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BR-P3-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-04 (Sunny · hoja de vistas, fase 2 sin grilletes (SUNNY-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-04-sunny-f2-v3.png`.
  - REF-20 (Sunny · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-20-sunny-expresiones-v1.png`.
  - REF-56 (Objeto · espada rota del veterano): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-56-espada-rota-v5.png`.
- **Bloques copiados:** fases `SUNNY-F2`; golpes/poderes `SUNNY-G09`; escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Fondo limpio · tras la masacre»; objetos `biblioteca/objetos/shadow-slave/espada-rota.md` «Fragmento para planos».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 2 s.

**Imagen**
```
Close-up, eye level: only Sunny's cold empty face, the act out of frame, the blade fragment dropping into the snow (generate two images: the face; the fragment in the snow). Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, wrists wrapped in dirty cloth strips, soot on his hands and knees. Action: Sunny's cold, empty face lit by a campfire, a broken sword fragment dropping from his hand into the snow, the man beside him out of frame. Set: the empty mountain camp at night after an attack, the great bonfire still burning, trampled snow kept clean and white with no stains and no red anywhere on the ground or the benches, a dozen long low dark mounds the size of a lying person half buried in the snow, scattered across the whole platform and clustered at the edges of the firelight, each one a clear dark silhouette against the lit snow, shapeless with nothing showing, the high end of the clearing empty where a cart stood, no tents, deep shadows. Objects: a broken imperial short sword snapped a hand's length above the bronze crossguard, a jagged bright break edge, lying in the trampled snow. Light and color: firelight. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Dos imágenes fijas: la cara (1,2 s) y el trozo en la nieve (0,8 s), corte seco con el sonido.

### N.º 76 · `sunny-rey-BR-P4` · 5 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BR-P4-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (1 de 1 aprobadas; máximo 4 imágenes por toma):
  - REF-04 (Sunny · hoja de vistas, fase 2 sin grilletes (SUNNY-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-04-sunny-f2-v3.png`.
- **Bloques copiados:** fases `SUNNY-F2`; efectos `SS-FX-03` (Mensaje del Hechizo); escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Fondo limpio · tras la masacre».
- **Narración / diálogo (storyboard):** H6.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 5 s.

**Imagen**
```
Medium shot, eye level: glowing runes hanging in the air in front of Sunny. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, wrists wrapped in dirty cloth strips, soot on his hands and knees. Set: the empty mountain camp at night after an attack, the great bonfire still burning, trampled snow kept clean and white with no stains and no red anywhere on the ground or the benches, a dozen long low dark mounds the size of a lying person half buried in the snow, scattered across the whole platform and clustered at the edges of the firelight, each one a clear dark silhouette against the lit snow, shapeless with nothing showing, the high end of the clearing empty where a cart stood, no tents, deep shadows. Effects: glowing ancient runes hanging in the air, faint silver light, an unknown alphabet. Light and color: silver light of the runes. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Runas con fundido de entrada y brillo pulsante.

### N.º 77 · `sunny-rey-BR-P5` · 3 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BR-P5-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-19 (Objeto · Campana de Plata): **aprobada** con nota → `biblioteca/objetos/shadow-slave/referencias/ref-19-campana-plata-v1.png`.
  - REF-04 (Sunny · hoja de vistas, fase 2 sin grilletes (SUNNY-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-04-sunny-f2-v3.png`.
- **Bloques copiados:** fases `SUNNY-F2`; golpes/poderes `SUNNY-P06`; efectos `SS-FX-08` (Recuerdo que aparece); escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Fondo limpio · tras la masacre»; objetos `biblioteca/objetos/shadow-slave/campana-plata.md` «Fragmento para planos».
- **Narración / diálogo (storyboard):** N11 (inicio).
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 3 s en montaje. Genera el clip más corto que dé el modelo y recorta a 3 s.

**Imagen**
```
Detail shot, eye level: the small silver bell appearing in Sunny's open palm and fading, it does not ring. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, wrists wrapped in dirty cloth strips, soot on his hands and knees. Action: a small silver bell appearing out of thin air in Sunny's open palm, faint motes of silver light. Set: the empty mountain camp at night after an attack, the great bonfire still burning, trampled snow kept clean and white with no stains and no red anywhere on the ground or the benches, a dozen long low dark mounds the size of a lying person half buried in the snow, scattered across the whole platform and clustered at the edges of the firelight, each one a clear dark silhouette against the lit snow, shapeless with nothing showing, the high end of the clearing empty where a cart stood, no tents, deep shadows. Objects: a small silver hand bell held between his fingers. Effects: a small silver bell appearing out of thin air in an open palm, faint motes of silver light, then fading away. Light and color: cold silver. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
Silver motes gather in the open palm and form the small bell, it rests a moment and dissolves back into motes; static camera. Keep character designs identical to the reference image.
```

### N.º 78 · `sunny-rey-BR-P6` · 4 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BR-P6-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-05 (Sunny · hoja de vistas, fase 3 capa y botas (SUNNY-F3)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-05-sunny-f3-v1.png`.
  - REF-06 (Objeto · capa de piel y botas del veterano): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-06-capa-piel-botas-v1.png`.
  - REF-04 (Sunny · hoja de vistas, fase 2 sin grilletes (SUNNY-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-04-sunny-f2-v3.png`.
- **Bloques copiados:** fases `SUNNY-F2` → `SUNNY-F3`; escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Fondo limpio · tras la masacre»; objetos `biblioteca/objetos/shadow-slave/capa-piel-botas.md` «Fragmento para planos (Sunny, caps. 8–13)».
- **Cambio de fase dentro del plano** (SUNNY-F2 → SUNNY-F3): la imagen usa la primera fase. Si el modelo de video admite fotograma final, genera otra imagen con el mismo prompt cambiando el bloque por el de la última fase y úsala como final.
- **Narración / diálogo (storyboard):** N11 (final).
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 4 s en montaje. Genera el clip más corto que dé el modelo y recorta a 4 s.

**Imagen**
```
Medium shot framed from the waist up, eye level: Sunny throwing the veteran's heavy fur cloak over his shoulders, much too big for him. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, wrists wrapped in dirty cloth strips, soot on his hands and knees. Set: the empty mountain camp at night after an attack, the great bonfire still burning, trampled snow kept clean and white with no stains and no red anywhere on the ground or the benches, a dozen long low dark mounds the size of a lying person half buried in the snow, scattered across the whole platform and clustered at the edges of the firelight, each one a clear dark silhouette against the lit snow, shapeless with nothing showing, the high end of the clearing empty where a cart stood, no tents, deep shadows. Objects: a heavy grey-brown long-haired fur cloak too big for him reaching his ankles, tied at the throat with a leather cord, dried dark rust-brown stains on the collar and chest, sturdy dark leather officer's boots too big for him, laced tight. Light and color: firelight. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
Sunny swings the heavy fur cloak over his shoulders, it settles too big around him, he ties the cord at his throat; static camera, framed from the waist up. Keep character designs identical to the reference image.
```

### N.º 79 · `sunny-rey-BR-P7` · 4 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BR-P7-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-05 (Sunny · hoja de vistas, fase 3 capa y botas (SUNNY-F3)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-05-sunny-f3-v1.png`.
  - REF-59 (Objeto · cantimploras): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-59-cantimploras-v1.png`.
- **Bloques copiados:** fases `SUNNY-F3 + espada corta (caps. 8–9)`; escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Fondo limpio · tras la masacre»; objetos `biblioteca/objetos/shadow-slave/cantimploras.md` «Fragmento para planos».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 4 s.

**Imagen**
```
Medium shot, eye level: Sunny from behind, crouched beside the soldiers' leather water flasks, his body hiding what he is doing. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey tunic and trousers under a heavy grey-brown fur cloak too big for him, tied at the throat, with dried dark rust-brown stains on the collar, sturdy dark leather officer's boots too big for him, wrists wrapped in dirty cloth strips, a short sword in a plain leather scabbard at his hip. Set: the empty mountain camp at night after an attack, the great bonfire still burning, trampled snow kept clean and white with no stains and no red anywhere on the ground or the benches, a dozen long low dark mounds the size of a lying person half buried in the snow, scattered across the whole platform and clustered at the edges of the firelight, each one a clear dark silhouette against the lit snow, shapeless with nothing showing, the high end of the clearing empty where a cart stood, no tents, deep shadows. Objects: flattened pear-shaped hardened brown leather water flasks with visible stitching and wooden stoppers on cords. Light and color: deep shadow. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Sin movimiento (no se debe ver qué hace).

### N.º 80 · `sunny-rey-BR-P8` · 3 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BR-P8-v1.png` (o `sunny-rey-BR-P8-v1b.png` si usa la variante) (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (4 de 4 aprobadas; máximo 4 imágenes por toma):
  - REF-49 (Campamento · tras la masacre): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-49-campamento-hoguera-tras-masacre-v6.png`.
  - REF-05 (Sunny · hoja de vistas, fase 3 capa y botas (SUNNY-F3)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-05-sunny-f3-v1.png`.
  - REF-08 (Héroe · hoja de vistas, fase 2 sucio y rayado (HEROE-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-08-heroe-f2-v3.png`.
  - REF-27 (Shifty · hoja de vistas, fase 3): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-27-shifty-f3-v5.png`.
- **No se adjuntan** (máximo 4; van descritas en el texto del prompt): REF-23 (Erudito (Scholar) · hoja de vistas, fase 2 liberado (ERUDITO-F2)), REF-62 (Objeto · cuchillo y piedra de afilar de Héroe), REF-54 (Objeto · espada corta de Héroe), REF-61 (Objeto · anillos de los muertos).
- **No cabe:** REF-23 es un personaje con nombre que se queda sin ficha adjunta. Propuesta pendiente de consulta: una lámina combinada (ver «Pendientes que no son de este puesto»). No se ha añadido.
- **Bloques copiados:** fases `HEROE-F2`, `SHIFTY-F3`, `ERUDITO-F2`, `SUNNY-F3 + espada corta (caps. 8–9)`; escenario `biblioteca/escenarios/shadow-slave/campamento-hoguera.md` «Fondo limpio · tras la masacre»; objetos `biblioteca/objetos/shadow-slave/espada-corta-heroe.md` «Fragmento para planos», `biblioteca/objetos/shadow-slave/cuchillo-heroe.md` «Fragmento para planos + «Junto al fuego (cap. 8)»», `biblioteca/objetos/shadow-slave/anillos-muertos.md` «Fragmento para planos».
- **Duración:** 3 s.

**Imagen** · v1 · **Posible rechazo del filtro (2026-11-29).** Se deja como está; si Higgsfield lo bloquea, usa la variante segura v1b de debajo.
```
Wide shot, eye level: nobody sleeps, Hero sharpening his short sword with a whetstone, Shifty pulling rings off the fallen in the shadows, Scholar staring into the dark, Sunny apart. Characters: Hero: strikingly handsome young soldier, athletic lean build, perfect symmetrical features, calm amber-brown eyes, short light-brown hair swept to one side, soot on his right cheek, fully clothed in a plain brown leather cuirass scratched with three parallel gouges and smeared with mud over an ash-stained dark olive green wool tunic, dark brown trousers and leather boots, a short sword on the left hip, no cape; Shifty: wiry scrawny man, hunched and visibly weak, shivering, pallid grey sickly skin, sunken cheeks, deep dark circles, cracked lips, small dull light-brown eyes, unevenly shaved hair, patchy stubble, fully clothed in a sleeveless mud-brown tunic and ragged dark brown trousers with no coat, mismatched rings on his fingers and on a cord around his neck, a short sword stuck through his rope belt, feet wrapped in cloth rags; Scholar: tall, thin, elegant man, unsettlingly handsome long face, pale grey eyes, courteous half smile, dark brown hair with grey temples swept back, short neat stubble, fully clothed in a knee-length slate blue-grey tunic cinched with a cord, ragged dark grey trousers, feet wrapped in cloth rags, wrists wrapped in cloth strips; Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey tunic and trousers under a heavy grey-brown fur cloak too big for him, tied at the throat, with dried dark rust-brown stains on the collar, sturdy dark leather officer's boots too big for him, wrists wrapped in dirty cloth strips, a short sword in a plain leather scabbard at his hip. Set: the empty mountain camp at night after an attack, the great bonfire still burning, trampled snow kept clean and white with no stains and no red anywhere on the ground or the benches, a dozen long low dark mounds the size of a lying person half buried in the snow, scattered across the whole platform and clustered at the edges of the firelight, each one a clear dark silhouette against the lit snow, shapeless with nothing showing, the high end of the clearing empty where a cart stood, no tents, deep shadows. Objects: a well-kept imperial short sword with a polished bright edge, a clean straight bronze crossguard, a new cord-wrapped grip and a round bronze pommel; a small camp utility knife with an antler handle in a horizontal leather sheath at the back of his belt, running a worn dark grey whetstone along his short sword; several mismatched dirty rings too big for his thin fingers, bronze, silver and one gold ring with a dark stone, more rings strung on a rough cord around his neck. Light and color: their backs to the bonfire. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen · variante segura v1b** (archivo `sunny-rey-BR-P8-v1b.png`): la misma escena, con el lenguaje suavizado. Violencia sugerida, nunca explícita.
```
Wide shot, eye level: nobody sleeps, Hero sharpening his short sword with a whetstone, Shifty crouched among still shapes in the shadows gathering rings, Scholar staring into the dark, Sunny apart. Characters: Hero: strikingly handsome young soldier, athletic lean build, perfect symmetrical features, calm amber-brown eyes, short light-brown hair swept to one side, soot on his right cheek, fully clothed in a plain brown leather cuirass scratched with three parallel gouges and smeared with mud over an ash-stained dark olive green wool tunic, dark brown trousers and leather boots, a short sword on the left hip, no cape; Shifty: wiry scrawny man, hunched and visibly weak, shivering, pallid grey sickly skin, sunken cheeks, deep dark circles, cracked lips, small dull light-brown eyes, unevenly shaved hair, patchy stubble, fully clothed in a sleeveless mud-brown tunic and ragged dark brown trousers with no coat, mismatched rings on his fingers and on a cord around his neck, a short sword stuck through his rope belt, feet wrapped in cloth rags; Scholar: tall, thin, elegant man, unsettlingly handsome long face, pale grey eyes, courteous half smile, dark brown hair with grey temples swept back, short neat stubble, fully clothed in a knee-length slate blue-grey tunic cinched with a cord, ragged dark grey trousers, feet wrapped in cloth rags, wrists wrapped in cloth strips; Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey tunic and trousers under a heavy grey-brown fur cloak too big for him, tied at the throat, sturdy dark leather officer's boots too big for him, wrists wrapped in dirty cloth strips, a short sword in a plain leather scabbard at his hip. Set: the empty mountain camp at night after an attack, the great bonfire still burning, trampled snow kept clean and white with no stains and no red anywhere on the ground or the benches, a dozen long low dark mounds the size of a lying person half buried in the snow, scattered across the whole platform and clustered at the edges of the firelight, each one a clear dark silhouette against the lit snow, shapeless with nothing showing, the high end of the clearing empty where a cart stood, no tents, deep shadows. Objects: a well-kept imperial short sword with a polished bright edge, a clean straight bronze crossguard, a new cord-wrapped grip and a round bronze pommel; a small camp utility knife with an antler handle in a horizontal leather sheath at the back of his belt, running a worn dark grey whetstone along his short sword; several mismatched dirty rings too big for his thin fingers, bronze, silver and one gold ring with a dark stone, more rings strung on a rough cord around his neck. Light and color: their backs to the bonfire. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Deriva muy lenta (100 % a 102 %). Fundido de salida.

### N.º 81 · `sunny-rey-BR-P9` · 4 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BR-P9-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (4 de 4 aprobadas; máximo 4 imágenes por toma):
  - REF-47 (Montaña negra · de día (caps. 8–9)): **aprobada** → `biblioteca/escenarios/shadow-slave/referencias/ref-47-montana-negra-dia-v3.png`.
  - REF-05 (Sunny · hoja de vistas, fase 3 capa y botas (SUNNY-F3)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-05-sunny-f3-v1.png`.
  - REF-08 (Héroe · hoja de vistas, fase 2 sucio y rayado (HEROE-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-08-heroe-f2-v3.png`.
  - REF-27 (Shifty · hoja de vistas, fase 3): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-27-shifty-f3-v5.png`.
- **No se adjuntan** (máximo 4; van descritas en el texto del prompt): REF-24 (Erudito (Scholar) · hoja de vistas, fase 3), REF-55 (Objeto · espada corta imperial (la de Sunny, caps. 8–9)).
- **No cabe:** REF-24 es un personaje con nombre que se queda sin ficha adjunta. Propuesta pendiente de consulta: una lámina combinada (ver «Pendientes que no son de este puesto»). No se ha añadido.
- **Bloques copiados:** fases `SUNNY-F3 + espada corta (caps. 8–9)`, `HEROE-F2`, `SHIFTY-F3`, `ERUDITO-F3`; escenario `biblioteca/escenarios/shadow-slave/montana-negra.md` «Variante de día · caps. 8–9 (días de subida)»; objetos `biblioteca/objetos/shadow-slave/espada-corta-imperial.md` «Fragmento para planos».
- **Duración:** 4 s.

**Imagen**
```
Wide shot, high angle: at dawn the four climbing on foot up an icy unstable slope of the black mountain, Sunny with a short sword at his hip. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey tunic and trousers under a heavy grey-brown fur cloak too big for him, tied at the throat, with dried dark rust-brown stains on the collar, sturdy dark leather officer's boots too big for him, wrists wrapped in dirty cloth strips, a short sword in a plain leather scabbard at his hip; Hero: strikingly handsome young soldier, athletic lean build, perfect symmetrical features, calm amber-brown eyes, short light-brown hair swept to one side, soot on his right cheek, fully clothed in a plain brown leather cuirass scratched with three parallel gouges and smeared with mud over an ash-stained dark olive green wool tunic, dark brown trousers and leather boots, a short sword on the left hip, no cape; Shifty: wiry scrawny man, hunched and visibly weak, shivering, pallid grey sickly skin, sunken cheeks, deep dark circles, cracked lips, small dull light-brown eyes, unevenly shaved hair, patchy stubble, fully clothed in a sleeveless mud-brown tunic and ragged dark brown trousers with no coat, mismatched rings on his fingers and on a cord around his neck, a short sword stuck through his rope belt, feet wrapped in cloth rags; Scholar: tall, thin, elegant man, unsettlingly handsome long face, pale grey eyes, calculating half smile, dark brown hair with grey temples swept back, short neat stubble, fully clothed in a slate blue-grey tunic under a short-haired dark grey fur cloak reaching mid-leg with its collar turned up, held closed with one hand, wrists wrapped in cloth strips with no shackles or metal cuffs, plain soldier's boots, leaning on a wooden spear like a staff. Set: the same lone jagged black mountain by day, a sharp crooked main peak with three smaller teeth on the right ridge lost in low clouds, black basalt streaked with ice and snow, flat grey-white daylight with no visible sun, gusts of blowing snow coming and going across the slopes, muted cold colors, tiny figures climbing far below. Objects: a plain imperial short sword with small nicks, a short straight bronze crossguard, a cord-wrapped wooden grip and a round bronze pommel. Light and color: grey dawn, no sun visible. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Grúa simulada: escala de 106 % a 100 % con inclinación hacia arriba en 4 s.

### N.º 82 · `sunny-rey-BR-P10` · 2 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BR-P10-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-55 (Objeto · espada corta imperial (la de Sunny, caps. 8–9)): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-55-espada-corta-imperial-v1.png`.
  - REF-05 (Sunny · hoja de vistas, fase 3 capa y botas (SUNNY-F3)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-05-sunny-f3-v1.png`.
  - REF-47 (Montaña negra · de día (caps. 8–9)): **aprobada** → `biblioteca/escenarios/shadow-slave/referencias/ref-47-montana-negra-dia-v3.png`.
- **Bloques copiados:** fases `SUNNY-F3 + espada corta (caps. 8–9)`; escenario `biblioteca/escenarios/shadow-slave/montana-negra.md` «Fondo limpio · de día · caps. 8–9»; objetos `biblioteca/objetos/shadow-slave/espada-corta-imperial.md` «Fragmento para planos».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 2 s.

**Imagen**
```
Detail shot, eye level: Sunny's hand laying the short sword down on a rock, too heavy to carry. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey tunic and trousers under a heavy grey-brown fur cloak too big for him, tied at the throat, with dried dark rust-brown stains on the collar, sturdy dark leather officer's boots too big for him, wrists wrapped in dirty cloth strips, a short sword in a plain leather scabbard at his hip. Set: the same lone jagged black mountain by day, crooked peak with three smaller teeth on the right ridge, low clouds over the summit, black basalt and snow, flat grey-white daylight with no visible sun, intermittent blowing snow. Objects: a plain imperial short sword with small nicks, a short straight bronze crossguard, a cord-wrapped wooden grip and a round bronze pommel. Light and color: grey dawn. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Fundido de salida.


### Bloque G · La montaña cobra (caps. 10–11) · 15 planos · 5 [VIDEO] · 10 [IMAGEN FIJA]

### N.º 83 · `sunny-rey-BG-P1` · 4 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BG-P1-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (4 de 4 aprobadas; máximo 4 imágenes por toma):
  - REF-32 (Refugio de roca): **aprobada** → `biblioteca/escenarios/shadow-slave/referencias/ref-32-refugio-roca-v1.png`.
  - REF-05 (Sunny · hoja de vistas, fase 3 capa y botas (SUNNY-F3)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-05-sunny-f3-v1.png`.
  - REF-27 (Shifty · hoja de vistas, fase 3): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-27-shifty-f3-v5.png`.
  - REF-08 (Héroe · hoja de vistas, fase 2 sucio y rayado (HEROE-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-08-heroe-f2-v3.png`.
- **No se adjuntan** (máximo 4; van descritas en el texto del prompt): REF-24 (Erudito (Scholar) · hoja de vistas, fase 3).
- **No cabe:** REF-24 es un personaje con nombre que se queda sin ficha adjunta. Propuesta pendiente de consulta: una lámina combinada (ver «Pendientes que no son de este puesto»). No se ha añadido.
- **Bloques copiados:** fases `SUNNY-F3`, `SHIFTY-F3`, `HEROE-F2`, `ERUDITO-F3`; escenario `biblioteca/escenarios/shadow-slave/refugio-roca.md` «Establishing»; objetos `biblioteca/objetos/shadow-slave/capa-piel-botas.md` «Fragmento para planos (Sunny, caps. 8–13)».
- **Duración:** 4 s.

**Imagen**
```
Wide shot, eye level, static: night in the rock shelter, a small fire, Shifty asleep and alive beside it, Hero and Scholar asleep, Sunny keeping watch at the edge. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey tunic and trousers under a heavy grey-brown fur cloak too big for him, tied at the throat, with dried dark rust-brown stains on the collar, sturdy dark leather officer's boots too big for him, wrists wrapped in dirty cloth strips; Shifty: wiry scrawny man, hunched and visibly weak, shivering, pallid grey sickly skin, sunken cheeks, deep dark circles, cracked lips, small dull light-brown eyes, unevenly shaved hair, patchy stubble, fully clothed in a sleeveless mud-brown tunic and ragged dark brown trousers with no coat, mismatched rings on his fingers and on a cord around his neck, a short sword stuck through his rope belt, feet wrapped in cloth rags; Hero: strikingly handsome young soldier, athletic lean build, perfect symmetrical features, calm amber-brown eyes, short light-brown hair swept to one side, soot on his right cheek, fully clothed in a plain brown leather cuirass scratched with three parallel gouges and smeared with mud over an ash-stained dark olive green wool tunic, dark brown trousers and leather boots, a short sword on the left hip, no cape; Scholar: tall, thin, elegant man, unsettlingly handsome long face, pale grey eyes, calculating half smile, dark brown hair with grey temples swept back, short neat stubble, fully clothed in a slate blue-grey tunic under a short-haired dark grey fur cloak reaching mid-leg with its collar turned up, held closed with one hand, wrists wrapped in cloth strips with no shackles or metal cuffs, plain soldier's boots, leaning on a wooden spear like a staff. Set: a shallow rock shelter under a black stone overhang high on a dark mountainside at night, a small campfire at the back with three figures asleep around it, a lone slight figure in a fur cloak sitting at the edge with his back to the fire, looking down at a flat stone platform far below, a thin crescent moon and faint stars. Objects: a heavy grey-brown long-haired fur cloak too big for him reaching his ankles, tied at the throat with a leather cord, dried dark rust-brown stains on the collar and chest, sturdy dark leather officer's boots too big for him, laced tight. Light and color: thin crescent moon, a small orange glow. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Brillo del fuego pequeño en edición.

### N.º 84 · `sunny-rey-BG-P2` · 2 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BG-P2-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-05 (Sunny · hoja de vistas, fase 3 capa y botas (SUNNY-F3)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-05-sunny-f3-v1.png`.
  - REF-20 (Sunny · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-20-sunny-expresiones-v1.png`.
- **Bloques copiados:** fases `SUNNY-F3`; golpes/poderes `SUNNY-P01`; efectos `FX-09` (Ojos antes del poder); escenario `biblioteca/escenarios/shadow-slave/refugio-roca.md` «Fondo limpio · refugio».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 2 s.

**Imagen**
```
Extreme close-up of Sunny's eyes, eye level: seeing in the dark as if it were day, his eyes unchanged, no glow. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey tunic and trousers under a heavy grey-brown fur cloak too big for him, tied at the throat, with dried dark rust-brown stains on the collar, sturdy dark leather officer's boots too big for him, wrists wrapped in dirty cloth strips. Action: night scene seen with unnatural clarity, cold blue tones, every detail sharp. Set: an empty shallow rock shelter under a black stone overhang with icicles, a small low campfire, loose stones at the edge, a dark mountainside dropping away below, thin crescent moon. Effects: extreme close-up of the eyes, fast push-in. Light and color: sharp cold blue-grey. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Empuje rápido de 100 % a 120 % en 2 s.

### N.º 85 · `sunny-rey-BG-P3` · 5 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BG-P3-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-33 (Refugio de roca · vista abajo (la plataforma)): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-33-refugio-roca-vista-abajo-v5.png`.
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
- **Bloques copiados:** fases `REY-F3`; golpes/poderes `REY-G07`, `SUNNY-P01`; escenario `biblioteca/escenarios/shadow-slave/refugio-roca.md` «Fondo limpio · vista abajo (visión de Sunny)».
- **Duración:** 5 s.

**Imagen**
```
Wide point-of-view shot, high angle: far below, the monster climbing up over the cliff edge onto the platform of the first attack. Characters: the Mountain King: hunched four-meter-tall monster with thick dirty yellowish-grey fur matted with ice and frost, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin. Action: seen from high above at night, the Mountain King climbing up over the edge of a cliff onto a wide stone platform scattered with dark shapes in the snow, thin crescent moon, faint stars; night scene seen with unnatural clarity, cold blue tones, every detail sharp. Set: a view from a high rock shelter at night down onto the mountain camp far below: a snowy clearing under a black rock overhang on a bare black mountainside, its outer edge dropping into a bottomless black abyss, a cold dead fire pit in the middle, dark snow-covered shapes scattered across it, no trees or forests anywhere, only black rock and snow, seen with unnatural clarity in cold desaturated blue-grey tones with no light source, thin crescent moon. Light and color: Sunny's vision: cold blue-grey with no light source. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
Far below, the monster hauls itself up over the cliff edge onto the platform and crawls forward; static high camera. Keep character designs identical to the reference image.
```

### N.º 86 · `sunny-rey-BG-P4` · 4 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BG-P4-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-33 (Refugio de roca · vista abajo (la plataforma)): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-33-refugio-roca-vista-abajo-v5.png`.
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
- **Bloques copiados:** fases `REY-F3`; golpes/poderes `REY-G07`; escenario `biblioteca/escenarios/shadow-slave/refugio-roca.md` «Fondo limpio · vista abajo (visión de Sunny)».
- **Duración:** 4 s.

**Imagen**
```
Wide shot, high angle, static: the monster hunched among the dark shapes on the platform, seen from behind, head low, its shoulders moving as it eats, nothing shown. Characters: the Mountain King: hunched four-meter-tall monster with thick dirty yellowish-grey fur matted with ice and frost, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin. Action: seen from high above at night, the Mountain King climbing up over the edge of a cliff onto a wide stone platform scattered with dark shapes in the snow, thin crescent moon, faint stars. Set: a view from a high rock shelter at night down onto the mountain camp far below: a snowy clearing under a black rock overhang on a bare black mountainside, its outer edge dropping into a bottomless black abyss, a cold dead fire pit in the middle, dark snow-covered shapes scattered across it, no trees or forests anywhere, only black rock and snow, seen with unnatural clarity in cold desaturated blue-grey tones with no light source, thin crescent moon. Light and color: cold blue-grey. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Sin movimiento de cámara; leve respiración (escala 100 % a 101 %).

### N.º 87 · `sunny-rey-BG-P5` · 2 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BG-P5-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-32 (Refugio de roca): **aprobada** → `biblioteca/escenarios/shadow-slave/referencias/ref-32-refugio-roca-v1.png`.
  - REF-05 (Sunny · hoja de vistas, fase 3 capa y botas (SUNNY-F3)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-05-sunny-f3-v1.png`.
- **Bloques copiados:** fases `SUNNY-F3`; escenario `biblioteca/escenarios/shadow-slave/refugio-roca.md` «Fondo limpio · refugio».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 2 s en montaje. Genera el clip más corto que dé el modelo y recorta a 2 s.

**Imagen**
```
Detail shot, eye level: Sunny's hand brushing a loose stone at the edge of the shelter, the stone tipping over and falling down the slope. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey tunic and trousers under a heavy grey-brown fur cloak too big for him, tied at the throat, with dried dark rust-brown stains on the collar, sturdy dark leather officer's boots too big for him, wrists wrapped in dirty cloth strips. Set: an empty shallow rock shelter under a black stone overhang with icicles, a small low campfire, loose stones at the edge, a dark mountainside dropping away below, thin crescent moon. Light and color: cold blue-grey. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
His fingers brush the stone, it tips and drops away down the slope; static camera; hold half a second of stillness after. Keep character designs identical to the reference image.
```

### N.º 88 · `sunny-rey-BG-P6` · 3 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BG-P6-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-02 (Rey de la Montaña · hoja de detalle de cabeza): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-02-rey-de-la-montana-cabeza-v1.png`.
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
  - REF-33 (Refugio de roca · vista abajo (la plataforma)): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-33-refugio-roca-vista-abajo-v5.png`.
- **Bloques copiados:** fases `REY-F3`; golpes/poderes `REY-G02`; efectos `SS-FX-02` (Ojos del Rey en la oscuridad); escenario `biblioteca/escenarios/shadow-slave/refugio-roca.md` «Fondo limpio · vista abajo (visión de Sunny)».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 3 s en montaje. Genera el clip más corto que dé el modelo y recorta a 3 s.

**Imagen**
```
Telephoto close-up, low angle: the monster turning its head toward the sound for a few seconds, the five eyes perfectly still. Characters: the Mountain King: hunched four-meter-tall monster with thick dirty yellowish-grey fur matted with ice and frost, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin. Action: the blind Mountain King snapping its head toward a sound, five milky white eyes unfocused and unmoving. Set: a view from a high rock shelter at night down onto the mountain camp far below: a snowy clearing under a black rock overhang on a bare black mountainside, its outer edge dropping into a bottomless black abyss, a cold dead fire pit in the middle, dark snow-covered shapes scattered across it, no trees or forests anywhere, only black rock and snow, seen with unnatural clarity in cold desaturated blue-grey tones with no light source, thin crescent moon. Effects: five milky pupil-less eyes glowing pale in the darkness. Light and color: cold blue-grey, milky eyes. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
The head turns slowly toward the sound and holds, the five milky eyes never move; static telephoto camera. Keep character designs identical to the reference image.
```

### N.º 89 · `sunny-rey-BG-P7` · 3 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BG-P7-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-33 (Refugio de roca · vista abajo (la plataforma)): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-33-refugio-roca-vista-abajo-v5.png`.
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
- **Bloques copiados:** fases `REY-F3`; golpes/poderes `REY-P03`; escenario `biblioteca/escenarios/shadow-slave/refugio-roca.md` «Fondo limpio · vista abajo (visión de Sunny)».
- **Duración:** 3 s.

**Imagen**
```
Wide shot, high angle, static: the monster returning to its meal as if it had seen nothing, seen from behind. Characters: the Mountain King: hunched four-meter-tall monster with thick dirty yellowish-grey fur matted with ice and frost, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin. Action: five milky pupil-less eyes that never move, staring at nothing. Set: a view from a high rock shelter at night down onto the mountain camp far below: a snowy clearing under a black rock overhang on a bare black mountainside, its outer edge dropping into a bottomless black abyss, a cold dead fire pit in the middle, dark snow-covered shapes scattered across it, no trees or forests anywhere, only black rock and snow, seen with unnatural clarity in cold desaturated blue-grey tones with no light source, thin crescent moon. Light and color: cold blue-grey. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Puede reutilizar la imagen de BG-P4.

### N.º 90 · `sunny-rey-BG-P8` · 7 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BG-P8-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-05 (Sunny · hoja de vistas, fase 3 capa y botas (SUNNY-F3)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-05-sunny-f3-v1.png`.
  - REF-20 (Sunny · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-20-sunny-expresiones-v1.png`.
- **Bloques copiados:** fases `SUNNY-F3`; golpes/poderes `SUNNY-G03`; efectos `FX-09` (Ojos antes del poder); escenario `biblioteca/escenarios/shadow-slave/refugio-roca.md` «Fondo limpio · refugio».
- **Narración / diálogo (storyboard):** N12.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 7 s.

**Imagen**
```
Close-up, eye level: Sunny understanding, a calculating unblinking stare. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey tunic and trousers under a heavy grey-brown fur cloak too big for him, tied at the throat, with dried dark rust-brown stains on the collar, sturdy dark leather officer's boots too big for him, wrists wrapped in dirty cloth strips. Action: extreme close-up of Sunny's very dark grey eyes, perfectly still and unblinking, reading the scene, slow push-in. Set: an empty shallow rock shelter under a black stone overhang with icicles, a small low campfire, loose stones at the edge, a dark mountainside dropping away below, thin crescent moon. Effects: extreme close-up of the eyes, fast push-in. Light and color: cold blue-grey, a little orange from the fire behind him. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Empuje lento de 100 % a 112 % en 7 s. Fundido de salida.

### N.º 91 · `sunny-rey-BG-P9` · 5 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BG-P9-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (4 de 4 aprobadas; máximo 4 imágenes por toma):
  - REF-34 (Ladera del derrumbe): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-34-ladera-derrumbe-v1.png`.
  - REF-05 (Sunny · hoja de vistas, fase 3 capa y botas (SUNNY-F3)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-05-sunny-f3-v1.png`.
  - REF-27 (Shifty · hoja de vistas, fase 3): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-27-shifty-f3-v5.png`.
  - REF-08 (Héroe · hoja de vistas, fase 2 sucio y rayado (HEROE-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-08-heroe-f2-v3.png`.
- **No se adjuntan** (máximo 4; van descritas en el texto del prompt): REF-24 (Erudito (Scholar) · hoja de vistas, fase 3), REF-61 (Objeto · anillos de los muertos).
- **No cabe:** REF-24 es un personaje con nombre que se queda sin ficha adjunta. Propuesta pendiente de consulta: una lámina combinada (ver «Pendientes que no son de este puesto»). No se ha añadido.
- **Bloques copiados:** fases `SHIFTY-F3`, `SUNNY-F3`, `HEROE-F2`, `ERUDITO-F3`; escenario `biblioteca/escenarios/shadow-slave/ladera-derrumbe.md` «Establishing»; objetos `biblioteca/objetos/shadow-slave/anillos-muertos.md` «Fragmento para planos».
- **Duración:** 5 s.

**Imagen**
```
Wide shot, high angle: around midday the four climbing the steep icy slope, Shifty pale and weak falling behind. Characters: Shifty: wiry scrawny man, hunched and visibly weak, shivering, pallid grey sickly skin, sunken cheeks, deep dark circles, cracked lips, small dull light-brown eyes, unevenly shaved hair, patchy stubble, fully clothed in a sleeveless mud-brown tunic and ragged dark brown trousers with no coat, mismatched rings on his fingers and on a cord around his neck, a short sword stuck through his rope belt, feet wrapped in cloth rags; Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey tunic and trousers under a heavy grey-brown fur cloak too big for him, tied at the throat, with dried dark rust-brown stains on the collar, sturdy dark leather officer's boots too big for him, wrists wrapped in dirty cloth strips; Hero: strikingly handsome young soldier, athletic lean build, perfect symmetrical features, calm amber-brown eyes, short light-brown hair swept to one side, soot on his right cheek, fully clothed in a plain brown leather cuirass scratched with three parallel gouges and smeared with mud over an ash-stained dark olive green wool tunic, dark brown trousers and leather boots, a short sword on the left hip, no cape; Scholar: tall, thin, elegant man, unsettlingly handsome long face, pale grey eyes, calculating half smile, dark brown hair with grey temples swept back, short neat stubble, fully clothed in a slate blue-grey tunic under a short-haired dark grey fur cloak reaching mid-leg with its collar turned up, held closed with one hand, wrists wrapped in cloth strips with no shackles or metal cuffs, plain soldier's boots, leaning on a wooden spear like a staff. Set: a steep unstable slope of a rockslide on a jagged black mountain, loose angular black boulders, broken old paving stones of a destroyed road, hard snow and slabs of black ice, a large rounded black boulder at the bottom, four small figures climbing in a line using their hands, flat grey midday light, gusting wind. Objects: several mismatched dirty rings too big for his thin fingers, bronze, silver and one gold ring with a dark stone, more rings strung on a rough cord around his neck. Light and color: whitish grey, sun hidden. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Grúa simulada: escala de 106 % a 100 % con inclinación hacia arriba en 5 s. Ráfagas de nieve en partículas.

### N.º 92 · `sunny-rey-BG-P10` · 2 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BG-P10-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-27 (Shifty · hoja de vistas, fase 3): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-27-shifty-f3-v5.png`.
  - REF-34 (Ladera del derrumbe): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-34-ladera-derrumbe-v1.png`.
- **Bloques copiados:** fases `SHIFTY-F3`; golpes/poderes `SHIFTY-G02`; escenario `biblioteca/escenarios/shadow-slave/ladera-derrumbe.md` «Fondo limpio».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 2 s en montaje. Genera el clip más corto que dé el modelo y recorta a 2 s.

**Imagen**
```
Medium shot, eye level: Shifty stepping on an icy rock and falling backward. Characters: Shifty: wiry scrawny man, hunched and visibly weak, shivering, pallid grey sickly skin, sunken cheeks, deep dark circles, cracked lips, small dull light-brown eyes, unevenly shaved hair, patchy stubble, fully clothed in a sleeveless mud-brown tunic and ragged dark brown trousers with no coat, mismatched rings on his fingers and on a cord around his neck, a short sword stuck through his rope belt, feet wrapped in cloth rags. Action: seen from a distance, Shifty slips on an icy rock on a steep snowy slope, falls backward and tumbles down the mountainside, cut before he reaches the bottom. Set: an empty steep unstable rockslide slope on a black mountain, loose angular boulders, broken paving stones, hard snow and black ice, a large rounded black boulder at the bottom, flat grey daylight. Light and color: grey. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
Shifty's footing slips on the ice and he falls backward with his arms flung out; handheld camera. Keep character designs identical to the reference image.
```

### N.º 93 · `sunny-rey-BG-P11` · 2 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BG-P11-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-27 (Shifty · hoja de vistas, fase 3): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-27-shifty-f3-v5.png`.
  - REF-34 (Ladera del derrumbe): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-34-ladera-derrumbe-v1.png`.
- **Bloques copiados:** fases `SHIFTY-F3`; golpes/poderes `SHIFTY-G02`; efectos `FX-03` (Líneas de velocidad), `FX-10` (Sacudida de cámara); escenario `biblioteca/escenarios/shadow-slave/ladera-derrumbe.md` «Fondo limpio».
- **Duración:** 2 s en montaje. Genera el clip más corto que dé el modelo y recorta a 2 s.

**Imagen**
```
Wide shot, high angle: Shifty tumbling down the slope, cut before he reaches the large boulder. Characters: Shifty: wiry scrawny man, hunched and visibly weak, shivering, pallid grey sickly skin, sunken cheeks, deep dark circles, cracked lips, small dull light-brown eyes, unevenly shaved hair, patchy stubble, fully clothed in a sleeveless mud-brown tunic and ragged dark brown trousers with no coat, mismatched rings on his fingers and on a cord around his neck, a short sword stuck through his rope belt, feet wrapped in cloth rags. Action: seen from a distance, Shifty slips on an icy rock on a steep snowy slope, falls backward and tumbles down the mountainside, cut before he reaches the bottom. Set: an empty steep unstable rockslide slope on a black mountain, loose angular boulders, broken paving stones, hard snow and black ice, a large rounded black boulder at the bottom, flat grey daylight. Effects: anime speed lines streaking past the subject; camera shake in the direction of the hit. Light and color: grey. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
He tumbles down the slope in a spray of snow and loose stones; the camera tracks him with speed lines and cuts before the bottom. Keep character designs identical to the reference image.
```

### N.º 94 · `sunny-rey-BG-P12` · 5 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BG-P12-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (4 de 4 aprobadas; máximo 4 imágenes por toma):
  - REF-34 (Ladera del derrumbe): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-34-ladera-derrumbe-v1.png`.
  - REF-05 (Sunny · hoja de vistas, fase 3 capa y botas (SUNNY-F3)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-05-sunny-f3-v1.png`.
  - REF-08 (Héroe · hoja de vistas, fase 2 sucio y rayado (HEROE-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-08-heroe-f2-v3.png`.
  - REF-24 (Erudito (Scholar) · hoja de vistas, fase 3): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-24-erudito-f3-v5.png`.
- **Bloques copiados:** fases `SUNNY-F3`, `HEROE-F2`, `ERUDITO-F3`; escenario `biblioteca/escenarios/shadow-slave/ladera-derrumbe.md` «Fondo limpio».
- **Narración / diálogo (storyboard):** N13.
- **Duración:** 5 s.

**Imagen**
```
Wide shot, high angle, static: the empty slope and the wind, three small figures looking down from above. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey tunic and trousers under a heavy grey-brown fur cloak too big for him, tied at the throat, with dried dark rust-brown stains on the collar, sturdy dark leather officer's boots too big for him, wrists wrapped in dirty cloth strips; Hero: strikingly handsome young soldier, athletic lean build, perfect symmetrical features, calm amber-brown eyes, short light-brown hair swept to one side, soot on his right cheek, fully clothed in a plain brown leather cuirass scratched with three parallel gouges and smeared with mud over an ash-stained dark olive green wool tunic, dark brown trousers and leather boots, a short sword on the left hip, no cape; Scholar: tall, thin, elegant man, unsettlingly handsome long face, pale grey eyes, calculating half smile, dark brown hair with grey temples swept back, short neat stubble, fully clothed in a slate blue-grey tunic under a short-haired dark grey fur cloak reaching mid-leg with its collar turned up, held closed with one hand, wrists wrapped in cloth strips with no shackles or metal cuffs, plain soldier's boots, leaning on a wooden spear like a staff. Set: an empty steep unstable rockslide slope on a black mountain, loose angular boulders, broken paving stones, hard snow and black ice, a large rounded black boulder at the bottom, flat grey daylight. Light and color: grey. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Nieve arrastrada por el viento en partículas. Fundido de salida.

### N.º 95 · `sunny-rey-BG-P13` · 4 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BG-P13-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (4 de 4 aprobadas; máximo 4 imágenes por toma):
  - REF-28 (Sendero de los peregrinos · momento A (tarde)): **aprobada** → `biblioteca/escenarios/shadow-slave/referencias/ref-28-sendero-peregrinos-a-v5.png`.
  - REF-05 (Sunny · hoja de vistas, fase 3 capa y botas (SUNNY-F3)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-05-sunny-f3-v1.png`.
  - REF-08 (Héroe · hoja de vistas, fase 2 sucio y rayado (HEROE-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-08-heroe-f2-v3.png`.
  - REF-24 (Erudito (Scholar) · hoja de vistas, fase 3): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-24-erudito-f3-v5.png`.
- **Bloques copiados:** fases `SUNNY-F3`, `HEROE-F2`, `ERUDITO-F3`; escenario `biblioteca/escenarios/shadow-slave/sendero-peregrinos.md` «Establishing · A · llegada de tarde».
- **Duración:** 4 s.

**Imagen**
```
Wide shot, low angle: in the afternoon the three finding the pilgrims' path, Scholar sitting down exhausted. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey tunic and trousers under a heavy grey-brown fur cloak too big for him, tied at the throat, with dried dark rust-brown stains on the collar, sturdy dark leather officer's boots too big for him, wrists wrapped in dirty cloth strips; Hero: strikingly handsome young soldier, athletic lean build, perfect symmetrical features, calm amber-brown eyes, short light-brown hair swept to one side, soot on his right cheek, fully clothed in a plain brown leather cuirass scratched with three parallel gouges and smeared with mud over an ash-stained dark olive green wool tunic, dark brown trousers and leather boots, a short sword on the left hip, no cape; Scholar: tall, thin, elegant man, unsettlingly handsome long face, pale grey eyes, calculating half smile, dark brown hair with grey temples swept back, short neat stubble, fully clothed in a slate blue-grey tunic under a short-haired dark grey fur cloak reaching mid-leg with its collar turned up, held closed with one hand, wrists wrapped in cloth strips with no shackles or metal cuffs, plain soldier's boots, leaning on a wooden spear like a staff. Set: a narrow, flat, ancient pilgrims' path carved smoothly into the black rock of a jagged mountain, barely wide enough for two people, winding upward in long curves like the tail of a sleeping dragon, patches of snow covering it, a sheer drop on one side, the outer edge a smooth worn rounded lip flush with the path with no raised curb, no parapet and no railing, one continuous carved rock surface with no paving slabs, no trees or bushes, grey afternoon light, strong wind, three small figures on it. Light and color: grey afternoon, lower light. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Grúa simulada: escala de 104 % a 100 % con inclinación hacia arriba en 4 s.

### N.º 96 · `sunny-rey-BG-P14` · 3 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BG-P14-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-28 (Sendero de los peregrinos · momento A (tarde)): **aprobada** → `biblioteca/escenarios/shadow-slave/referencias/ref-28-sendero-peregrinos-a-v5.png`.
  - REF-05 (Sunny · hoja de vistas, fase 3 capa y botas (SUNNY-F3)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-05-sunny-f3-v1.png`.
  - REF-20 (Sunny · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-20-sunny-expresiones-v1.png`.
- **Bloques copiados:** fases `SUNNY-F3`; escenario `biblioteca/escenarios/shadow-slave/sendero-peregrinos.md` «Fondo limpio · A».
- **Narración / diálogo (storyboard):** N14 (inicio).
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 3 s.

**Imagen**
```
Close-up, eye level: Sunny looking back down the way they came, warning the others. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey tunic and trousers under a heavy grey-brown fur cloak too big for him, tied at the throat, with dried dark rust-brown stains on the collar, sturdy dark leather officer's boots too big for him, wrists wrapped in dirty cloth strips. Set: an empty narrow flat ancient path carved smoothly into black rock, winding up a jagged mountain in long curves like a dragon's tail, patches of snow, a drop on one side, the outer edge a smooth worn rounded lip flush with the path with no raised curb, no parapet and no railing, one continuous carved rock surface with no paving slabs, no trees or bushes, grey afternoon light. Light and color: grey afternoon. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Empuje muy leve (100 % a 104 %).

### N.º 97 · `sunny-rey-BG-P15` · 5 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BG-P15-v1.png` (o `sunny-rey-BG-P15-v1b.png` si usa la variante) (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (4 de 4 aprobadas; máximo 4 imágenes por toma):
  - REF-52 (Ladera del derrumbe · vista desde arriba (cap. 11)): **aprobada** → `biblioteca/escenarios/shadow-slave/referencias/ref-52-ladera-derrumbe-desde-arriba-v1.png`.
  - REF-05 (Sunny · hoja de vistas, fase 3 capa y botas (SUNNY-F3)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-05-sunny-f3-v1.png`.
  - REF-08 (Héroe · hoja de vistas, fase 2 sucio y rayado (HEROE-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-08-heroe-f2-v3.png`.
  - REF-24 (Erudito (Scholar) · hoja de vistas, fase 3): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-24-erudito-f3-v5.png`.
- **Bloques copiados:** fases `SUNNY-F3`, `HEROE-F2`, `ERUDITO-F3`; escenario `biblioteca/escenarios/shadow-slave/ladera-derrumbe.md` «Fondo limpio · vista desde arriba (cap. 11)».
- **Narración / diálogo (storyboard):** N14 (final).
- **Duración:** 5 s.

**Imagen** · v1 · **Posible rechazo del filtro (2026-11-29).** Se deja como está; si Higgsfield lo bloquea, usa la variante segura v1b de debajo.
```
Wide shot, high angle: the three seen from behind peering over the edge, dark stains like ink on the rocks far below, the body gone. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey tunic and trousers under a heavy grey-brown fur cloak too big for him, tied at the throat, with dried dark rust-brown stains on the collar, sturdy dark leather officer's boots too big for him, wrists wrapped in dirty cloth strips; Hero: strikingly handsome young soldier, athletic lean build, perfect symmetrical features, calm amber-brown eyes, short light-brown hair swept to one side, soot on his right cheek, fully clothed in a plain brown leather cuirass scratched with three parallel gouges and smeared with mud over an ash-stained dark olive green wool tunic, dark brown trousers and leather boots, a short sword on the left hip, no cape; Scholar: tall, thin, elegant man, unsettlingly handsome long face, pale grey eyes, calculating half smile, dark brown hair with grey temples swept back, short neat stubble, fully clothed in a slate blue-grey tunic under a short-haired dark grey fur cloak reaching mid-leg with its collar turned up, held closed with one hand, wrists wrapped in cloth strips with no shackles or metal cuffs, plain soldier's boots, leaning on a wooden spear like a staff. Set: looking down from a narrow carved path at a steep rockslide slope below, a large black boulder at the bottom with dark stains on the nearby rocks and no one there, grey afternoon light. Light and color: grey afternoon, the stains like dark ink. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen · variante segura v1b** (archivo `sunny-rey-BG-P15-v1b.png`): la misma escena, con el lenguaje suavizado. Violencia sugerida, nunca explícita.
```
Wide shot, high angle: the three seen from behind peering over the edge, the rocks far below dark and empty. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey tunic and trousers under a heavy grey-brown fur cloak too big for him, tied at the throat, sturdy dark leather officer's boots too big for him, wrists wrapped in dirty cloth strips; Hero: strikingly handsome young soldier, athletic lean build, perfect symmetrical features, calm amber-brown eyes, short light-brown hair swept to one side, soot on his right cheek, fully clothed in a plain brown leather cuirass scratched with three parallel gouges and smeared with mud over an ash-stained dark olive green wool tunic, dark brown trousers and leather boots, a short sword on the left hip, no cape; Scholar: tall, thin, elegant man, unsettlingly handsome long face, pale grey eyes, calculating half smile, dark brown hair with grey temples swept back, short neat stubble, fully clothed in a slate blue-grey tunic under a short-haired dark grey fur cloak reaching mid-leg with its collar turned up, held closed with one hand, wrists wrapped in cloth strips with no shackles or metal cuffs, plain soldier's boots, leaning on a wooden spear like a staff. Set: looking down from a narrow carved path at a steep rockslide slope below, a large black boulder at the bottom and no one there, grey afternoon light. Light and color: grey afternoon. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Empuje lento de 100 % a 110 % en 5 s hacia la roca grande.


### Bloque H · El cebo (caps. 11–12) · 7 planos · 2 [VIDEO] · 5 [IMAGEN FIJA]

### N.º 98 · `sunny-rey-BH-P1` · 6 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BH-P1-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (4 de 4 aprobadas; máximo 4 imágenes por toma):
  - REF-24 (Erudito (Scholar) · hoja de vistas, fase 3): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-24-erudito-f3-v5.png`.
  - REF-63 (Erudito (Scholar) · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-63-erudito-expresiones-v1.png`.
  - REF-05 (Sunny · hoja de vistas, fase 3 capa y botas (SUNNY-F3)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-05-sunny-f3-v1.png`.
  - REF-28 (Sendero de los peregrinos · momento A (tarde)): **aprobada** → `biblioteca/escenarios/shadow-slave/referencias/ref-28-sendero-peregrinos-a-v5.png`.
- **Bloques copiados:** fases `ERUDITO-F3`, `SUNNY-F3`; escenario `biblioteca/escenarios/shadow-slave/sendero-peregrinos.md` «Fondo limpio · A».
- **Narración / diálogo (storyboard):** D10.
- **Duración:** 6 s.

**Imagen**
```
Medium shot, eye level: Scholar speaking softly with a courteous half smile, gesturing toward Sunny, who stands perfectly still behind him. Characters: Scholar: tall, thin, elegant man, unsettlingly handsome long face, pale grey eyes, calculating half smile, dark brown hair with grey temples swept back, short neat stubble, fully clothed in a slate blue-grey tunic under a short-haired dark grey fur cloak reaching mid-leg with its collar turned up, held closed with one hand, wrists wrapped in cloth strips with no shackles or metal cuffs, plain soldier's boots, leaning on a wooden spear like a staff; Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey tunic and trousers under a heavy grey-brown fur cloak too big for him, tied at the throat, with dried dark rust-brown stains on the collar, sturdy dark leather officer's boots too big for him, wrists wrapped in dirty cloth strips. Set: an empty narrow flat ancient path carved smoothly into black rock, winding up a jagged mountain in long curves like a dragon's tail, patches of snow, a drop on one side, the outer edge a smooth worn rounded lip flush with the path with no raised curb, no parapet and no railing, one continuous carved rock surface with no paving slabs, no trees or bushes, grey afternoon light. Light and color: grey afternoon, slate grey. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Empuje muy lento hacia Scholar (100 % a 105 % en 6 s).

### N.º 99 · `sunny-rey-BH-P2` · 3 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BH-P2-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (4 de 4 aprobadas; máximo 4 imágenes por toma):
  - REF-08 (Héroe · hoja de vistas, fase 2 sucio y rayado (HEROE-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-08-heroe-f2-v3.png`.
  - REF-21 (Héroe · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-21-heroe-expresiones-v1.png`.
  - REF-29 (Sendero de los peregrinos · momento B (atardecer, cap. 12)): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-29-sendero-peregrinos-b-v5.png`.
  - REF-54 (Objeto · espada corta de Héroe): **aprobada** con nota → `biblioteca/objetos/shadow-slave/referencias/ref-54-espada-corta-heroe-v3.png`.
- **Bloques copiados:** fases `HEROE-F2`; escenario `biblioteca/escenarios/shadow-slave/sendero-peregrinos.md` «Fondo limpio · B»; objetos `biblioteca/objetos/shadow-slave/espada-corta-heroe.md` «Fragmento para planos».
- **Narración / diálogo (storyboard):** D11.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 3 s.

**Imagen**
```
Close-up, low angle: Hero listening perfectly still, then telling Scholar he knows who he is. Characters: Hero: strikingly handsome young soldier, athletic lean build, perfect symmetrical features, calm amber-brown eyes, short light-brown hair swept to one side, soot on his right cheek, fully clothed in a plain brown leather cuirass scratched with three parallel gouges and smeared with mud over an ash-stained dark olive green wool tunic, dark brown trousers and leather boots, a short sword on the left hip, no cape. Set: an empty narrow flat ancient path carved smoothly into black rock at dusk, winding in long curves like a dragon's tail, patches of snow, a drop on one side, the outer edge a smooth worn rounded lip flush with the path with no raised curb, no parapet and no railing, one continuous carved rock surface with no paving slabs, no trees or bushes, the last cold blue light fading from the sky, no sun, deepening shadows. Objects: a well-kept imperial short sword with a polished bright edge, a clean straight bronze crossguard, a new cord-wrapped grip and a round bronze pommel. Light and color: the last cold light of dusk, dark olive green. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Empuje imperceptible (100 % a 103 %).

### N.º 100 · `sunny-rey-BH-P3` · 1 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BH-P3-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (4 de 4 aprobadas; máximo 4 imágenes por toma):
  - REF-08 (Héroe · hoja de vistas, fase 2 sucio y rayado (HEROE-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-08-heroe-f2-v3.png`.
  - REF-24 (Erudito (Scholar) · hoja de vistas, fase 3): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-24-erudito-f3-v5.png`.
  - REF-54 (Objeto · espada corta de Héroe): **aprobada** con nota → `biblioteca/objetos/shadow-slave/referencias/ref-54-espada-corta-heroe-v3.png`.
  - REF-29 (Sendero de los peregrinos · momento B (atardecer, cap. 12)): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-29-sendero-peregrinos-b-v5.png`.
- **Bloques copiados:** fases `HEROE-F2`, `ERUDITO-F3`; golpes/poderes `HEROE-P03`; efectos `FX-03` (Líneas de velocidad), `FX-05` (Destello en la hoja); escenario `biblioteca/escenarios/shadow-slave/sendero-peregrinos.md` «Fondo limpio · B»; objetos `biblioteca/objetos/shadow-slave/espada-corta-heroe.md` «Fragmento para planos».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 1 s en montaje. Genera el clip más corto que dé el modelo y recorta a 1 s.

**Imagen**
```
Medium shot, low angle: Hero drawing his sword and already standing beside Scholar. Characters: Hero: strikingly handsome young soldier, athletic lean build, perfect symmetrical features, calm amber-brown eyes, short light-brown hair swept to one side, soot on his right cheek, fully clothed in a plain brown leather cuirass scratched with three parallel gouges and smeared with mud over an ash-stained dark olive green wool tunic, dark brown trousers and leather boots, a short sword on the left hip, no cape; Scholar: tall, thin, elegant man, unsettlingly handsome long face, pale grey eyes, calculating half smile, dark brown hair with grey temples swept back, short neat stubble, fully clothed in a slate blue-grey tunic under a short-haired dark grey fur cloak reaching mid-leg with its collar turned up, held closed with one hand, wrists wrapped in cloth strips with no shackles or metal cuffs, plain soldier's boots, leaning on a wooden spear like a staff. Action: Hero dashing forward as a blur, speed lines, short sword low. Set: an empty narrow flat ancient path carved smoothly into black rock at dusk, winding in long curves like a dragon's tail, patches of snow, a drop on one side, the outer edge a smooth worn rounded lip flush with the path with no raised curb, no parapet and no railing, one continuous carved rock surface with no paving slabs, no trees or bushes, the last cold blue light fading from the sky, no sun, deepening shadows. Objects: a well-kept imperial short sword with a polished bright edge, a clean straight bronze crossguard, a new cord-wrapped grip and a round bronze pommel. Effects: anime speed lines streaking past the subject; a glint of light running along the blade. Light and color: a glint on the blade, last cold light. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
Hero vanishes from one spot and is beside Scholar in a blur, a glint running along the drawn blade; speed lines; static camera, half a second of silence after. Keep character designs identical to the reference image.
```

### N.º 101 · `sunny-rey-BH-P4` · 1 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BH-P4-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (4 de 4 aprobadas; máximo 4 imágenes por toma):
  - REF-08 (Héroe · hoja de vistas, fase 2 sucio y rayado (HEROE-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-08-heroe-f2-v3.png`.
  - REF-24 (Erudito (Scholar) · hoja de vistas, fase 3): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-24-erudito-f3-v5.png`.
  - REF-54 (Objeto · espada corta de Héroe): **aprobada** con nota → `biblioteca/objetos/shadow-slave/referencias/ref-54-espada-corta-heroe-v3.png`.
  - REF-29 (Sendero de los peregrinos · momento B (atardecer, cap. 12)): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-29-sendero-peregrinos-b-v5.png`.
- **Bloques copiados:** fases `HEROE-F2`, `ERUDITO-F3`; golpes/poderes `HEROE-G08`; efectos `FX-10` (Sacudida de cámara); escenario `biblioteca/escenarios/shadow-slave/sendero-peregrinos.md` «Fondo limpio · B»; objetos `biblioteca/objetos/shadow-slave/espada-corta-heroe.md` «Fragmento para planos».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 1 s en montaje. Genera el clip más corto que dé el modelo y recorta a 1 s.

**Imagen**
```
Medium shot framed from the waist up, low angle: the flat of the blade coming down out of frame, the leg never visible, Scholar in silhouette. Characters: Hero: strikingly handsome young soldier, athletic lean build, perfect symmetrical features, calm amber-brown eyes, short light-brown hair swept to one side, soot on his right cheek, fully clothed in a plain brown leather cuirass scratched with three parallel gouges and smeared with mud over an ash-stained dark olive green wool tunic, dark brown trousers and leather boots, a short sword on the left hip, no cape; Scholar: tall, thin, elegant man, unsettlingly handsome long face, pale grey eyes, calculating half smile, dark brown hair with grey temples swept back, short neat stubble, fully clothed in a slate blue-grey tunic under a short-haired dark grey fur cloak reaching mid-leg with its collar turned up, held closed with one hand, wrists wrapped in cloth strips with no shackles or metal cuffs, plain soldier's boots, leaning on a wooden spear like a staff. Action: Hero raises his short sword flat side down over a tall man in a fur cloak on a narrow path carved into black rock, the moment before the strike. Set: an empty narrow flat ancient path carved smoothly into black rock at dusk, winding in long curves like a dragon's tail, patches of snow, a drop on one side, the outer edge a smooth worn rounded lip flush with the path with no raised curb, no parapet and no railing, one continuous carved rock surface with no paving slabs, no trees or bushes, the last cold blue light fading from the sky, no sun, deepening shadows. Objects: a well-kept imperial short sword with a polished bright edge, a clean straight bronze crossguard, a new cord-wrapped grip and a round bronze pommel. Effects: camera shake in the direction of the hit. Light and color: last cold light, silhouette. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
The flat of the blade swings down and out of the bottom of the frame; camera shake on the hit; cut immediately. Keep character designs identical to the reference image.
```

### N.º 102 · `sunny-rey-BH-P5` · 2 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BH-P5-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-05 (Sunny · hoja de vistas, fase 3 capa y botas (SUNNY-F3)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-05-sunny-f3-v1.png`.
  - REF-20 (Sunny · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-20-sunny-expresiones-v1.png`.
  - REF-29 (Sendero de los peregrinos · momento B (atardecer, cap. 12)): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-29-sendero-peregrinos-b-v5.png`.
- **Bloques copiados:** fases `SUNNY-F3`; efectos `FX-10` (Sacudida de cámara); escenario `biblioteca/escenarios/shadow-slave/sendero-peregrinos.md` «Fondo limpio · B».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 2 s.

**Imagen**
```
Close-up, eye level: Sunny's face, the second crack off-frame, suppressed fear, wide eyes and tight lips. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey tunic and trousers under a heavy grey-brown fur cloak too big for him, tied at the throat, with dried dark rust-brown stains on the collar, sturdy dark leather officer's boots too big for him, wrists wrapped in dirty cloth strips. Set: an empty narrow flat ancient path carved smoothly into black rock at dusk, winding in long curves like a dragon's tail, patches of snow, a drop on one side, the outer edge a smooth worn rounded lip flush with the path with no raised curb, no parapet and no railing, one continuous carved rock surface with no paving slabs, no trees or bushes, the last cold blue light fading from the sky, no sun, deepening shadows. Effects: camera shake in the direction of the hit. Light and color: last cold light. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija con sacudida corta en edición (FX-10) justo con el crujido.

### N.º 103 · `sunny-rey-BH-P6` · 5 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BH-P6-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-29 (Sendero de los peregrinos · momento B (atardecer, cap. 12)): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-29-sendero-peregrinos-b-v5.png`.
  - REF-08 (Héroe · hoja de vistas, fase 2 sucio y rayado (HEROE-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-08-heroe-f2-v3.png`.
  - REF-24 (Erudito (Scholar) · hoja de vistas, fase 3): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-24-erudito-f3-v5.png`.
- **Bloques copiados:** fases `HEROE-F2`, `ERUDITO-F3`; escenario `biblioteca/escenarios/shadow-slave/sendero-peregrinos.md` «Establishing · B · atardecer (cap. 12)».
- **Duración:** 5 s.

**Imagen**
```
Wide shot, high angle, static: small figures in the snow, Hero dragging Scholar down the path. Characters: Hero: strikingly handsome young soldier, athletic lean build, perfect symmetrical features, calm amber-brown eyes, short light-brown hair swept to one side, soot on his right cheek, fully clothed in a plain brown leather cuirass scratched with three parallel gouges and smeared with mud over an ash-stained dark olive green wool tunic, dark brown trousers and leather boots, a short sword on the left hip, no cape; Scholar: tall, thin, elegant man, unsettlingly handsome long face, pale grey eyes, calculating half smile, dark brown hair with grey temples swept back, short neat stubble, fully clothed in a slate blue-grey tunic under a short-haired dark grey fur cloak reaching mid-leg with its collar turned up, held closed with one hand, wrists wrapped in cloth strips with no shackles or metal cuffs, plain soldier's boots, leaning on a wooden spear like a staff. Set: a narrow, flat, ancient path carved smoothly into the black rock of a jagged mountain at dusk, barely wide enough for two people, winding in long curves like the tail of a sleeping dragon, patches of snow, a sheer drop on one side, the outer edge a smooth worn rounded lip flush with the path with no raised curb, no parapet and no railing, one continuous carved rock surface with no paving slabs, no trees or bushes, the last cold blue light of the day fading from the sky with no sun visible, deepening shadows along the rock wall, wind, two figures on it. Light and color: dusk. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Paneo muy lento siguiendo el arrastre (3–4 % del ancho en 5 s).

### N.º 104 · `sunny-rey-BH-P7` · 5 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BH-P7-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-29 (Sendero de los peregrinos · momento B (atardecer, cap. 12)): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-29-sendero-peregrinos-b-v5.png`.
  - REF-05 (Sunny · hoja de vistas, fase 3 capa y botas (SUNNY-F3)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-05-sunny-f3-v1.png`.
- **Bloques copiados:** fases `SUNNY-F3`; escenario `biblioteca/escenarios/shadow-slave/sendero-peregrinos.md` «Fondo limpio · B».
- **Narración / diálogo (storyboard):** N15.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 5 s.

**Imagen**
```
Wide shot, eye level: Sunny alone on the path, terrible screams far away off-frame. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey tunic and trousers under a heavy grey-brown fur cloak too big for him, tied at the throat, with dried dark rust-brown stains on the collar, sturdy dark leather officer's boots too big for him, wrists wrapped in dirty cloth strips. Set: an empty narrow flat ancient path carved smoothly into black rock at dusk, winding in long curves like a dragon's tail, patches of snow, a drop on one side, the outer edge a smooth worn rounded lip flush with the path with no raised curb, no parapet and no railing, one continuous carved rock surface with no paving slabs, no trees or bushes, the last cold blue light fading from the sky, no sun, deepening shadows. Light and color: the last grey before sunset. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Fundido de salida.


### Bloque I · La cueva (caps. 12–13) · 14 planos · 3 [VIDEO] · 11 [IMAGEN FIJA]

### N.º 105 · `sunny-rey-BI-P1` · 4 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BI-P1-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-29 (Sendero de los peregrinos · momento B (atardecer, cap. 12)): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-29-sendero-peregrinos-b-v5.png`.
  - REF-05 (Sunny · hoja de vistas, fase 3 capa y botas (SUNNY-F3)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-05-sunny-f3-v1.png`.
  - REF-08 (Héroe · hoja de vistas, fase 2 sucio y rayado (HEROE-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-08-heroe-f2-v3.png`.
- **Bloques copiados:** fases `SUNNY-F3`, `HEROE-F2`; escenario `biblioteca/escenarios/shadow-slave/sendero-peregrinos.md` «Establishing · B · atardecer (cap. 12)».
- **Duración:** 4 s.

**Imagen**
```
Wide shot, eye level, static: tall rocks beside the path, Sunny and Hero squeezing into a narrow crack in the rock. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey tunic and trousers under a heavy grey-brown fur cloak too big for him, tied at the throat, with dried dark rust-brown stains on the collar, sturdy dark leather officer's boots too big for him, wrists wrapped in dirty cloth strips; Hero: strikingly handsome young soldier, athletic lean build, perfect symmetrical features, calm amber-brown eyes, short light-brown hair swept to one side, soot on his right cheek, fully clothed in a plain brown leather cuirass scratched with three parallel gouges and smeared with mud over an ash-stained dark olive green wool tunic, dark brown trousers and leather boots, a short sword on the left hip, no cape. Set: a narrow, flat, ancient path carved smoothly into the black rock of a jagged mountain at dusk, barely wide enough for two people, winding in long curves like the tail of a sleeping dragon, patches of snow, a sheer drop on one side, the outer edge a smooth worn rounded lip flush with the path with no raised curb, no parapet and no railing, one continuous carved rock surface with no paving slabs, no trees or bushes, the last cold blue light of the day fading from the sky with no sun visible, deepening shadows along the rock wall, wind, two figures on it. Light and color: dusk fading out. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Oscurecimiento progresivo de la imagen en 4 s.

### N.º 106 · `sunny-rey-BI-P2` · 5 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BI-P2-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (4 de 4 aprobadas; máximo 4 imágenes por toma):
  - REF-31 (Cueva sin fuego · visión de Sunny): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-31-cueva-sin-fuego-vision-v1.png`.
  - REF-05 (Sunny · hoja de vistas, fase 3 capa y botas (SUNNY-F3)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-05-sunny-f3-v1.png`.
  - REF-08 (Héroe · hoja de vistas, fase 2 sucio y rayado (HEROE-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-08-heroe-f2-v3.png`.
  - REF-54 (Objeto · espada corta de Héroe): **aprobada** con nota → `biblioteca/objetos/shadow-slave/referencias/ref-54-espada-corta-heroe-v3.png`.
- **Bloques copiados:** fases `SUNNY-F3`, `HEROE-F2`; golpes/poderes `SUNNY-P03`; escenario `biblioteca/escenarios/shadow-slave/cueva-sin-fuego.md` «Establishing (visión de Sunny)»; objetos `biblioteca/objetos/shadow-slave/espada-corta-heroe.md` «Fragmento para planos».
- **Duración:** 5 s.

**Imagen**
```
Wide shot, eye level, static: inside in total darkness, the two sitting facing each other against opposite walls, Hero not guarding his sword and unable to sense Sunny. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey tunic and trousers under a heavy grey-brown fur cloak too big for him, tied at the throat, with dried dark rust-brown stains on the collar, sturdy dark leather officer's boots too big for him, wrists wrapped in dirty cloth strips; Hero: strikingly handsome young soldier, athletic lean build, perfect symmetrical features, calm amber-brown eyes, short light-brown hair swept to one side, soot on his right cheek, fully clothed in a plain brown leather cuirass scratched with three parallel gouges and smeared with mud over an ash-stained dark olive green wool tunic, dark brown trousers and leather boots, a short sword on the left hip, no cape. Action: pitch black small cave, a soldier staring blindly into the dark past a thin figure sitting motionless against the rock wall, only faint cold outlines visible. Set: inside a small hidden rock cave at night with no fire, reached through a narrow crack in the mountainside, seen with unnatural clarity in cold desaturated blue-grey tones with no light source, two figures sitting facing each other with their backs against opposite walls, a soldier in a leather cuirass near the entrance crack. Objects: a well-kept imperial short sword with a polished bright edge, a clean straight bronze crossguard, a new cord-wrapped grip and a round bronze pommel. Light and color: Sunny's vision: desaturated blue-grey. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Sin movimiento.

### N.º 107 · `sunny-rey-BI-P3` · 7 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BI-P3-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-50 (Cueva sin fuego · sin visión (negro de Héroe)): **aprobada** → `biblioteca/escenarios/shadow-slave/referencias/ref-50-cueva-sin-fuego-negro-v1.png`.
  - REF-08 (Héroe · hoja de vistas, fase 2 sucio y rayado (HEROE-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-08-heroe-f2-v3.png`.
  - REF-21 (Héroe · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-21-heroe-expresiones-v1.png`.
- **Bloques copiados:** fases `HEROE-F2`; escenario `biblioteca/escenarios/shadow-slave/cueva-sin-fuego.md` «Fondo limpio · sin visión».
- **Narración / diálogo (storyboard):** D12.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 7 s.

**Imagen**
```
Close-up, low angle: Hero confessing he means to kill him while he sleeps, a sacred duty, stoic calm. Characters: Hero: strikingly handsome young soldier, athletic lean build, perfect symmetrical features, calm amber-brown eyes, short light-brown hair swept to one side, soot on his right cheek, fully clothed in a plain brown leather cuirass scratched with three parallel gouges and smeared with mud over an ash-stained dark olive green wool tunic, dark brown trousers and leather boots, a short sword on the left hip, no cape. Set: a completely dark small rock cave, only a narrow vertical crack of faint dark blue night visible. Light and color: black, a minimal edge of light only on Hero. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Empuje imperceptible (100 % a 104 % en 7 s) mientras habla (D12).

### N.º 108 · `sunny-rey-BI-P4` · 4 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BI-P4-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-31 (Cueva sin fuego · visión de Sunny): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-31-cueva-sin-fuego-vision-v1.png`.
  - REF-05 (Sunny · hoja de vistas, fase 3 capa y botas (SUNNY-F3)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-05-sunny-f3-v1.png`.
  - REF-20 (Sunny · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-20-sunny-expresiones-v1.png`.
- **Bloques copiados:** fases `SUNNY-F3`; golpes/poderes `SUNNY-P03`; escenario `biblioteca/escenarios/shadow-slave/cueva-sin-fuego.md` «Fondo limpio · visión de Sunny».
- **Narración / diálogo (storyboard):** N16.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 4 s.

**Imagen**
```
Close-up, eye level: Sunny watching him in the dark, no edge of light on him, like one more shadow. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey tunic and trousers under a heavy grey-brown fur cloak too big for him, tied at the throat, with dried dark rust-brown stains on the collar, sturdy dark leather officer's boots too big for him, wrists wrapped in dirty cloth strips. Action: pitch black small cave, a soldier staring blindly into the dark past a thin figure sitting motionless against the rock wall, only faint cold outlines visible. Set: an empty small hidden rock cave with no fire, a narrow vertical crack as the only entrance, cold desaturated blue-grey clarity with no light source. Light and color: blue-grey. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Empuje lento de 100 % a 108 % en 4 s.

### N.º 109 · `sunny-rey-BI-P5` · 2 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BI-P5-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-05 (Sunny · hoja de vistas, fase 3 capa y botas (SUNNY-F3)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-05-sunny-f3-v1.png`.
  - REF-20 (Sunny · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-20-sunny-expresiones-v1.png`.
- **Bloques copiados:** fases `SUNNY-F3`; efectos `FX-09` (Ojos antes del poder); escenario `biblioteca/escenarios/shadow-slave/cueva-sin-fuego.md` «Fondo limpio · visión de Sunny».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 2 s.

**Imagen**
```
Extreme close-up of Sunny's eyes, eye level: the card he has kept hidden. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey tunic and trousers under a heavy grey-brown fur cloak too big for him, tied at the throat, with dried dark rust-brown stains on the collar, sturdy dark leather officer's boots too big for him, wrists wrapped in dirty cloth strips. Set: an empty small hidden rock cave with no fire, a narrow vertical crack as the only entrance, cold desaturated blue-grey clarity with no light source. Effects: extreme close-up of the eyes, fast push-in. Light and color: blue-grey. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Empuje rápido de 100 % a 120 % en 2 s. Corte a blanco.

### N.º 110 · `sunny-rey-BI-P6` · 4 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BI-P6-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-60 (Objeto · las bayas rojas (veneno)): **aprobada** con nota → `biblioteca/objetos/shadow-slave/referencias/ref-60-bloodbane-v1.png`.
  - REF-59 (Objeto · cantimploras): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-59-cantimploras-v1.png`.
  - REF-05 (Sunny · hoja de vistas, fase 3 capa y botas (SUNNY-F3)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-05-sunny-f3-v1.png`.
- **Bloques copiados:** fases `SUNNY-F3`; efectos `SS-FX-04` (Bloodbane: las bayas), `FX-07` (Kagenashi); objetos `biblioteca/objetos/shadow-slave/bloodbane.md` «Fragmento para planos», `biblioteca/objetos/shadow-slave/cantimploras.md` «Fragmento para planos».
- **Narración / diálogo (storyboard):** N17 (inicio).
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 4 s.

**Imagen**
```
Detail shot, eye level, flashback: crimson berries crushed between Sunny's fingers, the juice dripping into a leather water flask. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey tunic and trousers under a heavy grey-brown fur cloak too big for him, tied at the throat, with dried dark rust-brown stains on the collar, sturdy dark leather officer's boots too big for him, wrists wrapped in dirty cloth strips. Objects: small low bushes of twisted black almost leafless branches scattered in the snow where the old paved road ends and the sharp rocks begin, a few steps from the edge of the fire circle, more clusters here and there along the road, glossy pea-sized crimson berries with frost on them; flattened pear-shaped hardened brown leather water flasks with visible stitching and wooden stoppers on cords. Effects: small red berries crushed between fingers, dark red juice dripping into a leather canteen; flat colors with no shadows, kagenashi style. Light and color: kagenashi flat colors, crimson is the only red of the video. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Entra desde blanco; goteo opcional como capa animada en edición.

### N.º 111 · `sunny-rey-BI-P7` · 6 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BI-P7-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-59 (Objeto · cantimploras): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-59-cantimploras-v1.png`.
  - REF-27 (Shifty · hoja de vistas, fase 3): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-27-shifty-f3-v5.png`.
- **Bloques copiados:** fases `SHIFTY-F3`; efectos `FX-07` (Kagenashi); objetos `biblioteca/objetos/shadow-slave/cantimploras.md` «Fragmento para planos».
- **Narración / diálogo (storyboard):** N17.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 6 s.

**Imagen**
```
Detail shot, eye level, flashback: the row of leather flasks, one set apart with an extra knot in its strap, and Shifty drinking, pale. Characters: Shifty: wiry scrawny man, hunched and visibly weak, shivering, pallid grey sickly skin, sunken cheeks, deep dark circles, cracked lips, small dull light-brown eyes, unevenly shaved hair, patchy stubble, fully clothed in a sleeveless mud-brown tunic and ragged dark brown trousers with no coat, mismatched rings on his fingers and on a cord around his neck, a short sword stuck through his rope belt, feet wrapped in cloth rags. Objects: flattened pear-shaped hardened brown leather water flasks with visible stitching and wooden stoppers on cords. Effects: flat colors with no shadows, kagenashi style. Light and color: kagenashi flat colors. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Paneo lento a lo largo de la hilera (6 s). Corte a blanco.

### N.º 112 · `sunny-rey-BI-P8` · 3 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BI-P8-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (4 de 4 aprobadas; máximo 4 imágenes por toma):
  - REF-09 (Héroe · hoja de vistas, fase 3 envenenado (HEROE-F3)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-09-heroe-f3-v3.png`.
  - REF-21 (Héroe · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-21-heroe-expresiones-v1.png`.
  - REF-50 (Cueva sin fuego · sin visión (negro de Héroe)): **aprobada** → `biblioteca/escenarios/shadow-slave/referencias/ref-50-cueva-sin-fuego-negro-v1.png`.
  - REF-54 (Objeto · espada corta de Héroe): **aprobada** con nota → `biblioteca/objetos/shadow-slave/referencias/ref-54-espada-corta-heroe-v3.png`.
- **Bloques copiados:** fases `HEROE-F3`; escenario `biblioteca/escenarios/shadow-slave/cueva-sin-fuego.md` «Fondo limpio · sin visión»; objetos `biblioteca/objetos/shadow-slave/espada-corta-heroe.md` «Fragmento para planos».
- **Narración / diálogo (storyboard):** D2.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 3 s.

**Imagen**
```
Medium shot, low angle: Hero rising to his feet, sword still sheathed, saying he will make it quick. Characters: Hero: strikingly handsome young soldier, athletic lean build, perfect features gone grey and sickly, cold sweat on his forehead, darkened lips, cold amber-brown eyes, short light-brown hair, fully clothed in a scratched plain brown leather cuirass over a stained dark olive green wool tunic with a dark stain at the collar, a short sword on the left hip, no cape, standing upright. Set: a completely dark small rock cave, only a narrow vertical crack of faint dark blue night visible. Objects: a well-kept imperial short sword with a polished bright edge, a clean straight bronze crossguard, a new cord-wrapped grip and a round bronze pommel. Light and color: black, a thin edge of light. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Empuje imperceptible (100 % a 103 %).

### N.º 113 · `sunny-rey-BI-P9` · 3 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BI-P9-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-09 (Héroe · hoja de vistas, fase 3 envenenado (HEROE-F3)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-09-heroe-f3-v3.png`.
  - REF-31 (Cueva sin fuego · visión de Sunny): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-31-cueva-sin-fuego-vision-v1.png`.
- **Bloques copiados:** fases `HEROE-F3`; golpes/poderes `HEROE-P01`; efectos `SS-FX-09` (Efecto del veneno); escenario `biblioteca/escenarios/shadow-slave/cueva-sin-fuego.md` «Fondo limpio · visión de Sunny».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 3 s en montaje. Genera el clip más corto que dé el modelo y recorta a 3 s.

**Imagen**
```
Medium shot, eye level: Hero doubling over, his back to the camera, dark drops on the stone. Characters: Hero: strikingly handsome young soldier, athletic lean build, perfect features gone grey and sickly, cold sweat on his forehead, darkened lips, cold amber-brown eyes, short light-brown hair, fully clothed in a scratched plain brown leather cuirass over a stained dark olive green wool tunic with a dark stain at the collar, a short sword on the left hip, no cape, standing upright. Action: Hero doubling over in a pitch black cave, face turned away from camera, dark ink droplets on the stone floor, then straightening up. Set: an empty small hidden rock cave with no fire, a narrow vertical crack as the only entrance, cold desaturated blue-grey clarity with no light source. Effects: a figure doubling over in the dark, face turned away from camera, dark ink droplets on the stone floor. Light and color: blue-grey. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
Hero suddenly doubles over with his face turned away from camera, his shoulders heaving, dark ink droplets hitting the stone; static camera. Keep character designs identical to the reference image.
```

### N.º 114 · `sunny-rey-BI-P10` · 4 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BI-P10-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-09 (Héroe · hoja de vistas, fase 3 envenenado (HEROE-F3)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-09-heroe-f3-v3.png`.
  - REF-21 (Héroe · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-21-heroe-expresiones-v1.png`.
  - REF-50 (Cueva sin fuego · sin visión (negro de Héroe)): **aprobada** → `biblioteca/escenarios/shadow-slave/referencias/ref-50-cueva-sin-fuego-negro-v1.png`.
- **Bloques copiados:** fases `HEROE-F3`; golpes/poderes `HEROE-P01`; escenario `biblioteca/escenarios/shadow-slave/cueva-sin-fuego.md` «Fondo limpio · sin visión».
- **Narración / diálogo (storyboard):** N18.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 4 s.

**Imagen**
```
Medium shot, low angle: Hero straightening up again, cold-eyed, surviving. Characters: Hero: strikingly handsome young soldier, athletic lean build, perfect features gone grey and sickly, cold sweat on his forehead, darkened lips, cold amber-brown eyes, short light-brown hair, fully clothed in a scratched plain brown leather cuirass over a stained dark olive green wool tunic with a dark stain at the collar, a short sword on the left hip, no cape, standing upright. Action: Hero doubling over in a pitch black cave, face turned away from camera, dark ink droplets on the stone floor, then straightening up. Set: a completely dark small rock cave, only a narrow vertical crack of faint dark blue night visible. Light and color: black, a thin edge of light. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Empuje lento de 100 % a 108 % en 4 s.

### N.º 115 · `sunny-rey-BI-P11` · 2 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BI-P11-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-05 (Sunny · hoja de vistas, fase 3 capa y botas (SUNNY-F3)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-05-sunny-f3-v1.png`.
  - REF-31 (Cueva sin fuego · visión de Sunny): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-31-cueva-sin-fuego-vision-v1.png`.
- **Bloques copiados:** fases `SUNNY-F3`; escenario `biblioteca/escenarios/shadow-slave/cueva-sin-fuego.md` «Fondo limpio · visión de Sunny».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 2 s en montaje. Genera el clip más corto que dé el modelo y recorta a 2 s.

**Imagen**
```
Medium shot framed from the waist up, eye level: Sunny turning toward the crack to flee. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey tunic and trousers under a heavy grey-brown fur cloak too big for him, tied at the throat, with dried dark rust-brown stains on the collar, sturdy dark leather officer's boots too big for him, wrists wrapped in dirty cloth strips. Set: an empty small hidden rock cave with no fire, a narrow vertical crack as the only entrance, cold desaturated blue-grey clarity with no light source. Light and color: blue-grey, the line of the crack. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
Sunny twists and lunges toward the faint crack of the entrance; the camera follows him; half a second of silence at the end. Keep character designs identical to the reference image.
```

### N.º 116 · `sunny-rey-BI-P12` · 1 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BI-P12-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-05 (Sunny · hoja de vistas, fase 3 capa y botas (SUNNY-F3)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-05-sunny-f3-v1.png`.
  - REF-14 (Sunny · hoja de vistas, fase 4 herido (SUNNY-F4)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-14-sunny-f4-v1.png`.
  - REF-20 (Sunny · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-20-sunny-expresiones-v1.png`.
- **Bloques copiados:** fases `SUNNY-F3` → `SUNNY-F4`; golpes/poderes `HEROE-G09`; efectos `FX-01` (Impact frame) **en edición, no va en el prompt**, `FX-10` (Sacudida de cámara); escenario `biblioteca/escenarios/shadow-slave/cueva-sin-fuego.md` «Fondo limpio · visión de Sunny».
- **FX-01:** la imagen y el video van **en color**. El impact frame en blanco y negro lo pone el editor sobre el cuadro de contacto.
- **Cambio de fase dentro del plano** (SUNNY-F3 → SUNNY-F4): la imagen usa la primera fase. Si el modelo de video admite fotograma final, genera otra imagen con el mismo prompt cambiando el bloque por el de la última fase y úsala como final.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 1 s en montaje. Genera el clip más corto que dé el modelo y recorta a 1 s.

**Imagen**
```
Close-up from in front of Sunny, eye level: something hits his back and throws him toward the rock wall, Hero and whatever he hits with never visible. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey tunic and trousers under a heavy grey-brown fur cloak too big for him, tied at the throat, with dried dark rust-brown stains on the collar, sturdy dark leather officer's boots too big for him, wrists wrapped in dirty cloth strips. Action: pitch black small cave, a thin cloaked figure thrown forward toward the rock wall by an unseen blow from behind, face twisted in silent pain, the attacker out of frame. Set: an empty small hidden rock cave with no fire, a narrow vertical crack as the only entrance, cold desaturated blue-grey clarity with no light source. Effects: camera shake in the direction of the hit. Light and color: full color, the cold blue grey of the cave. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
He is hurled forward toward the camera and the rock wall, face twisted in silent pain, full color throughout; violent camera shake. Keep character designs identical to the reference image.
```

### N.º 117 · `sunny-rey-BI-P13` · 3 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BI-P13-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-31 (Cueva sin fuego · visión de Sunny): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-31-cueva-sin-fuego-vision-v1.png`.
  - REF-14 (Sunny · hoja de vistas, fase 4 herido (SUNNY-F4)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-14-sunny-f4-v1.png`.
  - REF-09 (Héroe · hoja de vistas, fase 3 envenenado (HEROE-F3)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-09-heroe-f3-v3.png`.
- **Bloques copiados:** fases `SUNNY-F4`, `HEROE-F3`; escenario `biblioteca/escenarios/shadow-slave/cueva-sin-fuego.md` «Fondo limpio · visión de Sunny».
- **Duración:** 3 s.

**Imagen**
```
Wide shot, eye level, static: Sunny on the ground against the wall, Hero standing as a silhouette in the black. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale grey skin, bluish lips, frost in his messy black hair and eyelashes, sunken dull very dark grey eyes, a dark smear at the corner of his mouth, bruises and scratches on his face and hands, fully clothed in a torn ragged ash-grey tunic and a torn grey-brown fur cloak covered in dark rust-brown stains, snow-caked dark leather boots, hunched over, left hand pressed to the left side of his chest; Hero: strikingly handsome young soldier, athletic lean build, perfect features gone grey and sickly, cold sweat on his forehead, darkened lips, cold amber-brown eyes, short light-brown hair, fully clothed in a scratched plain brown leather cuirass over a stained dark olive green wool tunic with a dark stain at the collar, a short sword on the left hip, no cape, standing upright. Set: an empty small hidden rock cave with no fire, a narrow vertical crack as the only entrance, cold desaturated blue-grey clarity with no light source. Light and color: blue-grey, Hero in black. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Sin movimiento.

### N.º 118 · `sunny-rey-BI-P14` · 4 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BI-P14-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-30 (Sendero de los peregrinos · momento C (luna)): **aprobada** → `biblioteca/escenarios/shadow-slave/referencias/ref-30-sendero-peregrinos-c-v5.png`.
  - REF-14 (Sunny · hoja de vistas, fase 4 herido (SUNNY-F4)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-14-sunny-f4-v1.png`.
- **Bloques copiados:** fases `SUNNY-F4`; golpes/poderes `SUNNY-G10`; escenario `biblioteca/escenarios/shadow-slave/sendero-peregrinos.md` «Fondo limpio · C».
- **Narración / diálogo (storyboard):** N19.
- **Duración:** 4 s.

**Imagen**
```
Wide shot, eye level: Sunny coming out of the crack onto the path, hunched, his hand pressed to his left side, stars and a pale moon. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale grey skin, bluish lips, frost in his messy black hair and eyelashes, sunken dull very dark grey eyes, a dark smear at the corner of his mouth, bruises and scratches on his face and hands, fully clothed in a torn ragged ash-grey tunic and a torn grey-brown fur cloak covered in dark rust-brown stains, snow-caked dark leather boots, hunched over, left hand pressed to the left side of his chest. Action: Sunny stumbling along a narrow moonlit path carved into black rock, hunched over, left hand pressed to the left side of his chest, breath steaming. Set: an empty narrow flat path carved into black rock at night, open sky on one side, the outer edge a smooth worn rounded lip flush with the path with no raised curb, no parapet and no railing, one continuous carved rock surface with no paving slabs, no trees or bushes, a pale bright moon, long hard shadows, still air. Light and color: pale bright moon, nothing warm. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Paneo de seguimiento lento de izquierda a derecha (5 % del ancho en 4 s).


### Bloque J · La campana (caps. 13–14) · 15 planos · 5 [VIDEO] · 10 [IMAGEN FIJA]

### N.º 119 · `sunny-rey-BJ-P1` · 3 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BJ-P1-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-30 (Sendero de los peregrinos · momento C (luna)): **aprobada** → `biblioteca/escenarios/shadow-slave/referencias/ref-30-sendero-peregrinos-c-v5.png`.
  - REF-14 (Sunny · hoja de vistas, fase 4 herido (SUNNY-F4)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-14-sunny-f4-v1.png`.
- **Bloques copiados:** fases `SUNNY-F4`; escenario `biblioteca/escenarios/shadow-slave/sendero-peregrinos.md` «Establishing · C · sendero bajo la luna».
- **Duración:** 3 s.

**Imagen**
```
Wide shot, eye level, static: Sunny stopping on the path, out of breath. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale grey skin, bluish lips, frost in his messy black hair and eyelashes, sunken dull very dark grey eyes, a dark smear at the corner of his mouth, bruises and scratches on his face and hands, fully clothed in a torn ragged ash-grey tunic and a torn grey-brown fur cloak covered in dark rust-brown stains, snow-caked dark leather boots, hunched over, left hand pressed to the left side of his chest. Set: a narrow flat path carved into black rock high on a jagged mountain at night, open sky and a drop on one side, the outer edge a smooth worn rounded lip flush with the path with no raised curb, no parapet and no railing, one continuous carved rock surface with no paving slabs, no trees or bushes, patches of snow, a pale bright moon and stars casting long hard shadows, perfectly still air, the summit visible above. Light and color: pale moon, long shadows. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Vaho en partículas.

### N.º 120 · `sunny-rey-BJ-P2` · 4 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BJ-P2-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (4 de 4 aprobadas; máximo 4 imágenes por toma):
  - REF-09 (Héroe · hoja de vistas, fase 3 envenenado (HEROE-F3)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-09-heroe-f3-v3.png`.
  - REF-21 (Héroe · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-21-heroe-expresiones-v1.png`.
  - REF-30 (Sendero de los peregrinos · momento C (luna)): **aprobada** → `biblioteca/escenarios/shadow-slave/referencias/ref-30-sendero-peregrinos-c-v5.png`.
  - REF-54 (Objeto · espada corta de Héroe): **aprobada** con nota → `biblioteca/objetos/shadow-slave/referencias/ref-54-espada-corta-heroe-v3.png`.
- **Bloques copiados:** fases `HEROE-F3`; golpes/poderes `HEROE-G03`; efectos `FX-05` (Destello en la hoja); escenario `biblioteca/escenarios/shadow-slave/sendero-peregrinos.md` «Fondo limpio · C»; objetos `biblioteca/objetos/shadow-slave/espada-corta-heroe.md` «Fragmento para planos».
- **Narración / diálogo (storyboard):** D3.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 4 s en montaje. Genera el clip más corto que dé el modelo y recorta a 4 s.

**Imagen**
```
Medium shot, low angle: Hero catching up, drawing his sword and asking if he has any last words. Characters: Hero: strikingly handsome young soldier, athletic lean build, perfect features gone grey and sickly, cold sweat on his forehead, darkened lips, cold amber-brown eyes, short light-brown hair, fully clothed in a scratched plain brown leather cuirass over a stained dark olive green wool tunic with a dark stain at the collar, a short sword on the left hip, no cape, standing upright. Action: Hero draws his short sword in one smooth motion on a narrow moonlit path, a glint of light running along the blade, his face grey and cold. Set: an empty narrow flat path carved into black rock at night, open sky on one side, the outer edge a smooth worn rounded lip flush with the path with no raised curb, no parapet and no railing, one continuous carved rock surface with no paving slabs, no trees or bushes, a pale bright moon, long hard shadows, still air. Objects: a well-kept imperial short sword with a polished bright edge, a clean straight bronze crossguard, a new cord-wrapped grip and a round bronze pommel. Effects: a glint of light running along the blade. Light and color: moonlight on the blade. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
Hero draws the short sword in one smooth pull, a glint runs along the blade, he lowers it and speaks; static low camera. Keep character designs identical to the reference image.
```

### N.º 121 · `sunny-rey-BJ-P3` · 6 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BJ-P3-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-14 (Sunny · hoja de vistas, fase 4 herido (SUNNY-F4)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-14-sunny-f4-v1.png`.
  - REF-20 (Sunny · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-20-sunny-expresiones-v1.png`.
- **Bloques copiados:** fases `SUNNY-F4`; escenario `biblioteca/escenarios/shadow-slave/sendero-peregrinos.md` «Fondo limpio · C».
- **Narración / diálogo (storyboard):** N20.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 6 s.

**Imagen**
```
Close-up, eye level: Sunny not answering, just breathing, exhausted. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale grey skin, bluish lips, frost in his messy black hair and eyelashes, sunken dull very dark grey eyes, a dark smear at the corner of his mouth, bruises and scratches on his face and hands, fully clothed in a torn ragged ash-grey tunic and a torn grey-brown fur cloak covered in dark rust-brown stains, snow-caked dark leather boots, hunched over, left hand pressed to the left side of his chest. Set: an empty narrow flat path carved into black rock at night, open sky on one side, the outer edge a smooth worn rounded lip flush with the path with no raised curb, no parapet and no railing, one continuous carved rock surface with no paving slabs, no trees or bushes, a pale bright moon, long hard shadows, still air. Light and color: pale moon. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Empuje lento de 100 % a 110 % en 6 s. Vaho en partículas.

### N.º 122 · `sunny-rey-BJ-P4` · 2 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BJ-P4-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-14 (Sunny · hoja de vistas, fase 4 herido (SUNNY-F4)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-14-sunny-f4-v1.png`.
  - REF-20 (Sunny · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-20-sunny-expresiones-v1.png`.
- **Bloques copiados:** fases `SUNNY-F4`; efectos `FX-09` (Ojos antes del poder); escenario `biblioteca/escenarios/shadow-slave/sendero-peregrinos.md` «Fondo limpio · C».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 2 s.

**Imagen**
```
Extreme close-up of Sunny's eyes, eye level: calculating, just before the Memory. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale grey skin, bluish lips, frost in his messy black hair and eyelashes, sunken dull very dark grey eyes, a dark smear at the corner of his mouth, bruises and scratches on his face and hands, fully clothed in a torn ragged ash-grey tunic and a torn grey-brown fur cloak covered in dark rust-brown stains, snow-caked dark leather boots, hunched over, left hand pressed to the left side of his chest. Set: an empty narrow flat path carved into black rock at night, open sky on one side, the outer edge a smooth worn rounded lip flush with the path with no raised curb, no parapet and no railing, one continuous carved rock surface with no paving slabs, no trees or bushes, a pale bright moon, long hard shadows, still air. Effects: extreme close-up of the eyes, fast push-in. Light and color: moonlight in his eyes. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Empuje rápido de 100 % a 120 % en 2 s.

### N.º 123 · `sunny-rey-BJ-P5` · 2 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BJ-P5-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-19 (Objeto · Campana de Plata): **aprobada** con nota → `biblioteca/objetos/shadow-slave/referencias/ref-19-campana-plata-v1.png`.
  - REF-14 (Sunny · hoja de vistas, fase 4 herido (SUNNY-F4)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-14-sunny-f4-v1.png`.
- **Bloques copiados:** fases `SUNNY-F4`; golpes/poderes `SUNNY-P06`; efectos `SS-FX-08` (Recuerdo que aparece); escenario `biblioteca/escenarios/shadow-slave/sendero-peregrinos.md` «Fondo limpio · C»; objetos `biblioteca/objetos/shadow-slave/campana-plata.md` «Fragmento para planos».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 2 s en montaje. Genera el clip más corto que dé el modelo y recorta a 2 s.

**Imagen**
```
Detail shot, eye level: the small silver bell appearing in Sunny's palm. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale grey skin, bluish lips, frost in his messy black hair and eyelashes, sunken dull very dark grey eyes, a dark smear at the corner of his mouth, bruises and scratches on his face and hands, fully clothed in a torn ragged ash-grey tunic and a torn grey-brown fur cloak covered in dark rust-brown stains, snow-caked dark leather boots, hunched over, left hand pressed to the left side of his chest. Action: a small silver bell appearing out of thin air in Sunny's open palm, faint motes of silver light. Set: an empty narrow flat path carved into black rock at night, open sky on one side, the outer edge a smooth worn rounded lip flush with the path with no raised curb, no parapet and no railing, one continuous carved rock surface with no paving slabs, no trees or bushes, a pale bright moon, long hard shadows, still air. Objects: a small silver hand bell held between his fingers. Effects: a small silver bell appearing out of thin air in an open palm, faint motes of silver light, then fading away. Light and color: cold silver. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
Silver motes gather in the open palm and form the small bell; static camera. Keep character designs identical to the reference image.
```

### N.º 124 · `sunny-rey-BJ-P6` · 2 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BJ-P6-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (4 de 4 aprobadas; máximo 4 imágenes por toma):
  - REF-19 (Objeto · Campana de Plata): **aprobada** con nota → `biblioteca/objetos/shadow-slave/referencias/ref-19-campana-plata-v1.png`.
  - REF-14 (Sunny · hoja de vistas, fase 4 herido (SUNNY-F4)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-14-sunny-f4-v1.png`.
  - REF-09 (Héroe · hoja de vistas, fase 3 envenenado (HEROE-F3)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-09-heroe-f3-v3.png`.
  - REF-30 (Sendero de los peregrinos · momento C (luna)): **aprobada** → `biblioteca/escenarios/shadow-slave/referencias/ref-30-sendero-peregrinos-c-v5.png`.
- **Bloques copiados:** fases `SUNNY-F4`, `HEROE-F3`; golpes/poderes `SUNNY-G05`; efectos `FX-08` (Anillo de sonido); escenario `biblioteca/escenarios/shadow-slave/sendero-peregrinos.md` «Fondo limpio · C»; objetos `biblioteca/objetos/shadow-slave/campana-plata.md` «Fragmento para planos».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 2 s en montaje. Genera el clip más corto que dé el modelo y recorta a 2 s.

**Imagen**
```
Wide overhead shot looking straight down: Sunny shaking the bell once, a ring of sound spreading across the snow of the path, Hero facing him. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale grey skin, bluish lips, frost in his messy black hair and eyelashes, sunken dull very dark grey eyes, a dark smear at the corner of his mouth, bruises and scratches on his face and hands, fully clothed in a torn ragged ash-grey tunic and a torn grey-brown fur cloak covered in dark rust-brown stains, snow-caked dark leather boots, hunched over, left hand pressed to the left side of his chest; Hero: strikingly handsome young soldier, athletic lean build, perfect features gone grey and sickly, cold sweat on his forehead, darkened lips, cold amber-brown eyes, short light-brown hair, fully clothed in a scratched plain brown leather cuirass over a stained dark olive green wool tunic with a dark stain at the collar, a short sword on the left hip, no cape, standing upright. Action: Sunny raises a small silver hand bell and shakes it once on a moonlit mountain path, a visible ring of sound rippling outward across the snow. Set: an empty narrow flat path carved into black rock at night, open sky on one side, the outer edge a smooth worn rounded lip flush with the path with no raised curb, no parapet and no railing, one continuous carved rock surface with no paving slabs, no trees or bushes, a pale bright moon, long hard shadows, still air. Objects: a small silver hand bell held between his fingers. Effects: a visible ring of sound rippling outward across the ground. Light and color: silver and blue. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
Sunny shakes the bell once and a visible ring of sound ripples outward across the snow; static overhead camera. Keep character designs identical to the reference image.
```

### N.º 125 · `sunny-rey-BJ-P7` · 3 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BJ-P7-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (1 de 1 aprobadas; máximo 4 imágenes por toma):
  - REF-46 (Montaña negra): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-46-montana-negra-v1.png`.
- **Bloques copiados:** efectos `FX-08` (Anillo de sonido); escenario `biblioteca/escenarios/shadow-slave/montana-negra.md` «Establishing».
- **Duración:** 3 s.

**Imagen**
```
Extreme wide shot, eye level: the sound carrying away across the mountain, kilometers away. Set: a lone jagged black mountain towering far above a snowy mountain range at night, a sharp crooked main peak with three smaller teeth along the right ridge, black basalt streaked with ice and snow, bright moonlight outlining the ridge, snow blowing from the crests in a fierce wind. Effects: a visible ring of sound rippling outward across the ground. Light and color: pale moon over the summit. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Anillo de sonido (FX-08) animado en edición: un círculo plata que se expande y se apaga.

### N.º 126 · `sunny-rey-BJ-P8` · 3 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BJ-P8-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-09 (Héroe · hoja de vistas, fase 3 envenenado (HEROE-F3)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-09-heroe-f3-v3.png`.
  - REF-21 (Héroe · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-21-heroe-expresiones-v1.png`.
  - REF-30 (Sendero de los peregrinos · momento C (luna)): **aprobada** → `biblioteca/escenarios/shadow-slave/referencias/ref-30-sendero-peregrinos-c-v5.png`.
- **Bloques copiados:** fases `HEROE-F3`; escenario `biblioteca/escenarios/shadow-slave/sendero-peregrinos.md` «Fondo limpio · C»; objetos `biblioteca/objetos/shadow-slave/espada-corta-heroe.md` «Fragmento para planos».
- **Narración / diálogo (storyboard):** D4, D5.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 3 s.

**Imagen**
```
Medium shot, eye level: Hero annoyed, demanding where he hid it and shouting at him to stop. Characters: Hero: strikingly handsome young soldier, athletic lean build, perfect features gone grey and sickly, cold sweat on his forehead, darkened lips, cold amber-brown eyes, short light-brown hair, fully clothed in a scratched plain brown leather cuirass over a stained dark olive green wool tunic with a dark stain at the collar, a short sword on the left hip, no cape, standing upright. Set: an empty narrow flat path carved into black rock at night, open sky on one side, the outer edge a smooth worn rounded lip flush with the path with no raised curb, no parapet and no railing, one continuous carved rock surface with no paving slabs, no trees or bushes, a pale bright moon, long hard shadows, still air. Objects: a well-kept imperial short sword with a polished bright edge, a clean straight bronze crossguard, a new cord-wrapped grip and a round bronze pommel. Light and color: moonlight. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Empuje muy leve (100 % a 103 %).

### N.º 127 · `sunny-rey-BJ-P9` · 2 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BJ-P9-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-19 (Objeto · Campana de Plata): **aprobada** con nota → `biblioteca/objetos/shadow-slave/referencias/ref-19-campana-plata-v1.png`.
  - REF-14 (Sunny · hoja de vistas, fase 4 herido (SUNNY-F4)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-14-sunny-f4-v1.png`.
- **Bloques copiados:** fases `SUNNY-F4`; efectos `SS-FX-08` (Recuerdo que aparece); escenario `biblioteca/escenarios/shadow-slave/sendero-peregrinos.md` «Fondo limpio · C»; objetos `biblioteca/objetos/shadow-slave/campana-plata.md` «Fragmento para planos».
- **Narración / diálogo (storyboard):** D6.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 2 s en montaje. Genera el clip más corto que dé el modelo y recorta a 2 s.

**Imagen**
```
Detail shot, eye level: the bell fading out of Sunny's hand. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale grey skin, bluish lips, frost in his messy black hair and eyelashes, sunken dull very dark grey eyes, a dark smear at the corner of his mouth, bruises and scratches on his face and hands, fully clothed in a torn ragged ash-grey tunic and a torn grey-brown fur cloak covered in dark rust-brown stains, snow-caked dark leather boots, hunched over, left hand pressed to the left side of his chest. Set: an empty narrow flat path carved into black rock at night, open sky on one side, the outer edge a smooth worn rounded lip flush with the path with no raised curb, no parapet and no railing, one continuous carved rock surface with no paving slabs, no trees or bushes, a pale bright moon, long hard shadows, still air. Objects: a small silver hand bell held between his fingers. Effects: a small silver bell appearing out of thin air in an open palm, faint motes of silver light, then fading away. Light and color: silver fading out. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
The bell dissolves into faint silver motes that drift away from the open palm; static camera. Keep character designs identical to the reference image.
```

### N.º 128 · `sunny-rey-BJ-P10` · 5 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BJ-P10-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-14 (Sunny · hoja de vistas, fase 4 herido (SUNNY-F4)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-14-sunny-f4-v1.png`.
  - REF-20 (Sunny · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-20-sunny-expresiones-v1.png`.
- **Bloques copiados:** fases `SUNNY-F4`; golpes/poderes `SUNNY-G04`; escenario `biblioteca/escenarios/shadow-slave/sendero-peregrinos.md` «Fondo limpio · C».
- **Narración / diálogo (storyboard):** D7.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 5 s.

**Imagen**
```
Close-up, low angle, static: Sunny silent, holding his breath, lips sealed, nothing moving. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale grey skin, bluish lips, frost in his messy black hair and eyelashes, sunken dull very dark grey eyes, a dark smear at the corner of his mouth, bruises and scratches on his face and hands, fully clothed in a torn ragged ash-grey tunic and a torn grey-brown fur cloak covered in dark rust-brown stains, snow-caked dark leather boots, hunched over, left hand pressed to the left side of his chest. Action: Sunny standing perfectly still on a narrow moonlit path carved into black rock, hunched, holding his breath, lips sealed, eyes wide and fixed on the darkness beyond the soldier in front of him. Set: an empty narrow flat path carved into black rock at night, open sky on one side, the outer edge a smooth worn rounded lip flush with the path with no raised curb, no parapet and no railing, one continuous carved rock surface with no paving slabs, no trees or bushes, a pale bright moon, long hard shadows, still air. Light and color: hard moonlight. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija y quieta del todo: ningún movimiento de cámara (el silencio es el golpe).

### N.º 129 · `sunny-rey-BJ-P11` · 4 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BJ-P11-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-09 (Héroe · hoja de vistas, fase 3 envenenado (HEROE-F3)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-09-heroe-f3-v3.png`.
  - REF-21 (Héroe · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-21-heroe-expresiones-v1.png`.
  - REF-30 (Sendero de los peregrinos · momento C (luna)): **aprobada** → `biblioteca/escenarios/shadow-slave/referencias/ref-30-sendero-peregrinos-c-v5.png`.
- **Bloques copiados:** fases `HEROE-F3`; escenario `biblioteca/escenarios/shadow-slave/sendero-peregrinos.md` «Fondo limpio · C»; objetos `biblioteca/objetos/shadow-slave/espada-corta-heroe.md` «Fragmento para planos».
- **Narración / diálogo (storyboard):** D8.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 4 s.

**Imagen**
```
Medium shot, eye level: Hero growing furious, demanding why he will not speak, darkness behind him. Characters: Hero: strikingly handsome young soldier, athletic lean build, perfect features gone grey and sickly, cold sweat on his forehead, darkened lips, cold amber-brown eyes, short light-brown hair, fully clothed in a scratched plain brown leather cuirass over a stained dark olive green wool tunic with a dark stain at the collar, a short sword on the left hip, no cape, standing upright. Set: an empty narrow flat path carved into black rock at night, open sky on one side, the outer edge a smooth worn rounded lip flush with the path with no raised curb, no parapet and no railing, one continuous carved rock surface with no paving slabs, no trees or bushes, a pale bright moon, long hard shadows, still air. Objects: a well-kept imperial short sword with a polished bright edge, a clean straight bronze crossguard, a new cord-wrapped grip and a round bronze pommel. Light and color: moonlight, black behind. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Empuje imperceptible (100 % a 103 %).

### N.º 130 · `sunny-rey-BJ-P12` · 2 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BJ-P12-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-14 (Sunny · hoja de vistas, fase 4 herido (SUNNY-F4)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-14-sunny-f4-v1.png`.
  - REF-20 (Sunny · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-20-sunny-expresiones-v1.png`.
- **Bloques copiados:** fases `SUNNY-F4`; golpes/poderes `SUNNY-P01`; efectos `FX-09` (Ojos antes del poder); escenario `biblioteca/escenarios/shadow-slave/sendero-peregrinos.md` «Fondo limpio · C».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 2 s.

**Imagen**
```
Extreme close-up of Sunny's eyes, eye level: looking past Hero into the darkness. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale grey skin, bluish lips, frost in his messy black hair and eyelashes, sunken dull very dark grey eyes, a dark smear at the corner of his mouth, bruises and scratches on his face and hands, fully clothed in a torn ragged ash-grey tunic and a torn grey-brown fur cloak covered in dark rust-brown stains, snow-caked dark leather boots, hunched over, left hand pressed to the left side of his chest. Action: night scene seen with unnatural clarity, cold blue tones, every detail sharp. Set: an empty narrow flat path carved into black rock at night, open sky on one side, the outer edge a smooth worn rounded lip flush with the path with no raised curb, no parapet and no railing, one continuous carved rock surface with no paving slabs, no trees or bushes, a pale bright moon, long hard shadows, still air. Effects: extreme close-up of the eyes, fast push-in. Light and color: blue-grey. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija (sin empuje, como pide el storyboard).

### N.º 131 · `sunny-rey-BJ-P13` · 2 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BJ-P13-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-09 (Héroe · hoja de vistas, fase 3 envenenado (HEROE-F3)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-09-heroe-f3-v3.png`.
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
  - REF-02 (Rey de la Montaña · hoja de detalle de cabeza): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-02-rey-de-la-montana-cabeza-v1.png`.
- **Bloques copiados:** fases `HEROE-F3`, `REY-F3`; golpes/poderes `REY-G02`; efectos `SS-FX-02` (Ojos del Rey en la oscuridad); escenario `biblioteca/escenarios/shadow-slave/sendero-peregrinos.md` «Fondo limpio · C».
- **Narración / diálogo (storyboard):** D9.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 2 s.

**Imagen**
```
Medium shot, low angle: Hero starting to say "What..."; behind him in the darkness, five milky eyes and a huge silhouette. Characters: Hero: strikingly handsome young soldier, athletic lean build, perfect features gone grey and sickly, cold sweat on his forehead, darkened lips, cold amber-brown eyes, short light-brown hair, fully clothed in a scratched plain brown leather cuirass over a stained dark olive green wool tunic with a dark stain at the collar, a short sword on the left hip, no cape, standing upright; the Mountain King: hunched four-meter-tall monster with thick dirty yellowish-grey fur matted with ice and frost, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin. Action: the blind Mountain King snapping its head toward a sound, five milky white eyes unfocused and unmoving. Set: an empty narrow flat path carved into black rock at night, open sky on one side, the outer edge a smooth worn rounded lip flush with the path with no raised curb, no parapet and no railing, one continuous carved rock surface with no paving slabs, no trees or bushes, a pale bright moon, long hard shadows, still air. Effects: five milky pupil-less eyes glowing pale in the darkness. Light and color: silhouette in black. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Los ojos del fondo entran con un fundido rápido (6 fotogramas); medio segundo de silencio.

### N.º 132 · `sunny-rey-BJ-P14` · 1 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BJ-P14-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-09 (Héroe · hoja de vistas, fase 3 envenenado (HEROE-F3)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-09-heroe-f3-v3.png`.
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
  - REF-54 (Objeto · espada corta de Héroe): **aprobada** con nota → `biblioteca/objetos/shadow-slave/referencias/ref-54-espada-corta-heroe-v3.png`.
- **Bloques copiados:** fases `HEROE-F3`, `REY-F3 + espada en la muñeca (cap. 14)`; golpes/poderes `REY-G08`, `HEROE-G10`, `HEROE-P03`; efectos `FX-01` (Impact frame) **en edición, no va en el prompt**, `FX-02` (Smear); escenario `biblioteca/escenarios/shadow-slave/sendero-peregrinos.md` «Fondo limpio · C»; objetos `biblioteca/objetos/shadow-slave/espada-corta-heroe.md` «Fragmento para planos».
- **FX-01:** la imagen y el video van **en color**. El impact frame en blanco y negro lo pone el editor sobre el cuadro de contacto.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 1 s en montaje. Genera el clip más corto que dé el modelo y recorta a 1 s.

**Imagen**
```
Medium shot, low angle: Hero spinning with his sword at full speed and driving it into the monster's wrist, but the monster has already seized him from behind, silhouette. Characters: Hero: strikingly handsome young soldier, athletic lean build, perfect features gone grey and sickly, cold sweat on his forehead, darkened lips, cold amber-brown eyes, short light-brown hair, fully clothed in a scratched plain brown leather cuirass over a stained dark olive green wool tunic with a dark stain at the collar, a short sword on the left hip, no cape, standing upright; the Mountain King: hunched four-meter-tall monster with thick dirty yellowish-grey fur matted with ice and frost, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin, a short sword buried to the crossguard in the wrist of its upper right arm. Action: on a moonlit mountain path, a huge furred silhouette rises out of the darkness behind a soldier and seizes him from behind with its long arms, silhouette only; Hero spins with his short sword at full speed on a moonlit mountain path, the blade sinking into the wrist of a huge furred arm that already grips him from behind, silhouette; Hero dashing forward as a blur, speed lines, short sword low. Set: an empty narrow flat path carved into black rock at night, open sky on one side, the outer edge a smooth worn rounded lip flush with the path with no raised curb, no parapet and no railing, one continuous carved rock surface with no paving slabs, no trees or bushes, a pale bright moon, long hard shadows, still air. Objects: a well-kept imperial short sword with a polished bright edge, a clean straight bronze crossguard, a new cord-wrapped grip and a round bronze pommel. Effects: smear frames, stretched motion blur shapes along the swing. Light and color: full color, cold moonlight on black rock. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
Hero whirls with a smear of the blade, the sword sinks into the huge wrist as the long arms close around him from behind, full color throughout; silhouette only; sharp camera jolt. Keep character designs identical to the reference image.
```

### N.º 133 · `sunny-rey-BJ-P15` · 5 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BJ-P15-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-30 (Sendero de los peregrinos · momento C (luna)): **aprobada** → `biblioteca/escenarios/shadow-slave/referencias/ref-30-sendero-peregrinos-c-v5.png`.
  - REF-14 (Sunny · hoja de vistas, fase 4 herido (SUNNY-F4)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-14-sunny-f4-v1.png`.
- **Bloques copiados:** fases `SUNNY-F4`; golpes/poderes `SUNNY-G10`; escenario `biblioteca/escenarios/shadow-slave/sendero-peregrinos.md` «Establishing · C · sendero bajo la luna».
- **Duración:** 5 s.

**Imagen**
```
Wide shot, eye level: Sunny fleeing uphill, a small figure under the moon, Hero's screams off-frame. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale grey skin, bluish lips, frost in his messy black hair and eyelashes, sunken dull very dark grey eyes, a dark smear at the corner of his mouth, bruises and scratches on his face and hands, fully clothed in a torn ragged ash-grey tunic and a torn grey-brown fur cloak covered in dark rust-brown stains, snow-caked dark leather boots, hunched over, left hand pressed to the left side of his chest. Action: Sunny stumbling along a narrow moonlit path carved into black rock, hunched over, left hand pressed to the left side of his chest, breath steaming. Set: a narrow flat path carved into black rock high on a jagged mountain at night, open sky and a drop on one side, the outer edge a smooth worn rounded lip flush with the path with no raised curb, no parapet and no railing, one continuous carved rock surface with no paving slabs, no trees or bushes, patches of snow, a pale bright moon and stars casting long hard shadows, perfectly still air, the summit visible above. Light and color: pale moon. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Fundido de salida.


### Bloque K · El altar (cap. 14) · 15 planos · 6 [VIDEO] · 9 [IMAGEN FIJA]

### N.º 134 · `sunny-rey-BK-P1` · 6 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BK-P1-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-10 (Templo de la cima · exterior): **aprobada** → `biblioteca/escenarios/shadow-slave/referencias/ref-10-templo-cima-exterior-v1.png`.
  - REF-14 (Sunny · hoja de vistas, fase 4 herido (SUNNY-F4)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-14-sunny-f4-v1.png`.
- **Bloques copiados:** fases `SUNNY-F4`; escenario `biblioteca/escenarios/shadow-slave/templo-cima.md` «Establishing · exterior».
- **Narración / diálogo (storyboard):** N21 (inicio).
- **Duración:** 6 s.

**Imagen**
```
Extreme wide shot, low angle: the summit, Sunny small and hunched at the foot of the bone-strewn staircase. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale grey skin, bluish lips, frost in his messy black hair and eyelashes, sunken dull very dark grey eyes, a dark smear at the corner of his mouth, bruises and scratches on his face and hands, fully clothed in a torn ragged ash-grey tunic and a torn grey-brown fur cloak covered in dark rust-brown stains, snow-caked dark leather boots, hunched over, left hand pressed to the left side of his chest. Set: a colossal ruined temple of black marble on a flat snow-covered rock plateau at the summit of a black mountain at night, eight colossal fluted black marble columns, a triangular pediment and frieze with fine worn reliefs of faceless figures, cracked walls, parts of the roof collapsed, tall bronze doors broken inward as if crushed by a giant hand, a wide snowy staircase strewn with thousands of white bones of humans and monsters, bright moonlight, starry sky, perfectly still air. Light and color: high moon, white bones in the snow. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Grúa simulada: escala de 110 % a 100 % con inclinación hacia arriba hasta el frontón en 6 s.

### N.º 135 · `sunny-rey-BK-P2` · 3 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BK-P2-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-10 (Templo de la cima · exterior): **aprobada** → `biblioteca/escenarios/shadow-slave/referencias/ref-10-templo-cima-exterior-v1.png`.
  - REF-14 (Sunny · hoja de vistas, fase 4 herido (SUNNY-F4)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-14-sunny-f4-v1.png`.
  - REF-20 (Sunny · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-20-sunny-expresiones-v1.png`.
- **Bloques copiados:** fases `SUNNY-F4`; escenario `biblioteca/escenarios/shadow-slave/templo-cima.md` «Fondo limpio · exterior».
- **Narración / diálogo (storyboard):** N21.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 3 s.

**Imagen**
```
Medium shot framed from the waist up, high angle: Sunny climbing the staircase among the bones, barely standing, frost in his hair and eyelashes. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale grey skin, bluish lips, frost in his messy black hair and eyelashes, sunken dull very dark grey eyes, a dark smear at the corner of his mouth, bruises and scratches on his face and hands, fully clothed in a torn ragged ash-grey tunic and a torn grey-brown fur cloak covered in dark rust-brown stains, snow-caked dark leather boots, hunched over, left hand pressed to the left side of his chest. Set: an empty colossal ruined black marble temple on a snowy summit plateau at night, eight colossal columns, worn reliefs on the pediment, collapsed roof, broken tall doors, a snowy staircase covered in white bones, moonlight. Light and color: moonlight. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Paneo lento hacia arriba siguiendo la subida (3 s).

### N.º 136 · `sunny-rey-BK-P3` · 4 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BK-P3-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-10 (Templo de la cima · exterior): **aprobada** → `biblioteca/escenarios/shadow-slave/referencias/ref-10-templo-cima-exterior-v1.png`.
  - REF-14 (Sunny · hoja de vistas, fase 4 herido (SUNNY-F4)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-14-sunny-f4-v1.png`.
- **Bloques copiados:** fases `SUNNY-F4`; golpes/poderes `SUNNY-P04`; efectos `SS-FX-05` (Guardián invisible); escenario `biblioteca/escenarios/shadow-slave/templo-cima.md` «Fondo limpio · exterior».
- **Narración / diálogo (storyboard):** N21 (final).
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 4 s en montaje. Genera el clip más corto que dé el modelo y recorta a 4 s.

**Imagen**
```
Medium shot, eye level: an invisible guardian approaching Sunny on the staircase, the air rippling, snow swirling in a circle, then drifting away. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale grey skin, bluish lips, frost in his messy black hair and eyelashes, sunken dull very dark grey eyes, a dark smear at the corner of his mouth, bruises and scratches on his face and hands, fully clothed in a torn ragged ash-grey tunic and a torn grey-brown fur cloak covered in dark rust-brown stains, snow-caked dark leather boots, hunched over, left hand pressed to the left side of his chest. Action: Sunny climbing a snowy stairway strewn with old bones toward a ruined black marble temple, the air beside him rippling around an invisible presence that drifts away. Set: an empty colossal ruined black marble temple on a snowy summit plateau at night, eight colossal columns, worn reliefs on the pediment, collapsed roof, broken tall doors, a snowy staircase covered in white bones, moonlight. Effects: the air rippling like heat haze around an invisible shapeless presence, snow swirling around it, then drifting away. Light and color: moonlight, rippling air. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
Beside Sunny the air ripples like heat haze and the snow swirls in a slow circle, then the disturbance drifts away and the wind stops; static camera. Keep character designs identical to the reference image.
```

### N.º 137 · `sunny-rey-BK-P4` · 5 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BK-P4-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-11 (Templo de la cima · interior): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-11-templo-cima-interior-v1.png`.
  - REF-16 (Sombras del dios · hoja de forma (SOMBRAS-F1 a F4)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-16-sombras-del-dios-v1.png`.
  - REF-14 (Sunny · hoja de vistas, fase 4 herido (SUNNY-F4)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-14-sunny-f4-v1.png`.
- **Bloques copiados:** fases `SUNNY-F4`, `SOMBRAS-F1`; escenario `biblioteca/escenarios/shadow-slave/templo-cima.md` «Establishing · interior».
- **Duración:** 5 s.

**Imagen**
```
Wide shot, eye level, static: inside the great hall, Sunny small at the entrance, the shadows surrounding the circles of moonlight without touching them. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale grey skin, bluish lips, frost in his messy black hair and eyelashes, sunken dull very dark grey eyes, a dark smear at the corner of his mouth, bruises and scratches on his face and hands, fully clothed in a torn ragged ash-grey tunic and a torn grey-brown fur cloak covered in dark rust-brown stains, snow-caked dark leather boots, hunched over, left hand pressed to the left side of his chest; deep black shadows lying still around circles of silver moonlight on a snowy marble floor, sharp clean edges. Set: inside a vast ruined black marble hall at night, two rows of colossal columns, five holes in the collapsed roof pouring moonlight down in cascades into five circles of silver light on a floor of snow and ice, deep black shadows surrounding the circles without touching them, at the far end a single block of black marble as wide as a bed, dry and clean, the only thing without snow. Light and color: only circles of moonlight and black. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Nieve fina cayendo por los agujeros, en partículas.

### N.º 138 · `sunny-rey-BK-P5` · 4 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BK-P5-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-51 (Templo · detalle del altar): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-51-templo-cima-altar-v1.png`.
  - REF-14 (Sunny · hoja de vistas, fase 4 herido (SUNNY-F4)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-14-sunny-f4-v1.png`.
- **Bloques copiados:** fases `SUNNY-F4`; golpes/poderes `SUNNY-G11`; escenario `biblioteca/escenarios/shadow-slave/templo-cima.md` «Detalle · altar».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 4 s.

**Imagen**
```
Medium shot, high angle: Sunny lying down on the altar, a single dry block of black marble as wide as a bed. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale grey skin, bluish lips, frost in his messy black hair and eyelashes, sunken dull very dark grey eyes, a dark smear at the corner of his mouth, bruises and scratches on his face and hands, fully clothed in a torn ragged ash-grey tunic and a torn grey-brown fur cloak covered in dark rust-brown stains, snow-caked dark leather boots, hunched over, left hand pressed to the left side of his chest. Action: Sunny lying on his back on a wide black marble altar in a ruined hall, circles of silver moonlight on the snowy floor, deep shadows around them, eyes half closed, a dark smear at the corner of his mouth. Set: a single block of polished black marble as wide as a bed, dry and spotless, worn reliefs on its sides, snow all around it but none on it, a circle of moonlight at its edge. Light and color: the last circle of moonlight cutting the altar out of the dark. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Empuje muy lento (100 % a 104 %).

### N.º 139 · `sunny-rey-BK-P6` · 3 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BK-P6-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-14 (Sunny · hoja de vistas, fase 4 herido (SUNNY-F4)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-14-sunny-f4-v1.png`.
  - REF-20 (Sunny · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-20-sunny-expresiones-v1.png`.
  - REF-51 (Templo · detalle del altar): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-51-templo-cima-altar-v1.png`.
- **Bloques copiados:** fases `SUNNY-F4`; escenario `biblioteca/escenarios/shadow-slave/templo-cima.md` «Detalle · altar».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 3 s.

**Imagen**
```
Close-up, overhead: Sunny lying on his back, eyes half open, frost on his eyelashes, exhausted. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale grey skin, bluish lips, frost in his messy black hair and eyelashes, sunken dull very dark grey eyes, a dark smear at the corner of his mouth, bruises and scratches on his face and hands, fully clothed in a torn ragged ash-grey tunic and a torn grey-brown fur cloak covered in dark rust-brown stains, snow-caked dark leather boots, hunched over, left hand pressed to the left side of his chest. Set: a single block of polished black marble as wide as a bed, dry and spotless, worn reliefs on its sides, snow all around it but none on it, a circle of moonlight at its edge. Light and color: cold moonlight. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Sin movimiento.

### N.º 140 · `sunny-rey-BK-P7` · 5 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BK-P7-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
  - REF-02 (Rey de la Montaña · hoja de detalle de cabeza): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-02-rey-de-la-montana-cabeza-v1.png`.
  - REF-11 (Templo de la cima · interior): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-11-templo-cima-interior-v1.png`.
- **Bloques copiados:** fases `REY-F3 + espada en la muñeca (cap. 14)`; golpes/poderes `REY-G03`; efectos `SS-FX-02` (Ojos del Rey en la oscuridad); escenario `biblioteca/escenarios/shadow-slave/templo-cima.md` «Fondo limpio · interior».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 5 s.

**Imagen**
```
Wide shot, low angle: the monster's silhouette in the broken doorway, backlit by the moon, raising its head and sniffing, Hero's sword in its wrist. Characters: the Mountain King: hunched four-meter-tall monster with thick dirty yellowish-grey fur matted with ice and frost, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin, a short sword buried to the crossguard in the wrist of its upper right arm. Action: the Mountain King standing in the broken doorway of a ruined black marble temple, raising its head and sniffing the air, silhouette against the moonlight, five milky blind eyes. Set: an empty vast ruined black marble hall, colossal columns, five circles of silver moonlight on a snowy icy floor, deep black shadows around them, a dry clean black marble altar block as wide as a bed at the far end. Effects: five milky pupil-less eyes glowing pale in the darkness. Light and color: moonlight backlight. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Empuje lento de 100 % a 106 % en 5 s.

### N.º 141 · `sunny-rey-BK-P8` · 4 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BK-P8-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (4 de 4 aprobadas; máximo 4 imágenes por toma):
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
  - REF-11 (Templo de la cima · interior): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-11-templo-cima-interior-v1.png`.
  - REF-16 (Sombras del dios · hoja de forma (SOMBRAS-F1 a F4)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-16-sombras-del-dios-v1.png`.
  - REF-14 (Sunny · hoja de vistas, fase 4 herido (SUNNY-F4)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-14-sunny-f4-v1.png`.
- **Bloques copiados:** fases `REY-F3 + espada en la muñeca (cap. 14)`, `SOMBRAS-F1`, `SUNNY-F4`; golpes/poderes `REY-G03`; escenario `biblioteca/escenarios/shadow-slave/templo-cima.md` «Establishing · interior».
- **Duración:** 4 s en montaje. Genera el clip más corto que dé el modelo y recorta a 4 s.

**Imagen**
```
Wide shot, low angle: the monster advancing toward the altar from circle to circle of moonlight, Sunny on the altar in the foreground. Characters: the Mountain King: hunched four-meter-tall monster with thick dirty yellowish-grey fur matted with ice and frost, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin, a short sword buried to the crossguard in the wrist of its upper right arm; deep black shadows lying still around circles of silver moonlight on a snowy marble floor, sharp clean edges; Sunny: slight, lean young man, short and narrow-shouldered, pale grey skin, bluish lips, frost in his messy black hair and eyelashes, sunken dull very dark grey eyes, a dark smear at the corner of his mouth, bruises and scratches on his face and hands, fully clothed in a torn ragged ash-grey tunic and a torn grey-brown fur cloak covered in dark rust-brown stains, snow-caked dark leather boots, hunched over, left hand pressed to the left side of his chest. Action: the Mountain King standing in the broken doorway of a ruined black marble temple, raising its head and sniffing the air, silhouette against the moonlight, five milky blind eyes. Set: inside a vast ruined black marble hall at night, two rows of colossal columns, five holes in the collapsed roof pouring moonlight down in cascades into five circles of silver light on a floor of snow and ice, deep black shadows surrounding the circles without touching them, at the far end a single block of black marble as wide as a bed, dry and clean, the only thing without snow. Light and color: circles of moonlight on the ochre fur. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
The monster lumbers forward through the circles of moonlight, leaning on its long arms, head raised and sniffing; slow dolly back in front of it. Keep character designs identical to the reference image.
```

### N.º 142 · `sunny-rey-BK-P9` · 3 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BK-P9-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (1 de 1 aprobadas; máximo 4 imágenes por toma):
  - REF-51 (Templo · detalle del altar): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-51-templo-cima-altar-v1.png`.
- **Bloques copiados:** fases `SUNNY-F4`; golpes/poderes `SUNNY-G11`; efectos `SS-FX-06` (El altar absorbe); escenario `biblioteca/escenarios/shadow-slave/templo-cima.md` «Detalle · altar».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 3 s en montaje. Genera el clip más corto que dé el modelo y recorta a 3 s.

**Imagen**
```
Detail shot, eye level: dark droplets falling on the black marble of the altar and sinking into the stone, the mouth out of frame. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale grey skin, bluish lips, frost in his messy black hair and eyelashes, sunken dull very dark grey eyes, a dark smear at the corner of his mouth, bruises and scratches on his face and hands, fully clothed in a torn ragged ash-grey tunic and a torn grey-brown fur cloak covered in dark rust-brown stains, snow-caked dark leather boots, hunched over, left hand pressed to the left side of his chest. Action: Sunny lying on his back on a wide black marble altar in a ruined hall, circles of silver moonlight on the snowy floor, deep shadows around them, eyes half closed, a dark smear at the corner of his mouth. Set: a single block of polished black marble as wide as a bed, dry and spotless, worn reliefs on its sides, snow all around it but none on it, a circle of moonlight at its edge. Effects: dark droplets on a black marble altar sinking into the stone and vanishing, the surface left spotless. Light and color: black on black, an edge of moonlight. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
A few dark droplets land on the marble and sink into the stone until the surface is spotless again; static camera. Keep character designs identical to the reference image.
```

### N.º 143 · `sunny-rey-BK-P10` · 4 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BK-P10-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-51 (Templo · detalle del altar): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-51-templo-cima-altar-v1.png`.
  - REF-14 (Sunny · hoja de vistas, fase 4 herido (SUNNY-F4)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-14-sunny-f4-v1.png`.
- **Bloques copiados:** fases `SUNNY-F4`; efectos `SS-FX-03` (Mensaje del Hechizo); escenario `biblioteca/escenarios/shadow-slave/templo-cima.md` «Detalle · altar».
- **Narración / diálogo (storyboard):** H2.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 4 s.

**Imagen**
```
Medium shot, high angle: glowing runes hanging above the altar and Sunny. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale grey skin, bluish lips, frost in his messy black hair and eyelashes, sunken dull very dark grey eyes, a dark smear at the corner of his mouth, bruises and scratches on his face and hands, fully clothed in a torn ragged ash-grey tunic and a torn grey-brown fur cloak covered in dark rust-brown stains, snow-caked dark leather boots, hunched over, left hand pressed to the left side of his chest. Set: a single block of polished black marble as wide as a bed, dry and spotless, worn reliefs on its sides, snow all around it but none on it, a circle of moonlight at its edge. Effects: glowing ancient runes hanging in the air, faint silver light, an unknown alphabet. Light and color: silver light of the runes. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Runas con fundido de entrada y eco visual (leve duplicado que se desvanece).

### N.º 144 · `sunny-rey-BK-P11` · 6 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BK-P11-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-14 (Sunny · hoja de vistas, fase 4 herido (SUNNY-F4)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-14-sunny-f4-v1.png`.
  - REF-20 (Sunny · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-20-sunny-expresiones-v1.png`.
  - REF-16 (Sombras del dios · hoja de forma (SOMBRAS-F1 a F4)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-16-sombras-del-dios-v1.png`.
- **Bloques copiados:** fases `SUNNY-F4`; efectos `FX-09` (Ojos antes del poder); escenario `biblioteca/escenarios/shadow-slave/templo-cima.md` «Fondo limpio · interior».
- **Narración / diálogo (storyboard):** N22.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 6 s.

**Imagen**
```
Extreme close-up of Sunny's eyes, eye level: the shadows of the hall starting to move reflected in them, he does nothing. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale grey skin, bluish lips, frost in his messy black hair and eyelashes, sunken dull very dark grey eyes, a dark smear at the corner of his mouth, bruises and scratches on his face and hands, fully clothed in a torn ragged ash-grey tunic and a torn grey-brown fur cloak covered in dark rust-brown stains, snow-caked dark leather boots, hunched over, left hand pressed to the left side of his chest. Set: an empty vast ruined black marble hall, colossal columns, five circles of silver moonlight on a snowy icy floor, deep black shadows around them, a dry clean black marble altar block as wide as a bed at the far end. Effects: extreme close-up of the eyes, fast push-in. Light and color: moonlight, the first violet only in the reflection. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Empuje rápido de 100 % a 115 % en los primeros 2 s; luego se sostiene 4 s mientras se mueve el reflejo.

### N.º 145 · `sunny-rey-BK-P12` · 3 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BK-P12-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-16 (Sombras del dios · hoja de forma (SOMBRAS-F1 a F4)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-16-sombras-del-dios-v1.png`.
  - REF-11 (Templo de la cima · interior): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-11-templo-cima-interior-v1.png`.
- **Bloques copiados:** fases `SOMBRAS-F2`; golpes/poderes `SOMBRAS-P01`; efectos `SS-FX-01` (Sombras vivas); escenario `biblioteca/escenarios/shadow-slave/templo-cima.md` «Fondo limpio · interior».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 3 s en montaje. Genera el clip más corto que dé el modelo y recorta a 3 s.

**Imagen**
```
Medium shot, low angle: the shadows of the hall awakening around the circles of moonlight, a violet edge appearing. Characters: living shadows of a ruined black marble hall: pitch black matte shadow like ink, smooth tentacles with no suckers or scales, thick as small columns at the base and tapering to a point, a thin glowing violet edge along every outline, never entering the circles of moonlight on the floor; the deep black shadows around the circles of moonlight thickening and rising from the floor, their edges starting to ripple with a faint violet glow. Action: living shadows of a ruined black marble hall rising from the floor around circles of moonlight. Set: an empty vast ruined black marble hall, colossal columns, five circles of silver moonlight on a snowy icy floor, deep black shadows around them, a dry clean black marble altar block as wide as a bed at the far end. Effects: living shadows like black ink with violet edges. Light and color: violet on absolute black. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
The black shadows around the circles thicken and rise from the floor, their edges rippling with a faint violet glow; static camera. Keep character designs identical to the reference image.
```

### N.º 146 · `sunny-rey-BK-P13` · 2 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BK-P13-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-16 (Sombras del dios · hoja de forma (SOMBRAS-F1 a F4)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-16-sombras-del-dios-v1.png`.
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
  - REF-11 (Templo de la cima · interior): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-11-templo-cima-interior-v1.png`.
- **Bloques copiados:** fases `SOMBRAS-F3`, `REY-F3 + espada en la muñeca (cap. 14)`; golpes/poderes `SOMBRAS-G01`; efectos `SS-FX-07` (Tentáculos de sombra), `SS-FX-01` (Sombras vivas); escenario `biblioteca/escenarios/shadow-slave/templo-cima.md` «Fondo limpio · interior».
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 2 s en montaje. Genera el clip más corto que dé el modelo y recorta a 2 s.

**Imagen**
```
Wide shot, low angle: shadow tentacles seizing the arms and legs of the monster. Characters: living shadows of a ruined black marble hall: pitch black matte shadow like ink, smooth tentacles with no suckers or scales, thick as small columns at the base and tapering to a point, a thin glowing violet edge along every outline, never entering the circles of moonlight on the floor; dozens of black ink shadow tentacles with glowing violet edges rising from the floor and the bases of the columns, coiling twice around each of the four arms and the legs of a huge hunched furred monster and pulling them in opposite directions, the monster in silhouette breaking apart into black ink, nothing graphic; the Mountain King: hunched four-meter-tall monster with thick dirty yellowish-grey fur matted with ice and frost, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin, a short sword buried to the crossguard in the wrist of its upper right arm. Action: black ink shadow tentacles with glowing violet edges rising from the floor and the bases of the columns of a ruined black marble hall, coiling around the four arms and the legs of a huge hunched furred monster, never entering the circles of moonlight. Set: an empty vast ruined black marble hall, colossal columns, five circles of silver moonlight on a snowy icy floor, deep black shadows around them, a dry clean black marble altar block as wide as a bed at the far end. Effects: the shadows of the hall rising into long black ink tentacles with violet edges, wrapping around the arms and legs of a huge creature and pulling in opposite directions, its silhouette breaking apart into scattering black ink, nothing graphic; living shadows like black ink with violet edges. Light and color: violet against ochre. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
Black ink tentacles with violet edges lash up from the floor and coil around the four arms and legs; static low camera. Keep character designs identical to the reference image.
```

### N.º 147 · `sunny-rey-BK-P14` · 2 s · [VIDEO]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BK-P14-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-16 (Sombras del dios · hoja de forma (SOMBRAS-F1 a F4)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-16-sombras-del-dios-v1.png`.
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
- **Bloques copiados:** fases `SOMBRAS-F3`, `REY-F4`; golpes/poderes `SOMBRAS-G02`; efectos `FX-01` (Impact frame) **en edición, no va en el prompt**, `SS-FX-07` (Tentáculos de sombra), `FX-10` (Sacudida de cámara); escenario `biblioteca/escenarios/shadow-slave/templo-cima.md` «Fondo limpio · interior».
- **FX-01:** la imagen y el video van **en color**. El impact frame en blanco y negro lo pone el editor sobre el cuadro de contacto.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 2 s en montaje. Genera el clip más corto que dé el modelo y recorta a 2 s.

**Imagen**
```
Wide shot, low angle: the tentacles pulling the monster's limbs in opposite directions, its silhouette breaking apart into black ink. Characters: living shadows of a ruined black marble hall: pitch black matte shadow like ink, smooth tentacles with no suckers or scales, thick as small columns at the base and tapering to a point, a thin glowing violet edge along every outline, never entering the circles of moonlight on the floor; dozens of black ink shadow tentacles with glowing violet edges rising from the floor and the bases of the columns, coiling twice around each of the four arms and the legs of a huge hunched furred monster and pulling them in opposite directions, the monster in silhouette breaking apart into black ink, nothing graphic; the Mountain King seized by tentacles of black shadow with violet edges pulling its four arms and legs in opposite directions, its body breaking apart into black ink silhouettes, nothing graphic. Action: the shadow tentacles pull the monster's limbs in opposite directions, the monster spread wide in silhouette breaking apart into scattering black ink, nothing graphic. Set: an empty vast ruined black marble hall, colossal columns, five circles of silver moonlight on a snowy icy floor, deep black shadows around them, a dry clean black marble altar block as wide as a bed at the far end. Effects: the shadows of the hall rising into long black ink tentacles with violet edges, wrapping around the arms and legs of a huge creature and pulling in opposite directions, its silhouette breaking apart into scattering black ink, nothing graphic; camera shake in the direction of the hit. Light and color: full color, black ink with violet edges in cold moonlight. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Imagen a video** (solo movimiento y cámara)
```
Half a second of black, then the tentacles pull hard in opposite directions and the silhouette bursts into scattering black ink, full color throughout; camera shake. Keep character designs identical to the reference image.
```

### N.º 148 · `sunny-rey-BK-P15` · 6 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BK-P15-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (3 de 3 aprobadas; máximo 4 imágenes por toma):
  - REF-11 (Templo de la cima · interior): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-11-templo-cima-interior-v1.png`.
  - REF-16 (Sombras del dios · hoja de forma (SOMBRAS-F1 a F4)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-16-sombras-del-dios-v1.png`.
  - REF-14 (Sunny · hoja de vistas, fase 4 herido (SUNNY-F4)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-14-sunny-f4-v1.png`.
- **Bloques copiados:** fases `SOMBRAS-F4`, `SUNNY-F4`; efectos `SS-FX-03` (Mensaje del Hechizo); escenario `biblioteca/escenarios/shadow-slave/templo-cima.md` «Fondo limpio · interior».
- **Narración / diálogo (storyboard):** N23 (silencio), H3.
- **Duración:** 6 s.

**Imagen**
```
Wide shot, eye level, static: the shadows lying still again, the last black ink fading away, the circles of moonlight untouched, Sunny motionless on the altar, glowing runes in the air. Characters: the black ink shadow tentacles sinking back into the floor of the ruined black marble hall, their violet edges fading out, the deep black shadows lying still again around circles of silver moonlight on the snowy marble floor, sharp clean edges, nothing left where the huge creature stood; Sunny: slight, lean young man, short and narrow-shouldered, pale grey skin, bluish lips, frost in his messy black hair and eyelashes, sunken dull very dark grey eyes, a dark smear at the corner of his mouth, bruises and scratches on his face and hands, fully clothed in a torn ragged ash-grey tunic and a torn grey-brown fur cloak covered in dark rust-brown stains, snow-caked dark leather boots, hunched over, left hand pressed to the left side of his chest. Set: an empty vast ruined black marble hall, colossal columns, five circles of silver moonlight on a snowy icy floor, deep black shadows around them, a dry clean black marble altar block as wide as a bed at the far end. Effects: glowing ancient runes hanging in the air, faint silver light, an unknown alphabet. Light and color: circles of moonlight and black. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. La tinta restante se disipa con fundido de máscara; runas con fundido de entrada; fundido a negro.


### Consecuencia · La evaluación (cap. 15) · 6 planos · 0 [VIDEO] · 6 [IMAGEN FIJA]

### N.º 149 · `sunny-rey-BZ-P1` · 6 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BZ-P1-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-48 (Vacío de la evaluación): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-48-vacio-evaluacion-v1.png`.
  - REF-14 (Sunny · hoja de vistas, fase 4 herido (SUNNY-F4)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-14-sunny-f4-v1.png`.
- **Bloques copiados:** fases `SUNNY-F4`; escenario `biblioteca/escenarios/shadow-slave/vacio-evaluacion.md` «Establishing».
- **Narración / diálogo (storyboard):** N24 (inicio).
- **Duración:** 6 s.

**Imagen**
```
Extreme wide shot, eye level: the endless void, Sunny small in silhouette at the center. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale grey skin, bluish lips, frost in his messy black hair and eyelashes, sunken dull very dark grey eyes, a dark smear at the corner of his mouth, bruises and scratches on his face and hands, fully clothed in a torn ragged ash-grey tunic and a torn grey-brown fur cloak covered in dark rust-brown stains, snow-caked dark leather boots, hunched over, left hand pressed to the left side of his chest. Set: an endless black void filled with countless stars connected by thin threads of silver light forming a vast web like constellations or a celestial neural network, a small lone figure floating at the center, glowing ancient runes hanging in the air in front of him, soft silver light from every direction. Light and color: silver of the stars and threads, no hard shadows. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Empuje muy lento de 100 % a 106 % en 6 s.

### N.º 150 · `sunny-rey-BZ-P2` · 5 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BZ-P2-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-48 (Vacío de la evaluación): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-48-vacio-evaluacion-v1.png`.
  - REF-14 (Sunny · hoja de vistas, fase 4 herido (SUNNY-F4)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-14-sunny-f4-v1.png`.
- **Bloques copiados:** fases `SUNNY-F4`; escenario `biblioteca/escenarios/shadow-slave/vacio-evaluacion.md` «Fondo limpio».
- **Narración / diálogo (storyboard):** N24.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 5 s.

**Imagen**
```
Medium shot, eye level: Sunny's silhouette among the silver threads, no moving shadows around him. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale grey skin, bluish lips, frost in his messy black hair and eyelashes, sunken dull very dark grey eyes, a dark smear at the corner of his mouth, bruises and scratches on his face and hands, fully clothed in a torn ragged ash-grey tunic and a torn grey-brown fur cloak covered in dark rust-brown stains, snow-caked dark leather boots, hunched over, left hand pressed to the left side of his chest. Set: an endless black void filled with countless stars connected by thin threads of silver light forming a vast celestial web. Light and color: silver. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Órbita simulada: paralaje 2.5D (figura y fondo en capas) con giro lento de 5 s.

### N.º 151 · `sunny-rey-BZ-P3` · 7 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BZ-P3-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (1 de 1 aprobadas; máximo 4 imágenes por toma):
  - REF-48 (Vacío de la evaluación): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-48-vacio-evaluacion-v1.png`.
- **Bloques copiados:** efectos `SS-FX-03` (Mensaje del Hechizo); escenario `biblioteca/escenarios/shadow-slave/vacio-evaluacion.md` «Fondo limpio».
- **Narración / diálogo (storyboard):** H4.
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 7 s.

**Imagen**
```
Detail shot, eye level: glowing runes filling the frame in the void. Set: an endless black void filled with countless stars connected by thin threads of silver light forming a vast celestial web. Effects: glowing ancient runes hanging in the air, faint silver light, an unknown alphabet. Light and color: silver. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. El texto legible (Aspecto, rango, Nombre Verdadero, nombre del Recuerdo) va como rótulo en edición, en español, sin mostrar el Recuerdo.

### N.º 152 · `sunny-rey-BZ-P4` · 4 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BZ-P4-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (2 de 2 aprobadas; máximo 4 imágenes por toma):
  - REF-48 (Vacío de la evaluación): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-48-vacio-evaluacion-v1.png`.
  - REF-14 (Sunny · hoja de vistas, fase 4 herido (SUNNY-F4)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-14-sunny-f4-v1.png`.
- **Bloques copiados:** fases `SUNNY-F4`; escenario `biblioteca/escenarios/shadow-slave/vacio-evaluacion.md` «Fondo limpio».
- **Narración / diálogo (storyboard):** N25 (inicio).
- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.
- **Duración:** 4 s.

**Imagen**
```
Close-up, eye level: Sunny's silhouette in profile, lips closed. Characters: Sunny: slight, lean young man, short and narrow-shouldered, pale grey skin, bluish lips, frost in his messy black hair and eyelashes, sunken dull very dark grey eyes, a dark smear at the corner of his mouth, bruises and scratches on his face and hands, fully clothed in a torn ragged ash-grey tunic and a torn grey-brown fur cloak covered in dark rust-brown stains, snow-caked dark leather boots, hunched over, left hand pressed to the left side of his chest. Set: an endless black void filled with countless stars connected by thin threads of silver light forming a vast celestial web. Light and color: silver on the outline. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Empuje lento de 100 % a 106 % en 4 s.

### N.º 153 · `sunny-rey-BZ-P5` · 4 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Archivo que entrega Luis:** `sunny-rey-BZ-P5-v1.png` (PNG suelto, a resolución completa, sin rótulos ni recortes).
- **Referencias que adjuntar** (1 de 1 aprobadas; máximo 4 imágenes por toma):
  - REF-48 (Vacío de la evaluación): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-48-vacio-evaluacion-v1.png`.
- **Bloques copiados:** escenario `biblioteca/escenarios/shadow-slave/vacio-evaluacion.md` «Fondo limpio».
- **Narración / diálogo (storyboard):** N25 (final).
- **Duración:** 4 s.

**Imagen**
```
Wide shot, eye level, static: the silver threads of the void. Set: an endless black void filled with countless stars connected by thin threads of silver light forming a vast celestial web. Light and color: silver fading out. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

**Movimiento en edición:** Fija. Los hilos se apagan uno a uno con máscaras animadas en edición hasta el negro.

### N.º 154 · `sunny-rey-BZ-P6` · 6 s · [IMAGEN FIJA + movimiento en edición]

- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **v1** · revisor supervisor-calidad · estado pendiente.
- **Referencias que adjuntar:** ninguna.
- **Movimiento en edición:** No se genera en Higgsfield: tarjeta de crédito en negro hecha en edición («Shadow Slave», de Guiltythree).
- **Formato:** vale igual en 16:9 y en 9:16 (es texto).

