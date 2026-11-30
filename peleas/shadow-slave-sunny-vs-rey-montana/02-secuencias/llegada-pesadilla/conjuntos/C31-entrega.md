# Conjunto 31 · Los ojos
## Ajustes
| Ajuste | Valor |
|---|---|
| Formato | **Horizontal 16:9**, fijado en los ajustes de la herramienta, no solo en el prompt |
| Nota de formato | Formato: horizontal 16:9. Los cortes verticales para TikTok y Shorts se hacen en edición. |
| Qué se genera | **Una sola imagen fija**: el fotograma inicial del plano. No es un video ni una hoja de varias viñetas |
| Imágenes de referencia | Las 2 de la lista de abajo, en ese orden, como referencias de diseño. Ninguna lámina del atlas se sube |
| Modelo | El mismo generador de imágenes con referencias para todos los fotogramas de la escena, para que no cambie el estilo. Si usas Gemini, sube las imágenes en el mismo orden y pon el formato en los ajustes |
| Resolución | La más alta que dé la herramienta; no se recorta después |
| Archivo de salida | `C31-<modelo>-t<n>.png`, por ejemplo `C31-gemini-t1.png`. Junto al archivo, una línea: «Prompt A normal» o «Prompt A variante segura» |
| Después | La imagen pasa la revisión del fotograma antes de que se escriba el video. No generes video con ella todavía |

## Resumen
| Campo | Valor |
|---|---|
| Momento | Novela *Shadow Slave*, de Guiltythree, Vol 01, pág. 17: «finalmente reconoció el lugar del campamento». |
| Antes | El campamento: la hoguera, el círculo y el escurridizo arrastrándose hacia las bayas. |
| Después | El suelo del campamento con los huesos de su sueño bajo la nieve, desaturado y sin fuego: es un recuerdo. |
| Clip | 6 s; se usan 2 s. Horizontal 16:9. En el clip: la mirada perdida en el fuego; luego los ojos se abren del todo y se mueven hacia el suelo de la plataforma, y se quedan quietos. |
| Qué fija esta imagen | El primer plano extremo de los ojos, a medio abrir, con el naranja de la hoguera reflejado. |
## Imágenes que se adjuntan (en este orden)
Lo que sale del Prompt A es la **imagen 1 del clip** (el fotograma inicial). [img:inicial]

1. **Referencia 1 · Expresiones del protagonista**: la cara del protagonista en varios gestos. Solo la cara y el gesto. [img:REF-20]
2. **Referencia 2 · El protagonista encadenado (hoja de vistas)**: solo por la cara: los ojos gris muy oscuro, las cejas, el pelo negro. [img:REF-03]
## Guía de pose del atlas (no se adjunta)
- **L13-G46**: el ángulo: plano detalle. Solo el ángulo. [pose:L13-G46]
## Cómo se usa, paso a paso
1. Pega el **Prompt A** y adjunta, en este orden, la hoja de expresiones del protagonista y la del protagonista encadenado. Formato horizontal 16:9.
2. Revisa la imagen antes de darla por buena:
   - solo se ven los ojos, las cejas y el arranque de la nariz;
   - el naranja de la hoguera se refleja en los ojos, que no brillan por sí solos;
   - los ojos son gris muy oscuro y el pelo negro.
   Si falla algo, repite la imagen.
3. Si la imagen se rechaza por el filtro, usa la **variante segura** del Prompt A.
4. Guarda la buena con su nombre y pásala a revisión del fotograma. El video se escribe después de aprobar la animática.
## Prompt A · Imagen del fotograma inicial
v2 (30 nov 2026): formato horizontal 16:9 (cambia solo el formato; el resto, igual que la v1).
```text
horizontal 16:9 cinematic anime frame, extreme close-up of the eyes, eye level, 100mm lens, a fast push-in in the edit.

SCENE: night in the mountain camp by the bonfire; the slight young man stares into the fire, lost, and is about to recognize this place.

LAYOUT: a band across the middle of the frame from the brows to the top of the cheekbones, both eyes, the bridge of the nose, strands of black hair falling over the brow; everything around them in darkness.

CHARACTER (Sunny, chained, after the whip): Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows; only the eyes and brows in frame.

POSE: eyes half open and unfocused, gazing into the fire just below the camera, the firelight reflected as two small orange points in the very dark grey irises, faint frost on the eyelashes.

LIGHTING: warm orange firelight from below and slightly in front, the top of the frame falling into dark, a faint cold blue-grey edge of reflected snow light on one side.

PALETTE: fire (#E8742A) on the skin and in the eyes; very dark grey irises; black hair (#121218); pale skin; darkness (#07080B).

ATMOSPHERE: only a faint warmth from the distant fire on his face, the cold at his back, sparks blurring past at the edge of the frame.

STYLE: dark cinematic anime, action manhwa style, clean linework, hard shadows.

NEGATIVE: no glowing eyes, no magic light in the eyes beyond the reflection of the fire; no moonlight; no tears; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
### Variante segura
Este plano no tiene riesgo de filtro; la variante es igual, sin la palabra «chained».
```text
horizontal 16:9 cinematic anime frame, extreme close-up of the eyes, eye level, 100mm lens, a fast push-in in the edit.

SCENE: night in the mountain camp by the bonfire; the slight young man stares into the fire, lost, and is about to recognize this place.

LAYOUT: a band across the middle of the frame from the brows to the top of the cheekbones, both eyes, the bridge of the nose, strands of black hair falling over the brow; everything around them in darkness.

CHARACTER (Sunny): Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows; only the eyes and brows in frame.

POSE: eyes half open and unfocused, gazing into the fire just below the camera, the firelight reflected as two small orange points in the very dark grey irises, faint frost on the eyelashes.

LIGHTING: warm orange firelight from below and slightly in front, the top of the frame falling into dark, a faint cold blue-grey edge of reflected snow light on one side.

PALETTE: fire (#E8742A) on the skin and in the eyes; very dark grey irises; black hair (#121218); pale skin; darkness (#07080B).

ATMOSPHERE: only a faint warmth from the distant fire on his face, the cold at his back, sparks blurring past at the edge of the frame.

STYLE: dark cinematic anime, action manhwa style, clean linework, hard shadows.

NEGATIVE: no glowing eyes, no magic light in the eyes beyond the reflection of the fire; no moonlight; no tears; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
**Prompt B · Video: se escribe después de aprobar la animática.**

Crédito: *Shadow Slave*, de Guiltythree. Cita de la traducción al español de LatamNovels, Vol 01.
