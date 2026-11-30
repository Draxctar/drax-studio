# Conjunto 23 · La cantimplora
## Ajustes
| Ajuste | Valor |
|---|---|
| Formato | **Horizontal 16:9**, fijado en los ajustes de la herramienta, no solo en el prompt |
| Nota de formato | Formato: horizontal 16:9. Los cortes verticales para TikTok y Shorts se hacen en edición. |
| Qué se genera | **Una sola imagen fija**: el fotograma inicial del plano. No es un video ni una hoja de varias viñetas |
| Imágenes de referencia | Las 4 de la lista de abajo, en ese orden, como referencias de diseño. Ninguna lámina del atlas se sube |
| Modelo | El mismo generador de imágenes con referencias para todos los fotogramas de la escena, para que no cambie el estilo. Si usas Gemini, sube las imágenes en el mismo orden y pon el formato en los ajustes |
| Resolución | La más alta que dé la herramienta; no se recorta después |
| Archivo de salida | `C23-<modelo>-t<n>.png`, por ejemplo `C23-gemini-t1.png`. Junto al archivo, una línea: «Prompt A normal» o «Prompt A variante segura» |
| Después | La imagen pasa la revisión del fotograma antes de que se escriba el video. No generes video con ella todavía |

## Resumen
| Campo | Valor |
|---|---|
| Momento | Novela *Shadow Slave*, de Guiltythree, Vol 01, pág. 13: «un joven soldado montado en un hermoso caballo blanco. Vestido con una simple coraza de cuero, armado con una lanza y una espada corta»; le ofrece su cantimplora al protagonista. |
| Antes | (Opcional) el hombre corpulento y el elegante hablan del protagonista; si no entran, el tropiezo. |
| Después | Corte seco, sin pausa: el veterano a caballo, en contrapicado, con el látigo alzado. |
| Clip | 6 s; se usan 4 s. Horizontal 16:9. En el clip: para el caballo junto al protagonista, descuelga la cantimplora, se inclina y se la tiende; las manos encadenadas suben hacia ella y terminan **a punto de tocarla**. |
| Qué fija esta imagen | El joven soldado inclinado desde el caballo blanco con la cantimplora tendida en el centro, y las manos encadenadas del protagonista subiendo hacia ella. |
## Imágenes que se adjuntan (en este orden)
Lo que sale del Prompt A es la **imagen 1 del clip** (el fotograma inicial). [img:inicial]

1. **Referencia 1 · El joven soldado amable, hoja de vistas**: el soldado joven y muy guapo, de pelo castaño claro corto peinado a un lado y ojos ámbar, con coraza sencilla de cuero endurecido sin placas, túnica verde oliva, espada corta y sin capa. La IA debe copiar la cara, el pelo y el uniforme. [img:REF-07]
2. **Referencia 2 · El caballo blanco, hoja de vistas**: el caballo de guerra blanco de crin larga, con silla y cabezada de cuero marrón, una chapa pequeña de bronce y la manta verde oliva. La IA debe copiar el caballo y sus arreos. [img:REF-40]
3. **Referencia 3 · Las cantimploras, hoja de objeto**: las cantimploras de cuero endurecido marrón en forma de pera aplanada, con costuras a la vista y tapón de madera con cordón. La IA debe copiar la forma. [img:REF-59]
4. **Referencia 4 · La lanza imperial, hoja de objeto**: la lanza de asta de fresno con punta de hierro en forma de hoja y una tira de tela verde oliva bajo la punta. La IA debe copiar la lanza, sin banderín. [img:REF-57]

El protagonista va de espaldas y la describe el prompt, con la túnica entera.
## Guía de pose del atlas (no se adjunta)
- **L12-O67**: el jinete erguido sobre la montura; aquí se inclina hacia un lado. Solo la postura. [pose:L12-O67]
- **L05-P05**: solo el ángulo de la lanza vertical. Sin capa granate, armadura de placas ni pelo rubio. [pose:L05-P05]
- **L12-O58**: paso del caballo, fase 1. [pose:L12-O58]
- **L12-O59**: paso del caballo, fase 2. [pose:L12-O59]
- **L12-O60**: paso del caballo, fase 3. [pose:L12-O60]
- **L12-O61**: paso del caballo, fase 4. Las cuatro son para el video (el caballo llega y para). [pose:L12-O61]
## Cómo se usa, paso a paso
1. Pega el **Prompt A** y adjunta, en este orden, la hoja del joven soldado, la del caballo blanco, la de las cantimploras y la de la lanza. Formato horizontal 16:9.
2. Revisa la imagen antes de darla por buena:
   - el soldado no lleva capa, lleva coraza de cuero sencilla y pelo castaño claro;
   - la cantimplora es de cuero en forma de pera;
   - las manos del protagonista aún no la tocan;
   - la túnica del protagonista está entera por detrás;
   - no hay látigo ni veterano en cuadro.
   Si falla algo, repite la imagen.
