# Conjunto 19 · Pasan los jinetes · opcional
## Ajustes
| Ajuste | Valor |
|---|---|
| Formato | **Horizontal 16:9**, fijado en los ajustes de la herramienta, no solo en el prompt |
| Nota de formato | Formato: horizontal 16:9. Los cortes verticales para TikTok y Shorts se hacen en edición. |
| Qué se genera | **Una sola imagen fija**: el fotograma inicial del plano. No es un video ni una hoja de varias viñetas |
| Imágenes de referencia | Las 3 de la lista de abajo, en ese orden, como referencias de diseño. Ninguna lámina del atlas se sube |
| Modelo | El mismo generador de imágenes con referencias para todos los fotogramas de la escena, para que no cambie el estilo. Si usas Gemini, sube las imágenes en el mismo orden y pon el formato en los ajustes |
| Resolución | La más alta que dé la herramienta; no se recorta después |
| Archivo de salida | `C19-<modelo>-t<n>.png`, por ejemplo `C19-gemini-t1.png`. Junto al archivo, una línea: «Prompt A normal» o «Prompt A variante segura» |
| Después | La imagen pasa la revisión del fotograma antes de que se escriba el video. No generes video con ella todavía |

## Resumen
| Campo | Valor |
|---|---|
| Momento | Novela *Shadow Slave*, de Guiltythree, Vol 01, pág. 11: «jinetes armados con armaduras de estilo antiguo pasaban, lanzando miradas amenazantes». **Es una toma opcional.** |
| Antes | El gran plano general de la caravana subiendo la montaña. |
| Después | Las runas delante de la cara del protagonista. |
| Clip | 6 s; se usan 4 s. Horizontal 16:9. En el clip: el caballo entra al paso por un lado y sale por el otro, el jinete gira la cabeza hacia la fila y los prisioneros bajan la mirada. |
| Qué fija esta imagen | El jinete en contrapicado cruzando de izquierda a derecha, a contramano de la fila, con dos cabezas gachas desenfocadas en la esquina. |
## Imágenes que se adjuntan (en este orden)
Lo que sale del Prompt A es la **imagen 1 del clip** (el fotograma inicial). [img:inicial]

1. **Referencia 1 · Los soldados imperiales, hoja de grupo**: soldados curtidos con corazas de cuero endurecido, faldar de tiras de cuero, túnica verde oliva apagado, algunos con capucha de lana parda, lanzas de punta de hoja y espada corta. La IA debe copiar el uniforme de cuero y el oliva. [img:REF-37]
2. **Referencia 2 · Los prisioneros de la caravana, hoja de grupo**: hombres y mujeres demacrados, con ropa gris y parda raída, algunos con mantas, los pies envueltos en trapos y los grilletes unidos a la cadena larga. La IA debe copiar la ropa y la gama de colores. [img:REF-38]
3. **Referencia 3 · El camino de tarde encapotada, fondo limpio**: el camino vacío de losas grandes, cuesta arriba, con la pared negra a la derecha, el abismo sin pretil a la izquierda y el cielo gris acero de tarde. La IA debe copiar el suelo, el borde y la luz. **Pendiente de generar: se genera antes con su propio prompt** (ver «Prompt previo», al final). [img:REF-77]
## Guía de pose del atlas (no se adjunta)
- **L12-O67**: el jinete erguido en la silla. Solo la postura. [pose:L12-O67]
- **L12-O68**: el jinete inclinado. Para el giro de cabeza del video. [pose:L12-O68]
- **L12-O58**: paso del caballo, fase 1. [pose:L12-O58]
- **L12-O59**: paso del caballo, fase 2. [pose:L12-O59]
- **L12-O60**: paso del caballo, fase 3. [pose:L12-O60]
- **L12-O61**: paso del caballo, fase 4. [pose:L12-O61]
## Cómo se usa, paso a paso
1. Si alguna imagen de la lista está pendiente, genérala antes con su **Prompt previo** (al final) y espera a que se apruebe. Sin ella no se genera este fotograma.
2. Pega el **Prompt A** y adjunta, en este orden, la hoja de los soldados, la de los prisioneros y la del camino de tarde encapotada. Formato horizontal 16:9.
3. Revisa la imagen antes de darla por buena:
   - el jinete lleva coraza de cuero, faldar de tiras y túnica oliva, sin placas ni capa;
   - cruza de izquierda a derecha, a contramano de la fila;
   - los prisioneros solo asoman en la esquina, desenfocados;
   - luz gris de tarde.
   Si falla algo, repite la imagen.
