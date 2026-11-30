# Conjunto 24 · El latigazo
## Ajustes
| Ajuste | Valor |
|---|---|
| Formato | **Horizontal 16:9**, fijado en los ajustes de la herramienta, no solo en el prompt |
| Nota de formato | Formato: horizontal 16:9. Los cortes verticales para TikTok y Shorts se hacen en edición. |
| Motor del fotograma | GPT Image 2.6 en Higgsfield, modo Unlimited · calidad Medium · 2K · 16:9 |
| Duración | **6 s**. Si la herramienta no deja elegir 6 s, genera la duración más corta que dé y quédate con el tramo útil (ver la línea de tiempo) |
| Primer fotograma | **Obligatorio:** sube la Imagen 1 (fotograma inicial) en la casilla de *primer fotograma* o *imagen inicial*, no como simple referencia. Sin ella el clip no arranca con el látigo alzado ni en contrapicado |
| Referencias | Las imágenes 2, 3 y 4, en ese orden, si la herramienta admite referencias además del primer fotograma |
| Modelo de video | **Kling 3.0 Omni** (o Seedance 2.0 Mini de segunda opción) |
| Si usas Gemini | Sube **solo la Imagen 1** como primer fotograma si no admite más imágenes; pon 16:9 en los ajustes; pega el Prompt B entero (las reglas clave ya van al principio); si genera más de 6 s, todo lo que va después del segundo 4 suele traer giros y repeticiones, y no se usa |
| Archivo de salida | `C24-<modelo>-t<n>.mp4`, por ejemplo `C24-gemini-t5.mp4`. Junto al archivo, una línea: «Prompt B normal» o «Prompt B variante segura» |

## Línea de tiempo del clip
```text
seg.   0.0    0.5    1.0    1.5    2.0    2.5    3.0    3.4 3.5    4.0    5.0    6.0
       |------|------|------|------|------|------|------|---|------|------|------|
       frena  ======== TRAMO ÚTIL (0,5 – 3,5 s) =================|  no se usa
                     alza el brazo   gira el látigo  baja  ^   ^
                                                    chasquido corte
```
- **Tramo útil:** del 0,5 al 3,5 s. El chasquido tiene que caer hacia 3,4 s y el corte, dos fotogramas después.
- **Descarta la toma tú mismo si:** el chasquido llega después de 3,5 s, el caballo gira antes del chasquido, el látigo desaparece o se separa de la mano antes de 3,5 s, aparece alguien en un borde, se ve un sol o el veterano abre la boca.

## Resumen
| Campo | Valor |
|---|---|
| Momento | En la marcha por la montaña, un soldado veterano a caballo detiene su montura unos pasos detrás del protagonista y, sin aviso, le da un latigazo; el golpe cae fuera de cuadro. Novela *Shadow Slave*, de Guiltythree, Vol 01, pág. 13: «Estaba a punto de tomar la cantimplora cuando un látigo crujió en el aire». |
| Antes | Un joven soldado amable, montado en un caballo blanco, le tiende su cantimplora al protagonista; se ven las manos encadenadas del protagonista a punto de tocarla. El clip anterior termina con un corte seco, sin pausa, y este empieza en mitad del gesto del veterano. Misma luz de tarde encapotada y misma nieve que cruza de lado. |
| Después | El protagonista, visto de espaldas, se encoge de dolor: la parte trasera de su túnica gris queda abierta en diagonal, del hombro derecho a la cintura izquierda, y la cantimplora se aleja. Está fuera de cuadro a la izquierda en este clip, así que el látigo sale de cuadro por el borde izquierdo. El eco del chasquido sigue sonando sobre el principio de ese plano. |
| Clip | 6 s, horizontal 16:9; se usa del 0,5 al 3,5 s (versión de entrega v2) |
| Modelo de video recomendado | **Kling 3.0 Omni**. Acepta un fotograma inicial y varias imágenes de referencia en la misma toma, así que la capa, el látigo y el caballo salen iguales a las imágenes que se adjuntan, y suele aguantar bien un gesto rápido de brazo con tela y pelo al viento. Segunda opción: **Seedance 2.0 Mini**, si Kling deforma el látigo; es más barata para repetir. Es una recomendación provisional hasta comparar los modelos con este mismo prompt. |
## Imágenes que se adjuntan (en este orden)
1. **Imagen 1 · Fotograma inicial**: la imagen fija del plano: el veterano a caballo, visto desde abajo, con el látigo alzado sobre la cabeza y el cielo gris detrás. Fija el encuadre, la pose, la luz y el color de todo el clip; el video arranca exactamente de ella. Se genera antes con el Prompt A. [img:inicial]
2. **Imagen 2 · El veterano a caballo, hoja de vistas**: el soldado en cuatro vistas sobre su caballo. La IA debe copiar de ella la cara ancha con barba y pelo gris cortos, la capa de piel pardo grisácea de pelo largo, la coraza de cuero con la placa pequeña de bronce verdoso en el pecho, la túnica verde oliva apagado, las botas de cuero oscuro y el caballo pardo oscuro con la estrella blanca en la frente, crines negras y manta verde oliva con flecos. [img:REF-35]
3. **Imagen 3 · El látigo, hoja de objeto**: un látigo largo de cuero oscuro trenzado, enrollado y suelto. La IA debe copiar el trenzado, el mango de madera forrado de cuero y la punta deshilachada, sin nada de metal. [img:REF-58]
4. **Imagen 4 · La capa de piel y las botas, hoja de objeto**: la capa de piel pesada pardo grisácea, de pelo largo, con cordón de cuero al cuello, y las botas de oficial de cuero oscuro engrasado. La IA debe copiar la forma y el color de la capa entera (no es una capa de tela rota) y de las botas. [img:REF-06]

