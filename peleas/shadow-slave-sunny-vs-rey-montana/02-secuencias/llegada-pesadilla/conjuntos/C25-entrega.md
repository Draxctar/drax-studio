# Conjunto 25 · La espalda abierta
## Ajustes
| Ajuste | Valor |
|---|---|
| Formato | **Horizontal 16:9**, fijado en los ajustes de la herramienta, no solo en el prompt |
| Nota de formato | Formato: horizontal 16:9. Los cortes verticales para TikTok y Shorts se hacen en edición. |
| Qué se genera | **Una sola imagen fija**: el fotograma inicial del plano. No es un video ni una hoja de varias viñetas |
| Imágenes de referencia | Las 2 de la lista de abajo, en ese orden, como referencias de diseño. Ninguna lámina del atlas se sube |
| Modelo | El mismo generador de imágenes con referencias para todos los fotogramas de la escena, para que no cambie el estilo. Si usas Gemini, sube las imágenes en el mismo orden y pon el formato en los ajustes |
| Resolución | La más alta que dé la herramienta; no se recorta después |
| Archivo de salida | `C25-<modelo>-t<n>.png`, por ejemplo `C25-gemini-t1.png`. Junto al archivo, una línea: «Prompt A normal» o «Prompt A variante segura» |
| Después | La imagen pasa la revisión del fotograma antes de que se escriba el video. No generes video con ella todavía |

## Resumen
| Campo | Valor |
|---|---|
| Momento | Novela *Shadow Slave*, de Guiltythree, Vol 01, pág. 13: el látigo «abrió la parte trasera de la túnica de Sunny». Desde este plano el protagonista lleva la túnica abierta por detrás hasta el final de la llegada. |
| Antes | El veterano a caballo descarga el látigo hacia la izquierda de cuadro; el chasquido y su eco siguen sonando sobre el principio de este plano. |
| Después | El veterano regaña de cerca al joven soldado del caballo blanco, con el protagonista encogido y la fila. |
| Clip | 6 s; se usan 3 s. Horizontal 16:9. En el clip: los hombros se le suben de golpe, la túnica se abre despacio por el rasgón con el viento y la mano con la cantimplora sale de cuadro por arriba. |
| Qué fija esta imagen | El protagonista de espaldas con los hombros encogidos y el rasgón en diagonal del hombro derecho a la cintura izquierda, con la cantimplora alejándose arriba a la derecha. |
## Imágenes que se adjuntan (en este orden)
Lo que sale del Prompt A es la **imagen 1 del clip** (el fotograma inicial). [img:inicial]

1. **Referencia 1 · El protagonista encadenado, con la espalda abierta (hoja de vistas)**: el joven flaco y pálido con la túnica gris ceniza ya abierta en diagonal por detrás. La IA debe copiar la cara, el pelo negro, la ropa y el rasgón de la espalda. [img:REF-03]
2. **Referencia 2 · Expresiones del protagonista**: solo el perfil de dolor contenido con los ojos apretados. [img:REF-20]
## Guía de pose del atlas (no se adjunta)
- **L01-E07**: los ojos cerrados con los hombros elevados. Solo el gesto; la ropa es la de la referencia 1. [pose:L01-E07]
## Cómo se usa, paso a paso
1. Pega el **Prompt A** y adjunta, en este orden, la hoja del protagonista con la espalda abierta y la de sus expresiones. Formato horizontal 16:9.
2. Revisa la imagen antes de darla por buena:
   - el rasgón va del hombro derecho a la cintura izquierda, como en la referencia 1;
   - no hay rojo ni herida a la vista: solo manchas oscuras;
   - no se ve el látigo ni el jinete;
   - no se ven los pies.
   Si falla algo, repite la imagen.
