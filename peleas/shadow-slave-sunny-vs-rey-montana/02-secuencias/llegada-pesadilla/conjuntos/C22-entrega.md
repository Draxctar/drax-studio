# Conjunto 22 · «La montaña lo matará» · opcional
## Ajustes
| Ajuste | Valor |
|---|---|
| Formato | **Horizontal 16:9**, fijado en los ajustes de la herramienta, no solo en el prompt |
| Nota de formato | Formato: horizontal 16:9. Los cortes verticales para TikTok y Shorts se hacen en edición. |
| Qué se genera | **Una sola imagen fija**: el fotograma inicial del plano. No es un video ni una hoja de varias viñetas |
| Imágenes de referencia | Las 3 de la lista de abajo, en ese orden, como referencias de diseño. Ninguna lámina del atlas se sube |
| Modelo | El mismo generador de imágenes con referencias para todos los fotogramas de la escena, para que no cambie el estilo. Si usas Gemini, sube las imágenes en el mismo orden y pon el formato en los ajustes |
| Resolución | La más alta que dé la herramienta; no se recorta después |
| Archivo de salida | `C22-<modelo>-t<n>.png`, por ejemplo `C22-gemini-t1.png`. Junto al archivo, una línea: «Prompt A normal» o «Prompt A variante segura» |
| Después | La imagen pasa la revisión del fotograma antes de que se escriba el video. No generes video con ella todavía |

## Resumen
| Campo | Valor |
|---|---|
| Momento | El corpulento: «El debilucho estará muerto al amanecer de todas formas. La montaña lo matará.» (pág. 12). Desde atrás, el hombre elegante: «¿No has visto las marcas en su piel? […] Un esclavo del templo» (pág. 13). Novela *Shadow Slave*, de Guiltythree, Vol 01. **Es una toma opcional.** |
| Antes | El tropiezo: el protagonista recupera el paso y las runas ya no están. |
| Después | El joven soldado del caballo blanco se inclina desde la silla y le ofrece su cantimplora al protagonista. |
| Clip | 6 s; se usan 5 s. Horizontal 16:9. En el clip: el corpulento camina y habla sin volver la cabeza; luego el foco pasa al hombre elegante, que levanta la vista hacia la nuca del protagonista. |
| Qué fija esta imagen | El corpulento nítido en primer término, el protagonista de espaldas desenfocado en el centro y el hombre elegante pequeño al fondo, mirando hacia arriba. |
## Imágenes que se adjuntan (en este orden)
Lo que sale del Prompt A es la **imagen 1 del clip** (el fotograma inicial). [img:inicial]

1. **Referencia 1 · El hombre corpulento, hoja de vistas**: el hombre enorme y calvo, de cuello de toro, con la túnica gris oscuro sin mangas rasgada en diagonal por detrás. La IA debe copiar el cuerpo, la cabeza y la ropa. [img:REF-36]
2. **Referencia 2 · El hombre elegante (Scholar), hoja de vistas**: el hombre alto, delgado y elegante, de cara alargada y guapa, ojos gris pálido, pelo castaño oscuro con sienes grises peinado hacia atrás, con la túnica gris pizarra azulado ceñida con un cordón. La IA debe copiar la cara y la ropa. [img:REF-22]
3. **Referencia 3 · Expresiones del hombre elegante**: su media sonrisa cortés e inquietante. Solo la cara. [img:REF-63]

La túnica entera del protagonista, de espaldas, la describe el prompt.
## Guía de pose del atlas (no se adjunta)
- **L02-E04**: la cabeza baja con la mirada al suelo del corpulento. Solo el gesto; la cara es la de la referencia 1. [pose:L02-E04]
- **L02-E05**: los dientes a la vista: gruñe al hablar. Solo el gesto. [pose:L02-E05]
## Cómo se usa, paso a paso
1. Pega el **Prompt A** y adjunta, en este orden, la hoja del hombre corpulento, la del hombre elegante y la de sus expresiones. Formato horizontal 16:9.
2. Revisa la imagen antes de darla por buena:
   - el corpulento no gira la cabeza y mira al suelo;
   - el hombre elegante no lleva gafas ni libro;
   - el protagonista, de espaldas, tiene la túnica entera;
   - no se ven los pies.
   Si falla algo, repite la imagen.