**Para el Prompt A (el fotograma inicial) se adjuntan otras cuatro, en este orden:** la hoja del veterano a caballo [img:REF-35], la hoja del látigo [img:REF-58], la hoja de la capa y las botas [img:REF-06] y, en cuarto lugar, la montaña negra de día bajo un cielo gris cubierto, solo para la luz y el color del fondo, no para el encuadre [img:REF-47].
## Guía de pose del atlas (no se adjunta)
- **L08-P01**: el brazo del látigo alzado por encima de la cabeza, con el codo doblado y el lazo del látigo subiendo por detrás del hombro. Se toma solo la pose del brazo y el giro del torso; el veterano va **sentado a caballo**, no de pie. No se toma la ropa del dibujo (capa de tela rota, pelo largo y rizado, espuelas) ni su boca abierta: aquí no grita. [pose:L08-P01]
- **L08-E01**: el ceño, con las cejas hundidas y arrugas hondas entre ellas, y la mirada dura. Se toma solo el gesto; la cara, el pelo corto y la barba son los de la imagen 2. [pose:L08-E01]
- **L08-D05**: el detalle del trenzado y la empuñadura del látigo. Coincide con la imagen 3; vale para comprobar el trenzado en los primeros planos del mango. Sin metal en la punta. [pose:L08-D05]
- **L10-O31**: primera fase del golpe en la mano: la muñeca girando con el látigo por encima de la cabeza (segundos 2,0 a 2,5 del video). Solo la posición de la mano y el antebrazo. [pose:L10-O31]
- **L10-O32**: el antebrazo cerrando el giro y cargando hacia atrás (segundos 2,5 a 3,0). Solo la mano y el antebrazo. [pose:L10-O32]
- **L10-O33**: el arranque del golpe: el brazo baja de arriba a la derecha hacia abajo a la izquierda, con el codo estirándose (segundos 3,0 a 3,2). [pose:L10-O33]
- **L10-O34**: el final del golpe: la muñeca da el último tirón y el brazo termina abajo, cruzado delante del cuerpo (segundos 3,2 a 3,4 y el remate). [pose:L10-O34]
- **L12-O30**: la curva en S del látigo en el aire mientras gira sobre la cabeza (segundos 2,0 a 3,0). Solo la forma de la curva; el color y el trenzado, de la imagen 3. [pose:L12-O30]
- **L12-O31**: el látigo desenrollándose en una curva que se cierra rápido, en la bajada (segundos 3,0 a 3,4). [pose:L12-O31]
- **L12-O32**: el látigo estirado en el instante del chasquido, saliendo de cuadro por abajo a la izquierda (segundo 3,4). [pose:L12-O32]
- **L13-G44**: el ángulo de cámara: contrapicado, desde abajo, para que el jinete domine el cuadro. Se toma solo el ángulo, no los personajes ni el fondo del dibujo. [pose:L13-G44]
## Cómo se usa, paso a paso
1. Genera el fotograma inicial: pega el **Prompt A** y adjunta, en este orden, la hoja del veterano a caballo, la del látigo, la de la capa y las botas y la de la montaña de día gris. Formato horizontal 16:9.
2. Revisa la imagen antes de seguir:
   - el veterano va a caballo, con el látigo alzado y la mirada abajo a la izquierda;
   - lleva capa de piel entera, coraza con la placa de bronce verdoso, túnica verde oliva y pelo gris corto, sin espuelas;
   - el cielo es gris cubierto, sin luna ni sol;
   - no sale nadie más.
   Si falla algo, repite la imagen.
3. Si la imagen se rechaza por el filtro, usa la **variante segura** del Prompt A.
4. Genera el video: pega el **Prompt B**, pon la imagen buena como **fotograma inicial** y adjunta, en este orden, la hoja del veterano, la del látigo y la de la capa y las botas. Duración: 6 s, horizontal 16:9.
5. Revisa el video:
   - la cámara no se mueve salvo una sacudida corta en el chasquido, hacia 3,4 s;
   - el látigo baja de arriba a la derecha hacia abajo a la izquierda y sale por la izquierda;
   - no se ve a quién golpea;
   - después del chasquido, el veterano mira al frente, hacia la izquierda, y no vuelve a mirar abajo.
