# Conjunto 06 · Se duerme
## Ajustes
| Ajuste | Valor |
|---|---|
| Formato | **Horizontal 16:9**, fijado en los ajustes de la herramienta, no solo en el prompt |
| Nota de formato | Formato: horizontal 16:9. Los cortes verticales para TikTok y Shorts se hacen en edición. |
| Qué se genera | **Una sola imagen fija**: el fotograma inicial del plano. No es un video ni una hoja de varias viñetas |
| Imágenes de referencia | Las 3 de la lista de abajo, en ese orden, como referencias de diseño. Ninguna lámina del atlas se sube |
| Motor del fotograma | GPT Image 2.6 en Higgsfield, modo Unlimited · calidad Medium · 2K · 16:9 |
| Resolución | La más alta que dé la herramienta; no se recorta después |
| Archivo de salida | `C06-<modelo>-t<n>.png`, por ejemplo `C06-gpt-image-t1.png`. Junto al archivo, una línea: «Prompt A normal» o «Prompt A variante segura» |
| Después | La imagen pasa la revisión del fotograma antes de que se escriba el video. No generes video con ella todavía |

## Resumen
| Campo | Valor |
|---|---|
| Momento | La habitación blindada se oscurece y el protagonista cae en un sueño profundo. Novela *Shadow Slave*, de Guiltythree, Vol 01, pág. 9: «La habitación blindada se volvía más oscura» · «Sunny finalmente cayó en un sueño profundo. Todo se volvió negro.» |
| Antes | El policía de pelo gris, en primer plano, le pide que no muera; mira hacia la derecha de cuadro, donde está el protagonista. |
| Después | Negro total y la voz del Hechizo (lo hace el editor). Si entra el sueño, después se ve la montaña bajo la luna. |
| Clip | 6 s; se usan 3 s. Horizontal 16:9. En el clip: lucha por mantener los ojos abiertos, los párpados caen, la cabeza se ladea y la sala se oscurece desde los bordes hasta dejar solo la cara. |
| Qué fija esta imagen | El primer plano de la cara, los párpados a medio cerrar, la luz cenital y los bordes del cuadro ya algo más oscuros. |
## Imágenes que se adjuntan (en este orden)
Lo que sale del Prompt A es la **imagen 1 del clip** (el fotograma inicial). [img:inicial]

1. **Referencia 1 · Imagen 2 · El protagonista en el mundo real, hoja de vistas**: la cara estrecha y pálida, las ojeras, el pelo negro revuelto y la sudadera gris parda. La IA debe copiar la cara y el pelo. [img:REF-42]
2. **Referencia 2 · Imagen 3 · Expresiones del protagonista**: solo la cara: los ojos, las ojeras y el gesto de sueño. [img:REF-20]
3. **Referencia 3 · Imagen 4 · La sala blindada**: solo el respaldo negro y la pared de acero, desenfocados. [img:REF-44]
## Guía de pose del atlas (no se adjunta)
- **L01-E04**: la cabeza inclinada con los ojos cerrados. Solo el gesto, a medio camino: en la imagen los ojos aún se ven un poco. El pelo es negro, no castaño. [pose:L01-E04]
## Cómo se usa, paso a paso
1. Pega el **Prompt A** y adjunta, en este orden, la hoja del protagonista en el mundo real, la de sus expresiones y la de la sala blindada. Formato horizontal 16:9.
2. Revisa la imagen antes de darla por buena:
   - la cara y el pelo negro son los de la referencia 1;
   - los ojos están a medio cerrar, no cerrados del todo;
   - no hay luz roja;
   - los bordes del cuadro están algo más oscuros que el centro.
   Si falla algo, repite la imagen.