3. Si la imagen se rechaza por el filtro, usa la **variante segura** del Prompt A.
4. Guarda la buena con su nombre y pásala a revisión del fotograma. El video se escribe después de aprobar la animática.
## Prompt A · Imagen del fotograma inicial
v2 (30 nov 2026): formato horizontal 16:9 (cambia solo el formato; el resto, igual que la v1).
```text
horizontal 16:9 cinematic anime frame, medium shot in depth along the column, eye level, 50mm lens, static camera, the focus on the burly man in the foreground.

SCENE: late afternoon during the march; the huge burly man walks on without turning his head and grumbles that the weakling will not last until dawn, the mountain will finish him; two or three places further back in the line, a tall elegant man raises his eyes toward the back of the slight young man's neck.

LAYOUT: the burly man in the right foreground, from the chest up, in three-quarter view facing frame right, in sharp focus; just behind him in the center, the slight young man seen from behind, out of focus, the back of his tunic whole; further back on the left, two or three places down the chain, the tall thin elegant man in the slate blue-grey tunic, small and softly focused, looking up; the long chain linking them at wrist height; the black rock wall behind.

CHARACTER 1 (the burly man): the burly man: huge broad muscular bald man, bull neck, heavy brows, deep frown, scars on his arms and forehead, fully clothed in a sleeveless dark grey tunic stretched tight across the shoulders, the back of the tunic torn open diagonally with dark stains along the tear, ragged dark grey trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain, a long iron chain running from the shackles.

CHARACTER 2 (Sunny, chained, before the whip, seen from behind): Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic whole and intact with no tear, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles, shivering, cracked lips, reddened nose and ears from the cold, hunched shoulders, fine frost in his black hair, visible breath, chafed red skin at the edge of the iron shackles.

CHARACTER 3 (Scholar): Scholar: tall, thin, elegant man, unsettlingly handsome long face, pale grey eyes, courteous half smile, dark brown hair with grey temples swept back, short neat stubble, fully clothed in a knee-length slate blue-grey tunic cinched with a cord, ragged dark grey trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain.

POSE: the burly man walking heavily with his head lowered and his eyes on the ground, lips pulled back over his teeth as he mutters, not turning; Sunny hunched, walking ahead of him; Scholar further back raising his pale grey eyes with a courteous, unsettling half smile.

BACKGROUND: an empty ancient road paved with large irregular worn grey flagstones half covered in snow, climbing a black mountainside in the late afternoon, seen looking uphill: a sheer black rock wall on the right and a bottomless black abyss on the left, the abyss edge completely open with no railing, no parapet and no low wall, a few plain weathered half-fallen stone markers without carvings at the edge, a trampled grey strip of snow down the middle, wind-blown snow, overcast steel-grey sky, the low sun hidden behind the ridge, cold diffuse light with no hard shadows coming from the abyss side, the rock wall darker, no moon, no stars; the black rock wall and trampled snow behind the line.

LIGHTING: soft cold diffuse daylight from an overcast steel-grey sky in the late afternoon, coming from the abyss side, the low sun hidden behind the ridge, no direct sun, no hard cast shadows, low contrast, the rock wall darker, every face and every piece of cloth still readable.

PALETTE: overcast sky steel grey (#7A828C); snow pale cool grey (#C3C9CF); flagstones (#5E6268); rock wall near-black (#1A1C22); iron (#6E7A86); the burly man dark grey (#3F3F45); Scholar slate blue-grey (#5A6470); Sunny ash grey (#4A4A50).

ATMOSPHERE: fierce cutting mountain wind, snow blowing sideways across the frame in fine streaks, visible breath, a bitter abnormal cold.

STYLE: dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows.

NEGATIVE: no glasses, no book on Scholar; no tear on Sunny's tunic, his back is whole; no marks visible on Sunny's neck; no feet in frame; no moon, no stars, no night sky, no sunset colors, no blue sky, no visible sun, no sun disc; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
### Variante segura
Quita la frase de la muerte. El resto, igual.
```text
horizontal 16:9 cinematic anime frame, medium shot in depth along the column, eye level, 50mm lens, static camera, the focus on the burly man in the foreground.

