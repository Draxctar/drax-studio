# Conjunto 18 · La cadena y los jinetes
## Ajustes
| Ajuste | Valor |
|---|---|
| Formato | **Horizontal 16:9**, fijado en los ajustes de la herramienta, no solo en el prompt |
| Nota de formato | Formato: horizontal 16:9. Los cortes verticales para TikTok y Shorts se hacen en edición. |
| Qué se genera | **Una sola imagen fija**: el fotograma inicial del plano. No es un video ni una hoja de varias viñetas |
| Imágenes de referencia | Las 4 de la lista de abajo, en ese orden, como referencias de diseño. Ninguna lámina del atlas se sube |
| Modelo | El mismo generador de imágenes con referencias para todos los fotogramas de la escena, para que no cambie el estilo. Si usas Gemini, sube las imágenes en el mismo orden y pon el formato en los ajustes |
| Resolución | La más alta que dé la herramienta; no se recorta después |
| Archivo de salida | `C18-<modelo>-t<n>.png`, por ejemplo `C18-gemini-t1.png`. Junto al archivo, una línea: «Prompt A normal» o «Prompt A variante segura» |
| Después | La imagen pasa la revisión del fotograma antes de que se escriba el video. No generes video con ella todavía |

## Resumen
| Campo | Valor |
|---|---|
| Momento | Novela *Shadow Slave*, de Guiltythree, Vol 01, pág. 11: «una larga cadena que serpenteaba por el camino, con docenas y docenas de personas de ojos hundidos»; jinetes con armaduras de estilo antiguo; el joven soldado del caballo blanco con su lanza y el veterano a caballo (pág. 13). |
| Antes | El detalle de las manos encadenadas del protagonista, de tarde encapotada. |
| Después | Las runas: el protagonista se concentra y aparecen en el aire delante de su cara. (Opcional antes: un jinete pasa en primer término mirando a la fila.) |
| Clip | 6 s; se usan los 6 s. Horizontal 16:9. En el clip: la fila avanza cuesta arriba, los jinetes al paso a su lado, la nieve vuela de las crestas y la grúa sube y deja ver más montaña. |
| Qué fija esta imagen | El gran plano general en picado con la montaña dominando, el carro con los bueyes a la cabeza, la cadena larga y los jinetes en los dos extremos. |
## Imágenes que se adjuntan (en este orden)
Lo que sale del Prompt A es la **imagen 1 del clip** (el fotograma inicial). [img:inicial]

1. **Referencia 1 · La montaña negra de día gris**: la montaña solitaria con el pico en cuerno y tres dientes bajo un cielo gris. La IA debe copiar la silueta y la luz; en el plano va un poco más oscura. [img:REF-47]
2. **Referencia 2 · Los prisioneros de la caravana, hoja de grupo**: hombres y mujeres demacrados, con ropa gris y parda raída, algunos con mantas, los pies envueltos en trapos y los grilletes unidos a la cadena larga. La IA debe copiar la ropa y la gama de colores. [img:REF-38]
3. **Referencia 3 · Los soldados imperiales, hoja de grupo**: soldados curtidos con corazas de cuero endurecido, faldar de tiras de cuero, túnica verde oliva apagado, algunos con capucha de lana parda, lanzas de punta de hoja y espada corta. La IA debe copiar el uniforme de cuero y el oliva. [img:REF-37]
4. **Referencia 4 · El carro pesado, hoja de objeto**: el carro de cuatro ruedas macizas con aro de hierro, laterales de tablas y la lona parda tiesa de escarcha, con la argolla de hierro para la cadena. La IA debe copiar el carro. [img:REF-13]

El joven soldado del caballo blanco, el veterano y los bueyes van muy pequeños: los describe el prompt.
## Guía de pose del atlas (no se adjunta)
- **L11-V01**: solo la idea de jinetes en los dos extremos de la fila. El carro jaula y la armadura de placas de la lámina no van. [pose:L11-V01]
- **L12-O58**: paso del caballo, fase 1. [pose:L12-O58]
- **L12-O59**: paso del caballo, fase 2. [pose:L12-O59]
- **L12-O60**: paso del caballo, fase 3. [pose:L12-O60]
- **L12-O61**: paso del caballo, fase 4. Las cuatro fases son para el video; en la imagen basta con que los caballos vayan al paso. [pose:L12-O61]
- **L12-O67**: el jinete erguido en la silla. Solo la postura. [pose:L12-O67]
- **L11-P01**: la marcha encorvada de la fila. [pose:L11-P01]
- **L11-P05**: el paso encorvado, cabeza baja. [pose:L11-P05]
- **L12-O13**: el perfil del desnivel entre el camino y el abismo. [pose:L12-O13]
- **L13-G42**: el ángulo: plano general. [pose:L13-G42]
- **L13-G45**: el ángulo: picado. [pose:L13-G45]
## Cómo se usa, paso a paso
1. Pega el **Prompt A** y adjunta, en este orden, la hoja de la montaña de día gris, la de los prisioneros, la de los soldados y la del carro. Formato horizontal 16:9.
2. Revisa la imagen antes de darla por buena:
   - el carro va a la cabeza, tirado por bueyes, con la cadena sujeta a él;
   - los jinetes van en los dos extremos y llevan cuero y oliva, sin placas ni capas rojas;
   - la montaña tiene el pico en cuerno y tres dientes en la cresta derecha;
   - luz gris de tarde, sin sol ni luna.
   Si falla algo, repite la imagen.
