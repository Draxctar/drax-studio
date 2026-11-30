# Conjunto 03 · La puerta se abre
## Ajustes
| Ajuste | Valor |
|---|---|
| Formato | **Horizontal 16:9**, fijado en los ajustes de la herramienta, no solo en el prompt |
| Nota de formato | Formato: horizontal 16:9. Los cortes verticales para TikTok y Shorts se hacen en edición. |
| Qué se genera | **Una sola imagen fija**: el fotograma inicial del plano. No es un video ni una hoja de varias viñetas |
| Imágenes de referencia | Las 3 de la lista de abajo, en ese orden, como referencias de diseño. Ninguna lámina del atlas se sube |
| Motor del fotograma | GPT Image 2.6 en Higgsfield, modo Unlimited · calidad Medium · 2K · 16:9 |
| Resolución | La más alta que dé la herramienta; no se recorta después |
| Archivo de salida | `C03-<modelo>-t<n>.png`, por ejemplo `C03-gpt-image-t1.png`. Junto al archivo, una línea: «Prompt A normal» o «Prompt A variante segura» |
| Después | La imagen pasa la revisión del fotograma antes de que se escriba el video. No generes video con ella todavía |

## Resumen
| Campo | Valor |
|---|---|
| Momento | Lo han atado a una silla que parece mezcla de cama de hospital y aparato de tortura, con policías armados junto a las paredes; la puerta blindada se abre y entra un policía de pelo gris. Novela *Shadow Slave*, de Guiltythree, Vol 01, págs. 7–8: «la puerta blindada se abrió y entró un policía de cabello gris». |
| Antes | El vestíbulo con la alarma (si entra ese plano) o el banco del parque. La luz roja no baja al sótano. |
| Después | El policía de pelo gris, ya dentro, de rodillas junto a la silla, en el mismo lado por el que entró (la izquierda de cuadro), revisando las correas. |
| Clip | 6 s; se usan 4 s. Horizontal 16:9. En el clip: la cámara baja despacio, el volante de la puerta gira, la puerta redonda se abre hacia dentro y el policía cruza el umbral; los de las paredes no se mueven. |
| Qué fija esta imagen | El picado general con la silla bajo el cono de luz, la puerta redonda todavía cerrada arriba a la izquierda, los policías en penumbra y la ausencia total de luz roja. |
## Imágenes que se adjuntan (en este orden)
Lo que sale del Prompt A es la **imagen 1 del clip** (el fotograma inicial). [img:inicial]

1. **Referencia 1 · Imagen 2 · La sala blindada**: la sala con paredes de placas de acero, techo blindado con vigas, la puerta redonda de bóveda con volante y pernos radiales, y la silla reclinada con cables. La IA debe copiar la sala y la puerta. Ojo: en la hoja la colchoneta es gris claro; en el plano es **negra**, y el prompt lo dice. [img:REF-44]
2. **Referencia 2 · Imagen 3 · El policía de pelo gris, hoja de vistas**: el policía curtido de pelo gris corto con la chaqueta táctica azul noche de placas finas y el reloj de acero. Aquí todavía no está en cuadro: se adjunta para que el uniforme de los policías de las paredes sea el mismo. [img:REF-39]
3. **Referencia 3 · Imagen 4 · El protagonista en el mundo real, hoja de vistas**: el joven flaco y pálido con la sudadera gris parda. La IA debe copiar la cara, el pelo negro y la ropa. [img:REF-42]

