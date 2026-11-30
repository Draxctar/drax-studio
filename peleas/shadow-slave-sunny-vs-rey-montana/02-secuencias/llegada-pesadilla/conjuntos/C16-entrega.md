# Conjunto 16 · Entre el corpulento y el escurridizo
## Ajustes
| Ajuste | Valor |
|---|---|
| Formato | **Horizontal 16:9**, fijado en los ajustes de la herramienta, no solo en el prompt |
| Nota de formato | Formato: horizontal 16:9. Los cortes verticales para TikTok y Shorts se hacen en edición. |
| Qué se genera | **Una sola imagen fija**: el fotograma inicial del plano. No es un video ni una hoja de varias viñetas |
| Imágenes de referencia | Las 4 de la lista de abajo, en ese orden, como referencias de diseño. Ninguna lámina del atlas se sube |
| Modelo | El mismo generador de imágenes con referencias para todos los fotogramas de la escena, para que no cambie el estilo. Si usas Gemini, sube las imágenes en el mismo orden y pon el formato en los ajustes |
| Resolución | La más alta que dé la herramienta; no se recorta después |
| Archivo de salida | `C16-<modelo>-t<n>.png`, por ejemplo `C16-gemini-t1.png`. Junto al archivo, una línea: «Prompt A normal» o «Prompt A variante segura» |
| Después | La imagen pasa la revisión del fotograma antes de que se escriba el video. No generes video con ella todavía |

## Resumen
| Campo | Valor |
|---|---|
| Momento | Tirita de frío; «su túnica deshilachada era casi inútil contra el viento cortante»; delante, un hombre de hombros anchos y espalda ensangrentada; detrás, un tipo escurridizo de ojos rápidos que maldice en un idioma que el protagonista no conoce, pero entiende. Novela *Shadow Slave*, de Guiltythree, Vol 01, pág. 11. |
| Antes | El detalle de las gotas oscuras en la nieve con la cadena que se arrastra de derecha a izquierda. |
| Después | El detalle de sus manos: el grillete helado golpea la muñeca a cada paso, en el mismo lado y con la misma luz. |
| Clip | 6 s; se usan los 6 s. Horizontal 16:9 (el travelling lateral lo hace el clip; sin formato panorámico). En el clip: avanzan al mismo paso, el protagonista tirita, la cadena tira de las muñecas, el escurridizo mueve los labios y mira a todos lados, y una ráfaga de nieve los golpea de lado. |
| Qué fija esta imagen | Los tres de perfil, de rodillas arriba, de derecha a izquierda, con la pared negra detrás. La túnica del protagonista, **entera por detrás**. |
## Imágenes que se adjuntan (en este orden)
Lo que sale del Prompt A es la **imagen 1 del clip** (el fotograma inicial). [img:inicial]

1. **Referencia 1 · El protagonista encadenado, túnica entera (hoja de vistas)**: el joven flaco y pálido en cuatro vistas, con la túnica de lana basta gris ceniza **entera por detrás**, sin rasgón ni manchas, las mangas rotas sobre el codo, el pantalón gris oscuro, los pies envueltos en trapos, los grilletes de hierro y la cadena. La IA debe copiar la cara, el pelo negro y la ropa pieza por pieza. **Pendiente de generar: se genera antes con su propio prompt** (ver «Prompt previo», al final). [img:REF-72]
2. **Referencia 2 · El hombre corpulento, hoja de vistas**: el hombre enorme y calvo, de cuello de toro, con la túnica gris oscuro sin mangas rasgada en diagonal por detrás. La IA debe copiar el cuerpo, la cabeza y la ropa. [img:REF-36]
3. **Referencia 3 · El escurridizo, hoja de vistas**: el hombre flaco y encorvado de cara huesuda, nariz torcida, ojos pequeños castaño claro, pelo castaño ratón mal rapado y una cicatriz en la ceja izquierda, con túnica sin mangas pardo barro. La IA debe copiar la cara y la ropa. [img:REF-25]
4. **Referencia 4 · El camino de tarde encapotada, fondo limpio**: el camino vacío de losas grandes, cuesta arriba, con la pared negra a la derecha, el abismo sin pretil a la izquierda y el cielo gris acero de tarde. La IA debe copiar el suelo, el borde y la luz. **Pendiente de generar: se genera antes con su propio prompt** (ver «Prompt previo», al final). [img:REF-77]

