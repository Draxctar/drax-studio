# Conjunto 20 · Las runas: su Aspecto
## Ajustes
| Ajuste | Valor |
|---|---|
| Formato | **Horizontal 16:9**, fijado en los ajustes de la herramienta, no solo en el prompt |
| Nota de formato | Formato: horizontal 16:9. Los cortes verticales para TikTok y Shorts se hacen en edición. |
| Qué se genera | **Una sola imagen fija**: el fotograma inicial del plano. No es un video ni una hoja de varias viñetas |
| Imágenes de referencia | Las 2 primeras de la lista de abajo (la hoja del protagonista y la de sus expresiones), en ese orden, como referencias de diseño. La 3, la de las runas, se guarda para el video. Ninguna lámina del atlas se sube |
| Modelo | El mismo generador de imágenes con referencias para todos los fotogramas de la escena, para que no cambie el estilo. Si usas Gemini, sube las imágenes en el mismo orden y pon el formato en los ajustes |
| Resolución | La más alta que dé la herramienta; no se recorta después |
| Archivo de salida | `C20-<modelo>-t<n>.png`, por ejemplo `C20-gemini-t1.png`. Junto al archivo, una línea: «Prompt A normal» o «Prompt A variante segura» |
| Después | La imagen pasa la revisión del fotograma antes de que se escriba el video. No generes video con ella todavía |

## Resumen
| Campo | Valor |
|---|---|
| Momento | Se concentra en «estado», «yo mismo», «información»; «runas brillantes aparecieron en el aire frente a él», de un alfabeto que no conoce, pero entiende; su Aspecto es [Esclavo del Templo], «un miserable inútil», y pierde la compostura. Novela *Shadow Slave*, de Guiltythree, Vol 01, pág. 12. |
| Antes | La caravana entera subiendo la montaña (o, si entra, el jinete que pasa mirando a la fila). |
| Después | Tropieza, la cadena da un tirón, el escurridizo le grita y él deshace las runas con un gesto. |
| Clip | 6 s; se usan los 6 s. Horizontal 16:9. En el clip: el primer segundo son los ojos que se fijan en el aire; luego las runas se encienden una a una, se ordenan en líneas, las lee y al final se le cae la cara. |
| Qué fija esta imagen | Los ojos antes del poder: el primer plano con la mirada fija en el aire vacío delante de la cara. **En esta imagen todavía no hay runas.** |
## Imágenes que se adjuntan (en este orden)
Lo que sale del Prompt A es la **imagen 1 del clip** (el fotograma inicial). [img:inicial]

1. **Referencia 1 · El protagonista encadenado (hoja de vistas)**: la cara estrecha y pálida, los ojos gris muy oscuro, el pelo negro revuelto y el cuello de la túnica gris ceniza. En primer plano la espalda no se ve, así que vale esta hoja. [img:REF-03]
2. **Referencia 2 · Expresiones del protagonista**: la cara del protagonista en varios gestos. Solo la cara y el gesto. [img:REF-20]
3. **Referencia 3 · Las runas del Hechizo, hoja de efecto**: la escritura inventada de trazo fino como grabado en piedra, en plata fría, con nueve grupos en columna, sin marco ni panel. **No se adjunta a esta imagen**, porque aquí aún no hay runas: va en el video. Tiene que estar aprobada antes de la animática. **Pendiente de generar: se genera antes con su propio prompt** (ver «Prompt previo», al final). [img:REF-78]
## Guía de pose del atlas (no se adjunta)
- **L01-E02**: la cabeza alzada con la boca abierta: pierde la compostura. Es para el final del video, no para esta imagen. [pose:L01-E02]
- **L01-E05**: el mismo gesto, más marcado. Para el final del video. [pose:L01-E05]
## Cómo se usa, paso a paso
1. La hoja de las runas (referencia 3) no hace falta para esta imagen: puede generarse después con su **Prompt previo** (al final), pero tiene que estar aprobada antes de la animática.
2. Pega el **Prompt A** y adjunta, en este orden, solo la hoja del protagonista encadenado y la de sus expresiones (la de las runas se guarda para el video). Formato horizontal 16:9.
3. Revisa la imagen antes de darla por buena:
   - todavía no hay runas ni nada brillante en el aire;
   - la mirada está fija en un punto delante de la cara, un poco por debajo de los ojos;
   - la cara y el pelo negro son los de la referencia 1;
   - luz gris de tarde, sin sol ni luna.
   Si falla algo, repite la imagen.
