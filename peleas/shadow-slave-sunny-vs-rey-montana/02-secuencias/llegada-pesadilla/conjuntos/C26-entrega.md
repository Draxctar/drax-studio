# Conjunto 26 · El regaño
## Ajustes
| Ajuste | Valor |
|---|---|
| Formato | **Horizontal 16:9**, fijado en los ajustes de la herramienta, no solo en el prompt |
| Nota de formato | Formato: horizontal 16:9. Los cortes verticales para TikTok y Shorts se hacen en edición. |
| Qué se genera | **Una sola imagen fija**: el fotograma inicial del plano. No es un video ni una hoja de varias viñetas |
| Imágenes de referencia | Las 4 de la lista de abajo, en ese orden, como referencias de diseño. Ninguna lámina del atlas se sube |
| Modelo | El mismo generador de imágenes con referencias para todos los fotogramas de la escena, para que no cambie el estilo. Si usas Gemini, sube las imágenes en el mismo orden y pon el formato en los ajustes |
| Resolución | La más alta que dé la herramienta; no se recorta después |
| Archivo de salida | `C26-<modelo>-t<n>.png`, por ejemplo `C26-gemini-t1.png`. Junto al archivo, una línea: «Prompt A normal» o «Prompt A variante segura» |
| Después | La imagen pasa la revisión del fotograma antes de que se escriba el video. No generes video con ella todavía |

## Resumen
| Campo | Valor |
|---|---|
| Momento | El veterano regaña de cerca al joven soldado: «Estos esclavos no son tus amigos. ¿Entendido? Ni siquiera son personas.»; el joven guarda la cantimplora y el veterano hace restallar el látigo en el aire y pasa. Novela *Shadow Slave*, de Guiltythree, Vol 01, págs. 13–14. |
| Antes | El protagonista de espaldas, encogido, con la túnica recién abierta. |
| Después | (Opcional) el primer plano del protagonista mirando a los dos jinetes alejarse, con el juramento en silencio. Si no entra, el anochecer. |
| Clip | 6 s; se usan 5 s. Horizontal 16:9. En el clip: el veterano habla y señala la fila, el joven soldado cuelga la cantimplora, y el veterano restalla el látigo en el aire y arranca al paso, saliendo por el borde por el que entró en el latigazo. |
| Qué fija esta imagen | Los dos jinetes cara a cara, el veterano señalando la fila con el látigo recogido en la mano, el joven soldado callado con la cantimplora y el protagonista encogido delante de la fila. |
## Imágenes que se adjuntan (en este orden)
Lo que sale del Prompt A es la **imagen 1 del clip** (el fotograma inicial). [img:inicial]

1. **Referencia 1 · El veterano a caballo, hoja de vistas**: el soldado veterano en cuatro vistas sobre su caballo: cara ancha con barba y pelo gris cortos, capa de piel pardo grisácea, coraza de cuero con la placa pequeña de bronce verdoso, túnica oliva, caballo pardo oscuro con estrella blanca y manta oliva. La IA debe copiar todo eso. [img:REF-35]
2. **Referencia 2 · El joven soldado amable, hoja de vistas**: el soldado joven y muy guapo, de pelo castaño claro corto peinado a un lado y ojos ámbar, con coraza sencilla de cuero endurecido sin placas, túnica verde oliva, espada corta y sin capa. La IA debe copiar la cara, el pelo y el uniforme. [img:REF-07]
3. **Referencia 3 · El caballo blanco, hoja de vistas**: el caballo de guerra blanco de crin larga, con silla y cabezada de cuero marrón, una chapa pequeña de bronce y la manta verde oliva. La IA debe copiar el caballo y sus arreos. [img:REF-40]
4. **Referencia 4 · El protagonista encadenado, con la espalda abierta (hoja de vistas)**: el joven flaco y pálido con la túnica gris ceniza ya abierta en diagonal por detrás. La IA debe copiar la cara, el pelo negro, la ropa y el rasgón de la espalda. [img:REF-03]

La capa de piel del veterano y su látigo van en la referencia 1 y en el texto.
## Guía de pose del atlas (no se adjunta)
- **L08-P03**: el brazo que señala. Solo la pose; va a caballo y con la ropa de la referencia 1. [pose:L08-P03]
- **L08-E02**: la boca muy abierta con el ceño marcado: el regaño. Solo el gesto. [pose:L08-E02]
- **L08-P04**: el látigo recogido en la mano. Para el restallido del video. [pose:L08-P04]
- **L08-E06**: la mirada baja con ceño. Para el video, al arrancar. [pose:L08-E06]
## Cómo se usa, paso a paso
1. Pega el **Prompt A** y adjunta, en este orden, la hoja del veterano a caballo, la del joven soldado, la del caballo blanco y la del protagonista con la espalda abierta. Formato horizontal 16:9.
2. Revisa la imagen antes de darla por buena:
   - el veterano lleva la capa de piel, la coraza con la placa de bronce verdoso y el látigo recogido en la mano, sin espuelas;
   - el joven soldado no lleva capa y tiene la cantimplora en la mano;
   - el protagonista tiene la túnica abierta por detrás, sin rojo;
   - no se ven los pies del protagonista.
   Si falla algo, repite la imagen.