Los grilletes y la cadena no caben en las cuatro: los describe el prompt.
## Guía de pose del atlas (no se adjunta)
- **L01-P01**: el paso corto con el torso inclinado. Solo la postura; la ropa es la de la referencia 1. [pose:L01-P01]
- **L01-P03**: la marcha con una mano en el pecho, contra el frío. [pose:L01-P03]
- **L10-O61**: la marcha con la cadena baja entre las muñecas. [pose:L10-O61]
- **L07-E01**: la mirada de lado del escurridizo. Solo el gesto; la cara es la de la referencia 3. [pose:L07-E01]
- **L07-E04**: los ojos muy abiertos del escurridizo. [pose:L07-E04]
- **L02-V03**: la espalda abierta del corpulento: dónde cae el rasgón. El trazo lo manda la referencia 2. [pose:L02-V03]
- **L13-G43**: el ángulo: plano medio. Solo el ángulo. [pose:L13-G43]
## Cómo se usa, paso a paso
1. Si alguna imagen de la lista está pendiente, genérala antes con su **Prompt previo** (al final) y espera a que se apruebe. Sin ella no se genera este fotograma.
2. Pega el **Prompt A** y adjunta, en este orden, la hoja del protagonista con la túnica entera, la del hombre corpulento, la del escurridizo y la del camino de tarde encapotada. Formato horizontal 16:9.
3. Revisa la imagen antes de darla por buena:
   - la túnica del protagonista está entera por detrás;
   - los tres van de derecha a izquierda, cortados por las rodillas: no se ven los pies;
   - la espalda del corpulento está rasgada en diagonal con manchas oscuras, nada rojo;
   - nadie lleva botas, cinturón de cuerda ni capucha;
   - luz gris de tarde, sin sol ni luna.
   Si falla algo, repite la imagen.