6. Si el video se rechaza por el filtro, usa la **variante segura** del Prompt B. Si aun así falla, genera el chasquido al aire y añade la sacudida de cámara en edición.
7. En el montaje se usa el tramo del 0,5 al 3,5 s: el corte al plano siguiente cae dos fotogramas después del chasquido. El audio que genere el modelo es solo una guía: el sonido final va en pistas separadas (ver la última tabla).
## Prompt A · Imagen del fotograma inicial
v3 (30 nov 2026): formato horizontal 16:9 (cambia solo el formato). v2 (30 nov 2026, tras la prueba con Gemini): látigo sin borla en el mango y con la punta fina, nieve horizontal más fuerte, y sin disco de sol ni figuras en los bordes.
```text
horizontal 16:9 cinematic anime frame, medium shot, low-angle shot looking up at a mounted soldier from about chest height of a walking person, about four metres away, 35mm lens with slight wide-angle perspective, the rider dominating the frame and towering over the camera.

SCENE: late afternoon on an ancient snow-covered mountain road during a march, a column of chained captives walking just out of frame below, one mounted officer of the escort has just reined in his horse a few steps behind a captive who is off-screen to the left, and he is raising his whip to strike without any warning.

LAYOUT: the rider and the horse fill the center and right half of the frame, the horse turned three-quarters toward frame left with its head and neck entering the lower left third, the rider's torso in the upper center, his raised right arm and the whip loop occupying the top of the frame against the sky, the edge of a sheer black rock wall rising along the right edge of the frame, the open overcast sky filling the upper left, wind-blown snow crossing the whole frame in the foreground and background, the lower edge of the frame cutting the horse at the chest and the rider's boots in the stirrups, nobody else in frame.

CHARACTER (veteran officer, mounted): the veteran officer: a burly weathered soldier with a thick neck and strong arms, broad square-jawed face, flat nose reddened by cold, a pale scar across his upper lip, small furious grey eyes, short grey soldier's hair and a short hard grey beard. Fully clothed in a heavy grey-brown fur cloak to mid-calf tied at the throat with a leather cord, a worn brown leather cuirass with a small verdigris bronze plate on the chest, a faded dark olive green wool tunic, sturdy dark greased leather officer's boots laced to mid-calf, a short sword on the left hip, riding a dark bay horse with a dark olive green saddle blanket. The cloak is a heavy grey-brown long-haired fur cloak, its long shaggy hair blown sideways by the wind and spilling over the horse's hindquarters.

POSE: seated deep in the saddle with his weight shifted back and his torso twisted toward his right, right arm raised high above his head with the elbow bent and the fist gripping the whip handle at the top of the swing, his right shoulder pulled back, left hand low on the horse's neck holding the reins short and tight, left elbow tucked in, chin down, head turned toward frame left, eyes fixed down and to the left on the unseen captive, a heavy scowl with deep furrows between the brows, mouth shut hard, jaw clenched, no shouting.

WHIP: a long braided dark leather whip with a leather-wrapped wooden handle, the wooden handle ends at his fist with no tassel, the braided lash tapers to a thin frayed tip at the far end, the handle firmly in his raised right fist, the lash rising from it in a long open loop up and back behind his head and over his right shoulder, its frayed dark tip trailing toward the right edge of the frame, the braid clearly visible, no metal on the tip.

HORSE: a dark bay horse with a black mane and tail and a narrow white blaze on the forehead, simple brown leather bridle and reins, a plain brown saddle over a dark olive green saddle blanket with a fringed edge, just pulled to a halt: front legs braced on the snowy flagstones, head tossed up and back against the reins, ears pinned back, nostrils flared, a puff of steaming breath from the nostrils, mane whipped sideways by the wind.

BACKGROUND: an empty ancient road paved with large irregular worn grey flagstones half covered in snow, climbing a black mountainside in the late afternoon, seen looking uphill: a sheer black rock wall on the right and a bottomless black abyss on the left, the abyss edge completely open with no railing, no parapet and no low wall, a few plain weathered half-fallen stone markers without carvings at the edge, a trampled grey strip of snow down the middle, wind-blown snow, overcast steel-grey sky, the low sun hidden behind the ridge, cold diffuse light with no hard shadows coming from the abyss side, the rock wall darker, no moon, no stars. From this low angle only the top of the rock wall on the right and a wide band of overcast sky are visible behind the rider; the flagstones show only as a sliver of snowy ground at the bottom edge.

LIGHTING: soft cold diffuse daylight from an overcast steel-grey sky, coming from frame left (the abyss side), no direct sun, no hard cast shadows, low contrast; the rider and horse slightly darker than the bright grey sky behind them, reading as a strong dark shape but with every detail of face, fur and leather still visible, a pale grey rim of skylight along the edges of the fur cloak, the grey hair and the whip loop, the rock wall on the right in deep shadow.

PALETTE: overcast sky steel grey (#7A828C); snow pale cool grey (#C3C9CF); rock wall near-black (#1A1C22); tunic faded olive (#423F35); fur cloak grey-brown (#6B5B4B); boots and whip dark leather brown (#3B2A20); whip handle brown (#5A4632); chest plate verdigris bronze (#4E8A7A); hair and beard grey (#8E8C88). Muted, cold and desaturated overall; no warm colors, no saturated red anywhere.

ATMOSPHERE: strong wind, heavy horizontal snow blowing from left to right across the whole frame in dense streaks and a few larger flakes close to the lens, steam from the horse's nostrils torn away by the wind, the fur cloak and the horse's mane streaming to the right, a bitter abnormal cold.

STYLE: dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows.

NEGATIVE: no moon, no stars, no night sky, no sunset colors, no blue sky, no visible sun, no sun disc, no glowing circle in the sky; no figure at the frame edge; nothing graphic, no wound, no injured person in frame, no impact; no other characters, no captive, no white horse; no spurs, no metal on the whip, no torn cloth cape, no long hair, no helmet, no plate armor, no bright red, dark red or blue cloak; no shouting mouth; no text, no logo, no watermark, no frame border.
```
#### v anterior (superada)
```text
horizontal 16:9 cinematic anime frame, medium shot, low-angle shot looking up at a mounted soldier from about chest height of a walking person, about four metres away, 35mm lens with slight wide-angle perspective, the rider dominating the frame and towering over the camera.

SCENE: late afternoon on an ancient snow-covered mountain road during a march, a column of chained captives walking just out of frame below, one mounted officer of the escort has just reined in his horse a few steps behind a captive who is off-screen to the left, and he is raising his whip to strike without any warning.

LAYOUT: the rider and the horse fill the center and right half of the frame, the horse turned three-quarters toward frame left with its head and neck entering the lower left third, the rider's torso in the upper center, his raised right arm and the whip loop occupying the top of the frame against the sky, the edge of a sheer black rock wall rising along the right edge of the frame, the open overcast sky filling the upper left, wind-blown snow crossing the whole frame in the foreground and background, the lower edge of the frame cutting the horse at the chest and the rider's boots in the stirrups, nobody else in frame.

CHARACTER (veteran officer, mounted): the veteran officer: a burly weathered soldier with a thick neck and strong arms, broad square-jawed face, flat nose reddened by cold, a pale scar across his upper lip, small furious grey eyes, short grey soldier's hair and a short hard grey beard. Fully clothed in a heavy grey-brown fur cloak to mid-calf tied at the throat with a leather cord, a worn brown leather cuirass with a small verdigris bronze plate on the chest, a faded dark olive green wool tunic, sturdy dark greased leather officer's boots laced to mid-calf, a short sword on the left hip, riding a dark bay horse with a dark olive green saddle blanket. The cloak is a heavy grey-brown long-haired fur cloak, its long shaggy hair blown sideways by the wind and spilling over the horse's hindquarters.

POSE: seated deep in the saddle with his weight shifted back and his torso twisted toward his right, right arm raised high above his head with the elbow bent and the fist gripping the whip handle at the top of the swing, his right shoulder pulled back, left hand low on the horse's neck holding the reins short and tight, left elbow tucked in, chin down, head turned toward frame left, eyes fixed down and to the left on the unseen captive, a heavy scowl with deep furrows between the brows, mouth shut hard, jaw clenched, no shouting.

WHIP: a long braided dark leather whip with a leather-wrapped wooden handle, the handle in his raised right fist, the lash rising from it in a long open loop up and back behind his head and over his right shoulder, its frayed dark tip trailing toward the right edge of the frame, the braid clearly visible, no metal on the tip.

HORSE: a dark bay horse with a black mane and tail and a narrow white blaze on the forehead, simple brown leather bridle and reins, a plain brown saddle over a dark olive green saddle blanket with a fringed edge, just pulled to a halt: front legs braced on the snowy flagstones, head tossed up and back against the reins, ears pinned back, nostrils flared, a puff of steaming breath from the nostrils, mane whipped sideways by the wind.

BACKGROUND: an empty ancient road paved with large irregular worn grey flagstones half covered in snow, climbing a black mountainside in the late afternoon, seen looking uphill: a sheer black rock wall on the right and a bottomless black abyss on the left, the abyss edge completely open with no railing, no parapet and no low wall, a few plain weathered half-fallen stone markers without carvings at the edge, a trampled grey strip of snow down the middle, wind-blown snow, overcast steel-grey sky, the low sun hidden behind the ridge, cold diffuse light with no hard shadows coming from the abyss side, the rock wall darker, no moon, no stars. From this low angle only the top of the rock wall on the right and a wide band of overcast sky are visible behind the rider; the flagstones show only as a sliver of snowy ground at the bottom edge.

LIGHTING: soft cold diffuse daylight from an overcast steel-grey sky, coming from frame left (the abyss side), no direct sun, no hard cast shadows, low contrast; the rider and horse slightly darker than the bright grey sky behind them, reading as a strong dark shape but with every detail of face, fur and leather still visible, a pale grey rim of skylight along the edges of the fur cloak, the grey hair and the whip loop, the rock wall on the right in deep shadow.

PALETTE: overcast sky steel grey (#7A828C); snow pale cool grey (#C3C9CF); rock wall near-black (#1A1C22); tunic faded olive (#423F35); fur cloak grey-brown (#6B5B4B); boots and whip dark leather brown (#3B2A20); whip handle brown (#5A4632); chest plate verdigris bronze (#4E8A7A); hair and beard grey (#8E8C88). Muted, cold and desaturated overall; no warm colors, no saturated red anywhere.

ATMOSPHERE: fierce cutting mountain wind, snow blowing horizontally from left to right across the frame in fine streaks and a few larger flakes close to the lens, steam from the horse's nostrils torn away by the wind, the fur cloak and the horse's mane streaming to the right, a bitter abnormal cold.

STYLE: dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows.

NEGATIVE: no moon, no stars, no night sky, no sunset colors, no blue sky, no visible sun; nothing graphic, no wound, no injured person in frame, no impact; no other characters, no captive, no white horse; no spurs, no metal on the whip, no torn cloth cape, no long hair, no helmet, no plate armor, no bright red, dark red or blue cloak; no shouting mouth; no text, no logo, no watermark, no frame border.
```
### Variante segura
```text
horizontal 16:9 cinematic anime frame, medium shot, low-angle shot looking up at a mounted soldier from about chest height of a walking person, about four metres away, 35mm lens with slight wide-angle perspective, the rider dominating the frame and towering over the camera.

SCENE: late afternoon on an ancient snow-covered mountain road, a mounted officer of an escort has just reined in his horse and raises his whip high to crack it in the air, a stern display of authority.

LAYOUT: the rider and the horse fill the center and right half of the frame, the horse turned three-quarters toward frame left with its head and neck entering the lower left third, the rider's torso in the upper center, his raised right arm and the whip loop occupying the top of the frame against the sky, the edge of a sheer black rock wall rising along the right edge of the frame, the open overcast sky filling the upper left, wind-blown snow crossing the whole frame in the foreground and background, the lower edge of the frame cutting the horse at the chest and the rider's boots in the stirrups, nobody else in frame.

CHARACTER (veteran officer, mounted): the veteran officer: a burly weathered soldier with a thick neck and strong arms, broad square-jawed face, flat nose reddened by cold, a pale scar across his upper lip, small furious grey eyes, short grey soldier's hair and a short hard grey beard. Fully clothed in a heavy grey-brown fur cloak to mid-calf tied at the throat with a leather cord, a worn brown leather cuirass with a small verdigris bronze plate on the chest, a faded dark olive green wool tunic, sturdy dark greased leather officer's boots laced to mid-calf, a short sword on the left hip, riding a dark bay horse with a dark olive green saddle blanket. The cloak is a heavy grey-brown long-haired fur cloak, its long shaggy hair blown sideways by the wind and spilling over the horse's hindquarters.

POSE: seated deep in the saddle, torso turned toward his right, right arm raised high above his head gripping the whip handle, left hand low on the horse's neck holding the reins, head turned toward frame left, eyes fixed down and to the left, a heavy scowl, mouth shut, jaw clenched.

WHIP: a long braided dark leather whip with a leather-wrapped wooden handle, the wooden handle ends at his fist with no tassel, the braided lash tapers to a thin frayed tip at the far end, the handle firmly in his raised right fist, the lash rising from it in a long open loop up and back behind his head and over his right shoulder, its frayed dark tip trailing toward the right edge of the frame, the braid clearly visible, no metal on the tip.

HORSE: a dark bay horse with a black mane and tail and a narrow white blaze on the forehead, simple brown leather bridle and reins, a plain brown saddle over a dark olive green saddle blanket with a fringed edge, just pulled to a halt: front legs braced on the snowy flagstones, head tossed up and back against the reins, ears pinned back, nostrils flared, a puff of steaming breath from the nostrils, mane whipped sideways by the wind.

BACKGROUND: an empty ancient road paved with large irregular worn grey flagstones half covered in snow, climbing a black mountainside in the late afternoon, seen looking uphill: a sheer black rock wall on the right and a bottomless black abyss on the left, the abyss edge completely open with no railing, no parapet and no low wall, a few plain weathered half-fallen stone markers without carvings at the edge, a trampled grey strip of snow down the middle, wind-blown snow, overcast steel-grey sky, the low sun hidden behind the ridge, cold diffuse light with no hard shadows coming from the abyss side, the rock wall darker, no moon, no stars. From this low angle only the top of the rock wall on the right and a wide band of overcast sky are visible behind the rider; the flagstones show only as a sliver of snowy ground at the bottom edge.

LIGHTING: soft cold diffuse daylight from an overcast steel-grey sky, coming from frame left (the abyss side), no direct sun, no hard cast shadows, low contrast; the rider and horse slightly darker than the bright grey sky behind them, reading as a strong dark shape but with every detail of face, fur and leather still visible, a pale grey rim of skylight along the edges of the fur cloak, the grey hair and the whip loop, the rock wall on the right in deep shadow.

PALETTE: overcast sky steel grey (#7A828C); snow pale cool grey (#C3C9CF); rock wall near-black (#1A1C22); tunic faded olive (#423F35); fur cloak grey-brown (#6B5B4B); boots and whip dark leather brown (#3B2A20); whip handle brown (#5A4632); chest plate verdigris bronze (#4E8A7A); hair and beard grey (#8E8C88). Muted, cold and desaturated overall; no warm colors, no saturated red anywhere.

ATMOSPHERE: strong wind, heavy horizontal snow blowing from left to right across the whole frame in dense streaks and a few larger flakes close to the lens, steam from the horse's nostrils torn away by the wind, the fur cloak and the horse's mane streaming to the right, a bitter abnormal cold.

STYLE: dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows.

NEGATIVE: no moon, no stars, no night sky, no sunset colors, no blue sky, no visible sun, no sun disc, no glowing circle in the sky; no figure at the frame edge; nothing graphic, no wound, no impact; no other characters, no white horse; no spurs, no metal on the whip, no torn cloth cape, no long hair, no helmet, no plate armor, no bright red, dark red or blue cloak; no shouting mouth; no text, no logo, no watermark, no frame border.
```
#### v anterior (superada)
```text
horizontal 16:9 cinematic anime frame, medium shot, low-angle shot looking up at a mounted soldier from about chest height of a walking person, about four metres away, 35mm lens with slight wide-angle perspective, the rider dominating the frame and towering over the camera.

SCENE: late afternoon on an ancient snow-covered mountain road, a mounted officer of an escort has just reined in his horse and raises his whip high to crack it in the air, a stern display of authority.

LAYOUT: the rider and the horse fill the center and right half of the frame, the horse turned three-quarters toward frame left with its head and neck entering the lower left third, the rider's torso in the upper center, his raised right arm and the whip loop occupying the top of the frame against the sky, the edge of a sheer black rock wall rising along the right edge of the frame, the open overcast sky filling the upper left, wind-blown snow crossing the whole frame in the foreground and background, the lower edge of the frame cutting the horse at the chest and the rider's boots in the stirrups, nobody else in frame.

CHARACTER (veteran officer, mounted): the veteran officer: a burly weathered soldier with a thick neck and strong arms, broad square-jawed face, flat nose reddened by cold, a pale scar across his upper lip, small furious grey eyes, short grey soldier's hair and a short hard grey beard. Fully clothed in a heavy grey-brown fur cloak to mid-calf tied at the throat with a leather cord, a worn brown leather cuirass with a small verdigris bronze plate on the chest, a faded dark olive green wool tunic, sturdy dark greased leather officer's boots laced to mid-calf, a short sword on the left hip, riding a dark bay horse with a dark olive green saddle blanket. The cloak is a heavy grey-brown long-haired fur cloak, its long shaggy hair blown sideways by the wind and spilling over the horse's hindquarters.

POSE: seated deep in the saddle, torso turned toward his right, right arm raised high above his head gripping the whip handle, left hand low on the horse's neck holding the reins, head turned toward frame left, eyes fixed down and to the left, a heavy scowl, mouth shut, jaw clenched.

WHIP: a long braided dark leather whip with a leather-wrapped wooden handle, the handle in his raised right fist, the lash rising from it in a long open loop up and back behind his head and over his right shoulder, its frayed dark tip trailing toward the right edge of the frame, the braid clearly visible, no metal on the tip.

HORSE: a dark bay horse with a black mane and tail and a narrow white blaze on the forehead, simple brown leather bridle and reins, a plain brown saddle over a dark olive green saddle blanket with a fringed edge, just pulled to a halt: front legs braced on the snowy flagstones, head tossed up and back against the reins, ears pinned back, nostrils flared, a puff of steaming breath from the nostrils, mane whipped sideways by the wind.

BACKGROUND: an empty ancient road paved with large irregular worn grey flagstones half covered in snow, climbing a black mountainside in the late afternoon, seen looking uphill: a sheer black rock wall on the right and a bottomless black abyss on the left, the abyss edge completely open with no railing, no parapet and no low wall, a few plain weathered half-fallen stone markers without carvings at the edge, a trampled grey strip of snow down the middle, wind-blown snow, overcast steel-grey sky, the low sun hidden behind the ridge, cold diffuse light with no hard shadows coming from the abyss side, the rock wall darker, no moon, no stars. From this low angle only the top of the rock wall on the right and a wide band of overcast sky are visible behind the rider; the flagstones show only as a sliver of snowy ground at the bottom edge.

LIGHTING: soft cold diffuse daylight from an overcast steel-grey sky, coming from frame left (the abyss side), no direct sun, no hard cast shadows, low contrast; the rider and horse slightly darker than the bright grey sky behind them, reading as a strong dark shape but with every detail of face, fur and leather still visible, a pale grey rim of skylight along the edges of the fur cloak, the grey hair and the whip loop, the rock wall on the right in deep shadow.

PALETTE: overcast sky steel grey (#7A828C); snow pale cool grey (#C3C9CF); rock wall near-black (#1A1C22); tunic faded olive (#423F35); fur cloak grey-brown (#6B5B4B); boots and whip dark leather brown (#3B2A20); whip handle brown (#5A4632); chest plate verdigris bronze (#4E8A7A); hair and beard grey (#8E8C88). Muted, cold and desaturated overall; no warm colors, no saturated red anywhere.

ATMOSPHERE: fierce cutting mountain wind, snow blowing horizontally from left to right across the frame in fine streaks and a few larger flakes close to the lens, steam from the horse's nostrils torn away by the wind, the fur cloak and the horse's mane streaming to the right, a bitter abnormal cold.

STYLE: dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows.

NEGATIVE: no moon, no stars, no night sky, no sunset colors, no blue sky, no visible sun; nothing graphic, no wound, no impact; no other characters, no white horse; no spurs, no metal on the whip, no torn cloth cape, no long hair, no helmet, no plate armor, no bright red, dark red or blue cloak; no shouting mouth; no text, no logo, no watermark, no frame border.
```
## Prompt B · Video de 6 segundos
v3 (30 nov 2026): formato horizontal 16:9 (cambia solo el formato). v2 (30 nov 2026, tras la prueba con Gemini): las reglas clave van **al principio**, en frases cortas, porque Gemini pierde las órdenes del final: caballo quieto mirando a la izquierda, cámara fija, un solo golpe, látigo siempre en la mano, nadie en los bordes, boca cerrada, sin sol y chasquido antes de 3,5 s.
```text
KEY RULES FOR THE WHOLE CLIP (most important first):
1. Start exactly from the attached first frame: same low-angle medium shot, same pose with the whip already raised, horizontal 16:9.
2. Static camera, no zoom, no dolly, no reframing. The only camera motion is one short shake at the whip crack.
3. The horse stands still and keeps facing frame left for the whole clip; it never turns toward the camera.
4. One single whip strike only; after it he does not raise the whip again.
5. The whip never leaves his right hand. The wooden handle ends at his fist with no tassel; the braided lash tapers to a thin frayed tip at the far end.
6. The whip crack happens before 3.5 seconds, at about 3.4 seconds.
7. Nobody and nothing at the frame edges. The strike lands out of frame on the left; no person is ever visible.
8. Mouth closed the whole time; no teeth, no shouting.
9. No visible sun, no sun disc, no glowing circle in the sky; flat overcast steel-grey sky.
10. Strong wind, heavy horizontal snow from left to right, fur cloak streaming.

horizontal 16:9, 6 seconds, locked-off low-angle medium shot continuing exactly from the attached start frame, same framing, same characters, same lighting, no cut, no zoom, no pan. The veteran officer: burly weathered soldier, broad square-jawed face with a pale scar across the upper lip, small grey eyes, short grey hair and beard, fully clothed in a heavy grey-brown fur cloak, a worn brown leather cuirass with a small verdigris bronze plate on the chest, a faded dark olive green tunic, dark leather officer's boots, riding a dark bay horse with a dark olive green saddle blanket. He cracks a long braided dark leather whip down toward the left edge of the frame at someone out of frame. The strike lands out of frame; nobody else appears. Late afternoon, overcast steel-grey sky with no visible sun, cold diffuse light from the left, strong wind, heavy horizontal snow blowing from left to right, the fur cloak streaming to the right.

0.0-1.0 s: the horse finishes its halt in place, facing frame left, front hooves planting on the snowy flagstones with a small scrape and a spray of snow, head tossed up against the short reins, ears back, a thick puff of steaming breath from its nostrils torn sideways by the wind, tail swishing once. The officer sways back in the saddle with the stop, left hand pulling the reins tight to the horse's neck, right arm already raised above his head with the whip handle in his fist, the lash hanging back over his right shoulder. His head is turned to frame left, eyes locked down and to the left, scowl fixed, mouth shut. The fur cloak and the horse's mane stream to the right in the wind. Camera completely still.

1.0-2.0 s: the horse stands, shifting its weight once from one foreleg to the other, a short snort with a second puff of breath, the bit and the bridle jingling. The officer draws his right arm higher and further back, his shoulder rolling back, his torso twisting toward his right, his elbow opening; the whip lash lifts off his shoulder and starts to rise behind his head in a loose curve. His eyes do not move off the target out of frame left; his jaw clenches. The long hair of the fur cloak ripples hard in a gust; fine snow streaks past the lens. Camera still. Light unchanged: soft, grey, no hard shadows.

2.0-3.0 s: the officer whirls the whip once above his head, his wrist rotating, the forearm turning in a tight circle; the lash draws a wide flowing arc over his head and behind him against the grey sky, the frayed tip tracing an S-curve from right to left, a faint airy whistle rising in pitch. His whole upper body coils back, the weight sinking into the saddle, the cloak lifting off his back with the motion. The horse's ears flick back toward the whistle and it tenses, neck arching, a third steaming breath. Snow keeps blowing left to right. Camera still.

3.0-3.4 s: the single downstroke, the only strike of the clip: the officer whips his right arm forward and down from top right to bottom left in one explosive motion, the shoulder driving, the elbow snapping straight, the wrist flicking at the end; the lash unrolls in a fast tightening curve that shoots out of frame across the lower left edge. Smear frames, stretched motion blur shapes along the swing, the whip and the forearm smeared into a dark streak. His face stays a hard scowl, no shout. The fur cloak swings forward off his shoulder with the throw.

3.4 s: one loud sharp whip crack just out of frame at the lower left; camera shake in the direction of the hit, a short sharp jolt of the whole frame toward the lower left, then the frame settles in about three frames. A burst of snow swirls off the ground at the lower left edge. Nothing is shown being hit.

3.4-4.0 s: follow-through: the officer's arm finishes low across his body toward frame left, the whip handle near his left knee, the lash slack and sliding back in from the left edge along the snow; without a glance at the ground he lifts his eyes from the lower left and fixes a cold contemptuous stare level toward frame left, at the other rider out of frame, breathing out once through his nose, a brief puff of breath in the cold. The horse startles at the crack, jerking its head up and sideways, ears pinned, nostrils flared, a big plume of steaming breath. Camera still again.

4.0-5.0 s: the officer draws the whip back toward himself with a short pull of the forearm, the lash curling back over the snow toward the horse's side; he straightens in the saddle, chin up, contempt on his face, his stare still level toward frame left at the other rider out of frame, never looking down again. The horse stamps a forehoof twice and swings its hindquarters slightly to the right, tail lashing, the saddle blanket fringe swaying. Wind gusts; the cloak streams right again.

5.0-6.0 s: he gathers the lash in loose loops in his right hand without looking at it, the whip staying in his hand, no second strike, his left hand easing the reins; the horse tosses its head once more and snorts, then steadies, breath steaming, standing three-quarters to frame left. Snow keeps blowing horizontally across the frame; the light stays flat, cold and grey from the left, the black rock wall dark at the right edge. Hold.

Audio cues for video model: strong gusting mountain wind; faint iron chains dragging and footsteps crunching in snow in the background; a horse reined to a halt on stone with a short snort; a leather whip whirls overhead with a rising airy whistle, then one loud sharp whip crack at about 3.4 s with a camera shake, followed by a short echo fading into a deep chasm; afterwards the horse stamps restlessly. No music, no speech, no voices.

Style: dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows. Negative: no moon, no night, nothing graphic, no wound, no injured person, no impact shown, no other characters, no white horse, no spurs, no shouting, no music, no speech, no camera movement except the single shake at 3.4 s, no sun disc, no glowing circle in the sky, no figure at the frame edge, no second strike, no horse turning, no whip leaving the hand, no open mouth, no teeth, no text.
```
#### v anterior (superada)
```text
horizontal 16:9, 6 seconds, locked-off low-angle medium shot continuing exactly from the attached start frame, same framing, same characters, same lighting, no cut, no zoom, no pan. The veteran officer: burly weathered soldier, broad square-jawed face with a pale scar across the upper lip, small grey eyes, short grey hair and beard, fully clothed in a heavy grey-brown fur cloak, a worn brown leather cuirass with a small verdigris bronze plate on the chest, a faded dark olive green tunic, dark leather officer's boots, riding a dark bay horse with a dark olive green saddle blanket. He cracks a long braided dark leather whip down toward the left edge of the frame at someone out of frame. The strike lands out of frame; nobody else appears. Late afternoon, overcast steel-grey sky, cold diffuse light from the left, fierce wind blowing snow horizontally from left to right.

0.0-1.0 s: the horse finishes its halt, front hooves planting on the snowy flagstones with a small scrape and a spray of snow, head tossed up against the short reins, ears back, a thick puff of steaming breath from its nostrils torn sideways by the wind, tail swishing once. The officer sways back in the saddle with the stop, left hand pulling the reins tight to the horse's neck, right arm already raised above his head with the whip handle in his fist, the lash hanging back over his right shoulder. His head is turned to frame left, eyes locked down and to the left, scowl fixed, mouth shut. The fur cloak and the horse's mane stream to the right in the wind. Camera completely still.

1.0-2.0 s: the horse stands, shifting its weight once from one foreleg to the other, a short snort with a second puff of breath, the bit and the bridle jingling. The officer draws his right arm higher and further back, his shoulder rolling back, his torso twisting toward his right, his elbow opening; the whip lash lifts off his shoulder and starts to rise behind his head in a loose curve. His eyes do not move off the target out of frame left; his jaw clenches. The long hair of the fur cloak ripples hard in a gust; fine snow streaks past the lens. Camera still. Light unchanged: soft, grey, no hard shadows.

2.0-3.0 s: the officer whirls the whip once above his head, his wrist rotating, the forearm turning in a tight circle; the lash draws a wide flowing arc over his head and behind him against the grey sky, the frayed tip tracing an S-curve from right to left, a faint airy whistle rising in pitch. His whole upper body coils back, the weight sinking into the saddle, the cloak lifting off his back with the motion. The horse's ears flick back toward the whistle and it tenses, neck arching, a third steaming breath. Snow keeps blowing left to right. Camera still.

3.0-3.4 s: the downstroke: the officer whips his right arm forward and down from top right to bottom left in one explosive motion, the shoulder driving, the elbow snapping straight, the wrist flicking at the end; the lash unrolls in a fast tightening curve that shoots out of frame across the lower left edge. Smear frames, stretched motion blur shapes along the swing, the whip and the forearm smeared into a dark streak. His face stays a hard scowl, no shout. The fur cloak swings forward off his shoulder with the throw.

3.4 s: one loud sharp whip crack just out of frame at the lower left; camera shake in the direction of the hit, a short sharp jolt of the whole frame toward the lower left, then the frame settles in about three frames. A burst of snow swirls off the ground at the lower left edge. Nothing is shown being hit.

3.4-4.0 s: follow-through: the officer's arm finishes low across his body toward frame left, the whip handle near his left knee, the lash slack and sliding back in from the left edge along the snow; without a glance at the ground he lifts his eyes from the lower left and fixes a cold contemptuous stare level toward frame left, at the other rider out of frame, breathing out once through his nose, a brief puff of breath in the cold. The horse startles at the crack, jerking its head up and sideways, ears pinned, nostrils flared, a big plume of steaming breath. Camera still again.

4.0-5.0 s: the officer draws the whip back toward himself with a short pull of the forearm, the lash curling back over the snow toward the horse's side; he straightens in the saddle, chin up, contempt on his face, his stare still level toward frame left at the other rider out of frame, never looking down again. The horse stamps a forehoof twice and swings its hindquarters slightly to the right, tail lashing, the saddle blanket fringe swaying. Wind gusts; the cloak streams right again.

5.0-6.0 s: he gathers the lash in loose loops in his right hand without looking at it, his left hand easing the reins; the horse tosses its head once more and snorts, then steadies, breath steaming, standing three-quarters to frame left. Snow keeps blowing horizontally across the frame; the light stays flat, cold and grey from the left, the black rock wall dark at the right edge. Hold.

Audio cues for video model: strong gusting mountain wind; faint iron chains dragging and footsteps crunching in snow in the background; a horse reined to a halt on stone with a short snort; a leather whip whirls overhead with a rising airy whistle, then one loud sharp whip crack at about 3.4 s with a camera shake, followed by a short echo fading into a deep chasm; afterwards the horse stamps restlessly. No music, no speech, no voices.

Style: dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows. Negative: no moon, no night, nothing graphic, no wound, no injured person, no impact shown, no other characters, no white horse, no spurs, no shouting, no music, no speech, no camera movement except the single shake at 3.4 s, no text.
```
### Variante segura
```text
KEY RULES FOR THE WHOLE CLIP (most important first):
1. Start exactly from the attached first frame: same low-angle medium shot, same pose with the whip already raised, horizontal 16:9.
2. Static camera, no zoom, no dolly, no reframing. The only camera motion is one short shake at the whip crack.
3. The horse stands still and keeps facing frame left for the whole clip; it never turns toward the camera.
4. One single whip strike only; after it he does not raise the whip again.
5. The whip never leaves his right hand. The wooden handle ends at his fist with no tassel; the braided lash tapers to a thin frayed tip at the far end.
6. The whip crack happens before 3.5 seconds, at about 3.4 seconds.
7. Nobody and nothing at the frame edges; no person is ever visible.
8. Mouth closed the whole time; no teeth, no shouting.
9. No visible sun, no sun disc, no glowing circle in the sky; flat overcast steel-grey sky.
10. Strong wind, heavy horizontal snow from left to right, fur cloak streaming.

horizontal 16:9, 6 seconds, locked-off low-angle medium shot continuing exactly from the attached start frame, same framing, same characters, same lighting, no cut, no zoom, no pan. The veteran officer: burly weathered soldier, broad square-jawed face with a pale scar across the upper lip, small grey eyes, short grey hair and beard, fully clothed in a heavy grey-brown fur cloak, a worn brown leather cuirass with a small verdigris bronze plate on the chest, a faded dark olive green tunic, dark leather officer's boots, riding a dark bay horse with a dark olive green saddle blanket. He cracks a long braided dark leather whip sharply in the air toward the left edge of the frame, a harsh display of authority. Nobody else appears. Late afternoon, overcast steel-grey sky with no visible sun, cold diffuse light from the left, strong wind, heavy horizontal snow blowing from left to right, the fur cloak streaming to the right.

0.0-1.0 s: the horse finishes its halt in place, facing frame left, front hooves planting on the snowy flagstones with a small scrape and a spray of snow, head tossed up against the short reins, ears back, a thick puff of steaming breath from its nostrils torn sideways by the wind, tail swishing once. The officer sways back in the saddle with the stop, left hand pulling the reins tight to the horse's neck, right arm already raised above his head with the whip handle in his fist, the lash hanging back over his right shoulder. His head is turned to frame left, eyes locked down and to the left, scowl fixed, mouth shut. The fur cloak and the horse's mane stream to the right in the wind. Camera completely still.

1.0-2.0 s: the horse stands, shifting its weight once from one foreleg to the other, a short snort with a second puff of breath, the bit and the bridle jingling. The officer draws his right arm higher and further back, his shoulder rolling back, his torso twisting toward his right, his elbow opening; the whip lash lifts off his shoulder and starts to rise behind his head in a loose curve. His eyes do not move off a point out of frame to the left; his jaw clenches. The long hair of the fur cloak ripples hard in a gust; fine snow streaks past the lens. Camera still. Light unchanged: soft, grey, no hard shadows.

2.0-3.0 s: the officer whirls the whip once above his head, his wrist rotating, the forearm turning in a tight circle; the lash draws a wide flowing arc over his head and behind him against the grey sky, the frayed tip tracing an S-curve from right to left, a faint airy whistle rising in pitch. His whole upper body coils back, the weight sinking into the saddle, the cloak lifting off his back with the motion. The horse's ears flick back toward the whistle and it tenses, neck arching, a third steaming breath. Snow keeps blowing left to right. Camera still.

3.0-3.4 s: the single downstroke, the only strike of the clip: the officer whips his right arm forward and down from top right to bottom left in one explosive motion, the shoulder driving, the elbow snapping straight, the wrist flicking at the end; the lash unrolls in a fast tightening curve that shoots out of frame across the lower left edge. Smear frames, stretched motion blur shapes along the swing, the whip and the forearm smeared into a dark streak. His face stays a hard scowl, no shout. The fur cloak swings forward off his shoulder with the throw.

3.4 s: one loud sharp whip crack just out of frame at the lower left; camera shake in the direction of the hit, a short sharp jolt of the whole frame toward the lower left, then the frame settles in about three frames. A burst of snow swirls off the ground at the lower left edge. Nothing is shown being hit.

3.4-4.0 s: follow-through: the officer's arm finishes low across his body toward frame left, the whip handle near his left knee, the lash slack and sliding back in from the left edge along the snow; without a glance at the ground he lifts his eyes from the lower left and fixes a cold contemptuous stare level toward frame left, at the other rider out of frame, breathing out once through his nose, a brief puff of breath in the cold. The horse startles at the crack, jerking its head up and sideways, ears pinned, nostrils flared, a big plume of steaming breath. Camera still again.

4.0-5.0 s: the officer draws the whip back toward himself with a short pull of the forearm, the lash curling back over the snow toward the horse's side; he straightens in the saddle, chin up, contempt on his face, his stare still level toward frame left at the other rider out of frame, never looking down again. The horse stamps a forehoof twice and swings its hindquarters slightly to the right, tail lashing, the saddle blanket fringe swaying. Wind gusts; the cloak streams right again.

5.0-6.0 s: he gathers the lash in loose loops in his right hand without looking at it, the whip staying in his hand, no second strike, his left hand easing the reins; the horse tosses its head once more and snorts, then steadies, breath steaming, standing three-quarters to frame left. Snow keeps blowing horizontally across the frame; the light stays flat, cold and grey from the left, the black rock wall dark at the right edge. Hold.

Audio cues for video model: strong gusting mountain wind; faint iron chains dragging and footsteps crunching in snow in the background; a horse reined to a halt on stone with a short snort; a leather whip whirls overhead with a rising airy whistle, then one loud sharp whip crack at about 3.4 s with a camera shake, followed by a short echo fading into a deep chasm; afterwards the horse stamps restlessly. No music, no speech, no voices.

Style: dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows. Negative: no moon, no night, nothing graphic, no wound, no impact shown, no other characters, no white horse, no spurs, no shouting, no music, no speech, no camera movement except the single shake at 3.4 s, no sun disc, no glowing circle in the sky, no figure at the frame edge, no second strike, no horse turning, no whip leaving the hand, no open mouth, no teeth, no text.
```
#### v anterior (superada)
```text
horizontal 16:9, 6 seconds, locked-off low-angle medium shot continuing exactly from the attached start frame, same framing, same characters, same lighting, no cut, no zoom, no pan. The veteran officer: burly weathered soldier, broad square-jawed face with a pale scar across the upper lip, small grey eyes, short grey hair and beard, fully clothed in a heavy grey-brown fur cloak, a worn brown leather cuirass with a small verdigris bronze plate on the chest, a faded dark olive green tunic, dark leather officer's boots, riding a dark bay horse with a dark olive green saddle blanket. He cracks a long braided dark leather whip sharply in the air toward the left edge of the frame, a harsh display of authority. Nobody else appears. Late afternoon, overcast steel-grey sky, cold diffuse light from the left, fierce wind blowing snow horizontally from left to right.

0.0-1.0 s: the horse finishes its halt, front hooves planting on the snowy flagstones with a small scrape and a spray of snow, head tossed up against the short reins, ears back, a thick puff of steaming breath from its nostrils torn sideways by the wind, tail swishing once. The officer sways back in the saddle with the stop, left hand pulling the reins tight to the horse's neck, right arm already raised above his head with the whip handle in his fist, the lash hanging back over his right shoulder. His head is turned to frame left, eyes locked down and to the left, scowl fixed, mouth shut. The fur cloak and the horse's mane stream to the right in the wind. Camera completely still.

1.0-2.0 s: the horse stands, shifting its weight once from one foreleg to the other, a short snort with a second puff of breath, the bit and the bridle jingling. The officer draws his right arm higher and further back, his shoulder rolling back, his torso twisting toward his right, his elbow opening; the whip lash lifts off his shoulder and starts to rise behind his head in a loose curve. His eyes do not move off a point out of frame to the left; his jaw clenches. The long hair of the fur cloak ripples hard in a gust; fine snow streaks past the lens. Camera still. Light unchanged: soft, grey, no hard shadows.

2.0-3.0 s: the officer whirls the whip once above his head, his wrist rotating, the forearm turning in a tight circle; the lash draws a wide flowing arc over his head and behind him against the grey sky, the frayed tip tracing an S-curve from right to left, a faint airy whistle rising in pitch. His whole upper body coils back, the weight sinking into the saddle, the cloak lifting off his back with the motion. The horse's ears flick back toward the whistle and it tenses, neck arching, a third steaming breath. Snow keeps blowing left to right. Camera still.

3.0-3.4 s: the downstroke: the officer whips his right arm forward and down from top right to bottom left in one explosive motion, the shoulder driving, the elbow snapping straight, the wrist flicking at the end; the lash unrolls in a fast tightening curve that shoots out of frame across the lower left edge. Smear frames, stretched motion blur shapes along the swing, the whip and the forearm smeared into a dark streak. His face stays a hard scowl, no shout. The fur cloak swings forward off his shoulder with the throw.

3.4 s: one loud sharp whip crack just out of frame at the lower left; camera shake in the direction of the hit, a short sharp jolt of the whole frame toward the lower left, then the frame settles in about three frames. A burst of snow swirls off the ground at the lower left edge. Nothing is shown being hit.

3.4-4.0 s: follow-through: the officer's arm finishes low across his body toward frame left, the whip handle near his left knee, the lash slack and sliding back in from the left edge along the snow; without a glance at the ground he lifts his eyes from the lower left and fixes a cold contemptuous stare level toward frame left, at the other rider out of frame, breathing out once through his nose, a brief puff of breath in the cold. The horse startles at the crack, jerking its head up and sideways, ears pinned, nostrils flared, a big plume of steaming breath. Camera still again.

4.0-5.0 s: the officer draws the whip back toward himself with a short pull of the forearm, the lash curling back over the snow toward the horse's side; he straightens in the saddle, chin up, contempt on his face, his stare still level toward frame left at the other rider out of frame, never looking down again. The horse stamps a forehoof twice and swings its hindquarters slightly to the right, tail lashing, the saddle blanket fringe swaying. Wind gusts; the cloak streams right again.

5.0-6.0 s: he gathers the lash in loose loops in his right hand without looking at it, his left hand easing the reins; the horse tosses its head once more and snorts, then steadies, breath steaming, standing three-quarters to frame left. Snow keeps blowing horizontally across the frame; the light stays flat, cold and grey from the left, the black rock wall dark at the right edge. Hold.

Audio cues for video model: strong gusting mountain wind; faint iron chains dragging and footsteps crunching in snow in the background; a horse reined to a halt on stone with a short snort; a leather whip whirls overhead with a rising airy whistle, then one loud sharp whip crack at about 3.4 s with a camera shake, followed by a short echo fading into a deep chasm; afterwards the horse stamps restlessly. No music, no speech, no voices.

Style: dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows. Negative: no moon, no night, nothing graphic, no wound, no impact shown, no other characters, no white horse, no spurs, no shouting, no music, no speech, no camera movement except the single shake at 3.4 s, no text.
```
## Sonido segundo a segundo
Volumen en dB respecto a la voz del narrador (0 dB), aunque en este plano no hay narración. No hay voces ni música con acento: el golpe lo da el látigo solo.

