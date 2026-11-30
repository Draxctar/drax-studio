# Conjunto 32 · Los huesos de su sueño
## Ajustes
| Ajuste | Valor |
|---|---|
| Formato | **Horizontal 16:9**, fijado en los ajustes de la herramienta, no solo en el prompt |
| Nota de formato | Formato: horizontal 16:9. Los cortes verticales para TikTok y Shorts se hacen en edición. |
| Qué se genera | **Una sola imagen fija**: el fotograma inicial del plano. No es un video ni una hoja de varias viñetas |
| Imágenes de referencia | Las 2 de la lista de abajo, en ese orden, como referencias de diseño. Ninguna lámina del atlas se sube |
| Modelo | El mismo generador de imágenes con referencias para todos los fotogramas de la escena, para que no cambie el estilo. Si usas Gemini, sube las imágenes en el mismo orden y pon el formato en los ajustes |
| Resolución | La más alta que dé la herramienta; no se recorta después |
| Archivo de salida | `C32-<modelo>-t<n>.png`, por ejemplo `C32-gemini-t1.png`. Junto al archivo, una línea: «Prompt A normal» o «Prompt A variante segura» |
| Después | La imagen pasa la revisión del fotograma antes de que se escriba el video. No generes video con ella todavía |

## Resumen
| Campo | Valor |
|---|---|
| Momento | Novela *Shadow Slave*, de Guiltythree, Vol 01, pág. 17: «reconoció el lugar del campamento como el lugar donde, en su visión al comienzo de la Pesadilla, los huesos de los esclavos estaban enterrados bajo la nieve». **No es una visión nueva: es un recuerdo.** |
| Antes | El primer plano de los ojos del protagonista, que se mueven hacia el suelo de la plataforma. |
| Después | Fin de la llegada. Después empieza el ataque, en esta misma plataforma, con la cámara desde la hoguera hacia la pared. |
| Clip | 6 s; se usan 4 s más 1 s de pausa. Horizontal 16:9. Casi fija: la nieve se mueve apenas sobre los huesos; puede ir como imagen fija con el movimiento en edición. El editor la funde sobre el campamento con un fundido que desatura. |
| Qué fija esta imagen | El suelo del campamento en picado, desaturado y sin fuego, con los huesos medio enterrados en la franja de nieve entre el círculo y la pared. |
## Imágenes que se adjuntan (en este orden)
Lo que sale del Prompt A es la **imagen 1 del clip** (el fotograma inicial). [img:inicial]

1. **Referencia 1 · Los huesos en el camino (el sueño)**: cómo son los huesos: grises, limpios, viejos, esparcidos y medio hundidos, nunca amontonados y sin cráneos de frente. **Pendiente de generar: se genera antes con su propio prompt** (ver «Prompt previo», al final). [img:REF-76]
2. **Referencia 2 · El campamento sin luna, fondo limpio**: el claro bajo la roca saliente con carámbanos, la gran hoguera, la franja de nieve libre hasta la pared, el carro de lado con la trasera al abismo y las matas de bayas donde acaba el empedrado, de noche sin luna. La IA debe copiar la planta del claro y la luz de hoguera. **Pendiente de generar: se genera antes con su propio prompt** (ver «Prompt previo», al final). [img:REF-12 v3]

Si entró el sueño, adjunta también el **fotograma final aprobado de los huesos del sueño**, para que sean los mismos huesos. Son tres imágenes.
## Guía de pose del atlas (no se adjunta)
- **L13-G45**: el ángulo: picado. Solo el ángulo. [pose:L13-G45]
## Cómo se usa, paso a paso
1. Si alguna imagen de la lista está pendiente, genérala antes con su **Prompt previo** (al final) y espera a que se apruebe. Sin ella no se genera este fotograma.
2. Pega el **Prompt A** y adjunta, en este orden, la hoja de los huesos, la del campamento sin luna y, si existe, el fotograma final aprobado de los huesos del sueño. Formato horizontal 16:9.
3. Revisa la imagen antes de darla por buena:
   - no hay fuego ni luz cálida: todo frío y desaturado;
   - los huesos están esparcidos y medio enterrados, sin montones ni cráneos de frente;
   - el suelo es el del campamento: la franja de nieve, la pared negra y la roca con carámbanos;
   - no hay nadie.
   Si falla algo, repite la imagen.