4. Si la imagen se rechaza por el filtro, usa la **variante segura** del Prompt A.
5. Guarda la buena con su nombre y pásala a revisión del fotograma. El video se escribe después de aprobar la animática.
## Prompt A · Imagen del fotograma inicial
v3 (30 nov 2026): sentido de la marcha corregido (con la cámara del lado del abismo, la fila va de derecha a izquierda). v2: formato horizontal 16:9.
```text
horizontal 16:9 cinematic anime frame, medium shot from the knees up, side view at eye level, 50mm lens, the camera on the abyss side of the road looking across at the rock wall, the column moving from frame right to frame left; framed for a lateral travelling in the edit.

SCENE: late afternoon on an ancient snow-covered mountain road; a long column of chained captives climbs at a measured pace; a slight pale young man shivers in the cutting wind between a huge broad-shouldered man ahead of him, whose back is torn open, and a scrawny shifty man behind him who mutters curses under his breath.

LAYOUT: three figures walking in single file from right to left across the frame, all cut at the knees by the lower edge: the burly man on the left, partly leaving frame, seen from behind and three-quarter so the diagonal tear across his back shows; the young man in the center, in profile facing left, the most visible; the shifty man on the right, half a step behind, in three-quarter view; the long iron chain running at wrist height from one to the next; the sheer black rock wall filling the background behind them, the snowy flagstones under their knees.

CHARACTER 1 (Sunny, chained, before the whip): Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic whole and intact with no tear, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles, shivering, cracked lips, reddened nose and ears from the cold, hunched shoulders, fine frost in his black hair, visible breath, chafed red skin at the edge of the iron shackles.

CHARACTER 2 (the burly man): the burly man: huge broad muscular bald man, bull neck, heavy brows, deep frown, scars on his arms and forehead, fully clothed in a sleeveless dark grey tunic stretched tight across the shoulders, the back of the tunic torn open diagonally with dark stains along the tear, ragged dark grey trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain, a long iron chain running from the shackles.

CHARACTER 3 (Shifty): Shifty: wiry scrawny man, hunched, narrow bony face, crooked nose, small darting light-brown eyes, unevenly shaved mousy-brown hair, patchy stubble, scar through the left eyebrow, fully clothed in a sleeveless mud-brown tunic and ragged dark brown trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain.

POSE: Sunny hunched forward in a short careful step, shoulders drawn up to his ears, chin tucked, one shackled hand pressed to his chest against the cold, the short chain between his wrists pulled taut by the long chain, his eyes down on the back of the man ahead; the burly man walking with a heavy measured step, head lowered; the shifty man darting a quick wide-eyed glance to the side, lips moving in a muttered curse.

BACKGROUND: an empty ancient road paved with large irregular worn grey flagstones half covered in snow, climbing a black mountainside in the late afternoon, seen looking uphill: a sheer black rock wall on the right and a bottomless black abyss on the left, the abyss edge completely open with no railing, no parapet and no low wall, a few plain weathered half-fallen stone markers without carvings at the edge, a trampled grey strip of snow down the middle, wind-blown snow, overcast steel-grey sky, the low sun hidden behind the ridge, cold diffuse light with no hard shadows coming from the abyss side, the rock wall darker, no moon, no stars; from this side view only the black rock wall and a strip of snowy flagstones are visible behind the three men.

LIGHTING: soft cold diffuse daylight from an overcast steel-grey sky in the late afternoon, coming from the abyss side, the low sun hidden behind the ridge, no direct sun, no hard cast shadows, low contrast, the rock wall darker, every face and every piece of cloth still readable.

PALETTE: overcast sky steel grey (#7A828C); snow pale cool grey (#C3C9CF); flagstones (#5E6268); rock wall near-black (#1A1C22); iron (#6E7A86); Sunny's tunic ash grey (#4A4A50) and black hair (#121218); Shifty mud brown (#6B5A45); the burly man dark grey (#3F3F45).

ATMOSPHERE: fierce cutting mountain wind, snow blowing sideways across the frame in fine streaks, visible breath, a bitter abnormal cold. Their breath steams and is torn away by the wind.

STYLE: dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows.

NEGATIVE: no tear on Sunny's tunic, his back is whole; no boots, no rope belts, no hoods on the captives; no moon, no stars, no night sky, no sunset colors, no blue sky, no visible sun, no sun disc; no bright red anywhere; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
### Variante segura
Quita el rasgón de la espalda del corpulento, las manchas y las maldiciones. Si se usa, el rasgón se vuelve a pedir en el video.
```text
horizontal 16:9 cinematic anime frame, medium shot from the knees up, side view at eye level, 50mm lens, the camera on the abyss side of the road looking across at the rock wall, the column moving from frame right to frame left; framed for a lateral travelling in the edit.

SCENE: late afternoon on an ancient snow-covered mountain road; a long column of travellers in chains climbs at a measured pace; a slight pale young man shivers in the cutting wind between a huge broad-shouldered man ahead of him, and a scrawny shifty man behind him who mutters under his breath.

LAYOUT: three figures walking in single file from right to left across the frame, all cut at the knees by the lower edge: the burly man on the left, partly leaving frame, seen from behind and three-quarter so his broad back shows; the young man in the center, in profile facing left, the most visible; the shifty man on the right, half a step behind, in three-quarter view; the long iron chain running at wrist height from one to the next; the sheer black rock wall filling the background behind them, the snowy flagstones under their knees.

CHARACTER 1 (Sunny, chained, before the whip): Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic whole and intact with no tear, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles, shivering, cracked lips, reddened nose and ears from the cold, hunched shoulders, fine frost in his black hair, visible breath, chafed red skin at the edge of the iron shackles.

CHARACTER 2 (the burly man): the burly man: huge broad muscular bald man, bull neck, heavy brows, deep frown, scars on his arms and forehead, fully clothed in a sleeveless dark grey tunic stretched tight across the shoulders, the back of the tunic torn open diagonally, ragged dark grey trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain, a long iron chain running from the shackles.

CHARACTER 3 (Shifty): Shifty: wiry scrawny man, hunched, narrow bony face, crooked nose, small darting light-brown eyes, unevenly shaved mousy-brown hair, patchy stubble, scar through the left eyebrow, fully clothed in a sleeveless mud-brown tunic and ragged dark brown trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain.