Los policías de las paredes no tienen hoja propia todavía; van pequeños y en penumbra y los describe el prompt.
## Guía de pose del atlas (no se adjunta)
- **L13-G45**: el ángulo: picado desde lo alto. Se toma solo el ángulo, no los personajes ni el fondo del dibujo. [pose:L13-G45]
- **L10-O99**: confirma que la puerta es redonda, de bóveda. Solo la forma; las tiras de luz azul de la lámina no van. [pose:L10-O99]
- **L04-P01**: cómo llevan el rifle los policías de las paredes: bajo, con el cañón al suelo. Solo la pose; el uniforme es el que describe el prompt. [pose:L04-P01]
- **L09-V04**: el encuadre de la puerta acorazada abierta con el pasillo detrás. Es para el video (la puerta se abre); en esta imagen sigue cerrada. La puerta es redonda, no rectangular. [pose:L09-V04]
- **L06-P03**: el policía entrando por la puerta abierta. Es para el video; en esta imagen aún no ha entrado. [pose:L06-P03]
## Cómo se usa, paso a paso
1. Pega el **Prompt A** y adjunta, en este orden, la hoja de la sala blindada, la del policía de pelo gris y la del protagonista en el mundo real. Formato horizontal 16:9.
2. Revisa la imagen antes de darla por buena:
   - no hay ninguna luz roja ni baliza;
   - la puerta es redonda y sigue cerrada; en el umbral no hay nadie;
   - la colchoneta de la silla es negra;
   - los policías están quietos en la penumbra, sin casco, con el rifle bajo y el cañón al suelo;
   - el protagonista está atado con correas negras y lleva la sudadera gris parda.
   Si falla algo, repite la imagen.
3. Si la imagen se rechaza por el filtro, usa la **variante segura** del Prompt A.
4. Guarda la buena con su nombre y pásala a revisión del fotograma. El video se escribe después de aprobar la animática.
## Prompt A · Imagen del fotograma inicial
v2 (30 nov 2026): la silla pequeña es de polímero gris acero claro de una pieza. v1 (30 nov 2026).
```text
horizontal 16:9 cinematic anime frame, wide high-angle shot looking down from near the armored ceiling, 28mm lens, the camera will crane down slowly in the edit.

SCENE: an underground armored room under a police station; a pale young man lies strapped into a bulky reclined chair that looks like a mix of a hospital bed and a restraint device, armed officers stand still along the walls, and at the back the round steel vault door is about to open, its central wheel starting to turn.

LAYOUT: the reclined chair in the lower center of the frame under one harsh cone of overhead light, the young man on it seen from above at a slight angle, his head toward frame right; the round vault door on the back wall in the upper left third, still closed, its wheel caught mid-turn; four officers in the dim shadows along the walls, two on each side, small in frame; the cheap one-piece light grey polymer chair beside the reclined chair.

CHARACTER 1 (Sunny, real world, strapped in): Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a faded cheap grey-brown hoodie with the hood down, light grey drawstrings and loose ribbed cuffs gathered at the wrists, loose worn black cloth trousers faded at the knees, low-top grey canvas sneakers with dirty white rubber toe caps and a sole coming loose, heavy dark circles under his eyes, heavy drooping eyelids, sleepy, lying back in the reclined chair, black padded straps with metal buckles across his wrists, chest and ankles, his sneakers in shadow.

CHARACTER 2 (officers along the walls): armored-room police officers: fit grown men and women with varied features, faces fully visible with stern, still expressions, no helmets, fully clothed in closed dark navy futuristic tactical police jackets with thin plain armor plates, matte dark grey bulletproof vests with no text or emblem, black cargo trousers, black knee pads, black boots and black gloves, holding compact matte black unmarked rifles low with the muzzles pointed at the floor, standing straight and still along the walls in the dim shadows outside the cone of overhead light, two on each side of the chair, only their outlines, the rifles held low and part of their stern faces visible.

BACKGROUND: an underground armored room with steel-plated walls and an armored ceiling with beams, a round steel vault door with a central wheel and radial bolts on the back wall, a bulky reclined chair in the center that looks like a mix of a hospital bed and a restraint device, black cracked vinyl padding, black padded straps with metal buckles and thick cables coming out of the base, a cheap one-piece molded chair of matte light steel-grey polymer beside it, seat, back and closed base formed as one continuous rounded shell, no separate legs, one harsh overhead light on the chair, armed police officers with rifles held low standing along the walls in shadow, cold steel-blue tones, no red light.

DOOR: the round steel vault door with a central wheel and radial bolts, still closed, the wheel starting to turn, nobody in the doorway yet.

LIGHTING: one harsh overhead light straight down on the chair, hard edges, everything outside its cone in deep dim shadow, the officers readable only as outlines and part of their faces, cold steel-blue tones; no red light anywhere.

PALETTE: steel (#4A5560); police navy (#1E2A3A); deep shadow (#14181E); black vinyl padding; pale skin; hoodie grey-brown (#5A524C).

ATMOSPHERE: heavy silence, cold recycled air, a held breath.

STYLE: dark cinematic anime, action manhwa style, clean linework, hard shadows.

NEGATIVE: no red light, no alarm beacon; no rectangular door; no grey or white padding, the padding is black; no rifle pointed at anyone, muzzles to the floor; no helmets, no readable insignia, no POLICE lettering; no blue light strips on the door; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
### Variante segura
Quita los rifles y la palabra «restraint»: los policías quedan con las manos a los lados. Si se usa, el rifle se recupera en el video.
```text
horizontal 16:9 cinematic anime frame, wide high-angle shot looking down from near the armored ceiling, 28mm lens, the camera will crane down slowly in the edit.

