# Conjunto 17 · Los grilletes en las muñecas
## Ajustes
| Ajuste | Valor |
|---|---|
| Formato | **Horizontal 16:9**, fijado en los ajustes de la herramienta, no solo en el prompt |
| Nota de formato | Formato: horizontal 16:9. Los cortes verticales para TikTok y Shorts se hacen en edición. |
| Qué se genera | **Una sola imagen fija**: el fotograma inicial del plano. No es un video ni una hoja de varias viñetas |
| Imágenes de referencia | Las 2 de la lista de abajo, en ese orden, como referencias de diseño. Ninguna lámina del atlas se sube |
| Modelo | El mismo generador de imágenes con referencias para todos los fotogramas de la escena, para que no cambie el estilo. Si usas Gemini, sube las imágenes en el mismo orden y pon el formato en los ajustes |
| Resolución | La más alta que dé la herramienta; no se recorta después |
| Archivo de salida | `C17-<modelo>-t<n>.png`, por ejemplo `C17-gemini-t1.png`. Junto al archivo, una línea: «Prompt A normal» o «Prompt A variante segura» |
| Después | La imagen pasa la revisión del fotograma antes de que se escriba el video. No generes video con ella todavía |

## Resumen
| Campo | Valor |
|---|---|
| Momento | Novela *Shadow Slave*, de Guiltythree, Vol 01, pág. 11: «Lo que más le dolía eran las muñecas, maltratadas por los grilletes de hierro»; cada roce del metal helado le da una punzada. |
| Antes | Los tres prisioneros de perfil, de derecha a izquierda, con la pared negra detrás. |
| Después | La caravana entera subiendo la montaña negra, en gran plano general. |
| Clip | 6 s; se usan 3 s. Horizontal 16:9. En el clip: las manos se balancean con el paso y la cadena corta tintinea; el grillete golpea la muñeca y los dedos se cierran y se abren despacio. |
| Qué fija esta imagen | El detalle de las dos manos colgando delante de la cintura, los grilletes con su cerradura de caja, la piel enrojecida en el borde del hierro y la escarcha. |
## Imágenes que se adjuntan (en este orden)
Lo que sale del Prompt A es la **imagen 1 del clip** (el fotograma inicial). [img:inicial]

1. **Referencia 1 · Los grilletes y la cadena, hoja de objeto**: los grilletes de hierro con cerradura de caja remachada, la cadena corta entre las muñecas y la cadena larga de eslabones ovalados. La IA debe copiar el hierro, la cerradura y los eslabones. [img:REF-17]
2. **Referencia 2 · El protagonista encadenado (hoja de vistas)**: solo por las manos, las muñecas y las mangas rotas sobre el codo; en este plano las manos son iguales antes y después del latigazo. [img:REF-03]
## Guía de pose del atlas (no se adjunta)
- **L11-D01**: cómo cuelgan las manos sujetas con grilletes. Solo la postura de las manos. [pose:L11-D01]
- **L11-D02**: el grillete, la muñeca y la cadena, de cerca. El grillete es el de la referencia 1, no el de bisagra de la lámina. [pose:L11-D02]
- **L10-O25**: eslabón ovalado de hierro. [pose:L10-O25]
- **L10-O26**: eslabón ovalado de hierro, otra vista. [pose:L10-O26]
- **L10-O27**: eslabones enlazados. [pose:L10-O27]
- **L10-O28**: tramo de cadena. [pose:L10-O28]
- **L10-O29**: tramo de cadena con escarcha. [pose:L10-O29]
- **L13-G46**: el ángulo: plano detalle. Solo el ángulo. [pose:L13-G46]
## Cómo se usa, paso a paso
1. Pega el **Prompt A** y adjunta, en este orden, la hoja de los grilletes y la cadena y la del protagonista encadenado. Formato horizontal 16:9.
2. Revisa la imagen antes de darla por buena:
   - los grilletes tienen cerradura de caja remachada, como la referencia 1;
   - la piel está enrojecida, sin sangre ni heridas abiertas;
   - solo se ven manos, muñecas y antebrazos;
   - luz gris de tarde.
   Si falla algo, repite la imagen.
