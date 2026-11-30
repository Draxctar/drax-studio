# Conjunto 14 · El tiempo se para
## Ajustes
| Ajuste | Valor |
|---|---|
| Formato | **Horizontal 16:9**, fijado en los ajustes de la herramienta, no solo en el prompt |
| Nota de formato | Formato: horizontal 16:9. Los cortes verticales para TikTok y Shorts se hacen en edición. |
| Qué se genera | **Una sola imagen fija**: el fotograma inicial del plano. No es un video ni una hoja de varias viñetas |
| Imágenes de referencia | 3 imágenes: primero el fotograma final aprobado de los huesos y después las 2 de la lista de abajo, en ese orden. Ninguna lámina del atlas se sube salvo la que la lista marca como silueta, y esa ya recortada a silueta negra plana |
| Modelo | El mismo generador de imágenes con referencias para todos los fotogramas de la escena, para que no cambie el estilo. Si usas Gemini, sube las imágenes en el mismo orden y pon el formato en los ajustes |
| Resolución | La más alta que dé la herramienta; no se recorta después |
| Archivo de salida | `C14-<modelo>-t<n>.png`, por ejemplo `C14-gemini-t1.png`. Junto al archivo, una línea: «Prompt A normal» o «Prompt A variante segura» |
| Después | La imagen pasa la revisión del fotograma antes de que se escriba el video. No generes video con ella todavía |

## Resumen
| Campo | Valor |
|---|---|
| Momento | Los huesos desaparecen y en su lugar aparece una caravana, «moviéndose hacia atrás montaña abajo en el estruendo de cadenas»; «el tiempo se ralentizó, se detuvo y luego reanudó su ritmo habitual», y la voz del Hechizo repite el mensaje. Novela *Shadow Slave*, de Guiltythree, Vol 01, pág. 11. |
| Antes | El mismo cuadro fijo con los huesos al descubierto sobre las losas, de día gris. El editor funde ese último cuadro con el primero de este clip (los huesos se vuelven siluetas). |
| Después | La marcha de verdad, ya de tarde encapotada: unas gotas oscuras en la nieve pisada y la cadena que se arrastra por encima. |
| Clip | 6 s; se usan del 0,5 al 5,5 s. Horizontal 16:9. En el clip: las siluetas bajan de espaldas hacia cámara, frenan y se quedan quietas con los copos suspendidos; tras un instante de quietud recuperan el color y echan a andar cuesta arriba, ya con la luz de la tarde. |
| Qué fija esta imagen | La fila de siluetas planas y oscuras bajando de espaldas por el camino gris, en el mismo cuadro fijo de todo el sueño. |
## Imágenes que se adjuntan (en este orden)
Lo que sale del Prompt A es la **imagen 1 del clip** (el fotograma inicial). [img:inicial]

1. **Referencia 1 · El camino de noche, fondo limpio**: solo por el encuadre y las losas. Su luna no vale: adjúntalo recortado sin el cielo. [img:REF-45]
2. **Referencia 2 · Silueta de la marcha encorvada (POSE · silueta)**: la única lámina del atlas que se adjunta en toda la llegada: recortada a silueta negra plana, sin ropa ni cara, para dar el paso encorvado con la cabeza baja. No se copia nada más de ella. [pose:L10-O64]

Además, adjunta como primera imagen el **fotograma final aprobado de los huesos** (el mismo cuadro, para que el fundido case). Son tres imágenes.
## Guía de pose del atlas (no se adjunta)
- **L10-O61**: la marcha con la cadena baja entre las muñecas. Solo la postura, en texto. [pose:L10-O61]
- **L11-P05**: el paso encorvado de la fila. Solo la postura. [pose:L11-P05]
## Cómo se usa, paso a paso
1. Pega el **Prompt A** y adjunta, en este orden, el fotograma final aprobado de los huesos, la hoja del camino de noche recortada sin cielo y la silueta de la marcha encorvada. Formato horizontal 16:9.
2. Revisa la imagen antes de darla por buena:
   - las figuras son siluetas planas y oscuras, sin cara, sin color y sin ropa;
   - todas se ven de espaldas y van unidas por una cadena fina;
   - el encuadre es idéntico al del sueño: pared a la derecha, abismo a la izquierda;
   - ya no quedan huesos en el camino;
   - no hay luna ni sol: luz gris plana.
   Si falla algo, repite la imagen.
