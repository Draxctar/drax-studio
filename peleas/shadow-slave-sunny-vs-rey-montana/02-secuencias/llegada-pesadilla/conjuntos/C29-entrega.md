# Conjunto 29 · Anochecer: «¡Alto la caravana!»
## Ajustes
| Ajuste | Valor |
|---|---|
| Formato | **Horizontal 16:9**, fijado en los ajustes de la herramienta, no solo en el prompt |
| Nota de formato | Formato: horizontal 16:9. Los cortes verticales para TikTok y Shorts se hacen en edición. |
| Qué se genera | **Una sola imagen fija**: el fotograma inicial del plano. No es un video ni una hoja de varias viñetas |
| Imágenes de referencia | Las 3 de la lista de abajo, en ese orden, como referencias de diseño. Ninguna lámina del atlas se sube |
| Modelo | El mismo generador de imágenes con referencias para todos los fotogramas de la escena, para que no cambie el estilo. Si usas Gemini, sube las imágenes en el mismo orden y pon el formato en los ajustes |
| Resolución | La más alta que dé la herramienta; no se recorta después |
| Archivo de salida | `C29-<modelo>-t<n>.png`, por ejemplo `C29-gemini-t1.png`. Junto al archivo, una línea: «Prompt A normal» o «Prompt A variante segura» |
| Después | La imagen pasa la revisión del fotograma antes de que se escriba el video. No generes video con ella todavía |

## Resumen
| Campo | Valor |
|---|---|
| Momento | «El sol se escondió detrás de la montaña y el cielo comenzó a oscurecerse»; «—¡Alto la caravana! ¡Preparen el campamento!»; «los esclavos se detuvieron y cayeron al suelo, temblando y exhaustos», en «el pequeño claro donde el camino se ensanchaba», algo protegido del viento «por una masa saliente de roca». Novela *Shadow Slave*, de Guiltythree, Vol 01, pág. 16. |
| Antes | El regaño del veterano (o, si entran, el juramento o los que no pueden andar), aún de tarde encapotada. |
| Después | La hoguera ya encendida en el claro, con el círculo de prisioneros, en la misma plataforma. |
| Clip | 6 s; se usan 5 s. Horizontal 16:9. En el clip: la fila llega al claro mientras la luz baja; el soldado de cabeza alza el brazo y la cadena se para; los prisioneros se dejan caer al suelo uno tras otro, temblando. |
| Qué fija esta imagen | El general cuesta arriba al anochecer, con las últimas losas, las rocas afiladas, las bayas rojas, la fila llegando y el claro bajo la roca saliente al fondo, **todavía sin hoguera**. |
## Imágenes que se adjuntan (en este orden)
Lo que sale del Prompt A es la **imagen 1 del clip** (el fotograma inicial). [img:inicial]

1. **Referencia 1 · El camino al anochecer, donde acaba el empedrado**: el mismo encuadre del camino de tarde, al anochecer: las últimas losas, las rocas negras afiladas, la entrada del claro bajo la roca saliente y las bayas rojas en la nieve, sin fuego. **Pendiente de generar: se genera antes con su propio prompt** (ver «Prompt previo», al final). [img:REF-79]
2. **Referencia 2 · Los prisioneros de la caravana, hoja de grupo**: hombres y mujeres demacrados, con ropa gris y parda raída, algunos con mantas, los pies envueltos en trapos y los grilletes unidos a la cadena larga. La IA debe copiar la ropa y la gama de colores. [img:REF-38]
3. **Referencia 3 · Los soldados imperiales, hoja de grupo**: soldados curtidos con corazas de cuero endurecido, faldar de tiras de cuero, túnica verde oliva apagado, algunos con capucha de lana parda, lanzas de punta de hoja y espada corta. La IA debe copiar el uniforme de cuero y el oliva. [img:REF-37]

