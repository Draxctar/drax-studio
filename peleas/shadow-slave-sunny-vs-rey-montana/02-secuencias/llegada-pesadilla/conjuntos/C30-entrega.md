# Conjunto 30 · El campamento y las bayas
## Ajustes
| Ajuste | Valor |
|---|---|
| Formato | **Horizontal 16:9**, fijado en los ajustes de la herramienta, no solo en el prompt |
| Nota de formato | Formato: horizontal 16:9. Los cortes verticales para TikTok y Shorts se hacen en edición. |
| Qué se genera | **Una sola imagen fija**: el fotograma inicial del plano. No es un video ni una hoja de varias viñetas |
| Imágenes de referencia | Las 4 de la lista de abajo, en ese orden, como referencias de diseño. Ninguna lámina del atlas se sube |
| Modelo | El mismo generador de imágenes con referencias para todos los fotogramas de la escena, para que no cambie el estilo. Si usas Gemini, sube las imágenes en el mismo orden y pon el formato en los ajustes |
| Resolución | La más alta que dé la herramienta; no se recorta después |
| Archivo de salida | `C30-<modelo>-t<n>.png`, por ejemplo `C30-gemini-t1.png`. Junto al archivo, una línea: «Prompt A normal» o «Prompt A variante segura» |
| Después | La imagen pasa la revisión del fotograma antes de que se escriba el video. No generes video con ella todavía |

## Resumen
| Campo | Valor |
|---|---|
| Momento | Los soldados reúnen a los prisioneros en un círculo apretado y encienden una gran hoguera; los más débiles, como el protagonista, quedan en el extremo exterior, «con la espalda congelándose por el frío» (pág. 16). «A unos pasos de ellos, donde el camino pavimentado terminaba y comenzaban las rocas afiladas, crecían entre la nieve bayas de color rojo brillante esparcidas»; «Los ojos del esclavo escurridizo brillaron mientras intentaba arrastrarse hacia las bayas a cuatro patas» (pág. 17). Novela *Shadow Slave*, de Guiltythree, Vol 01. |
| Antes | El anochecer: la caravana se para en el claro y los prisioneros se dejan caer, todavía sin fuego. |
| Después | El primer plano extremo de los ojos del protagonista con el naranja de la hoguera: reconoce el lugar. |
| Clip | 6 s; se usan 5 s. Horizontal 16:9. En el clip: llamas y chispas; el círculo se aprieta junto al fuego y el protagonista, en el borde, encoge los hombros; el escurridizo se arrastra a cuatro patas hacia las bayas, tirando de la cadena, y se queda quieto con la mano a medio camino. |
| Qué fija esta imagen | La hoguera bajo la roca saliente con el círculo, el protagonista en el borde al frío, y a la derecha, donde acaban las losas, las bayas rojas y el escurridizo empezando a arrastrarse. |
## Imágenes que se adjuntan (en este orden)
Lo que sale del Prompt A es la **imagen 1 del clip** (el fotograma inicial). [img:inicial]

1. **Referencia 1 · El campamento sin luna, fondo limpio**: el claro bajo la roca saliente con carámbanos, la gran hoguera, la franja de nieve libre hasta la pared, el carro de lado con la trasera al abismo y las matas de bayas donde acaba el empedrado, de noche sin luna. La IA debe copiar la planta del claro y la luz de hoguera. **Pendiente de generar: se genera antes con su propio prompt** (ver «Prompt previo», al final). [img:REF-12 v3]
2. **Referencia 2 · Las bayas, hoja de objeto**: matas bajas de ramas negras retorcidas, casi sin hojas, con racimos de bayas del tamaño de un guisante, rojo brillante y con escarcha. La IA debe copiar la forma y el color. [img:REF-60]
3. **Referencia 3 · El escurridizo, hoja de vistas**: el hombre flaco y encorvado de cara huesuda, nariz torcida, ojos pequeños castaño claro, pelo castaño ratón mal rapado y una cicatriz en la ceja izquierda, con túnica sin mangas pardo barro. La IA debe copiar la cara y la ropa. [img:REF-25]
4. **Referencia 4 · El protagonista encadenado, con la espalda abierta (hoja de vistas)**: el joven flaco y pálido con la túnica gris ceniza ya abierta en diagonal por detrás. La IA debe copiar la cara, el pelo negro, la ropa y el rasgón de la espalda. [img:REF-03]