4. Si la imagen se rechaza por el filtro, usa la **variante segura** del Prompt A.
5. Guarda la buena con su nombre y pásala a revisión del fotograma. El video se escribe después de aprobar la animática.
## Prompt A · Imagen del fotograma inicial
v2 (30 nov 2026): formato horizontal 16:9 (cambia solo el formato; el resto, igual que la v1).
```text
horizontal 16:9 cinematic anime frame, close-up of a face at eye level, 85mm lens, shallow depth of field, a slow push-in in the edit.

SCENE: late afternoon during a march on a mountain road; the slight pale young man, still walking in chains, focuses hard on the empty air in front of him, concentrating on words like status, myself, information; in a moment glowing runes will appear there that only he can see.

LAYOUT: his face filling the upper center of the frame in three-quarter view turned slightly toward frame left, the ragged collar of the tunic and his hunched shoulders at the bottom edge, the empty air in front of his face on the left side of the frame, the overcast sky and the blurred dark rock wall behind him.

CHARACTER (Sunny, chained, before the whip): Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic whole and intact with no tear, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles, shivering, cracked lips, reddened nose and ears from the cold, hunched shoulders, fine frost in his black hair, visible breath, chafed red skin at the edge of the iron shackles; only the head and shoulders in frame.

POSE: his very dark grey eyes fixed and focused on a point in the air about a forearm's length in front of his face, slightly below eye level, brows drawn together in concentration, lips pressed together, frost in his black hair, shoulders hunched against the wind.

BACKGROUND: the overcast steel-grey sky and the edge of the black rock wall, far out of focus.

LIGHTING: soft cold diffuse daylight from an overcast steel-grey sky in the late afternoon, coming from the abyss side, the low sun hidden behind the ridge, no direct sun, no hard cast shadows, low contrast, the rock wall darker, every face and every piece of cloth still readable.

PALETTE: overcast sky (#7A828C); black hair (#121218); pale skin with a cold-reddened nose; tunic ash grey (#4A4A50).

ATMOSPHERE: wind tugging at his hair, fine snow streaking past, his breath steaming.

STYLE: dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows.

NEGATIVE: no runes yet, no glowing symbols, no interface, no window, no panel, no blue holographic screen; no moon, no stars, no night sky, no sunset colors, no blue sky, no visible sun, no sun disc; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
### Variante segura
Este plano tiene poco riesgo; la variante quita la mención de las cadenas en la escena.
```text
horizontal 16:9 cinematic anime frame, close-up of a face at eye level, 85mm lens, shallow depth of field, a slow push-in in the edit.

SCENE: late afternoon during a march on a mountain road; the slight pale young man, focuses hard on the empty air in front of him, concentrating on words like status, myself, information; in a moment glowing runes will appear there that only he can see.

LAYOUT: his face filling the upper center of the frame in three-quarter view turned slightly toward frame left, the ragged collar of the tunic and his hunched shoulders at the bottom edge, the empty air in front of his face on the left side of the frame, the overcast sky and the blurred dark rock wall behind him.

CHARACTER (Sunny): Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic whole and intact with no tear, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles, shivering, cracked lips, reddened nose and ears from the cold, hunched shoulders, fine frost in his black hair, visible breath, chafed red skin at the edge of the iron shackles; only the head and shoulders in frame.

POSE: his very dark grey eyes fixed and focused on a point in the air about a forearm's length in front of his face, slightly below eye level, brows drawn together in concentration, lips pressed together, frost in his black hair, shoulders hunched against the wind.

BACKGROUND: the overcast steel-grey sky and the edge of the black rock wall, far out of focus.

LIGHTING: soft cold diffuse daylight from an overcast steel-grey sky in the late afternoon, coming from the abyss side, the low sun hidden behind the ridge, no direct sun, no hard cast shadows, low contrast, the rock wall darker, every face and every piece of cloth still readable.

PALETTE: overcast sky (#7A828C); black hair (#121218); pale skin with a cold-reddened nose; tunic ash grey (#4A4A50).

ATMOSPHERE: wind tugging at his hair, fine snow streaking past, his breath steaming.

STYLE: dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows.

NEGATIVE: no runes yet, no glowing symbols, no interface, no window, no panel, no blue holographic screen; no moon, no stars, no night sky, no sunset colors, no blue sky, no visible sun, no sun disc; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
**Prompt B · Video: se escribe después de aprobar la animática.**
## Prompt previo · las imágenes pendientes
### La hoja de las runas del Hechizo
No se adjunta ninguna imagen; tampoco la toma anterior de esta hoja, que se rechazó, porque la IA copiaría sus glifos. Formato horizontal 16:9. Revisa que no salga nada de interfaz (ventana, panel, marco, iconos, azul eléctrico) ni texto legible, que haya al menos 20 glifos distintos, que ninguno se lea como letra o número y que el trazo tenga el mismo grosor de punta a punta.
```text
effect design sheet, no character, glowing ancient runes of one single invented writing system hanging in empty air, faint silver light, every glyph built from two to four thin strokes of exactly even width, straight lines and shallow open arcs, like lines chiselled into stone with a fine chisel, each stroke ending in a short flat angled serif, no brush strokes, no tapering points, no calligraphy, no hooks, no claw or blade shapes, each glyph fitting inside a square, at least twenty clearly different glyphs across the sheet, no glyph repeated next to itself and no repeating sequence between lines, no glyph resembling any letter or digit of any real script, no S, G, C, Z, 3 or 6 shapes, an unknown alphabet, not Norse runes, not Latin letters, not Greek, not Cyrillic, not numbers, not Asian characters, four parts on one sheet: a) a full block of nine short groups stacked in a narrow column, each group one to three lines of four to twelve tightly spaced glyphs, the lines floating at slightly different depths and not perfectly aligned, the ninth group set a little apart from the others and glowing slightly brighter; b) six large single glyphs in a row, all six different, to show the writing clearly; c) three steps of a line of runes lighting up one glyph at a time from a faint point of light; d) three steps of the runes breaking into fine silver dust that fades in the air without falling; a near-white core in every stroke, a cold silver body and a short soft halo, nothing between the groups, empty air, no frame, no panel, no window, no border, no grid, no glass, no hologram, no screen, no scan lines, no icons, no readable text, no cyan, no electric blue, no violet, no gold, no red, no green, plain dark neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```

Crédito: *Shadow Slave*, de Guiltythree. Cita de la traducción al español de LatamNovels, Vol 01.