3. Si la imagen se rechaza por el filtro, usa la **variante segura** del Prompt A.
4. Guarda la buena con su nombre y pásala a revisión del fotograma. El video se escribe después de aprobar la animática.
## Prompt A · Imagen del fotograma inicial
v1 (30 nov 2026).
```text
horizontal 16:9 cinematic anime frame, wide medium shot at eye level, 35mm lens, static camera.

SCENE: late afternoon during the march; right after the whip strike, the gruff, angrier veteran officer on horseback has ridden up close to the young soldier on the white horse and scolds him face to face, pointing at the column: these captives are not your friends, they are not even people; the young soldier listens in silence with the water flask still in his hand; nearby, in front of the column, the slight young man stands hunched in pain with the back of his tunic torn open.

LAYOUT: the two riders face to face in the right two thirds of the frame, the veteran on the dark bay horse on the far right turned toward frame left, the young soldier on the white horse in the center turned toward frame right; the slight young man hunched in the left third in front of the line, three-quarter back view so the diagonal tear shows, cut at the knees; a few captives in the chain behind him, out of focus; the black rock wall behind everyone.

CHARACTER 1 (the veteran officer, mounted): the veteran officer: burly weathered soldier, broad square-jawed face with a pale scar across the upper lip, small grey eyes, short grey hair and beard, fully clothed in a heavy grey-brown fur cloak, a worn brown leather cuirass with a small verdigris bronze plate on the chest, a faded dark olive green tunic, dark leather officer's boots, a coiled braided leather whip held in his right hand, riding a dark bay horse with a dark olive green saddle blanket.

CHARACTER 2 (Hero): Hero: strikingly handsome young soldier, athletic lean build, perfect symmetrical features, calm amber-brown eyes, short clean light-brown hair swept to one side, fully clothed in a plain hardened brown leather cuirass with no metal plates over a dark olive green wool tunic, dark brown trousers and leather boots, a short sword on the left hip, a water flask on the belt, no cape, spotless, a leather water flask in his right hand.

HORSE (Hero's): a clean white warhorse with a long white mane, plain brown leather saddle and bridle with a small bronze badge, a dark olive green saddle blanket, breath steaming from its nostrils.

CHARACTER 3 (Sunny, chained, after the whip): Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles, shivering, cracked lips, reddened nose and ears from the cold, hunched shoulders, fine frost in his black hair, visible breath, chafed red skin at the edge of the iron shackles.

CAPTIVES: a long line of gaunt, weary men and women, fully clothed in ragged faded grey and brown tunics and trousers, some with tattered blankets over their shoulders, feet wrapped in dirty cloth rags, iron shackles on their wrists, each pair of shackles fixed to a long iron chain linking the whole line, heads bowed against the wind, frost in their hair, in the background, out of focus.

POSE: the veteran leaning toward the young soldier, mouth open mid-word, a deep scowl, his left arm thrust out pointing at the column, the coiled whip in his right fist; the young soldier sitting straight, jaw set, eyes lowered, silent; Sunny hunched with his shoulders up and his head down, not looking at them.

BACKGROUND: an empty ancient road paved with large irregular worn grey flagstones half covered in snow, climbing a black mountainside in the late afternoon, seen looking uphill: a sheer black rock wall on the right and a bottomless black abyss on the left, the abyss edge completely open with no railing, no parapet and no low wall, a few plain weathered half-fallen stone markers without carvings at the edge, a trampled grey strip of snow down the middle, wind-blown snow, overcast steel-grey sky, the low sun hidden behind the ridge, cold diffuse light with no hard shadows coming from the abyss side, the rock wall darker, no moon, no stars; the black rock wall and the trampled snow.

LIGHTING: soft cold diffuse daylight from an overcast steel-grey sky in the late afternoon, coming from the abyss side, the low sun hidden behind the ridge, no direct sun, no hard cast shadows, low contrast, the rock wall darker, every face and every piece of cloth still readable.

PALETTE: overcast sky steel grey (#7A828C); snow pale cool grey (#C3C9CF); flagstones (#5E6268); rock wall near-black (#1A1C22); iron (#6E7A86); olive (#423F35); dulled white horse; dark bay horse; fur cloak grey-brown (#6B5B4B); verdigris bronze plate (#4E8A7A); Sunny ash grey (#4A4A50).

ATMOSPHERE: fierce cutting mountain wind, snow blowing sideways across the frame in fine streaks, visible breath, a bitter abnormal cold.

STYLE: dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows.

NEGATIVE: no spurs, no torn cloth cape on the veteran, no helmet; no cape on the young soldier; no red on Sunny's back, only dark stains; no feet in frame; no moon, no stars, no night sky, no sunset colors, no blue sky, no visible sun, no sun disc; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
### Variante segura
Quita la frase del regaño y el latigazo de la escena. El resto, igual.
```text
horizontal 16:9 cinematic anime frame, wide medium shot at eye level, 35mm lens, static camera.

