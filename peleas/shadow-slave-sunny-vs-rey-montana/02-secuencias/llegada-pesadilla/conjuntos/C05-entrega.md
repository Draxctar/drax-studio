# Conjunto 05 · «No mueras»
## Ajustes
| Ajuste | Valor |
|---|---|
| Formato | **Horizontal 16:9**, fijado en los ajustes de la herramienta, no solo en el prompt |
| Nota de formato | Formato: horizontal 16:9. Los cortes verticales para TikTok y Shorts se hacen en edición. |
| Qué se genera | **Una sola imagen fija**: el fotograma inicial del plano. No es un video ni una hoja de varias viñetas |
| Imágenes de referencia | Las 2 de la lista de abajo, en ese orden, como referencias de diseño. Ninguna lámina del atlas se sube |
| Modelo | El mismo generador de imágenes con referencias para todos los fotogramas de la escena, para que no cambie el estilo. Si usas Gemini, sube las imágenes en el mismo orden y pon el formato en los ajustes |
| Resolución | La más alta que dé la herramienta; no se recorta después |
| Archivo de salida | `C05-<modelo>-t<n>.png`, por ejemplo `C05-gemini-t1.png`. Junto al archivo, una línea: «Prompt A normal» o «Prompt A variante segura» |
| Después | La imagen pasa la revisión del fotograma antes de que se escriba el video. No generes video con ella todavía |

## Resumen
| Campo | Valor |
|---|---|
| Momento | El policía le advierte de que, si muere, abrirá una puerta para que una Criatura de la Pesadilla aparezca en el mundo real, y le pide que no muera. Novela *Shadow Slave*, de Guiltythree, Vol 01, pág. 9: «por favor, no mueras, Sunless». Segunda toma del plano. |
| Antes | El mismo policía aprieta la correa, se levanta y mira el reloj; la cámara ha empujado hasta el primer plano. |
| Después | El protagonista, atado, en primer plano, lucha por no dormirse y la sala se oscurece desde los bordes. |
| Clip | 6 s; se usan 4 s. Horizontal 16:9. En el clip: se inclina, la cara entra en la luz cenital, habla bajo y despacio sin gestos y parpadea una vez; la boca se mueve poco, porque la voz va en edición. |
| Qué fija esta imagen | El primer plano del policía inclinado hacia la derecha de cuadro, la luz cenital dura en la cara y los ojos gris acero. |
## Imágenes que se adjuntan (en este orden)
Lo que sale del Prompt A es la **imagen 1 del clip** (el fotograma inicial). [img:inicial]

1. **Referencia 1 · Imagen 2 · El policía de pelo gris, hoja de vistas**: la cara curtida, los ojos gris acero, el pelo gris corto y la chaqueta azul noche. La IA debe copiar la cara y el pelo exactos. [img:REF-39]
2. **Referencia 2 · Imagen 3 · La sala blindada**: solo como fondo desenfocado: placas de acero y luz fría. [img:REF-44]
## Guía de pose del atlas (no se adjunta)
- **L06-E03**: la mirada lateral con la boca cerrada. Solo el gesto; la cara es la de la referencia 1. [pose:L06-E03]
- **L06-E06**: la cara curtida con los ojos severos. Solo el gesto. [pose:L06-E06]
## Cómo se usa, paso a paso
1. Pega el **Prompt A** y adjunta, en este orden, la hoja del policía de pelo gris y la de la sala blindada. Formato horizontal 16:9.
2. Revisa la imagen antes de darla por buena:
   - la cara, el pelo gris y los ojos son los de la referencia 1;
   - mira hacia la derecha de cuadro, hacia abajo;
   - la boca está cerrada; no grita ni gesticula;
   - sin luz roja, sin insignias.
   Si falla algo, repite la imagen.
