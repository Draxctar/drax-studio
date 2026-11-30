# Conjunto 21 · El tropiezo
## Ajustes
| Ajuste | Valor |
|---|---|
| Formato | **Horizontal 16:9**, fijado en los ajustes de la herramienta, no solo en el prompt |
| Nota de formato | Formato: horizontal 16:9. Los cortes verticales para TikTok y Shorts se hacen en edición. |
| Qué se genera | **Una sola imagen fija**: el fotograma inicial del plano. No es un video ni una hoja de varias viñetas |
| Imágenes de referencia | Las 3 de la lista de abajo, en ese orden, como referencias de diseño. Ninguna lámina del atlas se sube |
| Modelo | El mismo generador de imágenes con referencias para todos los fotogramas de la escena, para que no cambie el estilo. Si usas Gemini, sube las imágenes en el mismo orden y pon el formato en los ajustes |
| Resolución | La más alta que dé la herramienta; no se recorta después |
| Archivo de salida | `C21-<modelo>-t<n>.png`, por ejemplo `C21-gemini-t1.png`. Junto al archivo, una línea: «Prompt A normal» o «Prompt A variante segura» |
| Después | La imagen pasa la revisión del fotograma antes de que se escriba el video. No generes video con ella todavía |

## Resumen
| Campo | Valor |
|---|---|
| Momento | «Perdió el ritmo de sus pasos y tropezó, tirando de la cadena»; el escurridizo le grita «¡Hijo de puta! ¡Mira por dónde andas!»; el protagonista deshace las runas, «que solo eran visibles para él», y vuelve a tirar de la cadena sin querer. Novela *Shadow Slave*, de Guiltythree, Vol 01, pág. 12. |
| Antes | El primer plano del protagonista leyendo su Aspecto en las runas; se le cae la cara. |
| Después | (Opcional) el hombre corpulento dice sin girarse que la montaña lo matará; si no entra, el joven soldado del caballo blanco le ofrece agua. Después de este plano ya no hay runas en el aire. |
| Clip | 6 s; se usan 5 s. Horizontal 16:9. En el clip: pierde el paso y se va hacia delante, la cadena da un tirón y el escurridizo se tambalea, le grita; él barre las runas con la mano, que se deshacen en polvo de plata, y recupera el paso. |
| Qué fija esta imagen | El protagonista a media caída hacia delante, las últimas runas aún en el aire delante de su cara, la cadena tensa y el escurridizo detrás, desequilibrado. |
## Imágenes que se adjuntan (en este orden)
Lo que sale del Prompt A es la **imagen 1 del clip** (el fotograma inicial). [img:inicial]

1. **Referencia 1 · El protagonista encadenado, túnica entera (hoja de vistas)**: el joven flaco y pálido en cuatro vistas, con la túnica de lana basta gris ceniza **entera por detrás**, sin rasgón ni manchas, las mangas rotas sobre el codo, el pantalón gris oscuro, los pies envueltos en trapos, los grilletes de hierro y la cadena. La IA debe copiar la cara, el pelo negro y la ropa pieza por pieza. **Pendiente de generar: se genera antes con su propio prompt** (ver «Prompt previo», al final). [img:REF-72]
2. **Referencia 2 · El escurridizo, hoja de vistas**: el hombre flaco y encorvado de cara huesuda, nariz torcida, ojos pequeños castaño claro, pelo castaño ratón mal rapado y una cicatriz en la ceja izquierda, con túnica sin mangas pardo barro. La IA debe copiar la cara y la ropa. [img:REF-25]
3. **Referencia 3 · Expresiones del escurridizo**: la cara del escurridizo en varios gestos. La IA debe copiar el gesto de los ojos muy abiertos y la boca a punto de gritar. [img:REF-64]

Las runas no caben en las cuatro imágenes: van descritas en el texto del prompt (plata fría, trazo fino como grabado, sin marco ni panel).
## Guía de pose del atlas (no se adjunta)
- **L01-P05**: la caída sobre una rodilla. Solo hasta la rodilla: los pies quedan fuera de cuadro. [pose:L01-P05]
- **L10-O60**: la caída de rodillas con una mano hacia el suelo. Solo la postura. [pose:L10-O60]
- **L11-P06**: de rodillas con las manos apoyadas. Para el video, si llega a caer del todo. [pose:L11-P06]
- **L07-E04**: los ojos muy abiertos del escurridizo. Solo el gesto. [pose:L07-E04]
- **L13-G43**: el ángulo: plano medio. Solo el ángulo. [pose:L13-G43]
## Cómo se usa, paso a paso
1. Si alguna imagen de la lista está pendiente, genérala antes con su **Prompt previo** (al final) y espera a que se apruebe. Sin ella no se genera este fotograma.
2. Pega el **Prompt A** y adjunta, en este orden, la hoja del protagonista con la túnica entera, la del escurridizo y la de sus expresiones. Formato horizontal 16:9.
3. Revisa la imagen antes de darla por buena:
   - la túnica del protagonista está entera por detrás;
   - las runas son plata fría, sin marco, sin panel y sin texto legible;
   - no se ven los pies;
   - el escurridizo va detrás, a la derecha, tirado por la cadena.
   Si falla algo, repite la imagen.
