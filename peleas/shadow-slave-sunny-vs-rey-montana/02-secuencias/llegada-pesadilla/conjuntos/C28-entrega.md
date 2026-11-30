# Conjunto 28 · Los que no pueden andar · opcional
## Ajustes
| Ajuste | Valor |
|---|---|
| Formato | **Horizontal 16:9**, fijado en los ajustes de la herramienta, no solo en el prompt |
| Nota de formato | Formato: horizontal 16:9. Los cortes verticales para TikTok y Shorts se hacen en edición. |
| Qué se genera | **Una sola imagen fija**: el fotograma inicial del plano. No es un video ni una hoja de varias viñetas |
| Imágenes de referencia | Las 3 de la lista de abajo, en ese orden, como referencias de diseño. Ninguna lámina del atlas se sube |
| Modelo | El mismo generador de imágenes con referencias para todos los fotogramas de la escena, para que no cambie el estilo. Si usas Gemini, sube las imágenes en el mismo orden y pon el formato en los ajustes |
| Resolución | La más alta que dé la herramienta; no se recorta después |
| Archivo de salida | `C28-<modelo>-t<n>.png`, por ejemplo `C28-gemini-t1.png`. Junto al archivo, una línea: «Prompt A normal» o «Prompt A variante segura» |
| Después | La imagen pasa la revisión del fotograma antes de que se escriba el video. No generes video con ella todavía |

## Resumen
| Campo | Valor |
|---|---|
| Momento | Los que ya no pueden andar «fueron retirados de la cadena y arrojados sin ceremonia fuera del camino, hacia el abismo». Novela *Shadow Slave*, de Guiltythree, Vol 01, pág. 15. **Es una toma opcional.** La caída no se ve. |
| Antes | El regaño (o, si entra, el juramento en silencio). |
| Después | El anochecer: la luz se apaga tras la montaña y la caravana se para en el claro. |
| Clip | 6 s; se usan 4 s. Horizontal 16:9. En el clip: un prisionero cae de rodillas y no se levanta; los soldados lo sueltan de la cadena y lo arrastran hacia el borde; el corte llega antes del borde. |
| Qué fija esta imagen | El general en picado, de lejos, con un prisionero de rodillas junto al borde y dos soldados a su lado; la fila sigue pasando. |
## Imágenes que se adjuntan (en este orden)
Lo que sale del Prompt A es la **imagen 1 del clip** (el fotograma inicial). [img:inicial]

1. **Referencia 1 · El camino de tarde encapotada, fondo limpio**: el camino vacío de losas grandes, cuesta arriba, con la pared negra a la derecha, el abismo sin pretil a la izquierda y el cielo gris acero de tarde. La IA debe copiar el suelo, el borde y la luz. **Pendiente de generar: se genera antes con su propio prompt** (ver «Prompt previo», al final). [img:REF-77]
2. **Referencia 2 · Los prisioneros de la caravana, hoja de grupo**: hombres y mujeres demacrados, con ropa gris y parda raída, algunos con mantas, los pies envueltos en trapos y los grilletes unidos a la cadena larga. La IA debe copiar la ropa y la gama de colores. [img:REF-38]
3. **Referencia 3 · Los soldados imperiales, hoja de grupo**: soldados curtidos con corazas de cuero endurecido, faldar de tiras de cuero, túnica verde oliva apagado, algunos con capucha de lana parda, lanzas de punta de hoja y espada corta. La IA debe copiar el uniforme de cuero y el oliva. [img:REF-37]
## Guía de pose del atlas (no se adjunta)
- **L11-P06**: caída de rodillas con las manos apoyadas. [pose:L11-P06]
- **L11-P07**: de rodillas, cabeza muy baja. [pose:L11-P07]
- **L11-P08**: caída, otra fase. Para el video. [pose:L11-P08]
- **L11-P09**: caída, otra fase. Para el video. [pose:L11-P09]
- **L11-P10**: caída, última fase. Para el video. [pose:L11-P10]
- **L10-O60**: de rodillas con una mano en el suelo. [pose:L10-O60]
## Cómo se usa, paso a paso
1. Si alguna imagen de la lista está pendiente, genérala antes con su **Prompt previo** (al final) y espera a que se apruebe. Sin ella no se genera este fotograma.
2. Pega el **Prompt A** y adjunta, en este orden, la hoja del camino de tarde encapotada, la de los prisioneros y la de los soldados. Formato horizontal 16:9.
3. Revisa la imagen antes de darla por buena:
   - se ve de lejos, en picado, sin caras de cerca;
   - nadie cae ni es arrojado en la imagen;
   - los soldados llevan cuero y oliva;
   - la luz es de tarde que empieza a apagarse, sin colores de puesta.
   Si falla algo, repite la imagen.
