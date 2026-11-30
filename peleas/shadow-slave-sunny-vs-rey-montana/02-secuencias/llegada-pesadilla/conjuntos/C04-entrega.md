# Conjunto 04 · Las correas y el reloj
## Ajustes
| Ajuste | Valor |
|---|---|
| Formato | **Horizontal 16:9**, fijado en los ajustes de la herramienta, no solo en el prompt |
| Nota de formato | Formato: horizontal 16:9. Los cortes verticales para TikTok y Shorts se hacen en edición. |
| Qué se genera | **Una sola imagen fija**: el fotograma inicial del plano. No es un video ni una hoja de varias viñetas |
| Imágenes de referencia | Las 3 de la lista de abajo, en ese orden, como referencias de diseño. Ninguna lámina del atlas se sube |
| Motor del fotograma | GPT Image 2.6 en Higgsfield, modo Unlimited · calidad Medium · 2K · 16:9 |
| Resolución | La más alta que dé la herramienta; no se recorta después |
| Archivo de salida | `C04-<modelo>-t<n>.png`, por ejemplo `C04-gpt-image-t1.png`. Junto al archivo, una línea: «Prompt A normal» o «Prompt A variante segura» |
| Después | La imagen pasa la revisión del fotograma antes de que se escriba el video. No generes video con ella todavía |

## Resumen
| Campo | Valor |
|---|---|
| Momento | El policía de pelo gris revisa las ataduras y mira rápidamente su reloj de pulsera. Novela *Shadow Slave*, de Guiltythree, Vol 01, pág. 8: «después de revisar las ataduras», «miró rápidamente su reloj de pulsera». Es la primera de dos tomas del mismo plano. |
| Antes | La puerta redonda se abre y el policía entra por la izquierda de cuadro. |
| Después | La segunda toma del plano: el policía, en primer plano, se inclina hacia el protagonista y le habla bajo («No mueras»). Esta toma termina en primer plano para que la siguiente empiece ahí. |
| Clip | 6 s; se usan 4 s. Horizontal 16:9. En el clip: aprieta la correa, se levanta, gira la muñeca y mira el reloj; la cámara empuja despacio. |
| Qué fija esta imagen | El policía de rodillas junto a la silla, las dos manos en la correa de la muñeca del protagonista, el reloj de acero a la vista y media cara en sombra. |
## Imágenes que se adjuntan (en este orden)
Lo que sale del Prompt A es la **imagen 1 del clip** (el fotograma inicial). [img:inicial]

1. **Referencia 1 · Imagen 2 · El policía de pelo gris, hoja de vistas**: el policía curtido con el pelo gris corto, los ojos gris acero, la chaqueta táctica azul noche con placas finas y sin insignias, y el reloj de eslabones de acero. La IA debe copiar la cara, el pelo, el uniforme y el reloj. [img:REF-39]
2. **Referencia 2 · Imagen 3 · La sala blindada**: las paredes de placas de acero y la silla reclinada. Solo el fondo; la colchoneta es negra. [img:REF-44]
3. **Referencia 3 · Imagen 4 · El protagonista en el mundo real, hoja de vistas**: solo por el puño de la sudadera gris parda y la mano pálida que asoman en el borde. [img:REF-42]
## Guía de pose del atlas (no se adjunta)
- **L06-P01**: de rodillas junto a una silla, revisando algo con las dos manos. Solo la pose; sin chaleco, rifle ni abrigo largo. [pose:L06-P01]
- **L06-E01**: el ceño marcado. Solo el gesto; la cara es la de la referencia 1. [pose:L06-E01]
- **L10-O86**: el reloj analógico de esfera clara. La correa de la lámina es de cuero: aquí es de eslabones de acero, como en la referencia 1. [pose:L10-O86]
- **L10-O91**: la esfera clara del reloj, de cerca. [pose:L10-O91]
- **L06-P02**: el gesto de mirar el reloj. Es para el final del video, no para esta imagen. [pose:L06-P02]
## Cómo se usa, paso a paso
1. Pega el **Prompt A** y adjunta, en este orden, la hoja del policía de pelo gris, la de la sala blindada y la del protagonista en el mundo real. Formato horizontal 16:9.
2. Revisa la imagen antes de darla por buena:
   - el policía está de rodillas, con las dos manos en la correa;
   - lleva la chaqueta azul noche de la referencia 1, sin chaleco, rifle ni abrigo, y el reloj es de acero;
   - del protagonista solo se ven la mano y la muñeca;
   - no hay luz roja ni texto.
   Si falla algo, repite la imagen.
