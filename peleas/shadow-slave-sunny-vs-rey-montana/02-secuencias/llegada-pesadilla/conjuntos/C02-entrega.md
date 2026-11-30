# Conjunto 02 · Se entrega: «Código Negro» · opcional
## Ajustes
| Ajuste | Valor |
|---|---|
| Formato | **Horizontal 16:9**, fijado en los ajustes de la herramienta, no solo en el prompt |
| Nota de formato | Formato: horizontal 16:9. Los cortes verticales para TikTok y Shorts se hacen en edición. |
| Qué se genera | **Una sola imagen fija**: el fotograma inicial del plano. No es un video ni una hoja de varias viñetas |
| Imágenes de referencia | Las 3 de la lista de abajo, en ese orden, como referencias de diseño. Ninguna lámina del atlas se sube |
| Modelo | El mismo generador de imágenes con referencias para todos los fotogramas de la escena, para que no cambie el estilo. Si usas Gemini, sube las imágenes en el mismo orden y pon el formato en los ajustes |
| Resolución | La más alta que dé la herramienta; no se recorta después |
| Archivo de salida | `C02-<modelo>-t<n>.png`, por ejemplo `C02-gemini-t1.png`. Junto al archivo, una línea: «Prompt A normal» o «Prompt A variante segura» |
| Después | La imagen pasa la revisión del fotograma antes de que se escriba el video. No generes video con ella todavía |

## Resumen
| Campo | Valor |
|---|---|
| Momento | El protagonista se presenta en el mostrador para entregarse como portador del Hechizo de la Pesadilla; el oficial, cansado, da la alarma. Novela *Shadow Slave*, de Guiltythree, Vol 01, págs. 6–7: «Estoy aquí para entregarme como portador del Hechizo de la Pesadilla» · «¡Código Negro en el vestíbulo!». **Es una toma opcional.** |
| Antes | El protagonista, en el banco del parque, con su café, mirando hacia la comisaría (a la derecha de cuadro). |
| Después | La sala blindada del sótano: lo han atado a una cama médica reforzada y la puerta redonda se abre. Allí abajo no hay luz roja: la alarma se queda en el vestíbulo. |
| Clip | 6 s; se usan 3 s. Horizontal 16:9. En el clip: el oficial lo mira con fastidio, pulsa el botón y la baliza roja empieza a girar y barre las placas y la cara del protagonista, que no se mueve. |
| Qué fija esta imagen | El mostrador alto, el oficial detrás con la mano sobre el botón rojo, el protagonista de tres cuartos de espaldas a la izquierda y la luz fluorescente plana con la baliza todavía apagada. |
## Imágenes que se adjuntan (en este orden)
Lo que sale del Prompt A es la **imagen 1 del clip** (el fotograma inicial). [img:inicial]

1. **Referencia 1 · Imagen 2 · El vestíbulo vacío**: el vestíbulo blindado con el mostrador de acero, el terminal, el botón rojo, el vaso de plástico y la baliza apagada en el techo. La IA debe copiar las placas, las trampillas del techo y el mostrador. **Aprobada** (revisión del 30 nov 2026). [img:REF-75]
2. **Referencia 2 · Imagen 3 · El oficial del vestíbulo, hoja de vistas**: el oficial grueso y cansado con la chaqueta táctica abierta, la camiseta negra con la mancha de café y la tarjeta en blanco torcida en el pecho. La IA debe copiar su cara redonda, el pelo castaño grasiento con entradas y la ropa. **Aprobada; se adjunta la versión retocada (la mancha de café sin anillo).** [img:REF-73 v2]
3. **Referencia 3 · Imagen 4 · El protagonista en el mundo real, hoja de vistas**: el joven flaco y pálido con la sudadera gris parda. La IA debe copiar la cara, el pelo negro y la ropa. Aquí va con las manos vacías: el café ya lo tiró. [img:REF-42]
## Guía de pose del atlas (no se adjunta)
- **L09-D01**: la trampilla de torreta retraída en el techo, que se lee «mal escondida». Solo la forma; el color cálido de la lámina no vale: el acero es frío. [pose:L09-D01]
- **L09-D04**: el panel de blindaje remachado de las paredes. Solo la forma y el remachado. [pose:L09-D04]
- **L09-D02**: la torreta desplegada. No sale en esta imagen: es para el video, si la torreta llega a bajar. [pose:L09-D02]
## Cómo se usa, paso a paso
1. Si alguna imagen de la lista está pendiente, genérala antes con su **Prompt previo** (al final) y espera a que se apruebe. Sin ella no se genera este fotograma.
2. Pega el **Prompt A** y adjunta, en este orden, la hoja del vestíbulo, la del oficial y la del protagonista en el mundo real. Formato horizontal 16:9.
3. Revisa la imagen antes de darla por buena:
   - la baliza del techo está apagada: todavía no hay luz roja;
   - el oficial lleva la chaqueta abierta, la camiseta con la mancha y la tarjeta en blanco, y tiene la mano sobre el botón rojo;
   - el protagonista no lleva el vaso de café;
   - no hay ningún texto, escudo ni rótulo legible.
   Si falla algo, repite la imagen.