4. Si la imagen se rechaza por el filtro, usa la **variante segura** del Prompt A.
5. Guarda la buena con su nombre y pásala a revisión del fotograma. El video se escribe después de aprobar la animática.
## Prompt A · Imagen del fotograma inicial
v3 (30 nov 2026): sentido de la marcha corregido (con la cámara del lado del abismo, la fila va de derecha a izquierda y el jinete, a contramano, de izquierda a derecha). v2: formato horizontal 16:9.
```text
horizontal 16:9 cinematic anime frame, medium shot, low angle looking up at a passing rider, 35mm lens, static camera, the rider dominating the frame.

SCENE: late afternoon on an ancient snow-covered mountain road; an armed imperial rider in ancient-style leather armor passes at a walk along the abyss side of the column, casting a threatening look down at the chained captives.

LAYOUT: the rider and his horse in the center of the frame, crossing from frame left toward frame right, against the flow of the column, the horse in side view mid-stride, the rider's upper body against the grey sky, his head turned toward the column; in the lower right corner, out of focus and cut at the shoulders, two bowed heads of captives looking down; the rock wall dark at the far right edge.

CHARACTER (imperial rider): one imperial soldier: a weathered grown man with short hair and short beards, a brown wool hood down on his shoulders, fully clothed in ancient-style hardened brown leather cuirasses with skirts of leather strips over faded dark olive green wool tunics, plain brown leather boots, a small bronze badge on the belt, carrying a wooden spear with iron leaf-shaped heads and short swords at the hip, riding a dark bay horse with a dark olive green saddle blanket.

CAPTIVES: a long line of gaunt, weary men and women, fully clothed in ragged faded grey and brown tunics and trousers, some with tattered blankets over their shoulders, feet wrapped in dirty cloth rags, iron shackles on their wrists, each pair of shackles fixed to a long iron chain linking the whole line, heads bowed against the wind, frost in their hair; only two bowed heads and shoulders in the lower corner.

POSE: the rider sitting upright and stiff in the saddle, the spear held upright in his right hand, the reins in his left, chin raised, eyes narrowed in a cold threatening look down at the column; the horse at a slow walk, one foreleg lifted.

BACKGROUND: an empty ancient road paved with large irregular worn grey flagstones half covered in snow, climbing a black mountainside in the late afternoon, seen looking uphill: a sheer black rock wall on the right and a bottomless black abyss on the left, the abyss edge completely open with no railing, no parapet and no low wall, a few plain weathered half-fallen stone markers without carvings at the edge, a trampled grey strip of snow down the middle, wind-blown snow, overcast steel-grey sky, the low sun hidden behind the ridge, cold diffuse light with no hard shadows coming from the abyss side, the rock wall darker, no moon, no stars; from this low angle mostly the overcast sky behind the rider and the top of the black rock wall at the right edge.

LIGHTING: soft cold diffuse daylight from an overcast steel-grey sky in the late afternoon, coming from the abyss side, the low sun hidden behind the ridge, no direct sun, no hard cast shadows, low contrast, the rock wall darker, every face and every piece of cloth still readable.

PALETTE: overcast sky steel grey (#7A828C); snow pale cool grey (#C3C9CF); flagstones (#5E6268); rock wall near-black (#1A1C22); iron (#6E7A86); olive (#423F35); brown wool hood; dark bay horse.

ATMOSPHERE: fierce cutting mountain wind, snow blowing sideways across the frame in fine streaks, visible breath, a bitter abnormal cold.

STYLE: dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows.

NEGATIVE: no metal plate armor, no blue banner, no eagle, no red cape; no moon, no stars, no night sky, no sunset colors, no blue sky, no visible sun, no sun disc; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
### Variante segura
Suaviza la mirada amenazante y quita «armed» y «captives».
```text
horizontal 16:9 cinematic anime frame, medium shot, low angle looking up at a passing rider, 35mm lens, static camera, the rider dominating the frame.