El claro y el carro van pequeños, al fondo: los describe el prompt.
## Guía de pose del atlas (no se adjunta)
- **L11-P05**: la marcha encorvada y cansada de los que aún llegan. Solo la postura, con la ropa de la referencia 2. [pose:L11-P05]
- **L02-P05**: de rodillas con las manos en el suelo: se dejan caer. Para el video. [pose:L02-P05]
- **L11-P06**: de rodillas con las manos apoyadas. Para el video. [pose:L11-P06]
- **L11-P07**: de rodillas, cabeza muy baja. Para el video. [pose:L11-P07]
- **L10-O60**: de rodillas con una mano en el suelo. Para el video. [pose:L10-O60]
## Cómo se usa, paso a paso
1. Si alguna imagen de la lista está pendiente, genérala antes con su **Prompt previo** (al final) y espera a que se apruebe. Sin ella no se genera este fotograma.
2. Pega el **Prompt A** y adjunta, en este orden, la hoja del camino al anochecer, la de los prisioneros y la de los soldados. Formato horizontal 16:9.
3. Revisa la imagen antes de darla por buena:
   - el cielo es gris azulado oscuro, sin naranja, rosa ni disco de sol, y sin luna;
   - no hay hoguera ni ninguna luz cálida;
   - las losas se acaban a media altura y después hay rocas negras afiladas;
   - las bayas son rojo brillante, pequeñas y no brillan solas;
   - la fila se lee aunque esté oscuro.
   Si falla algo, repite la imagen.
4. Si la imagen se rechaza por el filtro, usa la **variante segura** del Prompt A.
5. Guarda la buena con su nombre y pásala a revisión del fotograma. El video se escribe después de aprobar la animática.
## Prompt A · Imagen del fotograma inicial
v1 (30 nov 2026).
```text
horizontal 16:9 cinematic anime frame, wide shot looking uphill along the road at eye level, 24mm lens, static camera with a slight breathing movement in the edit; the sheer black rock wall on the right, the open abyss on the left.

SCENE: dusk on the mountain road at the end of the march: the sun has gone behind the mountain and the sky is darkening; the column of chained captives and its escort reaches the small clearing where the road widens, sheltered by an overhanging mass of rock; in a moment the leading soldier will raise his arm and call the halt, and the exhausted captives will drop to the ground.

LAYOUT: the last large flagstones in the foreground and middle ground ending halfway up the frame in a ragged edge, sharp jagged black rock shards beyond with a trampled path of snow between them; the column of hunched captives on the chain walking up from the lower left toward the clearing in the background; a mounted soldier at the head of the column near the clearing, small; the heavy cart already entering the clearing under the dark overhanging rock on the right; low clumps of bright red berries scattered in the snow on both sides of the path where the flagstones end; no fire yet.

BACKGROUND: an empty ancient road paved with large irregular worn grey flagstones half covered in snow, climbing a black mountainside at dusk, seen looking uphill: a sheer black rock wall on the right in full shadow and a bottomless black abyss on the left, the abyss edge completely open with no railing, no parapet and no low wall, the last large flagstones in the foreground and middle ground ending halfway up the frame in a ragged edge with the last flagstone cracked, beyond them sharp jagged black rock shards from knee to thigh height jutting at angles out of the snow with a trampled path of snow winding between them, in the background the road widening into a small clearing under a dark overhanging mass of black rock like a roof over the wall, no fire and no warm light anywhere, low clumps of twisted black almost leafless branches with clusters of small pea-sized bright red berries scattered in the snow on both sides of the trampled strip, densest where the flagstones end in the foreground, the berries the only color in the frame and not glowing, the sun gone behind the mountain, an overcast sky darkening from medium blue-grey to almost black, a slightly lighter band just above the ridge on the right, the abyss side already dark, the ridge and the wall a black silhouette against that band, the snow the lightest surface returning a dim blue-grey, no direct light, no hard shadows, a little loose snow drifting low over the ground, no sunset colors, no sun disc, no moon, no stars.

CAPTIVES: a long line of gaunt, weary men and women, fully clothed in ragged faded grey and brown tunics and trousers, some with tattered blankets over their shoulders, feet wrapped in dirty cloth rags, iron shackles on their wrists, each pair of shackles fixed to a long iron chain linking the whole line, heads bowed against the wind, frost in their hair; small in frame, readable by their hunched shapes more than their colors; one slight young man among them with black hair and an ash-grey tunic torn at the back, tiny in the line.

SOLDIERS: a few imperial soldiers: weathered grown men with short hair and short beards, some with brown wool hoods, fully clothed in ancient-style hardened brown leather cuirasses with skirts of leather strips over faded dark olive green wool tunics, plain brown leather boots, a small bronze badge on the belt, carrying wooden spears with iron leaf-shaped heads and short swords at the hip, riding dark bay horses with dark olive green saddle blankets; small, at the head and along the column.

CART: a heavy four-wheeled wooden supply cart with solid iron-rimmed wheels and a frost-stiff brown canvas, pulled by oxen, entering the clearing.

LIGHTING: no direct light and no hard shadows, all light from the darkening sky, a little stronger from the right over the ridge; the figures soft-edged and read by their shapes; no warm light anywhere.

PALETTE: sky deep blue-grey (#3E4756) toward (#2A303B); band over the ridge (#59636F); wall and ridge silhouette (#101216); abyss (#05070C); flagstones (#3A3E45); sharp rocks (#15171C); snow (#6F7987); trampled snow (#4E5560); berries bright red (#B3122E), the only saturated color; branches (#1C1416); olive (#423F35) on the soldiers.

ATMOSPHERE: the wind easing, a little loose snow drifting low over the ground, the cold deepening, weary silence.

STYLE: dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows.

NEGATIVE: no sunset colors, no orange, no pink, no gold, no sun disc, no sun rays, no moon, no stars; no bonfire, no torches, no warm light; no glowing berries; no grey or brown rocks, the rocks are black and sharp; no feet in close view; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
### Variante segura
Cambia «captives» por viajeros. El resto, igual.
```text
horizontal 16:9 cinematic anime frame, wide shot looking uphill along the road at eye level, 24mm lens, static camera with a slight breathing movement in the edit; the sheer black rock wall on the right, the open abyss on the left.