3. Si la imagen se rechaza por el filtro, usa la **variante segura** del Prompt A.
4. Guarda la buena con su nombre y pásala a revisión del fotograma. El video se escribe después de aprobar la animática.
## Prompt A · Imagen del fotograma inicial
v2 (30 nov 2026): formato horizontal 16:9 (cambia solo el formato; el resto, igual que la v1).
```text
horizontal 16:9 cinematic anime frame, close-up at eye level, head and shoulders, 85mm lens, shallow depth of field, a slow push-in continues in the edit.

SCENE: the underground armored room; the grey-haired police officer leans over the strapped-in young man, who is off screen to frame right, and is about to tell him quietly not to die, because if he dies he will open a door for a Nightmare Creature into the real world.

LAYOUT: the officer's face in the left two thirds of the frame, three-quarter view turned toward frame right, eyes on the young man below and to the right off screen; the steel-plated wall far behind, fully out of focus.

CHARACTER (grey-haired police officer): a grey-haired police officer: weathered lined face, stern steel-grey eyes, short grey hair, fully clothed in a dark navy futuristic tactical police jacket with thin armor plates and no readable insignia, black trousers and boots.

POSE: leaning forward and down toward frame right, head tilted slightly, shoulders lowered, mouth closed and still, a sideways look full of tired gravity, severe steel-grey eyes, deep lines around the eyes and mouth, no gesture with the hands.

BACKGROUND: the armored room behind him: steel-plated walls in dim shadow and a soft out-of-focus glow from the overhead light, cold steel-blue tones, no red light.

LIGHTING: the harsh overhead light falling on his face as he leans into it, strong top light on his forehead, nose and cheekbones, the eye sockets in soft shadow but the steel-grey eyes catching a small highlight, the background falling into dark.

PALETTE: police navy (#1E2A3A); steel (#4A5560); deep shadow (#14181E); grey hair; weathered skin; cold overall.

ATMOSPHERE: intimate, quiet, grave.

STYLE: dark cinematic anime, action manhwa style, clean linework, hard shadows.

NEGATIVE: no open shouting mouth, no hands raised; no insignia, no POLICE lettering, no helmet; no red light; no second face in frame; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
### Variante segura
Quita la frase de la advertencia (morir, criatura). El resto, igual.
```text
horizontal 16:9 cinematic anime frame, close-up at eye level, head and shoulders, 85mm lens, shallow depth of field, a slow push-in continues in the edit.

SCENE: the underground armored room; the grey-haired police officer leans over the young man in the reclined chair, who is off screen to frame right and is about to speak to him quietly.

LAYOUT: the officer's face in the left two thirds of the frame, three-quarter view turned toward frame right, eyes on the young man below and to the right off screen; the steel-plated wall far behind, fully out of focus.

CHARACTER (grey-haired police officer): a grey-haired police officer: weathered lined face, stern steel-grey eyes, short grey hair, fully clothed in a dark navy futuristic tactical police jacket with thin armor plates and no readable insignia, black trousers and boots.

POSE: leaning forward and down toward frame right, head tilted slightly, shoulders lowered, mouth closed and still, a sideways look full of tired gravity, severe steel-grey eyes, deep lines around the eyes and mouth, no gesture with the hands.

BACKGROUND: the armored room behind him: steel-plated walls in dim shadow and a soft out-of-focus glow from the overhead light, cold steel-blue tones, no red light.

LIGHTING: the harsh overhead light falling on his face as he leans into it, strong top light on his forehead, nose and cheekbones, the eye sockets in soft shadow but the steel-grey eyes catching a small highlight, the background falling into dark.

PALETTE: police navy (#1E2A3A); steel (#4A5560); deep shadow (#14181E); grey hair; weathered skin; cold overall.

ATMOSPHERE: intimate, quiet, grave.

STYLE: dark cinematic anime, action manhwa style, clean linework, hard shadows.

NEGATIVE: no open shouting mouth, no hands raised; no insignia, no POLICE lettering, no helmet; no red light; no second face in frame; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
**Prompt B · Video: se escribe después de aprobar la animática.**

Crédito: *Shadow Slave*, de Guiltythree. Cita de la traducción al español de LatamNovels, Vol 01.