Los prisioneros del círculo y los soldados los describe el prompt.
## Guía de pose del atlas (no se adjunta)
- **L07-P04**: el escurridizo agachado con una mano en el suelo: se arrastra hacia las bayas. Solo la pose; la ropa y la cara son las de la referencia 3. [pose:L07-P04]
- **L11-E01**: cara de fondo del círculo (joven). [pose:L11-E01]
- **L11-E02**: cara de fondo (barbudo). [pose:L11-E02]
- **L11-E03**: cara de fondo (encapuchado). [pose:L11-E03]
- **L11-E04**: cara de fondo (pelo canoso). [pose:L11-E04]
- **L11-E05**: cara de fondo (mujer). Todas dentro de la gama de ropa de los prisioneros. [pose:L11-E05]
## Cómo se usa, paso a paso
1. Si alguna imagen de la lista está pendiente, genérala antes con su **Prompt previo** (al final) y espera a que se apruebe. Sin ella no se genera este fotograma.
2. Pega el **Prompt A** y adjunta, en este orden, la hoja del campamento sin luna, la de las bayas, la del escurridizo y la del protagonista con la espalda abierta. Formato horizontal 16:9.
3. Revisa la imagen antes de darla por buena:
   - es de noche sin luna: la única luz es la hoguera;
   - las bayas son lo único rojo y están donde acaban las losas, a la derecha; el carro, a la izquierda;
   - el escurridizo va a cuatro patas hacia ellas;
   - el protagonista está en el borde del círculo, del lado de la pared;
   - no hay tiendas ni luna.
   Si falla algo, repite la imagen.