4. Si la imagen se rechaza por el filtro, usa la **variante segura** del Prompt A.
5. Guarda la buena con su nombre y pásala a revisión del fotograma. El video se escribe después de aprobar la animática.
## Prompt A · Imagen del fotograma inicial
v3 (30 nov 2026): la mano sobre el botón de alarma es la izquierda del oficial (el botón, a la derecha de cuadro, como en la referencia del vestíbulo). v2: formato horizontal 16:9.
```text
horizontal 16:9 cinematic anime frame, medium shot over a tall steel front desk at eye level, 40mm lens, static camera.

SCENE: inside an armored police station lobby in a futuristic city, a pale tired young man stands in front of the desk and has just told the lobby officer that he is here to turn himself in as a carrier of the Nightmare Spell; the officer behind the desk stares back at him with weary annoyance, one hand already hovering over the large red alarm button.

LAYOUT: the officer behind the desk in the right half of the frame, seen from the front at chest height over the desk, the terminal screen and the red alarm button on the desk in the lower right, the young man in the left third, seen in three-quarter view from behind his right shoulder, facing the officer, the armored walls and the ceiling with turret hatches filling the background, the unlit red beacon on the ceiling at the top edge.

CHARACTER 1 (the lobby officer): the lobby officer: a tired, heavyset police officer with a soft build and a slight paunch, round puffy face, one-day stubble, small brown eyes with heavy eyelids and dark circles, short greasy brown hair with a receding hairline, fully clothed in a wrinkled dark navy futuristic tactical police jacket worn completely open with thin plain armor plates and no readable insignia, a stretched black t-shirt with a dried coffee stain on the chest, a loose black belt, wrinkled black cargo trousers and black boots, a blank white ID card clipped crooked to his chest.

CHARACTER 2 (Sunny, real world): Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a faded cheap grey-brown hoodie with the hood down, light grey drawstrings and loose ribbed cuffs gathered at the wrists, loose worn black cloth trousers faded at the knees, low-top grey canvas sneakers with dirty white rubber toe caps and a sole coming loose, heavy dark circles under his eyes, heavy drooping eyelids, sleepy, empty hands.

POSE: the officer slumped in his chair behind the desk, shoulders sagging, eyebrows raised in tired disbelief, mouth slightly open, his left hand hovering just above the red alarm button; the young man standing still and calm in front of the desk, arms hanging at his sides, looking straight at the officer.

BACKGROUND: an empty police station lobby in a futuristic city, walls lined with matte steel armor plates bolted from floor to ceiling, badly hidden turret hatches in the ceiling, a tall grey steel front desk facing the armored entrance doors with a screen terminal and a large red alarm button, a plastic cup of coffee by the terminal, a steel bench bolted to the side wall, scratched grey tile floor worn along the path from the door to the desk, an unlit red beacon on the ceiling, flat white fluorescent light with no shadows, no readable text.

LIGHTING: flat white fluorescent light from above, almost no shadows, cold and clinical; the red beacon still off.

PALETTE: steel (#4A5560); fluorescent white (#E8F0F2); police navy (#1E2A3A); alarm button red (#C4332E), the only saturated color; hoodie grey-brown (#5A524C).

ATMOSPHERE: bored, stale, an empty early-morning lobby.

STYLE: dark cinematic anime, action manhwa style, clean linework, hard shadows.

NEGATIVE: no red light yet, the beacon is off; no readable text, no insignia, no POLICE sign; no weapons drawn; no other people; no warm wood, no sepia tones; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
### Variante segura
Quita la mención del Hechizo, por si el filtro la lee como amenaza. El resto, igual.
```text
horizontal 16:9 cinematic anime frame, medium shot over a tall steel front desk at eye level, 40mm lens, static camera.

SCENE: inside an armored police station lobby in a futuristic city, a pale tired young man stands in front of the desk and has just told the lobby officer that he is here to turn himself in; the officer behind the desk stares back at him with weary annoyance, one hand already hovering over the large red alarm button.

