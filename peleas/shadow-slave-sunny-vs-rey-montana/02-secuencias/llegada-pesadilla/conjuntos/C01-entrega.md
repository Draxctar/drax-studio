# Conjunto 01 · El banco y el café
## Ajustes
| Ajuste | Valor |
|---|---|
| Formato | **Horizontal 16:9**, fijado en los ajustes de la herramienta, no solo en el prompt |
| Nota de formato | Formato: horizontal 16:9. Los cortes verticales para TikTok y Shorts se hacen en edición. |
| Qué se genera | **Una sola imagen fija**: el fotograma inicial del plano. No es un video ni una hoja de varias viñetas |
| Imágenes de referencia | Las 3 de la lista de abajo, en ese orden, como referencias de diseño. Ninguna lámina del atlas se sube |
| Modelo | El mismo generador de imágenes con referencias para todos los fotogramas de la escena, para que no cambie el estilo. Si usas Gemini, sube las imágenes en el mismo orden y pon el formato en los ajustes |
| Resolución | La más alta que dé la herramienta; no se recorta después |
| Archivo de salida | `C01-<modelo>-t<n>.png`, por ejemplo `C01-gemini-t1.png`. Junto al archivo, una línea: «Prompt A normal» o «Prompt A variante segura» |
| Después | La imagen pasa la revisión del fotograma antes de que se escriba el video. No generes video con ella todavía |

## Resumen
| Campo | Valor |
|---|---|
| Momento | Por la mañana, el protagonista está sentado en un banco oxidado frente a la comisaría con un café auténtico, no sintético, que le ha costado casi todos sus ahorros; da un sorbo pequeño y hace una mueca. Novela *Shadow Slave*, de Guiltythree, Vol 01, pág. 6: «Un joven de aspecto frágil, piel pálida y ojeras oscuras estaba sentado en un banco oxidado frente a la comisaría». Es el primer plano del video. |
| Antes | Nada: abre el video. El rótulo de crédito al autor entra a los 0,5 s. |
| Después | El protagonista ya está dentro de la comisaría (o, sin el plano del vestíbulo, atado en la sala blindada del sótano). Aquí mira hacia la comisaría, a la derecha de cuadro, que es la dirección por la que entra en el plano siguiente. |
| Clip | 6 s; se usan del 0,5 al 3,5 s. Horizontal 16:9. En el clip: aspira el aroma, da un sorbo pequeño con cautela y hace una mueca de amargor; detrás pasan dos oficinistas desenfocados. |
| Qué fija esta imagen | El encuadre de plano medio sentado, el vaso en las dos manos a la altura de la barbilla con su hilo de vapor, la luz fría y baja de la mañana y la comisaría desenfocada a la derecha. |
## Imágenes que se adjuntan (en este orden)
Lo que sale del Prompt A es la **imagen 1 del clip** (el fotograma inicial). [img:inicial]

1. **Referencia 1 · Imagen 2 · El protagonista en el mundo real, hoja de vistas**: el joven flaco y pálido en cuatro vistas. La IA debe copiar la cara estrecha con ojeras, los ojos gris muy oscuro, el pelo negro revuelto hasta las cejas, la sudadera barata gris parda con la capucha bajada y los cordones grises, el pantalón negro gastado y las zapatillas de lona gris. Esta hoja tiene las manos vacías: el vaso lo da la referencia 3. [img:REF-42]
2. **Referencia 2 · Imagen 3 · El parque frente a la comisaría**: el pequeño parque de cemento con el banco metálico verde oxidado y la comisaría blindada al otro lado de la calle. La IA debe copiar el banco, el suelo y la fachada; el encuadre lo da el prompt. [img:REF-43]
3. **Referencia 3 · Imagen 4 · El vaso de café, hoja de objeto**: un vaso desechable de papel blanco de doble pared, sin funda, con tapa de plástico marrón oscuro con boquilla, sin ningún logotipo ni texto. La IA debe copiar la forma, la tapa y el blanco limpio del papel. **Pendiente de generar: se genera antes con su propio prompt** (ver «Prompt previo», al final). [img:REF-80]
## Guía de pose del atlas (no se adjunta)
- **L13-G43**: el ángulo: plano medio, a la altura de los ojos. Se toma solo el ángulo, no los personajes ni el fondo del dibujo. La taza de cerámica y el banco de madera de las otras láminas no se usan. [pose:L13-G43]
- **L01-E04**: la cabeza un poco inclinada con los ojos casi cerrados, para el gesto de aspirar el aroma. Solo el gesto; el pelo es negro, no castaño, y la cara es la de la referencia 1. [pose:L01-E04]
## Cómo se usa, paso a paso
1. Si alguna imagen de la lista está pendiente, genérala antes con su **Prompt previo** (al final) y espera a que se apruebe. Sin ella no se genera este fotograma.
2. Pega el **Prompt A** y adjunta, en este orden, la hoja del protagonista en el mundo real, la del parque y la del vaso de café. Formato horizontal 16:9.
3. Revisa la imagen antes de darla por buena:
   - es un vaso de papel blanco con tapa marrón, sin logotipo, sin funda y sin asa, sujeto con las dos manos;
   - la ropa es la de la referencia 1: sudadera gris parda con la capucha bajada, pantalón negro gastado;
   - luz fría y baja de mañana, sombras largas, sin tonos cálidos de atardecer;
   - no hay texto legible en la comisaría ni en el vaso;
   - los transeúntes, si salen, son manchas desenfocadas sin cara.
   Si falla algo, repite la imagen.
