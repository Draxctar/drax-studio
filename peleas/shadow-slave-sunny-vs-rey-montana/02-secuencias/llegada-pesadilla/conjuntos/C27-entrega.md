# Conjunto 27 · El juramento · opcional
## Ajustes
| Ajuste | Valor |
|---|---|
| Formato | **Horizontal 16:9**, fijado en los ajustes de la herramienta, no solo en el prompt |
| Nota de formato | Formato: horizontal 16:9. Los cortes verticales para TikTok y Shorts se hacen en edición. |
| Qué se genera | **Una sola imagen fija**: el fotograma inicial del plano. No es un video ni una hoja de varias viñetas |
| Imágenes de referencia | Las 2 de la lista de abajo, en ese orden, como referencias de diseño. Ninguna lámina del atlas se sube |
| Modelo | El mismo generador de imágenes con referencias para todos los fotogramas de la escena, para que no cambie el estilo. Si usas Gemini, sube las imágenes en el mismo orden y pon el formato en los ajustes |
| Resolución | La más alta que dé la herramienta; no se recorta después |
| Archivo de salida | `C27-<modelo>-t<n>.png`, por ejemplo `C27-gemini-t1.png`. Junto al archivo, una línea: «Prompt A normal» o «Prompt A variante segura» |
| Después | La imagen pasa la revisión del fotograma antes de que se escriba el video. No generes video con ella todavía |

## Resumen
| Campo | Valor |
|---|---|
| Momento | Novela *Shadow Slave*, de Guiltythree, Vol 01, pág. 14: «No sé cómo, pero veré cómo mueres primero. […] Y a ti, segundo.» Lo jura en silencio. **Es una toma opcional.** |
| Antes | El regaño: el veterano restalla el látigo en el aire y los dos jinetes se alejan. |
| Después | El anochecer: la luz se apaga tras la montaña y la caravana se para. |
| Clip | 6 s; se usan 3 s. Horizontal 16:9. En el clip: la mirada sigue a los jinetes, la mandíbula se aprieta y el viento le mueve el pelo. |
| Qué fija esta imagen | El primer plano con la cabeza algo baja y la mirada dura al frente, hacia la derecha de cuadro. |
## Imágenes que se adjuntan (en este orden)
Lo que sale del Prompt A es la **imagen 1 del clip** (el fotograma inicial). [img:inicial]

1. **Referencia 1 · El protagonista encadenado, con la espalda abierta (hoja de vistas)**: el joven flaco y pálido con la túnica gris ceniza ya abierta en diagonal por detrás. La IA debe copiar la cara, el pelo negro, la ropa y el rasgón de la espalda. [img:REF-03]
2. **Referencia 2 · Expresiones del protagonista**: la cara del protagonista en varios gestos. Solo la cara y el gesto. [img:REF-20]
## Guía de pose del atlas (no se adjunta)
- **L01-E06**: la cabeza baja con la mirada al frente: desconfiado. Solo el gesto; la cara es la de la referencia 1. [pose:L01-E06]
## Cómo se usa, paso a paso
1. Pega el **Prompt A** y adjunta, en este orden, la hoja del protagonista con la espalda abierta y la de sus expresiones. Formato horizontal 16:9.
2. Revisa la imagen antes de darla por buena:
   - la cara y el pelo negro son los de la referencia 1;
   - mira al frente, hacia la derecha de cuadro, con la mandíbula apretada;
   - no llora ni abre la boca.
   Si falla algo, repite la imagen.