3. Si la imagen se rechaza por el filtro, usa la **variante segura** del Prompt A.
4. Guarda la buena con su nombre y pásala a revisión del fotograma. El video se escribe después de aprobar la animática.
## Prompt A · Imagen del fotograma inicial
v3 (30 nov 2026): la silla pequeña es de polímero gris acero claro de una pieza, sin la puerta de bóveda en el fondo y con el negativo de puerta y sillas. Con este prompt Luis aprobó el fotograma inicial (30 nov 2026). v2 (30 nov 2026): formato horizontal 16:9 (cambia solo el formato; el resto, igual que la v1).
```text
horizontal 16:9 cinematic anime frame, medium shot at eye level of a man kneeling beside a reclined chair, 50mm lens, a slow push-in will follow in the edit.

SCENE: the underground armored room; the grey-haired police officer who has just come in kneels beside the reclined restraint chair and checks the strap on the strapped-in young man's wrist before the young man falls asleep.

LAYOUT: the officer in the center, kneeling on one knee beside the chair, seen in three-quarter view facing frame right; the edge of the reclined chair along the right side of the frame with the young man's forearm and wrist in the black padded strap entering from the right edge, only his hand and wrist visible; the dim armored wall behind the officer.

CHARACTER (grey-haired police officer): a grey-haired police officer: weathered lined face, stern steel-grey eyes, short grey hair, fully clothed in a dark navy futuristic tactical police jacket with thin armor plates and no readable insignia, black trousers and boots, a steel link wristwatch with a pale dial on his left wrist.

SECOND FIGURE (only a hand in frame): a slender pale wrist and hand at the right edge in the loose ribbed grey-brown cuff of a cheap hoodie, held down by a black padded strap with a metal buckle on the black vinyl armrest.

POSE: kneeling on his right knee, back straight, both hands on the strap at the young man's wrist, pulling the buckle tight with a short firm tug, his left wrist turned so the steel watch catches the light, his head bent toward the strap, a deep frown, his weathered face half in shadow.

BACKGROUND: an empty underground armored room with steel-plated walls and an armored ceiling with beams, a bulky reclined restraint chair like a hospital bed with black cracked vinyl padding, black straps with metal buckles and thick cables, a cheap one-piece molded chair of matte light steel-grey polymer beside it, seat, back and closed base formed as one continuous rounded shell, no separate legs, under one harsh overhead light, the walls in dim shadow, cold steel-blue tones, no red light; only the steel-plated wall and part of the reclined chair are in frame, out of focus behind him.

LIGHTING: the harsh overhead light from above and slightly behind the chair, cutting across the officer so that half of his face is in shadow, a cold highlight on his grey hair and on the steel watch, the wall in dim shadow; no red light.

PALETTE: police navy (#1E2A3A); steel (#4A5560); deep shadow (#14181E); black vinyl and straps; grey hair; cold overall.

ATMOSPHERE: quiet, methodical, the hum of the armored room.

STYLE: dark cinematic anime, action manhwa style, clean linework, hard shadows.

NEGATIVE: no tactical vest, no rifle, no long coat, no sidearm, no POLICE lettering, no insignia; no leather watch strap, the strap is steel links; no red light; no face of the strapped man in frame; no vault door in frame, no extra chairs, no plastic chair; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
### Variante segura
Cambia «restraint chair» por silla médica y la correa ya no «sujeta» la muñeca. El resto, igual.
```text
horizontal 16:9 cinematic anime frame, medium shot at eye level of a man kneeling beside a reclined chair, 50mm lens, a slow push-in will follow in the edit.

SCENE: the underground armored room; the grey-haired police officer who has just come in kneels beside the reclined reclined medical chair and checks the strap on the young man's wrist before the young man falls asleep.

LAYOUT: the officer in the center, kneeling on one knee beside the chair, seen in three-quarter view facing frame right; the edge of the reclined chair along the right side of the frame with the young man's forearm and wrist in the black padded strap entering from the right edge, only his hand and wrist visible; the dim armored wall behind the officer.

CHARACTER (grey-haired police officer): a grey-haired police officer: weathered lined face, stern steel-grey eyes, short grey hair, fully clothed in a dark navy futuristic tactical police jacket with thin armor plates and no readable insignia, black trousers and boots, a steel link wristwatch with a pale dial on his left wrist.

SECOND FIGURE (only a hand in frame): a slender pale wrist and hand at the right edge in the loose ribbed grey-brown cuff of a cheap hoodie, resting under a black padded strap with a metal buckle on the black vinyl armrest.

POSE: kneeling on his right knee, back straight, both hands on the strap at the young man's wrist, pulling the buckle tight with a short firm tug, his left wrist turned so the steel watch catches the light, his head bent toward the strap, a deep frown, his weathered face half in shadow.

BACKGROUND: an empty underground armored room with steel-plated walls and an armored ceiling with beams, a bulky reclined medical chair like a hospital bed with black cracked vinyl padding, black straps with metal buckles and thick cables, a cheap one-piece molded chair of matte light steel-grey polymer beside it, seat, back and closed base formed as one continuous rounded shell, no separate legs, under one harsh overhead light, the walls in dim shadow, cold steel-blue tones, no red light; only the steel-plated wall and part of the reclined chair are in frame, out of focus behind him.

LIGHTING: the harsh overhead light from above and slightly behind the chair, cutting across the officer so that half of his face is in shadow, a cold highlight on his grey hair and on the steel watch, the wall in dim shadow; no red light.

PALETTE: police navy (#1E2A3A); steel (#4A5560); deep shadow (#14181E); black vinyl and straps; grey hair; cold overall.

ATMOSPHERE: quiet, methodical, the hum of the armored room.

STYLE: dark cinematic anime, action manhwa style, clean linework, hard shadows.

NEGATIVE: no tactical vest, no rifle, no long coat, no sidearm, no POLICE lettering, no insignia; no leather watch strap, the strap is steel links; no red light; no face of the strapped man in frame; no vault door in frame, no extra chairs, no plastic chair; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
**Prompt B · Video: se escribe después de aprobar la animática.**

Crédito: *Shadow Slave*, de Guiltythree. Cita de la traducción al español de LatamNovels, Vol 01.