POSE: Sunny hunched forward in a short careful step, shoulders drawn up to his ears, chin tucked, one shackled hand pressed to his chest against the cold, the short chain between his wrists pulled taut by the long chain, his eyes down on the back of the man ahead; the burly man walking with a heavy measured step, head lowered; the shifty man darting a quick wide-eyed glance to the side, lips moving in a mutter.

BACKGROUND: an empty ancient road paved with large irregular worn grey flagstones half covered in snow, climbing a black mountainside in the late afternoon, seen looking uphill: a sheer black rock wall on the right and a bottomless black abyss on the left, the abyss edge completely open with no railing, no parapet and no low wall, a few plain weathered half-fallen stone markers without carvings at the edge, a trampled grey strip of snow down the middle, wind-blown snow, overcast steel-grey sky, the low sun hidden behind the ridge, cold diffuse light with no hard shadows coming from the abyss side, the rock wall darker, no moon, no stars; from this side view only the black rock wall and a strip of snowy flagstones are visible behind the three men.

LIGHTING: soft cold diffuse daylight from an overcast steel-grey sky in the late afternoon, coming from the abyss side, the low sun hidden behind the ridge, no direct sun, no hard cast shadows, low contrast, the rock wall darker, every face and every piece of cloth still readable.

PALETTE: overcast sky steel grey (#7A828C); snow pale cool grey (#C3C9CF); flagstones (#5E6268); rock wall near-black (#1A1C22); iron (#6E7A86); Sunny's tunic ash grey (#4A4A50) and black hair (#121218); Shifty mud brown (#6B5A45); the burly man dark grey (#3F3F45).

ATMOSPHERE: fierce cutting mountain wind, snow blowing sideways across the frame in fine streaks, visible breath, a bitter abnormal cold. Their breath steams and is torn away by the wind.

STYLE: dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows.

NEGATIVE: no tear on Sunny's tunic, his back is whole; no boots, no rope belts, no hoods on the travellers; no moon, no stars, no night sky, no sunset colors, no blue sky, no visible sun, no sun disc; no bright red anywhere; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
**Prompt B · Video: se escribe después de aprobar la animática.**
## Prompt previo · las imágenes pendientes
### La hoja de Sunny encadenado con la túnica entera
Adjunta, en este orden: la hoja de Sunny encadenado ya aprobada, **recortada a sus tres primeras vistas** (frente, tres cuartos y perfil; la de espaldas trae el rasgón y el modelo lo copiaría), y la hoja de los grilletes y la cadena. Formato horizontal. Revisa que las tres primeras vistas salgan iguales a la hoja aprobada y que en la de espaldas la túnica esté entera, sin rasgón ni manchas. Si la espalda sale rasgada igual, genera solo la vista de espaldas cambiando las cuatro vistas por «back view only, single figure».
```text
character turnaround sheet, single character only, Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic whole and intact with no tear, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles, front view, three-quarter view, side view and back view, full body, same outfit in every view, the back of the tunic whole and intact with no tear and no stains clearly visible in the back view, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```
### El camino de tarde encapotada
Adjunta, en este orden: el camino de noche ya aprobado (por el encuadre y la geografía: cuesta arriba, pared a la derecha, abismo a la izquierda, losas grandes, sin pretil) y la montaña negra de día gris (por la luz). Si la luna del camino de noche se cuela, adjúntalo recortado sin el cielo. Formato horizontal.
```text
an empty ancient road paved with large irregular worn grey flagstones half covered in snow, climbing a black mountainside in the late afternoon, seen looking uphill: a sheer black rock wall on the right and a bottomless black abyss on the left, the abyss edge completely open with no railing, no parapet and no low wall, a few plain weathered half-fallen stone markers without carvings at the edge, a trampled grey strip of snow down the middle, wind-blown snow, overcast steel-grey sky, the low sun hidden behind the ridge, cold diffuse light with no hard shadows coming from the abyss side, the rock wall darker, no moon, no stars, no people, dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows
```

Crédito: *Shadow Slave*, de Guiltythree. Cita de la traducción al español de LatamNovels, Vol 01.
