# Conjunto 08 · La montaña y el camino bajo la luna
## Ajustes
| Ajuste | Valor |
|---|---|
| Formato | **Horizontal 16:9**, fijado en los ajustes de la herramienta, no solo en el prompt |
| Nota de formato | Formato: horizontal 16:9. Los cortes verticales para TikTok y Shorts se hacen en edición. |
| Qué se genera | **Una sola imagen fija**: el fotograma inicial del plano. No es un video ni una hoja de varias viñetas |
| Imágenes de referencia | Las 2 de la lista de abajo, en ese orden, como referencias de diseño. Ninguna lámina del atlas se sube |
| Modelo | El mismo generador de imágenes con referencias para todos los fotogramas de la escena, para que no cambie el estilo. Si usas Gemini, sube las imágenes en el mismo orden y pon el formato en los ajustes |
| Resolución | La más alta que dé la herramienta; no se recorta después |
| Archivo de salida | `C08-<modelo>-t<n>.png`, por ejemplo `C08-gemini-t1.png`. Junto al archivo, una línea: «Prompt A normal» o «Prompt A variante segura» |
| Después | La imagen pasa la revisión del fotograma antes de que se escriba el video. No generes video con ella todavía |

## Resumen
| Campo | Valor |
|---|---|
| Momento | El sueño de entrada empieza. Novela *Shadow Slave*, de Guiltythree, Vol 01, pág. 11: «Sunny soñó con una montaña. […] Una luna radiante bañaba sus laderas con una luz fantasmal y pálida». Un viejo camino se aferra a la ladera, con un acantilado a un lado y «un silencioso mar negro de la nada» al otro; el viento grita «con ira impotente». El protagonista no sale en cuadro: es quien sueña. |
| Antes | Negro total y la voz del Hechizo, que le da la bienvenida a la Pesadilla. |
| Después | El mismo cuadro, sin mover la cámara: después de un parpadeo rápido de días y noches (lo hace el editor), el camino aparece de día gris, cubierto de nieve, y la nieve se retira dejando al descubierto los huesos. |
| Clip | 6 s; se usan del 1,0 al 4,0 s. Horizontal 16:9. En el clip: ráfagas de nieve de lado, un penacho que se desprende de la cumbre y el viento que vela un instante el camino. La luna y la cámara no se mueven. |
| Qué fija esta imagen | El cuadro fijo de todo el sueño: el camino cuesta arriba, la pared a la derecha, el abismo a la izquierda, la cumbre en cuerno arriba y la luna llena arriba a la izquierda. Los dos conjuntos siguientes del sueño parten de este mismo encuadre. |
## Imágenes que se adjuntan (en este orden)
Lo que sale del Prompt A es la **imagen 1 del clip** (el fotograma inicial). [img:inicial]

1. **Referencia 1 · El camino de noche, fondo limpio**: el camino vacío de losas grandes e irregulares medio cubiertas de nieve, cuesta arriba, con la pared negra a la derecha, el abismo sin pretil a la izquierda y los mojones lisos medio caídos, de noche y con luna. La IA debe copiar el encuadre, las losas, el borde abierto y la luz. Este fondo solo vale para el sueño. [img:REF-45]
2. **Referencia 2 · La montaña negra con luna**: la montaña solitaria de basalto negro con el pico principal en cuerno torcido hacia la derecha y tres dientes más pequeños en la cresta derecha. La IA debe copiar esa silueta exacta, que no cambia en todo el video. [img:REF-46]
## Guía de pose del atlas (no se adjunta)
- **L03-V03**: la cornisa sin pretil con la pared a la derecha, mirando cuesta arriba. Solo la geometría: la roca es negra y el suelo son losas. [pose:L03-V03]
- **L03-V04**: la misma cornisa, más abierta hacia la caída de la izquierda. Solo la geometría. [pose:L03-V04]
- **L03-D06**: el borde del camino, sin pretil ni murete. Solo la forma del borde. [pose:L03-D06]
- **L12-O10**: el abismo oscuro, sin fondo a la vista. [pose:L12-O10]
- **L03-D05**: la nieve que el viento arrastra a ras de suelo. [pose:L03-D05]
- **L13-G42**: el ángulo: plano general. Se toma solo el ángulo, no los personajes ni el fondo del dibujo. [pose:L13-G42]
## Cómo se usa, paso a paso
1. Pega el **Prompt A** y adjunta, en este orden, la hoja del camino de noche y la de la montaña negra con luna. Formato horizontal 16:9.
2. Revisa la imagen antes de darla por buena:
   - no hay nadie: ni figuras, ni huellas, ni animales;
   - la pared está a la derecha y el abismo a la izquierda, sin pretil;
   - la cumbre tiene el pico en cuerno torcido a la derecha y tres dientes en la cresta derecha;
   - la luna llena está arriba a la izquierda, del lado del abismo;
   - la roca es negra y el suelo son losas grandes.
   Si falla algo, repite la imagen.