3. Si la imagen se rechaza por el filtro, usa la **variante segura** del Prompt A.
4. Guarda la buena con su nombre y pásala a revisión del fotograma. El video se escribe después de aprobar la animática.
## Prompt A · Imagen del fotograma inicial
v2 (30 nov 2026): formato horizontal 16:9 (cambia solo el formato; el resto, igual que la v1).
```text
horizontal 16:9 cinematic anime frame, medium shot at eye level, 50mm lens, static camera with a slight breathing movement in the edit; the rider does not dominate the frame: he is kind.

SCENE: late afternoon during the march; a young soldier on a beautiful white horse, dressed in a simple leather cuirass and armed with a spear and a short sword, has reined in beside the slight young man in chains and leans down from the saddle to offer him his water flask.

LAYOUT: the white horse and the young rider filling the right half of the frame, the horse in side view facing frame left, the rider leaning down and to the left out of the saddle, the flask held out in his right hand in the center of the frame; the chained young man on the left, seen from behind his left shoulder in three-quarter back view, cut at the waist, raising his shackled hands toward the flask; the spear held upright in the rider's left hand rising out of the top of the frame; the black rock wall dark behind.

CHARACTER 1 (Hero): Hero: strikingly handsome young soldier, athletic lean build, perfect symmetrical features, calm amber-brown eyes, short clean light-brown hair swept to one side, fully clothed in a plain hardened brown leather cuirass with no metal plates over a dark olive green wool tunic, dark brown trousers and leather boots, a short sword on the left hip, a water flask on the belt, no cape, spotless.

HORSE: a clean white warhorse with a long white mane, plain brown leather saddle and bridle with a small bronze badge, a dark olive green saddle blanket, breath steaming from its nostrils.

SPEAR: a plain military spear with an ash wood shaft, an iron leaf-shaped head and a strip of dark olive green cloth tied below the head.

FLASK: flattened pear-shaped hardened brown leather water flasks with visible stitching and wooden stoppers on cords; one of them in his hand.

CHARACTER 2 (Sunny, chained, before the whip, from behind): Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic whole and intact with no tear, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles, shivering, cracked lips, reddened nose and ears from the cold, hunched shoulders, fine frost in his black hair, visible breath, chafed red skin at the edge of the iron shackles; only his head, shoulders and raised arms from behind.

POSE: the rider leaning down from the saddle with a calm, kind face and a small sympathetic look, his arm stretched out with the flask; Sunny's shackled hands rising toward it, not yet touching, the short chain hanging between his wrists.

BACKGROUND: an empty ancient road paved with large irregular worn grey flagstones half covered in snow, climbing a black mountainside in the late afternoon, seen looking uphill: a sheer black rock wall on the right and a bottomless black abyss on the left, the abyss edge completely open with no railing, no parapet and no low wall, a few plain weathered half-fallen stone markers without carvings at the edge, a trampled grey strip of snow down the middle, wind-blown snow, overcast steel-grey sky, the low sun hidden behind the ridge, cold diffuse light with no hard shadows coming from the abyss side, the rock wall darker, no moon, no stars; behind them the black rock wall and the overcast sky.

LIGHTING: soft cold diffuse daylight from an overcast steel-grey sky in the late afternoon, coming from the abyss side, the low sun hidden behind the ridge, no direct sun, no hard cast shadows, low contrast, the rock wall darker, every face and every piece of cloth still readable. The white of the horse dulled under the grey sky.

PALETTE: overcast sky steel grey (#7A828C); snow pale cool grey (#C3C9CF); flagstones (#5E6268); rock wall near-black (#1A1C22); iron (#6E7A86); olive (#423F35); brown leather cuirass; dulled white horse; Sunny black hair (#121218), ash-grey tunic (#4A4A50).

ATMOSPHERE: fierce cutting mountain wind, snow blowing sideways across the frame in fine streaks, visible breath, a bitter abnormal cold.

STYLE: dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows.

NEGATIVE: no tear on Sunny's tunic, his back is whole; no cape on the rider, no maroon cape, no plate armor, no blue banner, no blond hair; no whip, no veteran officer in frame; no moon, no stars, no night sky, no sunset colors, no blue sky, no visible sun, no sun disc; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
### Variante segura
Quita «in chains» y «armed». El resto, igual.
```text
horizontal 16:9 cinematic anime frame, medium shot at eye level, 50mm lens, static camera with a slight breathing movement in the edit; the rider does not dominate the frame: he is kind.