4. Si la imagen se rechaza por el filtro, usa la **variante segura** del Prompt A.
5. Guarda la buena con su nombre y pásala a revisión del fotograma. El video se escribe después de aprobar la animática.
## Prompt A · Imagen del fotograma inicial
v2 (30 nov 2026): formato horizontal 16:9 (cambia solo el formato; el resto, igual que la v1).
```text
horizontal 16:9 cinematic anime frame, medium shot at eye level, seated figure framed from the knees up, 50mm lens, shallow depth of field, a very slow sideways drift in the edit later, so the subject sits slightly left of center with breathing room on the right.

SCENE: early morning in a rich futuristic city, a frail young man sits alone on a rusty bench in a small concrete park facing the police station across the street, holding a cup of real coffee that cost him almost all his savings, lifting it toward his face to breathe in the aroma before the first sip.

LAYOUT: the young man on the bench in the center-left of the frame, turned three-quarters toward frame right, the bench running out of the lower left corner, the armored police station across the street visible behind him on the right, out of focus, glass towers above it, two tall office workers walking past in the far background as soft blurred shapes, nobody between him and the camera.

CHARACTER (Sunny, real world): Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a faded cheap grey-brown hoodie with the hood down, light grey drawstrings and loose ribbed cuffs gathered at the wrists, loose worn black cloth trousers faded at the knees, low-top grey canvas sneakers with dirty white rubber toe caps and a sole coming loose, heavy dark circles under his eyes, heavy drooping eyelids, sleepy.

COFFEE CUP: a disposable double-walled white paper coffee cup with a dark brown plastic snap-on lid with a small drinking spout, no cardboard sleeve, no logo and no text, a thin wisp of steam rising from the spout, held in both hands at chest height, the fingers wrapped around it for warmth.

POSE: sitting hunched forward on the bench, knees together, both elbows tucked in, the cup raised in both hands just below his chin, the wisp of steam drifting across his face, eyes half closed, breathing in the aroma, a tired almost guilty little pleasure on his gaunt face, his gaze turned slightly toward frame right where the police station is.

BACKGROUND: a small concrete park in a rich futuristic city in the morning, a rusty peeling green metal bench facing an armored police station across the street, glass towers behind, cold low sunlight and long shadows, well-dressed commuters walking past; the bench is a rusty peeling green metal bench, the police station front is plain armored concrete with no readable lettering.

LIGHTING: cold low morning sunlight from frame right slanting between the towers, long cool shadows across the concrete, a faint haze of fine dust in the air, his breath barely visible, the white cup the brightest object on him, soft rim light on his black hair.

PALETTE: concrete grey (#8C8C8E); rust on the bench (#B5652E); bench green (#4F6B57); hoodie grey-brown (#5A524C); cup paper off-white (#F2F0EA); lid dark brown (#5A3A26); pale skin; muted and cold overall.

ATMOSPHERE: quiet early city, a thin morning chill, fine floating dust in the light.

STYLE: dark cinematic anime, action manhwa style, clean linework, hard shadows.

NEGATIVE: no ceramic mug, no handle, no saucer, no cardboard sleeve, no logo on the cup, no milk foam; no readable text anywhere, no sign that says POLICE, no wooden bench, no neoclassical facade; no recognizable faces on the passers-by; no warm sunset light, no rain; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
### Variante segura
Sin cambios de fondo: solo quita la frase de los ahorros y «frail». Úsala si el filtro rechaza la normal.
```text
horizontal 16:9 cinematic anime frame, medium shot at eye level, seated figure framed from the knees up, 50mm lens, shallow depth of field, a very slow sideways drift in the edit later, so the subject sits slightly left of center with breathing room on the right.