4. Si la imagen se rechaza por el filtro, usa la **variante segura** del Prompt A.
5. Guarda la buena con su nombre y pásala a revisión del fotograma. El video se escribe después de aprobar la animática.
## Prompt A · Imagen del fotograma inicial
v2 (30 nov 2026): formato horizontal 16:9 y el campamento de referencia con la planta reflejada; el prompt no nombra lados del campamento.
```text
horizontal 16:9 cinematic anime frame, wide high-angle shot looking down at the snowy floor of the camp platform, 28mm lens, static camera; nearly a still image.

SCENE: a memory, not a new vision: the slight young man recognizes the camp as the place where, in his dream at the start of the Nightmare, ancient bones lay buried under the snow; the snowy floor of the clearing is seen cold and desaturated, without the fire, with pale bones half buried in it.

LAYOUT: the wide strip of trampled snow between the fire circle and the rock wall filling the frame from above; ancient pale bones half buried in the snow, scattered thinly, ribs and long bones only, never piled up, none close to the lens; the base of the black rock wall along the top edge with the tips of icicles hanging from the ledge; the place where the bonfire stands is only a dark empty patch with no flame; no people.

BACKGROUND: the same snowy clearing seen cold and desaturated, scattered pale bones half buried in snow, no tents, no fire light, still air; the same empty camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, the bonfire unlit, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire, the rock wall bare of plants, no tents, a moonless night under a pitch-black overcast sky with no stars, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight.

LIGHTING: cold, flat and desaturated, no firelight, no direct light, a dim grey-blue glow from the snow, the image drained of warmth like a faded memory.

PALETTE: desaturated vision grey (#8E959C); bones (#A39E93); rock (#1A1C22); snow dull grey; no orange, no red.

ATMOSPHERE: still air, a faint drift of snow across the bones, silence.

STYLE: dark cinematic anime, action manhwa style, clean linework, hard shadows.

NEGATIVE: no skulls facing the camera, no piles of bones, no flesh, nothing graphic; no fire, no warm light; no people, no figures; no moon, no moonlight; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
### Variante segura
Cambia los huesos por fragmentos «como madera de deriva». Úsala si el filtro rechaza la normal.
```text
horizontal 16:9 cinematic anime frame, wide high-angle shot looking down at the snowy floor of the camp platform, 28mm lens, static camera; nearly a still image.

SCENE: a memory, not a new vision: the slight young man recognizes the camp as the place where, in his dream at the start of the Nightmare, ancient remains lay buried under the snow; the snowy floor of the clearing is seen cold and desaturated, without the fire, with pale weathered fragments like weathered driftwood half buried in it.

LAYOUT: the wide strip of trampled snow between the fire circle and the rock wall filling the frame from above; pale weathered fragments like weathered driftwood half buried in the snow, scattered thinly, never piled up, none close to the lens; the base of the black rock wall along the top edge with the tips of icicles hanging from the ledge; the place where the bonfire stands is only a dark empty patch with no flame; no people.

BACKGROUND: the same snowy clearing seen cold and desaturated, scattered pale fragments half buried in snow, no tents, no fire light, still air; the same empty camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, the bonfire unlit, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire, the rock wall bare of plants, no tents, a moonless night under a pitch-black overcast sky with no stars, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight.

LIGHTING: cold, flat and desaturated, no firelight, no direct light, a dim grey-blue glow from the snow, the image drained of warmth like a faded memory.

PALETTE: desaturated vision grey (#8E959C); pale fragments (#A39E93); rock (#1A1C22); snow dull grey; no orange, no red.

ATMOSPHERE: still air, a faint drift of snow across the fragments, silence.

STYLE: dark cinematic anime, action manhwa style, clean linework, hard shadows.

NEGATIVE: nothing graphic, no piles; no fire, no warm light; no people, no figures; no moon, no moonlight; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
**Prompt B · Video: se escribe después de aprobar la animática.**
## Prompt previo · las imágenes pendientes
### Los huesos en el camino (el sueño)
Adjunta, en este orden: el camino de noche ya aprobado (solo por las losas y la geografía; si la luna se cuela, recórtale el cielo) y la montaña negra de día gris (solo por la luz). Formato horizontal. Si el filtro lo rechaza, usa la variante segura de debajo, con fragmentos de hueso «como madera de deriva».
```text
low angle at ground level on an ancient road of large irregular worn grey flagstones bared of snow on a black mountainside, ancient clean weathered grey bones scattered across the stones, ribs and long bones, half sunk between the flagstones, never piled up, a sheer black rock wall on the right and the open edge of a black abyss on the left with no railing, flat cold grey daylight with no direct sun, still air, no snow falling, no people, dark cinematic anime, action manhwa style, clean linework, hard shadows
```
Variante segura:
```text
low angle at ground level on an ancient road of large irregular worn grey flagstones bared of snow on a black mountainside, pale weathered bone fragments and ribs like weathered driftwood scattered across the stones, half sunk between the flagstones, a sheer black rock wall on the right and the open edge of a black abyss on the left with no railing, flat cold grey daylight with no direct sun, still air, no people, dark cinematic anime, action manhwa style, clean linework, hard shadows
```
### El campamento sin luna
Adjunta el campamento de la versión anterior **solo como planta** (roca saliente con carámbanos, hoguera, carro de lado, bayas) y **volteada en horizontal** (en espejo), porque la planta se ha reflejado: mirando hacia el extremo alto del claro, la pared queda a la derecha y el abismo a la izquierda. La luz la marca el prompt. Esa versión tiene luna: si se cuela, recórtale el cielo. Formato horizontal 16:9.
```text
an empty night camp in a clearing on a black mountainside, seen from where the paved road ends looking along the platform toward its high end, the sheer black rock wall and an overhanging black rock ledge with icicles on the right, a bottomless black abyss on the left, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the far high end with its back to the abyss, small red berry bushes scattered in the snow in the foreground where the paved road ends and the sharp rocks begin, a few steps from the fire, the rock wall bare of plants, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight, no people, dark cinematic anime, action manhwa style, clean linework, hard shadows
```

Crédito: *Shadow Slave*, de Guiltythree. Cita de la traducción al español de LatamNovels, Vol 01.