3. Si la imagen se rechaza por el filtro, usa la **variante segura** del Prompt A.
4. Guarda la buena con su nombre y pásala a revisión del fotograma. El video se escribe después de aprobar la animática.
## Prompt A · Imagen del fotograma inicial
v2 (30 nov 2026): formato horizontal 16:9 (cambia solo el formato; el resto, igual que la v1).
```text
horizontal 16:9 cinematic anime frame, close-up at eye level, head and shoulders, 85mm lens, a slow push-in in the edit.

SCENE: late afternoon during the march; the slight young man, the back of his tunic torn open, watches the two riders move away up the column and silently swears to himself that he will see them both die, the veteran officer first.

LAYOUT: his face in the center of the frame, three-quarter view turned toward frame right, where the riders went; his hunched shoulders and the ragged collar at the bottom edge; the grey sky and the dark rock wall out of focus behind.

CHARACTER (Sunny, chained, after the whip): Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally with dark stains, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles, shivering, cracked lips, reddened nose and ears from the cold, hunched shoulders, fine frost in his black hair, visible breath, chafed red skin at the edge of the iron shackles; only the head and shoulders.

POSE: head slightly lowered, eyes raised and fixed straight ahead toward frame right, a hard distrustful stare, jaw clenched, lips pressed thin, the wind moving his black hair across his brow, his breath steaming.

BACKGROUND: the overcast steel-grey sky and the edge of the black rock wall, far out of focus.

LIGHTING: soft cold diffuse daylight from an overcast steel-grey sky in the late afternoon, coming from the abyss side, the low sun hidden behind the ridge, no direct sun, no hard cast shadows, low contrast, the rock wall darker, every face and every piece of cloth still readable.

PALETTE: overcast sky (#7A828C); black hair (#121218); pale skin, cold-reddened nose; tunic ash grey (#4A4A50).

ATMOSPHERE: fierce cutting mountain wind, snow blowing sideways across the frame in fine streaks, visible breath, a bitter abnormal cold.

STYLE: dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows.

NEGATIVE: no tears, no open mouth; no glowing eyes; no moon, no stars, no night sky, no sunset colors, no blue sky, no visible sun, no sun disc; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
### Variante segura
Quita la frase del juramento de muerte. El resto, igual.
```text
horizontal 16:9 cinematic anime frame, close-up at eye level, head and shoulders, 85mm lens, a slow push-in in the edit.

SCENE: late afternoon during the march; the slight young man, watches the two riders move away up the column with a silent cold resolve.

LAYOUT: his face in the center of the frame, three-quarter view turned toward frame right, where the riders went; his hunched shoulders and the ragged collar at the bottom edge; the grey sky and the dark rock wall out of focus behind.

CHARACTER (Sunny, chained, after the whip): Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey coarse wool tunic with sleeves torn above the elbows, the back of the tunic torn diagonally, loose ragged dark grey trousers to the ankles, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles, shivering, cracked lips, reddened nose and ears from the cold, hunched shoulders, fine frost in his black hair, visible breath, chafed red skin at the edge of the iron shackles; only the head and shoulders.

POSE: head slightly lowered, eyes raised and fixed straight ahead toward frame right, a hard distrustful stare, jaw clenched, lips pressed thin, the wind moving his black hair across his brow, his breath steaming.

BACKGROUND: the overcast steel-grey sky and the edge of the black rock wall, far out of focus.

LIGHTING: soft cold diffuse daylight from an overcast steel-grey sky in the late afternoon, coming from the abyss side, the low sun hidden behind the ridge, no direct sun, no hard cast shadows, low contrast, the rock wall darker, every face and every piece of cloth still readable.

PALETTE: overcast sky (#7A828C); black hair (#121218); pale skin, cold-reddened nose; tunic ash grey (#4A4A50).

ATMOSPHERE: fierce cutting mountain wind, snow blowing sideways across the frame in fine streaks, visible breath, a bitter abnormal cold.

STYLE: dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows.

NEGATIVE: no tears, no open mouth; no glowing eyes; no moon, no stars, no night sky, no sunset colors, no blue sky, no visible sun, no sun disc; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
**Prompt B · Video: se escribe después de aprobar la animática.**

Crédito: *Shadow Slave*, de Guiltythree. Cita de la traducción al español de LatamNovels, Vol 01.