4. Si la imagen se rechaza por el filtro, usa la **variante segura** del Prompt A.
5. Guarda la buena con su nombre y pásala a revisión del fotograma. El video se escribe después de aprobar la animática.
## Prompt A · Imagen del fotograma inicial
v2 (30 nov 2026): planta del campamento reflejada (bayas a la derecha, carro a la izquierda, el protagonista a la izquierda del fuego) y formato horizontal 16:9. La v1 tenía los lados al revés.
```text
horizontal 16:9 cinematic anime frame, wide shot at eye level from beside the bonfire looking toward the black rock wall, 28mm lens, static camera with a slight breathing movement in the edit.

SCENE: night in the mountain camp: the soldiers have gathered the chained captives in a tight circle around a great bonfire under the overhanging rock; the weakest, like the slight young man, are left on the outer edge with their backs freezing; a few steps away, where the paved road ends and the sharp rocks begin, bright red berries grow scattered in the snow, and the scrawny shifty man's eyes gleam as he starts to crawl toward them on all fours.

LAYOUT: the bonfire in the lower center, its flames cut by the bottom edge; the tight circle of captives around it, backs and shoulders lit orange; the slight young man sitting on the outer edge of the circle on the side of the rock wall, at the left of the fire, hugging his knees, half of him in the dark; on the right, where the flagstones end among sharp black rocks, low bushes with red berries in the snow at the edge of the firelight, and the shifty man down on his hands and knees moving toward them; the overhanging black rock ledge with icicles across the top; the heavy cart parked sideways on the left; two soldiers standing beyond the circle.

BACKGROUND: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight.

CHARACTER 1 (Sunny, chained, after the whip): Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles, shivering, cracked lips, reddened nose and ears from the cold, hunched shoulders, fine frost in his black hair, visible breath, chafed red skin at the edge of the iron shackles.

CHARACTER 2 (Shifty): Shifty: wiry scrawny man, hunched, narrow bony face, crooked nose, small darting light-brown eyes, unevenly shaved mousy-brown hair, patchy stubble, scar through the left eyebrow, fully clothed in a sleeveless mud-brown tunic and ragged dark brown trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain.

CAPTIVES: a long line of gaunt, weary men and women, fully clothed in ragged faded grey and brown tunics and trousers, some with tattered blankets over their shoulders, feet wrapped in dirty cloth rags, iron shackles on their wrists, each pair of shackles fixed to a long iron chain linking the whole line, heads bowed against the wind, frost in their hair, sitting packed around the fire.

SOLDIERS: imperial soldiers: weathered grown men with short hair and short beards, some with brown wool hoods, fully clothed in ancient-style hardened brown leather cuirasses with skirts of leather strips over faded dark olive green wool tunics, plain brown leather boots, a small bronze badge on the belt, short swords at the hip, standing on foot and holding wooden spears with iron leaf-shaped heads.

BERRIES: small low bushes of twisted black almost leafless branches scattered in the snow where the ancient paved road ends and the sharp rocks begin, a few steps from the edge of the fire circle, more clusters here and there along the road, glossy pea-sized bright red berries with frost on them.

POSE: Sunny huddled with his knees drawn up and his arms around them, shoulders hunched, his torn back toward the dark; Shifty crouched low on his hands and knees, one hand reaching forward over the snow, his small eyes gleaming in the firelight, fixed on the berries.

LIGHTING: a moonless night: the bonfire is the only light, warm orange from below on the faces and on the underside of the rock ledge, the circle bright and the edges falling quickly into black, a faint cold blue-grey glow reflected off the snow at the edges, the berries at the very edge of the firelight; sparks rising.

PALETTE: fire (#E8742A); embers (#FF9A3C); snow glow (#3A4658); sky and abyss (#07080B); rock (#1A1C22); berries (#B3122E), the only saturated red; Shifty mud brown (#6B5A45); Sunny ash grey (#4A4A50).

ATMOSPHERE: the crackle of the fire, sparks drifting up, the wind cut off by the rock, deep cold outside the circle.

STYLE: dark cinematic anime, action manhwa style, clean linework, hard shadows.

NEGATIVE: no moon, no moonlight, no stars; no tents; no red on anyone, the only red is the berries; no glowing berries; no feet in close view; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
### Variante segura
Cambia «captives» por viajeros y quita la espalda rasgada de la pose. El resto, igual.
```text
horizontal 16:9 cinematic anime frame, wide shot at eye level from beside the bonfire looking toward the black rock wall, 28mm lens, static camera with a slight breathing movement in the edit.

SCENE: night in the mountain camp: the soldiers have gathered the travellers in a tight circle around a great bonfire under the overhanging rock; the weakest, like the slight young man, are left on the outer edge; a few steps away, where the paved road ends and the sharp rocks begin, bright red berries grow scattered in the snow, and the scrawny shifty man's eyes gleam as he starts to crawl toward them on all fours.

LAYOUT: the bonfire in the lower center, its flames cut by the bottom edge; the tight circle of travellers around it, backs and shoulders lit orange; the slight young man sitting on the outer edge of the circle on the side of the rock wall, at the left of the fire, hugging his knees, half of him in the dark; on the right, where the flagstones end among sharp black rocks, low bushes with red berries in the snow at the edge of the firelight, and the shifty man down on his hands and knees moving toward them; the overhanging black rock ledge with icicles across the top; the heavy cart parked sideways on the left; two soldiers standing beyond the circle.

BACKGROUND: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, small red berry bushes scattered in the snow where the paved road ends and the sharp rocks begin, a few steps from the fire circle, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight.

CHARACTER 1 (Sunny, chained, after the whip): Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles, shivering, cracked lips, reddened nose and ears from the cold, hunched shoulders, fine frost in his black hair, visible breath, chafed red skin at the edge of the iron shackles.