| Segundo | Qué se oye | Volumen |
|---|---|---|
| 0,0–6,0 | Viento de montaña fuerte y racheado; entra más por el lado del abismo, a la izquierda | -12 dB; baja a -16 dB de 2,0 a 3,4 s para dejar sitio al silbido |
| 0,0–6,0 | De fondo, la cadena larga de hierro de la fila de prisioneros, que se arrastra al ritmo de los pasos | -20 dB |
| 0,0–6,0 | De fondo, pasos de la caravana en la nieve pisada | -22 dB |
| 0,0–6,0 | Música: cuerdas graves sostenidas, nivel bajo, tema de la montaña | -18 dB; otros -3 dB de 2,0 a 3,4 s; vuelve en 0,6 s tras el chasquido |
| 0,0–1,5 | El caballo frena: los cascos raspan la losa nevada y se paran | -10 dB |
| 1,5–2,0 | Resoplido corto del caballo; la capa de piel roza al alzar el brazo | -14 dB / -20 dB |
| 2,0–3,0 | Silbido del látigo que gira sobre la cabeza y sube de tono | De -24 a -8 dB, en crescendo |
| 3,0–3,4 | La bajada: barrido rápido del látigo de arriba abajo | -6 dB |
| 3,4 | **Chasquido**: seco, alto, sin graves, con la sacudida de cámara | Pico de -3 dBFS, lo más fuerte del plano |
| 3,45–5,0 | Eco del chasquido en el abismo: dos rebotes rápidos que se pierden; sigue sonando sobre el principio del plano siguiente | De -14 a -40 dB |
| 3,5 | **Corte** al plano siguiente | — |
| 3,5–6,0 | El látigo vuelve a la mano y roza la nieve (fuera del tramo montado) | -18 dB |
| 4,0–6,0 | El caballo se agita: patea y resopla (fuera del tramo montado) | -12 dB |

Crédito: *Shadow Slave*, de Guiltythree. Cita de la traducción al español de LatamNovels, Vol 01.