SCENE: late afternoon on an ancient snow-covered mountain road; an imperial rider in ancient-style leather armor passes at a walk along the abyss side of the column, looking down sternly at the column.

LAYOUT: the rider and his horse in the center of the frame, crossing from frame left toward frame right, against the flow of the column, the horse in side view mid-stride, the rider's upper body against the grey sky, his head turned toward the column; in the lower right corner, out of focus and cut at the shoulders, two bowed heads of travellers looking down; the rock wall dark at the far right edge.

CHARACTER (imperial rider): one imperial soldier: a weathered grown man with short hair and short beards, a brown wool hood down on his shoulders, fully clothed in ancient-style hardened brown leather cuirasses with skirts of leather strips over faded dark olive green wool tunics, plain brown leather boots, a small bronze badge on the belt, carrying a wooden spear with iron leaf-shaped heads and short swords at the hip, riding a dark bay horse with a dark olive green saddle blanket.

CAPTIVES: a long line of gaunt, weary men and women, fully clothed in ragged faded grey and brown tunics and trousers, some with tattered blankets over their shoulders, feet wrapped in dirty cloth rags, iron shackles on their wrists, each pair of shackles fixed to a long iron chain linking the whole line, heads bowed against the wind, frost in their hair; only two bowed heads and shoulders in the lower corner.

POSE: the rider sitting upright and stiff in the saddle, the spear held upright in his right hand, the reins in his left, chin raised, eyes narrowed in a stern look down at the column; the horse at a slow walk, one foreleg lifted.

BACKGROUND: an empty ancient road paved with large irregular worn grey flagstones half covered in snow, climbing a black mountainside in the late afternoon, seen looking uphill: a sheer black rock wall on the right and a bottomless black abyss on the left, the abyss edge completely open with no railing, no parapet and no low wall, a few plain weathered half-fallen stone markers without carvings at the edge, a trampled grey strip of snow down the middle, wind-blown snow, overcast steel-grey sky, the low sun hidden behind the ridge, cold diffuse light with no hard shadows coming from the abyss side, the rock wall darker, no moon, no stars; from this low angle mostly the overcast sky behind the rider and the top of the black rock wall at the right edge.

LIGHTING: soft cold diffuse daylight from an overcast steel-grey sky in the late afternoon, coming from the abyss side, the low sun hidden behind the ridge, no direct sun, no hard cast shadows, low contrast, the rock wall darker, every face and every piece of cloth still readable.

PALETTE: overcast sky steel grey (#7A828C); snow pale cool grey (#C3C9CF); flagstones (#5E6268); rock wall near-black (#1A1C22); iron (#6E7A86); olive (#423F35); brown wool hood; dark bay horse.

ATMOSPHERE: fierce cutting mountain wind, snow blowing sideways across the frame in fine streaks, visible breath, a bitter abnormal cold.

STYLE: dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows.

NEGATIVE: no metal plate armor, no blue banner, no eagle, no red cape; no moon, no stars, no night sky, no sunset colors, no blue sky, no visible sun, no sun disc; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
**Prompt B · Video: se escribe después de aprobar la animática.**
## Prompt previo · las imágenes pendientes
### El camino de tarde encapotada
Adjunta, en este orden: el camino de noche ya aprobado (por el encuadre y la geografía: cuesta arriba, pared a la derecha, abismo a la izquierda, losas grandes, sin pretil) y la montaña negra de día gris (por la luz). Si la luna del camino de noche se cuela, adjúntalo recortado sin el cielo. Formato horizontal.
```text
an empty ancient road paved with large irregular worn grey flagstones half covered in snow, climbing a black mountainside in the late afternoon, seen looking uphill: a sheer black rock wall on the right and a bottomless black abyss on the left, the abyss edge completely open with no railing, no parapet and no low wall, a few plain weathered half-fallen stone markers without carvings at the edge, a trampled grey strip of snow down the middle, wind-blown snow, overcast steel-grey sky, the low sun hidden behind the ridge, cold diffuse light with no hard shadows coming from the abyss side, the rock wall darker, no moon, no stars, no people, dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows
```

Crédito: *Shadow Slave*, de Guiltythree. Cita de la traducción al español de LatamNovels, Vol 01.