CHARACTER 2 (Shifty): Shifty: wiry scrawny man, hunched, narrow bony face, crooked nose, small darting light-brown eyes, unevenly shaved mousy-brown hair, patchy stubble, scar through the left eyebrow, fully clothed in a sleeveless mud-brown tunic and ragged dark brown trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain.

CAPTIVES: a long line of gaunt, weary men and women, fully clothed in ragged faded grey and brown tunics and trousers, some with tattered blankets over their shoulders, feet wrapped in dirty cloth rags, iron shackles on their wrists, each pair of shackles fixed to a long iron chain linking the whole line, heads bowed against the wind, frost in their hair, sitting packed around the fire.

SOLDIERS: imperial soldiers: weathered grown men with short hair and short beards, some with brown wool hoods, fully clothed in ancient-style hardened brown leather cuirasses with skirts of leather strips over faded dark olive green wool tunics, plain brown leather boots, a small bronze badge on the belt, short swords at the hip, standing on foot and holding wooden spears with iron leaf-shaped heads.

BERRIES: small low bushes of twisted black almost leafless branches scattered in the snow where the ancient paved road ends and the sharp rocks begin, a few steps from the edge of the fire circle, more clusters here and there along the road, glossy pea-sized bright red berries with frost on them.

POSE: Sunny huddled with his knees drawn up and his arms around them, shoulders hunched, his back toward the dark; Shifty crouched low on his hands and knees, one hand reaching forward over the snow, his small eyes gleaming in the firelight, fixed on the berries.

LIGHTING: a moonless night: the bonfire is the only light, warm orange from below on the faces and on the underside of the rock ledge, the circle bright and the edges falling quickly into black, a faint cold blue-grey glow reflected off the snow at the edges, the berries at the very edge of the firelight; sparks rising.

PALETTE: fire (#E8742A); embers (#FF9A3C); snow glow (#3A4658); sky and abyss (#07080B); rock (#1A1C22); berries (#B3122E), the only saturated red; Shifty mud brown (#6B5A45); Sunny ash grey (#4A4A50).

ATMOSPHERE: the crackle of the fire, sparks drifting up, the wind cut off by the rock, deep cold outside the circle.

STYLE: dark cinematic anime, action manhwa style, clean linework, hard shadows.

NEGATIVE: no moon, no moonlight, no stars; no tents; no red on anyone, the only red is the berries; no glowing berries; no feet in close view; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
**Prompt B · Video: se escribe después de aprobar la animática.**
## Prompt previo · las imágenes pendientes
### El campamento sin luna
Adjunta el campamento de la versión anterior **solo como planta** (roca saliente con carámbanos, hoguera, carro de lado, bayas) y **volteada en horizontal** (en espejo), porque la planta se ha reflejado: mirando hacia el extremo alto del claro, la pared queda a la derecha y el abismo a la izquierda. La luz la marca el prompt. Esa versión tiene luna: si se cuela, recórtale el cielo. Formato horizontal 16:9.
```text
an empty night camp in a clearing on a black mountainside, seen from where the paved road ends looking along the platform toward its high end, the sheer black rock wall and an overhanging black rock ledge with icicles on the right, a bottomless black abyss on the left, a great bonfire in the center, a wide strip of open trampled snow between the fire and the rock wall, a heavy wooden cart parked sideways at the far high end with its back to the abyss, small red berry bushes scattered in the snow in the foreground where the paved road ends and the sharp rocks begin, a few steps from the fire, the rock wall bare of plants, no tents, a moonless night under a pitch-black overcast sky with no stars, warm firelight as the only light, a faint cold blue-grey glow reflected off the snow, no moon, no moonlight, no people, dark cinematic anime, action manhwa style, clean linework, hard shadows
```

Crédito: *Shadow Slave*, de Guiltythree. Cita de la traducción al español de LatamNovels, Vol 01.