SCENE: early morning in a rich futuristic city, a pale tired young man sits alone on a rusty bench in a small concrete park facing the police station across the street, holding a cup of real coffee, lifting it toward his face to breathe in the aroma before the first sip.

LAYOUT: the young man on the bench in the center-left of the frame, turned three-quarters toward frame right, the bench running out of the lower left corner, the armored police station across the street visible behind him on the right, out of focus, glass towers above it, two tall office workers walking past in the far background as soft blurred shapes, nobody between him and the camera.

CHARACTER (Sunny, real world): Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a faded cheap grey-brown hoodie with the hood down, light grey drawstrings and loose ribbed cuffs gathered at the wrists, loose worn black cloth trousers faded at the knees, low-top grey canvas sneakers with dirty white rubber toe caps and a sole coming loose, heavy dark circles under his eyes, heavy drooping eyelids, sleepy.

COFFEE CUP: a disposable double-walled white paper coffee cup with a dark brown plastic snap-on lid with a small drinking spout, no cardboard sleeve, no logo and no text, a thin wisp of steam rising from the spout, held in both hands at chest height, the fingers wrapped around it for warmth.

POSE: sitting hunched forward on the bench, knees together, both elbows tucked in, the cup raised in both hands just below his chin, the wisp of steam drifting across his face, eyes half closed, breathing in the aroma, a tired almost guilty little pleasure on his gaunt face, his gaze turned slightly toward frame right where the police station is.

BACKGROUND: a small concrete park in a rich futuristic city in the morning, a rusty peeling green metal bench facing an armored police station across the street, glass towers behind, cold low sunlight and long shadows, well-dressed commuters walking past; the bench is a rusty peeling green metal bench, the police station front is plain armored concrete with no readable lettering.

LIGHTING: cold low morning sunlight from frame right slanting between the towers, long cool shadows across the concrete, a faint haze of fine dust in the air, his breath barely visible, the white cup the brightest object on him, soft rim light on his black hair.

PALETTE: concrete grey (#8C8C8E); rust on the bench (#B5652E); bench green (#4F6B57); hoodie grey-brown (#5A524C); cup paper off-white (#F2F0EA); lid dark brown (#5A3A26); pale skin; muted and cold overall.

ATMOSPHERE: quiet early city, a thin morning chill, fine floating dust in the light.

STYLE: dark cinematic anime, action manhwa style, clean linework, hard shadows.

NEGATIVE: no ceramic mug, no handle, no saucer, no cardboard sleeve, no logo on the cup, no milk foam; no readable text anywhere, no sign that says POLICE, no wooden bench, no neoclassical facade; no recognizable faces on the passers-by; no warm sunset light, no rain; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
**Prompt B · Video: se escribe después de aprobar la animática.**
## Prompt previo · las imágenes pendientes
### La hoja del vaso de café
Adjunta la hoja de Sunny en el mundo real, solo para las manos y los puños de la sudadera (si copia la cara, recórtala a manos y antebrazos). Formato horizontal.
```text
prop design sheet, a disposable double-walled white paper coffee cup, tapered, wider at the mouth than at the base, about the height of a hand, a smooth thick matte off-white paper wall with no cardboard sleeve, a rolled round rim under the lid, a rigid slightly glossy dark brown plastic snap-on lid with an embossed oval drinking spout on one side and a tiny vent hole on the other, no logo, no brand, no text, no print, no seal, clean and new with no creases and no stains, four views side by side: front view, three-quarter view, top view of the lid showing the spout and the vent hole, and the cup held in two slender pale hands with loose ribbed grey-brown hoodie cuffs at the wrists, the fingers wrapped around the wall for warmth, a thin wisp of steam rising from the spout and fading at once, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```

Crédito: *Shadow Slave*, de Guiltythree. Cita de la traducción al español de LatamNovels, Vol 01.