3. Si la imagen se rechaza por el filtro, usa la **variante segura** del Prompt A.
4. Guarda la buena con su nombre y pásala a revisión del fotograma. El video se escribe después de aprobar la animática.
## Prompt A · Imagen del fotograma inicial
v2 (30 nov 2026): formato horizontal 16:9 (cambia solo el formato; el resto, igual que la v1).
```text
horizontal 16:9 cinematic anime frame, locked-off wide shot looking uphill along the road at eye level, slightly tilted up toward the summit, 24mm lens; the sheer black rock wall on the right, the open edge of the abyss on the left, the road climbing through the center toward the mountain, the summit and the road kept in the center of the wide frame, the wall and the abyss opening out on both sides.

SCENE: a dream: an empty ancient road clings to the side of a lone black mountain at night under a radiant full moon; the mountain is taller than all the other peaks and cuts the night sky with its sharp edges; on the left a silent black sea of nothing; the wind screams with impotent rage; nobody is there.

LAYOUT: the empty road of large worn flagstones half covered in snow starting at the bottom of the frame and climbing straight ahead into the middle ground; the sheer black rock wall rising along the whole right edge; the abyss edge open on the left with nothing beyond it but black; the jagged black summit at the top center with its crooked horn-like main peak curving to the right and three smaller teeth along the right ridge; the full moon high in the upper left, over the abyss side.

ROAD: an empty ancient road paved with large irregular worn grey flagstones half covered in snow, climbing a black mountainside at night, seen looking uphill: a sheer black rock wall on the right and a bottomless black abyss on the left, the abyss edge completely open with no railing, no parapet and no low wall, a few plain weathered half-fallen stone markers without carvings at the edge, wind-blown snow, bright moonlight from the abyss side.

MOUNTAIN: a lone jagged black mountain towering far above a snowy mountain range at night, a sharp crooked main peak with three smaller teeth along the right ridge, black basalt streaked with ice and snow, bright moonlight outlining the ridge, snow blowing from the crests in a fierce wind.

LIGHTING: a radiant full moon, pale and ghostly, from the upper left on the abyss side, hard bluish shadows on the snow, the rock wall on the right in half shadow, the moonlight outlining the ridge of the summit, plumes of snow torn from the crests glowing silver against the black sky.

PALETTE: moonlight (#CFDAE8); snow (#B9C6D6); snow in shadow (#5C6B80); rock near-black (#1A1C22); flagstones (#5E6268); abyss and sky deep black-blue; cold silver overall, no warm color anywhere.

ATMOSPHERE: fierce wind, snow blowing sideways across the flagstones and in long low streams along the ground, plumes of snow streaming from the crests, utterly empty and still apart from the wind.

STYLE: dark cinematic anime, action manhwa style, clean linework, hard shadows.

NEGATIVE: no people, no figures, no footprints, no animals; no railing, no parapet, no low wall at the edge; no small cobblestones, the stones are large irregular flagstones; no carvings on the stone markers; no grey or brown rock, the rock is black; no blue daytime sky, no sun, no clouds lit by sun; no violet, no gold; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
### Variante segura
Este plano no tiene riesgo de filtro; la variante solo quita la palabra «dream», por si acaso.
```text
horizontal 16:9 cinematic anime frame, locked-off wide shot looking uphill along the road at eye level, slightly tilted up toward the summit, 24mm lens; the sheer black rock wall on the right, the open edge of the abyss on the left, the road climbing through the center toward the mountain, the summit and the road kept in the center of the wide frame, the wall and the abyss opening out on both sides.

SCENE: an empty ancient road clings to the side of a lone black mountain at night under a radiant full moon; the mountain is taller than all the other peaks and cuts the night sky with its sharp edges; on the left a silent black sea of nothing; the wind screams with impotent rage; nobody is there.

LAYOUT: the empty road of large worn flagstones half covered in snow starting at the bottom of the frame and climbing straight ahead into the middle ground; the sheer black rock wall rising along the whole right edge; the abyss edge open on the left with nothing beyond it but black; the jagged black summit at the top center with its crooked horn-like main peak curving to the right and three smaller teeth along the right ridge; the full moon high in the upper left, over the abyss side.

ROAD: an empty ancient road paved with large irregular worn grey flagstones half covered in snow, climbing a black mountainside at night, seen looking uphill: a sheer black rock wall on the right and a bottomless black abyss on the left, the abyss edge completely open with no railing, no parapet and no low wall, a few plain weathered half-fallen stone markers without carvings at the edge, wind-blown snow, bright moonlight from the abyss side.

MOUNTAIN: a lone jagged black mountain towering far above a snowy mountain range at night, a sharp crooked main peak with three smaller teeth along the right ridge, black basalt streaked with ice and snow, bright moonlight outlining the ridge, snow blowing from the crests in a fierce wind.

LIGHTING: a radiant full moon, pale and ghostly, from the upper left on the abyss side, hard bluish shadows on the snow, the rock wall on the right in half shadow, the moonlight outlining the ridge of the summit, plumes of snow torn from the crests glowing silver against the black sky.

PALETTE: moonlight (#CFDAE8); snow (#B9C6D6); snow in shadow (#5C6B80); rock near-black (#1A1C22); flagstones (#5E6268); abyss and sky deep black-blue; cold silver overall, no warm color anywhere.

ATMOSPHERE: fierce wind, snow blowing sideways across the flagstones and in long low streams along the ground, plumes of snow streaming from the crests, utterly empty and still apart from the wind.

STYLE: dark cinematic anime, action manhwa style, clean linework, hard shadows.

NEGATIVE: no people, no figures, no footprints, no animals; no railing, no parapet, no low wall at the edge; no small cobblestones, the stones are large irregular flagstones; no carvings on the stone markers; no grey or brown rock, the rock is black; no blue daytime sky, no sun, no clouds lit by sun; no violet, no gold; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
**Prompt B · Video: se escribe después de aprobar la animática.**

Crédito: *Shadow Slave*, de Guiltythree. Cita de la traducción al español de LatamNovels, Vol 01.