SCENE: late afternoon during the march; the gruff, angrier veteran officer on horseback has ridden up close to the young soldier on the white horse and scolds him face to face, pointing at the column; the young soldier listens in silence with the water flask still in his hand; nearby, in front of the column, the slight young man stands hunched with the back of his tunic torn.

LAYOUT: the two riders face to face in the right two thirds of the frame, the veteran on the dark bay horse on the far right turned toward frame left, the young soldier on the white horse in the center turned toward frame right; the slight young man hunched in the left third in front of the line, three-quarter back view so the diagonal tear shows, cut at the knees; a few travellers in the chain behind him, out of focus; the black rock wall behind everyone.

CHARACTER 1 (the veteran officer, mounted): the veteran officer: burly weathered soldier, broad square-jawed face with a pale scar across the upper lip, small grey eyes, short grey hair and beard, fully clothed in a heavy grey-brown fur cloak, a worn brown leather cuirass with a small verdigris bronze plate on the chest, a faded dark olive green tunic, dark leather officer's boots, a coiled braided leather whip held in his right hand, riding a dark bay horse with a dark olive green saddle blanket.

CHARACTER 2 (Hero): Hero: strikingly handsome young soldier, athletic lean build, perfect symmetrical features, calm amber-brown eyes, short clean light-brown hair swept to one side, fully clothed in a plain hardened brown leather cuirass with no metal plates over a dark olive green wool tunic, dark brown trousers and leather boots, a short sword on the left hip, a water flask on the belt, no cape, spotless, a leather water flask in his right hand.

HORSE (Hero's): a clean white warhorse with a long white mane, plain brown leather saddle and bridle with a small bronze badge, a dark olive green saddle blanket, breath steaming from its nostrils.

CHARACTER 3 (Sunny, chained, after the whip): Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles, shivering, cracked lips, reddened nose and ears from the cold, hunched shoulders, fine frost in his black hair, visible breath, chafed red skin at the edge of the iron shackles.

CAPTIVES: a long line of gaunt, weary men and women, fully clothed in ragged faded grey and brown tunics and trousers, some with tattered blankets over their shoulders, feet wrapped in dirty cloth rags, iron shackles on their wrists, each pair of shackles fixed to a long iron chain linking the whole line, heads bowed against the wind, frost in their hair, in the background, out of focus.

POSE: the veteran leaning toward the young soldier, mouth open mid-word, a deep scowl, his left arm thrust out pointing at the column, the coiled whip in his right fist; the young soldier sitting straight, jaw set, eyes lowered, silent; Sunny hunched with his shoulders up and his head down, not looking at them.

BACKGROUND: an empty ancient road paved with large irregular worn grey flagstones half covered in snow, climbing a black mountainside in the late afternoon, seen looking uphill: a sheer black rock wall on the right and a bottomless black abyss on the left, the abyss edge completely open with no railing, no parapet and no low wall, a few plain weathered half-fallen stone markers without carvings at the edge, a trampled grey strip of snow down the middle, wind-blown snow, overcast steel-grey sky, the low sun hidden behind the ridge, cold diffuse light with no hard shadows coming from the abyss side, the rock wall darker, no moon, no stars; the black rock wall and the trampled snow.

LIGHTING: soft cold diffuse daylight from an overcast steel-grey sky in the late afternoon, coming from the abyss side, the low sun hidden behind the ridge, no direct sun, no hard cast shadows, low contrast, the rock wall darker, every face and every piece of cloth still readable.

PALETTE: overcast sky steel grey (#7A828C); snow pale cool grey (#C3C9CF); flagstones (#5E6268); rock wall near-black (#1A1C22); iron (#6E7A86); olive (#423F35); dulled white horse; dark bay horse; fur cloak grey-brown (#6B5B4B); verdigris bronze plate (#4E8A7A); Sunny ash grey (#4A4A50).

ATMOSPHERE: fierce cutting mountain wind, snow blowing sideways across the frame in fine streaks, visible breath, a bitter abnormal cold.

STYLE: dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows.

NEGATIVE: no spurs, no torn cloth cape on the veteran, no helmet; no cape on the young soldier; no red on Sunny's back, only dark stains; no feet in frame; no moon, no stars, no night sky, no sunset colors, no blue sky, no visible sun, no sun disc; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
**Prompt B · Video: se escribe después de aprobar la animática.**

Crédito: *Shadow Slave*, de Guiltythree. Cita de la traducción al español de LatamNovels, Vol 01.