3. Si la imagen se rechaza por el filtro, usa la **variante segura** del Prompt A.
4. Guarda la buena con su nombre y pásala a revisión del fotograma. El video se escribe después de aprobar la animática.
## Prompt A · Imagen del fotograma inicial
v1 (30 nov 2026).
```text
horizontal 16:9 cinematic anime frame, locked-off wide shot looking uphill along the road at eye level, slightly tilted up toward the summit, 24mm lens; the sheer black rock wall on the right, the open edge of the abyss on the left, the road climbing through the center toward the mountain; exactly the same framing as the grey-day shot of the bones on this road.

SCENE: a dream: where the scattered bones lay, a ghostly caravan has appeared, a long line of flat dark featureless silhouettes linked by a chain, walking backwards down the mountain toward the camera, their backs to the camera; in a moment time will slow down, stop, and start again.

LAYOUT: the bare road climbing straight ahead; a single file of dark silhouettes along the middle of the road from the far middle ground down to the near middle ground, the nearest ones about a third of the frame tall, the farthest tiny near the bend under the summit, spaced evenly, a thin dark chain line running from one to the next at wrist height, every figure seen from behind, heads bowed, the sheer black rock wall on the right, the open edge of the abyss on the left, the summit at the top center.

FIGURES: flat dark featureless silhouettes (#1C1F26), no faces, no clothing detail, no color, shapes of gaunt hunched people with heads bowed walking in a single file, seen from behind, a thin chain swinging between their wrists, the feet lost in a thin haze of snow dust at ground level.

ROAD: an empty ancient road paved with large irregular worn grey flagstones, climbing a black mountainside, seen looking uphill: a sheer black rock wall on the right and a bottomless black abyss on the left, the abyss edge completely open with no railing, no parapet and no low wall, a few plain weathered half-fallen stone markers without carvings at the edge, flat cold grey daylight with no direct sun, still air, no moon, no stars, the flagstones mostly bared of snow, a little frost dust lingering where the bones crumbled.

LIGHTING: flat cold grey daylight with no direct sun, no hard shadows, low contrast; the silhouettes read as flat dark cut-outs against the grey stones and snow.

PALETTE: silhouettes (#1C1F26); grey day (#A7AEB5); flagstones (#5E6268); rock near-black (#1A1C22); cold silver-grey overall.

ATMOSPHERE: still air, a faint puff of snow dust drifting around the lower edges of the figures, silence about to break.

STYLE: dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows.

NEGATIVE: no faces, no color on the figures, no clothing detail, no front views; no bones left on the road; no moon, no night, no sun disc; no riders, no cart; no railing, no parapet; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
### Variante segura
Este plano tiene poco riesgo; la variante quita «dream» y «ghostly».
```text
horizontal 16:9 cinematic anime frame, locked-off wide shot looking uphill along the road at eye level, slightly tilted up toward the summit, 24mm lens; the sheer black rock wall on the right, the open edge of the abyss on the left, the road climbing through the center toward the mountain; exactly the same framing as the grey-day shot of the bones on this road.

SCENE: where the scattered bones lay, a caravan of shadows has appeared, a long line of flat dark featureless silhouettes linked by a chain, walking backwards down the mountain toward the camera, their backs to the camera; in a moment time will slow down, stop, and start again.

LAYOUT: the bare road climbing straight ahead; a single file of dark silhouettes along the middle of the road from the far middle ground down to the near middle ground, the nearest ones about a third of the frame tall, the farthest tiny near the bend under the summit, spaced evenly, a thin dark chain line running from one to the next at wrist height, every figure seen from behind, heads bowed, the sheer black rock wall on the right, the open edge of the abyss on the left, the summit at the top center.

FIGURES: flat dark featureless silhouettes (#1C1F26), no faces, no clothing detail, no color, shapes of gaunt hunched people with heads bowed walking in a single file, seen from behind, a thin chain swinging between their wrists, the feet lost in a thin haze of snow dust at ground level.

ROAD: an empty ancient road paved with large irregular worn grey flagstones, climbing a black mountainside, seen looking uphill: a sheer black rock wall on the right and a bottomless black abyss on the left, the abyss edge completely open with no railing, no parapet and no low wall, a few plain weathered half-fallen stone markers without carvings at the edge, flat cold grey daylight with no direct sun, still air, no moon, no stars, the flagstones mostly bared of snow, a little frost dust lingering where the bones crumbled.

LIGHTING: flat cold grey daylight with no direct sun, no hard shadows, low contrast; the silhouettes read as flat dark cut-outs against the grey stones and snow.

PALETTE: silhouettes (#1C1F26); grey day (#A7AEB5); flagstones (#5E6268); rock near-black (#1A1C22); cold silver-grey overall.

ATMOSPHERE: still air, a faint puff of snow dust drifting around the lower edges of the figures, silence about to break.

STYLE: dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows.

NEGATIVE: no faces, no color on the figures, no clothing detail, no front views; no bones left on the road; no moon, no night, no sun disc; no riders, no cart; no railing, no parapet; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
**Prompt B · Video: se escribe después de aprobar la animática.**

Crédito: *Shadow Slave*, de Guiltythree. Cita de la traducción al español de LatamNovels, Vol 01.