SCENE: dusk on the mountain road at the end of the march: the sun has gone behind the mountain and the sky is darkening; the column of travellers and its escort reaches the small clearing where the road widens, sheltered by an overhanging mass of rock; in a moment the leading soldier will raise his arm and call the halt, and the exhausted travellers will sit down.

LAYOUT: the last large flagstones in the foreground and middle ground ending halfway up the frame in a ragged edge, sharp jagged black rock shards beyond with a trampled path of snow between them; the column of hunched travellers walking up from the lower left toward the clearing in the background; a mounted soldier at the head of the column near the clearing, small; the heavy cart already entering the clearing under the dark overhanging rock on the right; low clumps of bright red berries scattered in the snow on both sides of the path where the flagstones end; no fire yet.

BACKGROUND: an empty ancient road paved with large irregular worn grey flagstones half covered in snow, climbing a black mountainside at dusk, seen looking uphill: a sheer black rock wall on the right in full shadow and a bottomless black abyss on the left, the abyss edge completely open with no railing, no parapet and no low wall, the last large flagstones in the foreground and middle ground ending halfway up the frame in a ragged edge with the last flagstone cracked, beyond them sharp jagged black rock shards from knee to thigh height jutting at angles out of the snow with a trampled path of snow winding between them, in the background the road widening into a small clearing under a dark overhanging mass of black rock like a roof over the wall, no fire and no warm light anywhere, low clumps of twisted black almost leafless branches with clusters of small pea-sized bright red berries scattered in the snow on both sides of the trampled strip, densest where the flagstones end in the foreground, the berries the only color in the frame and not glowing, the sun gone behind the mountain, an overcast sky darkening from medium blue-grey to almost black, a slightly lighter band just above the ridge on the right, the abyss side already dark, the ridge and the wall a black silhouette against that band, the snow the lightest surface returning a dim blue-grey, no direct light, no hard shadows, a little loose snow drifting low over the ground, no sunset colors, no sun disc, no moon, no stars.

CAPTIVES: a long line of gaunt, weary men and women, fully clothed in ragged faded grey and brown tunics and trousers, some with tattered blankets over their shoulders, feet wrapped in dirty cloth rags, iron shackles on their wrists, each pair of shackles fixed to a long iron chain linking the whole line, heads bowed against the wind, frost in their hair; small in frame, readable by their hunched shapes more than their colors; one slight young man among them with black hair and an ash-grey tunic torn at the back, tiny in the line.

SOLDIERS: a few imperial soldiers: weathered grown men with short hair and short beards, some with brown wool hoods, fully clothed in ancient-style hardened brown leather cuirasses with skirts of leather strips over faded dark olive green wool tunics, plain brown leather boots, a small bronze badge on the belt, carrying wooden spears with iron leaf-shaped heads and short swords at the hip, riding dark bay horses with dark olive green saddle blankets; small, at the head and along the column.