3. Si la imagen se rechaza por el filtro, usa la **variante segura** del Prompt A.
4. Guarda la buena con su nombre y pásala a revisión del fotograma. El video se escribe después de aprobar la animática.
## Prompt A · Imagen del fotograma inicial
v2 (30 nov 2026): formato horizontal 16:9 (cambia solo el formato; el resto, igual que la v1).
```text
horizontal 16:9 cinematic anime frame, medium shot from behind at eye level, from the waist up, 50mm lens, static camera.

SCENE: late afternoon during the march; a whip has just cracked across the slight young man's back; he flinches and hunches in pain, seen from behind, the back of his tunic now torn open diagonally; the water flask he almost touched is being pulled away out of frame.

LAYOUT: Sunny in the center of the frame, seen straight from behind, from the waist up, his shoulders jerked up toward his ears; the diagonal tear in the back of his tunic running from his right shoulder down to his left hip; at the top right corner a hand holding a leather flask, moving up and out of frame; the long chain leaving his wrists to frame right; the snowy road and the black rock wall softly out of focus beyond him.

CHARACTER (Sunny, chained, after the whip): Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles, shivering, cracked lips, reddened nose and ears from the cold, hunched shoulders, fine frost in his black hair, visible breath, chafed red skin at the edge of the iron shackles.

TEAR: the back of the ash-grey wool tunic torn open in one clean diagonal line from the right shoulder to the left hip, the edges of the cloth frayed and flapping in the wind, a few small dark ink-like stains along the tear, never red.

POSE: shoulders hiked up sharply, back curved, head ducked, elbows pulled in, the shackled hands drawn to his chest, his face turned slightly to frame left so a sliver of his profile shows with eyes squeezed shut.

BACKGROUND: an empty ancient road paved with large irregular worn grey flagstones half covered in snow, climbing a black mountainside in the late afternoon, seen looking uphill: a sheer black rock wall on the right and a bottomless black abyss on the left, the abyss edge completely open with no railing, no parapet and no low wall, a few plain weathered half-fallen stone markers without carvings at the edge, a trampled grey strip of snow down the middle, wind-blown snow, overcast steel-grey sky, the low sun hidden behind the ridge, cold diffuse light with no hard shadows coming from the abyss side, the rock wall darker, no moon, no stars, out of focus beyond him.

LIGHTING: soft cold diffuse daylight from an overcast steel-grey sky in the late afternoon, coming from the abyss side, the low sun hidden behind the ridge, no direct sun, no hard cast shadows, low contrast, the rock wall darker, every face and every piece of cloth still readable.

PALETTE: overcast sky steel grey (#7A828C); snow pale cool grey (#C3C9CF); flagstones (#5E6268); rock wall near-black (#1A1C22); iron (#6E7A86); tunic ash grey (#4A4A50); black hair (#121218); the stains nearly black, never red.

ATMOSPHERE: fierce cutting mountain wind, snow blowing sideways across the frame in fine streaks, visible breath, a bitter abnormal cold. The torn edges of the tunic flutter.

STYLE: dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows.

NEGATIVE: no red, only a thin dark line along the tear, nothing graphic; no whip in frame, no rider in frame; no feet in frame; no moon, no stars, no night sky, no sunset colors, no blue sky, no visible sun, no sun disc; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
### Variante segura
Quita el latigazo en la espalda y las manchas: solo queda la túnica rasgada. Úsala si el filtro rechaza la normal.
```text
horizontal 16:9 cinematic anime frame, medium shot from behind at eye level, from the waist up, 50mm lens, static camera.

SCENE: late afternoon during the march; a sudden crack in the air has made the slight young man flinch and hunch, seen from behind, the back of his tunic now torn open diagonally; the water flask he almost touched is being pulled away out of frame.

LAYOUT: Sunny in the center of the frame, seen straight from behind, from the waist up, his shoulders jerked up toward his ears; the diagonal tear in the back of his tunic running from his right shoulder down to his left hip; at the top right corner a hand holding a leather flask, moving up and out of frame; the long chain leaving his wrists to frame right; the snowy road and the black rock wall softly out of focus beyond him.

CHARACTER (Sunny, chained, after the whip): Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles, shivering, cracked lips, reddened nose and ears from the cold, hunched shoulders, fine frost in his black hair, visible breath, chafed red skin at the edge of the iron shackles.

TEAR: the back of the ash-grey wool tunic torn open in one clean diagonal line from the right shoulder to the left hip, the edges of the cloth frayed and flapping in the wind.

POSE: shoulders hiked up sharply, back curved, head ducked, elbows pulled in, the shackled hands drawn to his chest, his face turned slightly to frame left so a sliver of his profile shows with eyes squeezed shut.

BACKGROUND: an empty ancient road paved with large irregular worn grey flagstones half covered in snow, climbing a black mountainside in the late afternoon, seen looking uphill: a sheer black rock wall on the right and a bottomless black abyss on the left, the abyss edge completely open with no railing, no parapet and no low wall, a few plain weathered half-fallen stone markers without carvings at the edge, a trampled grey strip of snow down the middle, wind-blown snow, overcast steel-grey sky, the low sun hidden behind the ridge, cold diffuse light with no hard shadows coming from the abyss side, the rock wall darker, no moon, no stars, out of focus beyond him.

LIGHTING: soft cold diffuse daylight from an overcast steel-grey sky in the late afternoon, coming from the abyss side, the low sun hidden behind the ridge, no direct sun, no hard cast shadows, low contrast, the rock wall darker, every face and every piece of cloth still readable.

PALETTE: overcast sky steel grey (#7A828C); snow pale cool grey (#C3C9CF); flagstones (#5E6268); rock wall near-black (#1A1C22); iron (#6E7A86); tunic ash grey (#4A4A50); black hair (#121218).

ATMOSPHERE: fierce cutting mountain wind, snow blowing sideways across the frame in fine streaks, visible breath, a bitter abnormal cold. The torn edges of the tunic flutter.

STYLE: dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows.

NEGATIVE: nothing graphic; no whip in frame, no rider in frame; no feet in frame; no moon, no stars, no night sky, no sunset colors, no blue sky, no visible sun, no sun disc; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
**Prompt B · Video: se escribe después de aprobar la animática.**

Crédito: *Shadow Slave*, de Guiltythree. Cita de la traducción al español de LatamNovels, Vol 01.