3. Si la imagen se rechaza por el filtro, usa la **variante segura** del Prompt A.
4. Guarda la buena con su nombre y pásala a revisión del fotograma. El video se escribe después de aprobar la animática.
## Prompt A · Imagen del fotograma inicial
v3 (30 nov 2026): sentido de la marcha corregido (con la cámara del lado del abismo, la fila va de derecha a izquierda). v2: formato horizontal 16:9.
```text
horizontal 16:9 cinematic anime frame, detail shot of two shackled hands at waist height, eye level, 85mm lens, shallow depth of field, a locked-off camera with only a slight breathing movement in the edit.

SCENE: late afternoon on a mountain road during a march; the slight pale young man's wrists hurt most of all, battered by the iron shackles; every touch of the frozen metal against the raw skin sends a stab of pain.

LAYOUT: the two hands and wrists in the center of the frame, hanging in front of his waist, swinging slightly with the step; the heavy iron shackles on both wrists joined by the short chain; the long chain leaving the shackles toward frame left, the way the column walks; the ash-grey wool of the tunic and the ragged sleeve edges above the elbows at the top of the frame; the snowy road out of focus far below.

CHARACTER (only his hands and forearms, Sunny chained, before the whip): Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic whole and intact with no tear, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles, shivering, cracked lips, reddened nose and ears from the cold, hunched shoulders, fine frost in his black hair, visible breath, chafed red skin at the edge of the iron shackles; only the hands, wrists and forearms are in frame.

SHACKLES: heavy iron shackles on both wrists joined by a short thin iron chain, fixed to a long thick iron chain linking the line; box locks riveted on the cuffs, fine frost on the iron.

POSE: the fingers half curled from the cold, knuckles reddened, the cuffs hanging heavy on the thin bony wrists, the skin chafed red at the edge of the iron, one cuff knocking against the wrist bone.

BACKGROUND: the trampled snow of the flagstone road far out of focus, a soft grey.

LIGHTING: soft cold diffuse daylight from an overcast steel-grey sky in the late afternoon, coming from the abyss side, the low sun hidden behind the ridge, no direct sun, no hard cast shadows, low contrast, the rock wall darker, a cold grey highlight on the frost of the iron.

PALETTE: iron (#6E7A86); very pale skin reddened at the wrists; tunic ash grey (#4A4A50); out-of-focus snow (#C3C9CF); no red stains.

ATMOSPHERE: fine snow flakes drifting past, visible breath at the top edge of the frame, bitter cold.

STYLE: dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows.

NEGATIVE: only chafed skin at the wrists, nothing graphic; no hinged shackles, no pin shackles, the shackles have riveted box locks; no moon, no stars, no night sky, no sunset colors, no blue sky, no visible sun, no sun disc; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
### Variante segura
Quita el dolor y la piel irritada. El resto, igual.
```text
horizontal 16:9 cinematic anime frame, detail shot of two shackled hands at waist height, eye level, 85mm lens, shallow depth of field, a locked-off camera with only a slight breathing movement in the edit.

SCENE: late afternoon on a mountain road during a march; the slight pale young man's wrists hurt most of all, weighed down by the iron shackles; every touch of the frozen metal against the raw skin is painful.

LAYOUT: the two hands and wrists in the center of the frame, hanging in front of his waist, swinging slightly with the step; the heavy iron shackles on both wrists joined by the short chain; the long chain leaving the shackles toward frame left, the way the column walks; the ash-grey wool of the tunic and the ragged sleeve edges above the elbows at the top of the frame; the snowy road out of focus far below.

CHARACTER (only his hands and forearms, Sunny chained, before the whip): Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic whole and intact with no tear, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles, shivering, cracked lips, reddened nose and ears from the cold, hunched shoulders, fine frost in his black hair, visible breath, chafed red skin at the edge of the iron shackles; only the hands, wrists and forearms are in frame.

SHACKLES: heavy iron shackles on both wrists joined by a short thin iron chain, fixed to a long thick iron chain linking the line; box locks riveted on the cuffs, fine frost on the iron.

POSE: the fingers half curled from the cold, knuckles reddened, the cuffs hanging heavy on the thin bony wrists, one cuff knocking against the wrist bone.

BACKGROUND: the trampled snow of the flagstone road far out of focus, a soft grey.

LIGHTING: soft cold diffuse daylight from an overcast steel-grey sky in the late afternoon, coming from the abyss side, the low sun hidden behind the ridge, no direct sun, no hard cast shadows, low contrast, the rock wall darker, a cold grey highlight on the frost of the iron.

PALETTE: iron (#6E7A86); very pale skin reddened at the wrists; tunic ash grey (#4A4A50); out-of-focus snow (#C3C9CF); no red stains.

ATMOSPHERE: fine snow flakes drifting past, visible breath at the top edge of the frame, bitter cold.

STYLE: dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows.

NEGATIVE: no hinged shackles, no pin shackles, the shackles have riveted box locks; no moon, no stars, no night sky, no sunset colors, no blue sky, no visible sun, no sun disc; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
**Prompt B · Video: se escribe después de aprobar la animática.**

Crédito: *Shadow Slave*, de Guiltythree. Cita de la traducción al español de LatamNovels, Vol 01.