4. Si la imagen se rechaza por el filtro, usa la **variante segura** del Prompt A.
5. Guarda la buena con su nombre y pásala a revisión del fotograma. El video se escribe después de aprobar la animática.
## Prompt A · Imagen del fotograma inicial
v1 (30 nov 2026).
```text
horizontal 16:9 cinematic anime frame, wide high-angle shot from above the road, 28mm lens, static camera; distant and restrained.

SCENE: late afternoon fading toward dusk on the mountain road; one of the captives has collapsed onto his knees and cannot get up; two soldiers on foot stand over him, about to take him off the chain; the rest of the line keeps walking past with bowed heads.

LAYOUT: the road running diagonally across the frame from lower left to upper right; the column of captives walking along it, small; near the abyss edge in the center, one captive on his knees with his head hanging low and one hand on the snow, two soldiers standing beside him, one bending toward the chain at his wrists; the open edge of the abyss on the left, the black rock wall on the right; nothing beyond the edge is shown.

CAPTIVES: a long line of gaunt, weary men and women, fully clothed in ragged faded grey and brown tunics and trousers, some with tattered blankets over their shoulders, feet wrapped in dirty cloth rags, iron shackles on their wrists, each pair of shackles fixed to a long iron chain linking the whole line, heads bowed against the wind, frost in their hair.

SOLDIERS: imperial soldiers: weathered grown men with short hair and short beards, some with brown wool hoods, fully clothed in ancient-style hardened brown leather cuirasses with skirts of leather strips over faded dark olive green wool tunics, plain brown leather boots, a small bronze badge on the belt, short swords at the hip, standing on foot and holding wooden spears with iron leaf-shaped heads.

BACKGROUND: an empty ancient road paved with large irregular worn grey flagstones half covered in snow, climbing a black mountainside in the late afternoon, seen looking uphill: a sheer black rock wall on the right and a bottomless black abyss on the left, the abyss edge completely open with no railing, no parapet and no low wall, a few plain weathered half-fallen stone markers without carvings at the edge, a trampled grey strip of snow down the middle, wind-blown snow, overcast steel-grey sky, the low sun hidden behind the ridge, cold diffuse light with no hard shadows coming from the abyss side, the rock wall darker, no moon, no stars.

LIGHTING: the late-afternoon overcast light starting to fade, flat cold grey turning a little bluer, no direct sun, no hard shadows, the rock wall darker.

PALETTE: sky steel grey (#7A828C) turning toward blue-grey (#3E4756); snow (#C3C9CF); flagstones (#5E6268); rock (#1A1C22); olive (#423F35) on the soldiers; captives grey and brown.

ATMOSPHERE: fierce cutting mountain wind, snow blowing sideways across the frame in fine streaks, visible breath, a bitter abnormal cold.

STYLE: dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows.

NEGATIVE: nobody falling, nobody thrown, no fall shown, nothing graphic; no faces in close view; no moon, no stars, no night sky, no sunset colors, no blue sky, no visible sun, no sun disc; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
### Variante segura
Quita la idea de sacarlo de la cadena: solo descansa de rodillas. Úsala si el filtro rechaza la normal.
```text
horizontal 16:9 cinematic anime frame, wide high-angle shot from above the road, 28mm lens, static camera; distant and restrained.