3. Si la imagen se rechaza por el filtro, usa la **variante segura** del Prompt A.
4. Guarda la buena con su nombre y pásala a revisión del fotograma. El video se escribe después de aprobar la animática.
## Prompt A · Imagen del fotograma inicial
v1 (30 nov 2026).
```text
horizontal 16:9 cinematic anime frame, extreme wide shot, high angle from above the slope, 24mm lens, the mountain dominating the frame, a slow rising crane in the edit.

SCENE: late afternoon on a lone black mountain; the whole caravan climbs an ancient road along the lower slope: a heavy covered supply cart pulled by oxen at the head, a long chain snaking along the road with dozens and dozens of hollow-eyed captives, mounted soldiers in ancient-style leather armor riding at both ends of the line, a rider on a white horse among them.

LAYOUT: the black mountain filling the upper two thirds of the frame with its crooked horn-like main peak and three smaller teeth on the right ridge; the road cutting a pale diagonal line across the lower third from lower left to middle right; the cart and the oxen at the head of the column on the right, already higher up the road; the long thin line of captives on the chain behind it; small riders at the front and the back of the line and one on a white horse near the middle; the abyss falling away along the left and lower edge.

MOUNTAIN: a lone jagged black mountain towering far above a snowy mountain range in the late afternoon, a sharp crooked main peak curving to the right like a horn with three smaller teeth along the right ridge, black basalt streaked with ice and snow, overcast steel-grey sky, the low sun hidden behind the ridge, cold diffuse light with no hard shadows, snow blowing from the crests in a fierce wind, a tiny thin line of a caravan on an ancient road along the lower slope, no moon, no stars.

ROAD AND COLUMN: an ancient snow-covered road paved with large irregular worn grey flagstones climbing a black mountain in the late afternoon, a sheer black rock wall on one side and a bottomless black abyss on the other with no railing and no parapet, plain weathered half-fallen stone markers without carvings at the edge, a trampled grey strip of snow down the middle, a long column of shackled figures in ragged clothes linked by an iron chain climbing it beside soldiers on horseback with spears and a rider on a white horse, a heavy covered cart pulled by oxen at the head of the column, fierce wind blowing snow sideways, visible breath, overcast steel-grey sky, the low sun hidden behind the ridge, cold diffuse light with no hard shadows coming from the abyss side, the rock wall darker, no moon, no stars.

CAPTIVES: a long line of gaunt, weary men and women, fully clothed in ragged faded grey and brown tunics and trousers, some with tattered blankets over their shoulders, feet wrapped in dirty cloth rags, iron shackles on their wrists, each pair of shackles fixed to a long iron chain linking the whole line, heads bowed against the wind, frost in their hair, tiny at this distance, readable only as a hunched grey and brown line.

RIDERS: imperial soldiers: weathered grown men with short hair and short beards, some with brown wool hoods, fully clothed in ancient-style hardened brown leather cuirasses with skirts of leather strips over faded dark olive green wool tunics, plain brown leather boots, a small bronze badge on the belt, carrying wooden spears with iron leaf-shaped heads and short swords at the hip, riding dark bay horses with dark olive green saddle blankets, tiny at this distance; one young rider on a clean white horse holding a spear upright; one burly rider in a heavy grey-brown fur cloak on a dark bay horse.

CART: a heavy four-wheeled wooden supply cart with solid iron-rimmed wooden wheels and a frost-stiff brown canvas tied over its load, pulled by a pair of oxen, the long chain fixed to an iron ring on its front axle.

LIGHTING: soft cold diffuse daylight from an overcast steel-grey sky in the late afternoon, coming from the abyss side, the low sun hidden behind the ridge, no direct sun, no hard cast shadows, low contrast, the rock wall darker, the whole scene muted and slightly dark in color.

PALETTE: overcast sky steel grey (#7A828C); snow pale cool grey (#C3C9CF); flagstones (#5E6268); rock wall near-black (#1A1C22); iron (#6E7A86); the Empire olive (#423F35) on the riders; captives grey and brown (#4C4C50, #5E5145, #55594F).

ATMOSPHERE: snow blowing in long plumes from the crests, a fierce wind, the column small and fragile against the mountain.

STYLE: dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows.

NEGATIVE: no cage wagon, no barred windows, no spoked wheels; the cart is at the head of the column, never behind and never pulled by the captives; no metal plate armor, no blue banners, no eagles, no red capes; no moon, no stars, no night sky, no sunset colors, no blue sky, no visible sun, no sun disc; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
### Variante segura
Cambia «captives» por viajeros y quita «shackled». El resto, igual.
```text
horizontal 16:9 cinematic anime frame, extreme wide shot, high angle from above the slope, 24mm lens, the mountain dominating the frame, a slow rising crane in the edit.