3. Si la imagen se rechaza por el filtro, usa la **variante segura** del Prompt A.
4. Guarda la buena con su nombre y pásala a revisión del fotograma. El video se escribe después de aprobar la animática.
## Prompt A · Imagen del fotograma inicial
v3 (30 nov 2026): la silla pequeña es de polímero gris acero claro de una pieza. v2 (30 nov 2026): formato horizontal 16:9 (cambia solo el formato; el resto, igual que la v1).
```text
horizontal 16:9 cinematic anime frame, close-up at eye level, a locked-off camera, 85mm lens.

SCENE: the underground armored room; the young man strapped into the reclined chair fights to keep his eyes open as a deep sleep pulls him under; in a moment the room will go dark from the edges of the frame.

LAYOUT: his face in the center of the frame, lying back against the black vinyl headrest, tilted slightly toward frame left, the black padded strap across his chest at the bottom edge, the dim armored room behind.

CHARACTER (Sunny, real world): Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a faded cheap grey-brown hoodie with the hood down, light grey drawstrings and loose ribbed cuffs gathered at the wrists, loose worn black cloth trousers faded at the knees, low-top grey canvas sneakers with dirty white rubber toe caps and a sole coming loose, heavy dark circles under his eyes, heavy drooping eyelids, sleepy.

POSE: head resting back, tilting slightly to one side, heavy eyelids half closed, the very dark grey eyes still just visible under them, struggling to stay awake, lips slightly parted, very pale skin, the black hair falling across his brow.

BACKGROUND: an empty underground armored room with steel-plated walls and an armored ceiling with beams, a round steel vault door with a central wheel and radial bolts, a bulky reclined restraint chair like a hospital bed with black cracked vinyl padding, black straps with metal buckles and thick cables, a cheap one-piece molded chair of matte light steel-grey polymer beside it, seat, back and closed base formed as one continuous rounded shell, no separate legs, under one harsh overhead light, the walls in dim shadow, cold steel-blue tones, no red light; only the headrest, the strap and the dark steel wall are in frame, out of focus.

LIGHTING: the harsh overhead light from straight above on his face, the edges of the frame already darker than the center, a natural vignette closing in, cold tones; no red light.

PALETTE: steel (#4A5560); deep shadow (#14181E); very pale skin; black hair; black vinyl; hoodie grey-brown (#5A524C).

ATMOSPHERE: heavy, drowsy, falling.

STYLE: dark cinematic anime, action manhwa style, clean linework, hard shadows.

NEGATIVE: no brown hair, the hair is black; no red light; no other faces; no tears; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
### Variante segura
Quita la correa del pecho y la palabra «strapped». El resto, igual.
```text
horizontal 16:9 cinematic anime frame, close-up at eye level, a locked-off camera, 85mm lens.

SCENE: the underground armored room; the young man lying in the reclined chair fights to keep his eyes open as a deep sleep pulls him under; in a moment the room will go dark from the edges of the frame.

LAYOUT: his face in the center of the frame, lying back against the black vinyl headrest, tilted slightly toward frame left, the dim armored room behind.

CHARACTER (Sunny, real world): Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a faded cheap grey-brown hoodie with the hood down, light grey drawstrings and loose ribbed cuffs gathered at the wrists, loose worn black cloth trousers faded at the knees, low-top grey canvas sneakers with dirty white rubber toe caps and a sole coming loose, heavy dark circles under his eyes, heavy drooping eyelids, sleepy.

POSE: head resting back, tilting slightly to one side, heavy eyelids half closed, the very dark grey eyes still just visible under them, struggling to stay awake, lips slightly parted, very pale skin, the black hair falling across his brow.

BACKGROUND: an empty underground armored room with steel-plated walls and an armored ceiling with beams, a round steel vault door with a central wheel and radial bolts, a bulky reclined restraint chair like a hospital bed with black cracked vinyl padding, black straps with metal buckles and thick cables, a cheap one-piece molded chair of matte light steel-grey polymer beside it, seat, back and closed base formed as one continuous rounded shell, no separate legs, under one harsh overhead light, the walls in dim shadow, cold steel-blue tones, no red light; only the headrest, the strap and the dark steel wall are in frame, out of focus.

LIGHTING: the harsh overhead light from straight above on his face, the edges of the frame already darker than the center, a natural vignette closing in, cold tones; no red light.

PALETTE: steel (#4A5560); deep shadow (#14181E); very pale skin; black hair; black vinyl; hoodie grey-brown (#5A524C).

ATMOSPHERE: heavy, drowsy, falling.

STYLE: dark cinematic anime, action manhwa style, clean linework, hard shadows.

NEGATIVE: no brown hair, the hair is black; no red light; no other faces; no tears; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
**Prompt B · Video: se escribe después de aprobar la animática.**

Crédito: *Shadow Slave*, de Guiltythree. Cita de la traducción al español de LatamNovels, Vol 01.