SCENE: late afternoon during the march; a young soldier on a beautiful white horse, dressed in a simple leather cuirass and carrying a spear and a short sword, has reined in beside the slight young man and leans down from the saddle to offer him his water flask.

LAYOUT: the white horse and the young rider filling the right half of the frame, the horse in side view facing frame left, the rider leaning down and to the left out of the saddle, the flask held out in his right hand in the center of the frame; the young man on the left, seen from behind his left shoulder in three-quarter back view, cut at the waist, raising his shackled hands toward the flask; the spear held upright in the rider's left hand rising out of the top of the frame; the black rock wall dark behind.

CHARACTER 1 (Hero): Hero: strikingly handsome young soldier, athletic lean build, perfect symmetrical features, calm amber-brown eyes, short clean light-brown hair swept to one side, fully clothed in a plain hardened brown leather cuirass with no metal plates over a dark olive green wool tunic, dark brown trousers and leather boots, a short sword on the left hip, a water flask on the belt, no cape, spotless.

HORSE: a clean white warhorse with a long white mane, plain brown leather saddle and bridle with a small bronze badge, a dark olive green saddle blanket, breath steaming from its nostrils.

SPEAR: a plain military spear with an ash wood shaft, an iron leaf-shaped head and a strip of dark olive green cloth tied below the head.

FLASK: flattened pear-shaped hardened brown leather water flasks with visible stitching and wooden stoppers on cords; one of them in his hand.

CHARACTER 2 (Sunny, chained, before the whip, from behind): Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic whole and intact with no tear, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles, shivering, cracked lips, reddened nose and ears from the cold, hunched shoulders, fine frost in his black hair, visible breath, chafed red skin at the edge of the iron shackles; only his head, shoulders and raised arms from behind.

POSE: the rider leaning down from the saddle with a calm, kind face and a small sympathetic look, his arm stretched out with the flask; Sunny's shackled hands rising toward it, not yet touching, the short chain hanging between his wrists.

BACKGROUND: an empty ancient road paved with large irregular worn grey flagstones half covered in snow, climbing a black mountainside in the late afternoon, seen looking uphill: a sheer black rock wall on the right and a bottomless black abyss on the left, the abyss edge completely open with no railing, no parapet and no low wall, a few plain weathered half-fallen stone markers without carvings at the edge, a trampled grey strip of snow down the middle, wind-blown snow, overcast steel-grey sky, the low sun hidden behind the ridge, cold diffuse light with no hard shadows coming from the abyss side, the rock wall darker, no moon, no stars; behind them the black rock wall and the overcast sky.

LIGHTING: soft cold diffuse daylight from an overcast steel-grey sky in the late afternoon, coming from the abyss side, the low sun hidden behind the ridge, no direct sun, no hard cast shadows, low contrast, the rock wall darker, every face and every piece of cloth still readable. The white of the horse dulled under the grey sky.

PALETTE: overcast sky steel grey (#7A828C); snow pale cool grey (#C3C9CF); flagstones (#5E6268); rock wall near-black (#1A1C22); iron (#6E7A86); olive (#423F35); brown leather cuirass; dulled white horse; Sunny black hair (#121218), ash-grey tunic (#4A4A50).

ATMOSPHERE: fierce cutting mountain wind, snow blowing sideways across the frame in fine streaks, visible breath, a bitter abnormal cold.

STYLE: dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows.

NEGATIVE: no tear on Sunny's tunic, his back is whole; no cape on the rider, no maroon cape, no plate armor, no blue banner, no blond hair; no whip, no veteran officer in frame; no moon, no stars, no night sky, no sunset colors, no blue sky, no visible sun, no sun disc; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
**Prompt B · Video: se escribe después de aprobar la animática.**

Crédito: *Shadow Slave*, de Guiltythree. Cita de la traducción al español de LatamNovels, Vol 01.