SCENE: late afternoon fading toward dusk on the mountain road; one exhausted traveller has sunk to his knees to rest; two soldiers on foot stand beside him; the rest of the line keeps walking past with bowed heads.

LAYOUT: the road running diagonally across the frame from lower left to upper right; the column of travellers walking along it, small; near the abyss edge in the center, one traveller on his knees with his head hanging low and one hand on the snow, two soldiers standing beside him, one bending toward him; the open edge of the abyss on the left, the black rock wall on the right; nothing beyond the edge is shown.

CAPTIVES: a long line of gaunt, weary men and women, fully clothed in ragged faded grey and brown tunics and trousers, some with tattered blankets over their shoulders, feet wrapped in dirty cloth rags, iron shackles on their wrists, each pair of shackles fixed to a long iron chain linking the whole line, heads bowed against the wind, frost in their hair.

SOLDIERS: imperial soldiers: weathered grown men with short hair and short beards, some with brown wool hoods, fully clothed in ancient-style hardened brown leather cuirasses with skirts of leather strips over faded dark olive green wool tunics, plain brown leather boots, a small bronze badge on the belt, short swords at the hip, standing on foot and holding wooden spears with iron leaf-shaped heads.

BACKGROUND: an empty ancient road paved with large irregular worn grey flagstones half covered in snow, climbing a black mountainside in the late afternoon, seen looking uphill: a sheer black rock wall on the right and a bottomless black abyss on the left, the abyss edge completely open with no railing, no parapet and no low wall, a few plain weathered half-fallen stone markers without carvings at the edge, a trampled grey strip of snow down the middle, wind-blown snow, overcast steel-grey sky, the low sun hidden behind the ridge, cold diffuse light with no hard shadows coming from the abyss side, the rock wall darker, no moon, no stars.

LIGHTING: the late-afternoon overcast light starting to fade, flat cold grey turning a little bluer, no direct sun, no hard shadows, the rock wall darker.

PALETTE: sky steel grey (#7A828C) turning toward blue-grey (#3E4756); snow (#C3C9CF); flagstones (#5E6268); rock (#1A1C22); olive (#423F35) on the soldiers; travellers grey and brown.

ATMOSPHERE: fierce cutting mountain wind, snow blowing sideways across the frame in fine streaks, visible breath, a bitter abnormal cold.

STYLE: dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows.

NEGATIVE: nobody falling, nobody thrown, no fall shown, nothing graphic; no faces in close view; no moon, no stars, no night sky, no sunset colors, no blue sky, no visible sun, no sun disc; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
**Prompt B · Video: se escribe después de aprobar la animática.**
## Prompt previo · las imágenes pendientes
### El camino de tarde encapotada
Adjunta, en este orden: el camino de noche ya aprobado (por el encuadre y la geografía: cuesta arriba, pared a la derecha, abismo a la izquierda, losas grandes, sin pretil) y la montaña negra de día gris (por la luz). Si la luna del camino de noche se cuela, adjúntalo recortado sin el cielo. Formato horizontal.
```text
an empty ancient road paved with large irregular worn grey flagstones half covered in snow, climbing a black mountainside in the late afternoon, seen looking uphill: a sheer black rock wall on the right and a bottomless black abyss on the left, the abyss edge completely open with no railing, no parapet and no low wall, a few plain weathered half-fallen stone markers without carvings at the edge, a trampled grey strip of snow down the middle, wind-blown snow, overcast steel-grey sky, the low sun hidden behind the ridge, cold diffuse light with no hard shadows coming from the abyss side, the rock wall darker, no moon, no stars, no people, dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows
```

Crédito: *Shadow Slave*, de Guiltythree. Cita de la traducción al español de LatamNovels, Vol 01.