SCENE: late afternoon during the march; the huge burly man walks on without turning his head and grumbles something without looking back; two or three places further back in the line, a tall elegant man raises his eyes toward the back of the slight young man's neck.

LAYOUT: the burly man in the right foreground, from the chest up, in three-quarter view facing frame right, in sharp focus; just behind him in the center, the slight young man seen from behind, out of focus, the back of his tunic whole; further back on the left, two or three places down the chain, the tall thin elegant man in the slate blue-grey tunic, small and softly focused, looking up; the long chain linking them at wrist height; the black rock wall behind.

CHARACTER 1 (the burly man): the burly man: huge broad muscular bald man, bull neck, heavy brows, deep frown, scars on his arms and forehead, fully clothed in a sleeveless dark grey tunic stretched tight across the shoulders, the back of the tunic torn open diagonally, ragged dark grey trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain, a long iron chain running from the shackles.

CHARACTER 2 (Sunny, chained, before the whip, seen from behind): Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic whole and intact with no tear, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles, shivering, cracked lips, reddened nose and ears from the cold, hunched shoulders, fine frost in his black hair, visible breath, chafed red skin at the edge of the iron shackles.

CHARACTER 3 (Scholar): Scholar: tall, thin, elegant man, unsettlingly handsome long face, pale grey eyes, courteous half smile, dark brown hair with grey temples swept back, short neat stubble, fully clothed in a knee-length slate blue-grey tunic cinched with a cord, ragged dark grey trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain.

POSE: the burly man walking heavily with his head lowered and his eyes on the ground, lips pulled back over his teeth as he mutters, not turning; Sunny hunched, walking ahead of him; Scholar further back raising his pale grey eyes with a courteous, unsettling half smile.

BACKGROUND: an empty ancient road paved with large irregular worn grey flagstones half covered in snow, climbing a black mountainside in the late afternoon, seen looking uphill: a sheer black rock wall on the right and a bottomless black abyss on the left, the abyss edge completely open with no railing, no parapet and no low wall, a few plain weathered half-fallen stone markers without carvings at the edge, a trampled grey strip of snow down the middle, wind-blown snow, overcast steel-grey sky, the low sun hidden behind the ridge, cold diffuse light with no hard shadows coming from the abyss side, the rock wall darker, no moon, no stars; the black rock wall and trampled snow behind the line.

LIGHTING: soft cold diffuse daylight from an overcast steel-grey sky in the late afternoon, coming from the abyss side, the low sun hidden behind the ridge, no direct sun, no hard cast shadows, low contrast, the rock wall darker, every face and every piece of cloth still readable.

PALETTE: overcast sky steel grey (#7A828C); snow pale cool grey (#C3C9CF); flagstones (#5E6268); rock wall near-black (#1A1C22); iron (#6E7A86); the burly man dark grey (#3F3F45); Scholar slate blue-grey (#5A6470); Sunny ash grey (#4A4A50).

ATMOSPHERE: fierce cutting mountain wind, snow blowing sideways across the frame in fine streaks, visible breath, a bitter abnormal cold.

STYLE: dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows.

NEGATIVE: no glasses, no book on Scholar; no tear on Sunny's tunic, his back is whole; no marks visible on Sunny's neck; no feet in frame; no moon, no stars, no night sky, no sunset colors, no blue sky, no visible sun, no sun disc; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
**Prompt B · Video: se escribe después de aprobar la animática.**

Crédito: *Shadow Slave*, de Guiltythree. Cita de la traducción al español de LatamNovels, Vol 01.