4. Si la imagen se rechaza por el filtro, usa la **variante segura** del Prompt A.
5. Guarda la buena con su nombre y pásala a revisión del fotograma. El video se escribe después de aprobar la animática.
## Prompt A · Imagen del fotograma inicial
v3 (30 nov 2026): sentido de la marcha corregido (con la cámara del lado del abismo, la fila va de derecha a izquierda). v2: formato horizontal 16:9.
```text
horizontal 16:9 cinematic anime frame, medium shot from the knees up, eye level, 50mm lens, static camera with a short shake later in the video.

SCENE: late afternoon during the march; the slight pale young man, distracted by the glowing runes in front of him, loses the rhythm of his steps and stumbles forward, jerking the chain; behind him the scrawny shifty man is yanked off balance and starts to shout at him.

LAYOUT: Sunny in the center of the frame in three-quarter view facing frame left, pitching forward mid-stumble, one knee buckling, his shackled hands thrown forward; a few faint silver runes still hanging in the air just in front of his face on the left; the shifty man behind him on the right, half a step back, jerked forward by the chain, arms out for balance; the long chain pulled taut between them at wrist height; the dark rock wall behind them; both cut by the lower edge of the frame at the knees.

CHARACTER 1 (Sunny, chained, before the whip): Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic whole and intact with no tear, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles, shivering, cracked lips, reddened nose and ears from the cold, hunched shoulders, fine frost in his black hair, visible breath, chafed red skin at the edge of the iron shackles.

CHARACTER 2 (Shifty): Shifty: wiry scrawny man, hunched, narrow bony face, crooked nose, small darting light-brown eyes, unevenly shaved mousy-brown hair, patchy stubble, scar through the left eyebrow, fully clothed in a sleeveless mud-brown tunic and ragged dark brown trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain.

RUNES: glowing ancient runes of an unknown alphabet hanging in the empty air about a forearm's length in front of his face, slightly below his eyes, faint silver light, thin carved-looking strokes, short lines of glyphs grouped in a narrow column at slightly different depths, no frame, no panel, no window, no hologram, no readable text, the faint silver glow touching only his cheekbones, the bridge of his nose and a small point in each eye, nothing else lit by them; only three or four short lines left, fading.

POSE: Sunny falling forward, torso pitched over his front knee, head snapping up in surprise, eyes wide, the short chain between his wrists stretched; Shifty stumbling forward a step, eyes very wide, his mouth opening to yell.

BACKGROUND: an empty ancient road paved with large irregular worn grey flagstones half covered in snow, climbing a black mountainside in the late afternoon, seen looking uphill: a sheer black rock wall on the right and a bottomless black abyss on the left, the abyss edge completely open with no railing, no parapet and no low wall, a few plain weathered half-fallen stone markers without carvings at the edge, a trampled grey strip of snow down the middle, wind-blown snow, overcast steel-grey sky, the low sun hidden behind the ridge, cold diffuse light with no hard shadows coming from the abyss side, the rock wall darker, no moon, no stars; from this angle the black rock wall and a strip of trampled snow behind them.

LIGHTING: soft cold diffuse daylight from an overcast steel-grey sky in the late afternoon, coming from the abyss side, the low sun hidden behind the ridge, no direct sun, no hard cast shadows, low contrast, the rock wall darker, every face and every piece of cloth still readable.

PALETTE: overcast sky steel grey (#7A828C); snow pale cool grey (#C3C9CF); flagstones (#5E6268); rock wall near-black (#1A1C22); iron (#6E7A86); Sunny black hair (#121218) and ash-grey tunic (#4A4A50); Shifty mud brown (#6B5A45); runes cold silver (#CFDAE8).

ATMOSPHERE: fierce cutting mountain wind, snow blowing sideways across the frame in fine streaks, visible breath, a bitter abnormal cold.

STYLE: dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows.

NEGATIVE: no tear on Sunny's tunic, his back is whole; no blue interface, no window, no panel around the runes, no readable text; no feet in frame; no moon, no stars, no night sky, no sunset colors, no blue sky, no visible sun, no sun disc; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
### Variante segura
Suaviza el grito y el tirón. El resto, igual.
```text
horizontal 16:9 cinematic anime frame, medium shot from the knees up, eye level, 50mm lens, static camera with a short shake later in the video.