SCENE: late afternoon on a lone black mountain; the whole caravan climbs an ancient road along the lower slope: a heavy covered supply cart pulled by oxen at the head, a long chain snaking along the road with dozens and dozens of weary travellers, mounted soldiers in ancient-style leather armor riding at both ends of the line, a rider on a white horse among them.

LAYOUT: the black mountain filling the upper two thirds of the frame with its crooked horn-like main peak and three smaller teeth on the right ridge; the road cutting a pale diagonal line across the lower third from lower left to middle right; the cart and the oxen at the head of the column on the right, already higher up the road; the long thin line of travellers on the chain behind it; small riders at the front and the back of the line and one on a white horse near the middle; the abyss falling away along the left and lower edge.

MOUNTAIN: a lone jagged black mountain towering far above a snowy mountain range in the late afternoon, a sharp crooked main peak curving to the right like a horn with three smaller teeth along the right ridge, black basalt streaked with ice and snow, overcast steel-grey sky, the low sun hidden behind the ridge, cold diffuse light with no hard shadows, snow blowing from the crests in a fierce wind, a tiny thin line of a caravan on an ancient road along the lower slope, no moon, no stars.

ROAD AND COLUMN: an ancient snow-covered road paved with large irregular worn grey flagstones climbing a black mountain in the late afternoon, a sheer black rock wall on one side and a bottomless black abyss on the other with no railing and no parapet, plain weathered half-fallen stone markers without carvings at the edge, a trampled grey strip of snow down the middle, a long column of figures in ragged clothes linked by an iron chain climbing it beside soldiers on horseback with spears and a rider on a white horse, a heavy covered cart pulled by oxen at the head of the column, fierce wind blowing snow sideways, visible breath, overcast steel-grey sky, the low sun hidden behind the ridge, cold diffuse light with no hard shadows coming from the abyss side, the rock wall darker, no moon, no stars.

CAPTIVES: a long line of gaunt, weary men and women, fully clothed in ragged faded grey and brown tunics and trousers, some with tattered blankets over their shoulders, feet wrapped in dirty cloth rags, iron shackles on their wrists, each pair of shackles fixed to a long iron chain linking the whole line, heads bowed against the wind, frost in their hair, tiny at this distance, readable only as a hunched grey and brown line.

RIDERS: imperial soldiers: weathered grown men with short hair and short beards, some with brown wool hoods, fully clothed in ancient-style hardened brown leather cuirasses with skirts of leather strips over faded dark olive green wool tunics, plain brown leather boots, a small bronze badge on the belt, carrying wooden spears with iron leaf-shaped heads and short swords at the hip, riding dark bay horses with dark olive green saddle blankets, tiny at this distance; one young rider on a clean white horse holding a spear upright; one burly rider in a heavy grey-brown fur cloak on a dark bay horse.

CART: a heavy four-wheeled wooden supply cart with solid iron-rimmed wooden wheels and a frost-stiff brown canvas tied over its load, pulled by a pair of oxen, the long chain fixed to an iron ring on its front axle.

LIGHTING: soft cold diffuse daylight from an overcast steel-grey sky in the late afternoon, coming from the abyss side, the low sun hidden behind the ridge, no direct sun, no hard cast shadows, low contrast, the rock wall darker, the whole scene muted and slightly dark in color.

PALETTE: overcast sky steel grey (#7A828C); snow pale cool grey (#C3C9CF); flagstones (#5E6268); rock wall near-black (#1A1C22); iron (#6E7A86); the Empire olive (#423F35) on the riders; travellers grey and brown (#4C4C50, #5E5145, #55594F).

ATMOSPHERE: snow blowing in long plumes from the crests, a fierce wind, the column small and fragile against the mountain.

STYLE: dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows.

NEGATIVE: no cage wagon, no barred windows, no spoked wheels; the cart is at the head of the column; no metal plate armor, no blue banners, no eagles, no red capes; no moon, no stars, no night sky, no sunset colors, no blue sky, no visible sun, no sun disc; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
**Prompt B · Video: se escribe después de aprobar la animática.**

Crédito: *Shadow Slave*, de Guiltythree. Cita de la traducción al español de LatamNovels, Vol 01.