CART: a heavy four-wheeled wooden supply cart with solid iron-rimmed wheels and a frost-stiff brown canvas, pulled by oxen, entering the clearing.

LIGHTING: no direct light and no hard shadows, all light from the darkening sky, a little stronger from the right over the ridge; the figures soft-edged and read by their shapes; no warm light anywhere.

PALETTE: sky deep blue-grey (#3E4756) toward (#2A303B); band over the ridge (#59636F); wall and ridge silhouette (#101216); abyss (#05070C); flagstones (#3A3E45); sharp rocks (#15171C); snow (#6F7987); trampled snow (#4E5560); berries bright red (#B3122E), the only saturated color; branches (#1C1416); olive (#423F35) on the soldiers.

ATMOSPHERE: the wind easing, a little loose snow drifting low over the ground, the cold deepening, weary silence.

STYLE: dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows.

NEGATIVE: no sunset colors, no orange, no pink, no gold, no sun disc, no sun rays, no moon, no stars; no bonfire, no torches, no warm light; no glowing berries; no grey or brown rocks, the rocks are black and sharp; no feet in close view; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
**Prompt B · Video: se escribe después de aprobar la animática.**
## Prompt previo · las imágenes pendientes
### El camino al anochecer, donde acaba el empedrado
Se genera con el mismo encuadre del camino de tarde encapotada. Adjunta, en este orden: el camino de tarde encapotada **retocado** (la versión sin el disco pálido del cielo; encuadre y geometría, la luz la marca el prompt) y la hoja de las bayas **recortada a las matas pequeñas** (la fila de arbustos bajos de la derecha de la hoja), nunca el arbusto grande ni los detalles de baya. Formato horizontal 16:9. Revisa que las matas no pasen de un palmo sobre la nieve y que las bayas sean del tamaño de un guisante. Si se pierde el encuadre o la roca saliente, añade como tercera imagen la toma anterior recortada sin la mata grande del primer término.
```text
an empty ancient road paved with large irregular worn grey flagstones half covered in snow, climbing a black mountainside at dusk, seen looking uphill: a sheer black rock wall on the right in full shadow and a bottomless black abyss on the left, the abyss edge completely open with no railing, no parapet and no low wall, the last large flagstones in the foreground and middle ground ending halfway up the frame in a ragged edge with the last flagstone cracked, beyond them sharp jagged black rock shards from knee to thigh height jutting at angles out of the snow with a trampled path of snow winding between them, in the background the road widening into a small clearing under a dark overhanging mass of black rock like a roof over the wall, no fire and no warm light anywhere, very low ground-hugging clumps of twisted black almost leafless twigs, each clump no taller than a hand span above the snow and much lower than the rock shards, with tiny pea-sized bright red berries, scattered in the snow on both sides of the trampled strip, densest where the flagstones end in the foreground, the berries the only color in the frame and not glowing, no large shrub, no tree-like bush, no big berries, the sun gone behind the mountain, an overcast sky darkening from medium blue-grey to almost black, a slightly lighter band just above the ridge on the right, the abyss side already dark, the ridge and the wall a black silhouette against that band, the snow the lightest surface returning a dim blue-grey, no direct light, no hard shadows, a little loose snow drifting low over the ground, no sunset colors, no sun disc, no moon, no stars, no people, dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows
```
### El camino de tarde encapotada
Adjunta, en este orden: el camino de noche ya aprobado (por el encuadre y la geografía: cuesta arriba, pared a la derecha, abismo a la izquierda, losas grandes, sin pretil) y la montaña negra de día gris (por la luz). Si la luna del camino de noche se cuela, adjúntalo recortado sin el cielo. Formato horizontal.
```text
an empty ancient road paved with large irregular worn grey flagstones half covered in snow, climbing a black mountainside in the late afternoon, seen looking uphill: a sheer black rock wall on the right and a bottomless black abyss on the left, the abyss edge completely open with no railing, no parapet and no low wall, a few plain weathered half-fallen stone markers without carvings at the edge, a trampled grey strip of snow down the middle, wind-blown snow, overcast steel-grey sky, the low sun hidden behind the ridge, cold diffuse light with no hard shadows coming from the abyss side, the rock wall darker, no moon, no stars, no people, dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows
```

Crédito: *Shadow Slave*, de Guiltythree. Cita de la traducción al español de LatamNovels, Vol 01.