SCENE: late afternoon during the march; the slight pale young man, distracted by the glowing runes in front of him, loses the rhythm of his steps and stumbles forward, tugging the chain; behind him the scrawny shifty man is pulled off balance and turns on him.

LAYOUT: Sunny in the center of the frame in three-quarter view facing frame left, pitching forward mid-stumble, one knee buckling, his shackled hands thrown forward; a few faint silver runes still hanging in the air just in front of his face on the left; the shifty man behind him on the right, half a step back, pulled forward by the chain, arms out for balance; the long chain pulled taut between them at wrist height; the dark rock wall behind them; both cut by the lower edge of the frame at the knees.

CHARACTER 1 (Sunny, chained, before the whip): Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic whole and intact with no tear, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles, shivering, cracked lips, reddened nose and ears from the cold, hunched shoulders, fine frost in his black hair, visible breath, chafed red skin at the edge of the iron shackles.

CHARACTER 2 (Shifty): Shifty: wiry scrawny man, hunched, narrow bony face, crooked nose, small darting light-brown eyes, unevenly shaved mousy-brown hair, patchy stubble, scar through the left eyebrow, fully clothed in a sleeveless mud-brown tunic and ragged dark brown trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain.

RUNES: glowing ancient runes of an unknown alphabet hanging in the empty air about a forearm's length in front of his face, slightly below his eyes, faint silver light, thin carved-looking strokes, short lines of glyphs grouped in a narrow column at slightly different depths, no frame, no panel, no window, no hologram, no readable text, the faint silver glow touching only his cheekbones, the bridge of his nose and a small point in each eye, nothing else lit by them; only three or four short lines left, fading.

POSE: Sunny falling forward, torso pitched over his front knee, head snapping up in surprise, eyes wide, the short chain between his wrists stretched; Shifty stumbling forward a step, eyes very wide, his mouth opening.

BACKGROUND: an empty ancient road paved with large irregular worn grey flagstones half covered in snow, climbing a black mountainside in the late afternoon, seen looking uphill: a sheer black rock wall on the right and a bottomless black abyss on the left, the abyss edge completely open with no railing, no parapet and no low wall, a few plain weathered half-fallen stone markers without carvings at the edge, a trampled grey strip of snow down the middle, wind-blown snow, overcast steel-grey sky, the low sun hidden behind the ridge, cold diffuse light with no hard shadows coming from the abyss side, the rock wall darker, no moon, no stars; from this angle the black rock wall and a strip of trampled snow behind them.

LIGHTING: soft cold diffuse daylight from an overcast steel-grey sky in the late afternoon, coming from the abyss side, the low sun hidden behind the ridge, no direct sun, no hard cast shadows, low contrast, the rock wall darker, every face and every piece of cloth still readable.

PALETTE: overcast sky steel grey (#7A828C); snow pale cool grey (#C3C9CF); flagstones (#5E6268); rock wall near-black (#1A1C22); iron (#6E7A86); Sunny black hair (#121218) and ash-grey tunic (#4A4A50); Shifty mud brown (#6B5A45); runes cold silver (#CFDAE8).

ATMOSPHERE: fierce cutting mountain wind, snow blowing sideways across the frame in fine streaks, visible breath, a bitter abnormal cold.

STYLE: dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows.

NEGATIVE: no tear on Sunny's tunic, his back is whole; no blue interface, no window, no panel around the runes, no readable text; no feet in frame; no moon, no stars, no night sky, no sunset colors, no blue sky, no visible sun, no sun disc; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
**Prompt B · Video: se escribe después de aprobar la animática.**
## Prompt previo · las imágenes pendientes
### La hoja de Sunny encadenado con la túnica entera
Adjunta, en este orden: la hoja de Sunny encadenado ya aprobada, **recortada a sus tres primeras vistas** (frente, tres cuartos y perfil; la de espaldas trae el rasgón y el modelo lo copiaría), y la hoja de los grilletes y la cadena. Formato horizontal. Revisa que las tres primeras vistas salgan iguales a la hoja aprobada y que en la de espaldas la túnica esté entera, sin rasgón ni manchas. Si la espalda sale rasgada igual, genera solo la vista de espaldas cambiando las cuatro vistas por «back view only, single figure».
```text
character turnaround sheet, single character only, Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic whole and intact with no tear, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles, front view, three-quarter view, side view and back view, full body, same outfit in every view, the back of the tunic whole and intact with no tear and no stains clearly visible in the back view, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```

Crédito: *Shadow Slave*, de Guiltythree. Cita de la traducción al español de LatamNovels, Vol 01.