SCENE: an underground armored room under a police station; a pale young man lies strapped into a bulky reclined chair that looks like a mix of a hospital bed and a medical device, armed officers stand still along the walls, and at the back the round steel vault door is about to open, its central wheel starting to turn.

LAYOUT: the reclined chair in the lower center of the frame under one harsh cone of overhead light, the young man on it seen from above at a slight angle, his head toward frame right; the round vault door on the back wall in the upper left third, still closed, its wheel caught mid-turn; four officers in the dim shadows along the walls, two on each side, small in frame; the cheap one-piece light grey polymer chair beside the reclined chair.

CHARACTER 1 (Sunny, real world, strapped in): Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a faded cheap grey-brown hoodie with the hood down, light grey drawstrings and loose ribbed cuffs gathered at the wrists, loose worn black cloth trousers faded at the knees, low-top grey canvas sneakers with dirty white rubber toe caps and a sole coming loose, heavy dark circles under his eyes, heavy drooping eyelids, sleepy, lying back in the reclined chair, black padded straps with metal buckles across his wrists, chest, his sneakers in shadow.

CHARACTER 2 (officers along the walls): armored-room police officers: fit grown men and women with varied features, faces fully visible with stern, still expressions, no helmets, fully clothed in closed dark navy futuristic tactical police jackets with thin plain armor plates, matte dark grey bulletproof vests with no text or emblem, black cargo trousers, black knee pads, black boots and black gloves, their hands at their sides, standing straight and still along the walls in the dim shadows outside the cone of overhead light, two on each side of the chair, only their outlines, part of their stern faces visible.

BACKGROUND: an underground armored room with steel-plated walls and an armored ceiling with beams, a round steel vault door with a central wheel and radial bolts on the back wall, a bulky reclined chair in the center that looks like a mix of a hospital bed and a medical device, black cracked vinyl padding, black padded straps with metal buckles and thick cables coming out of the base, a cheap one-piece molded chair of matte light steel-grey polymer beside it, seat, back and closed base formed as one continuous rounded shell, no separate legs, one harsh overhead light on the chair, police officers standing along the walls in shadow, cold steel-blue tones, no red light.

DOOR: the round steel vault door with a central wheel and radial bolts, still closed, the wheel starting to turn, nobody in the doorway yet.

LIGHTING: one harsh overhead light straight down on the chair, hard edges, everything outside its cone in deep dim shadow, the officers readable only as outlines and part of their faces, cold steel-blue tones; no red light anywhere.

PALETTE: steel (#4A5560); police navy (#1E2A3A); deep shadow (#14181E); black vinyl padding; pale skin; hoodie grey-brown (#5A524C).

ATMOSPHERE: heavy silence, cold recycled air, a held breath.

STYLE: dark cinematic anime, action manhwa style, clean linework, hard shadows.

NEGATIVE: no red light, no alarm beacon; no rectangular door; no grey or white padding, the padding is black; no helmets, no readable insignia, no POLICE lettering; no blue light strips on the door; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
**Prompt B · Video: se escribe después de aprobar la animática.**

Crédito: *Shadow Slave*, de Guiltythree. Cita de la traducción al español de LatamNovels, Vol 01.