LAYOUT: the officer behind the desk in the right half of the frame, seen from the front at chest height over the desk, the terminal screen and the red alarm button on the desk in the lower right, the young man in the left third, seen in three-quarter view from behind his right shoulder, facing the officer, the armored walls and the ceiling with turret hatches filling the background, the unlit red beacon on the ceiling at the top edge.

CHARACTER 1 (the lobby officer): the lobby officer: a tired, heavyset police officer with a soft build and a slight paunch, round puffy face, one-day stubble, small brown eyes with heavy eyelids and dark circles, short greasy brown hair with a receding hairline, fully clothed in a wrinkled dark navy futuristic tactical police jacket worn completely open with thin plain armor plates and no readable insignia, a stretched black t-shirt with a dried coffee stain on the chest, a loose black belt, wrinkled black cargo trousers and black boots, a blank white ID card clipped crooked to his chest.

CHARACTER 2 (Sunny, real world): Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a faded cheap grey-brown hoodie with the hood down, light grey drawstrings and loose ribbed cuffs gathered at the wrists, loose worn black cloth trousers faded at the knees, low-top grey canvas sneakers with dirty white rubber toe caps and a sole coming loose, heavy dark circles under his eyes, heavy drooping eyelids, sleepy, empty hands.

POSE: the officer slumped in his chair behind the desk, shoulders sagging, eyebrows raised in tired disbelief, mouth slightly open, his left hand hovering just above the red alarm button; the young man standing still and calm in front of the desk, arms hanging at his sides, looking straight at the officer.

BACKGROUND: an empty police station lobby in a futuristic city, walls lined with matte steel armor plates bolted from floor to ceiling, badly hidden turret hatches in the ceiling, a tall grey steel front desk facing the armored entrance doors with a screen terminal and a large red alarm button, a plastic cup of coffee by the terminal, a steel bench bolted to the side wall, scratched grey tile floor worn along the path from the door to the desk, an unlit red beacon on the ceiling, flat white fluorescent light with no shadows, no readable text.

LIGHTING: flat white fluorescent light from above, almost no shadows, cold and clinical; the red beacon still off.

PALETTE: steel (#4A5560); fluorescent white (#E8F0F2); police navy (#1E2A3A); alarm button red (#C4332E), the only saturated color; hoodie grey-brown (#5A524C).

ATMOSPHERE: bored, stale, an empty early-morning lobby.

STYLE: dark cinematic anime, action manhwa style, clean linework, hard shadows.

NEGATIVE: no red light yet, the beacon is off; no readable text, no insignia, no POLICE sign; no weapons drawn; no other people; no warm wood, no sepia tones; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
**Prompt B · Video: se escribe después de aprobar la animática.**
## Prompt previo · las imágenes pendientes
### El vestíbulo vacío
No se adjunta ninguna imagen. Formato horizontal. Cámara desde la puerta blindada hacia el mostrador.
```text
an empty police station lobby in a futuristic city, walls lined with matte steel armor plates bolted from floor to ceiling, badly hidden turret hatches in the ceiling, a tall grey steel front desk facing the armored entrance doors with a screen terminal and a large red alarm button, a plastic cup of coffee by the terminal, a steel bench bolted to the side wall, scratched grey tile floor worn along the path from the door to the desk, an unlit red beacon on the ceiling, flat white fluorescent light with no shadows, no readable text, no people, dark cinematic anime, action manhwa style, clean linework, hard shadows
```
### La hoja del oficial del vestíbulo
Adjunta solo la hoja del policía de pelo gris, **recortada del cuello para abajo**, como modelo de la chaqueta; si va entera, el modelo copia su pelo y su cara. Formato horizontal.
```text
character turnaround sheet, single character only, the lobby officer: a tired, heavyset police officer with a soft build and a slight paunch, round puffy face, one-day stubble, small brown eyes with heavy eyelids and dark circles, short greasy brown hair with a receding hairline, fully clothed in a wrinkled dark navy futuristic tactical police jacket worn completely open with thin plain armor plates and no readable insignia, a stretched black t-shirt with a dried coffee stain on the chest, a loose black belt, wrinkled black cargo trousers and black boots, a blank white ID card clipped crooked to his chest, front view, three-quarter view, side view and back view, full body, slouched posture with sagging shoulders, same outfit in every view, jacket open in every view, hands empty, neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```

Crédito: *Shadow Slave*, de Guiltythree. Cita de la traducción al español de LatamNovels, Vol 01.
