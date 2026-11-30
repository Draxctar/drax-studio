# Conjunto 11 · Los siglos: aparecen los huesos
## Ajustes
| Ajuste | Valor |
|---|---|
| Formato | **Horizontal 16:9**, fijado en los ajustes de la herramienta, no solo en el prompt |
| Nota de formato | Formato: horizontal 16:9. Los cortes verticales para TikTok y Shorts se hacen en edición. |
| Qué se genera | **Una sola imagen fija**: el fotograma inicial del plano. No es un video ni una hoja de varias viñetas |
| Imágenes de referencia | Las 3 de la lista de abajo, en ese orden, como referencias de diseño. Ninguna lámina del atlas se sube |
| Modelo | El mismo generador de imágenes con referencias para todos los fotogramas de la escena, para que no cambie el estilo. Si usas Gemini, sube las imágenes en el mismo orden y pon el formato en los ajustes |
| Resolución | La más alta que dé la herramienta; no se recorta después |
| Archivo de salida | `C11-<modelo>-t<n>.png`, por ejemplo `C11-gemini-t1.png`. Junto al archivo, una línea: «Prompt A normal» o «Prompt A variante segura» |
| Después | La imagen pasa la revisión del fotograma antes de que se escriba el video. No generes video con ella todavía |

## Resumen
| Campo | Valor |
|---|---|
| Momento | En el sueño pasan en un instante cientos de años; la nieve se retira y deja al descubierto el viejo camino. Novela *Shadow Slave*, de Guiltythree, Vol 01, pág. 11: «Escalofríos recorrieron la espalda de Sunny al notar huesos humanos esparcidos por el suelo». Este conjunto lleva **dos imágenes**: el fotograma inicial (el camino cubierto de nieve) y el final (los huesos al descubierto). |
| Antes | El camino bajo la luna llena, con el mismo encuadre fijo. Entre los dos, el editor pone un parpadeo de días y noches (el tiempo al revés). |
| Después | Los huesos se deshacen y en su lugar se levanta una fila de siluetas oscuras que baja de espaldas hacia cámara (un fundido del editor entre el último cuadro de este clip y el primero del siguiente). |
| Clip | 6 s; se usan del 1,5 al 5,5 s. Horizontal 16:9. En el clip: la nieve se encoge hacia los bordes del camino en oleadas rápidas, asoman las losas y los huesos, y queda quieto con un polvo de escarcha. La cámara no se mueve ni un píxel. |
| Qué fija esta imagen | Fotograma inicial: el mismo cuadro del camino bajo la luna, de día gris y cubierto de nieve. Fotograma final: el mismo cuadro con las losas y los huesos al descubierto. El final se vuelve a usar al final de la llegada, cuando el protagonista reconoce el lugar. |
## Imágenes que se adjuntan (en este orden)
Lo que sale del Prompt A es la **imagen 1 del clip** (el fotograma inicial). [img:inicial]

1. **Referencia 1 · El camino de noche, fondo limpio**: solo por el encuadre, las losas y la geografía (pared a la derecha, abismo a la izquierda, sin pretil). Su luz de luna **no vale**: adjúntalo recortado sin el cielo si la luna se cuela. [img:REF-45]
2. **Referencia 2 · La montaña negra de día gris**: solo por la luz: cielo blanco grisáceo plano, sin sol directo, sin sombras duras. [img:REF-47]
3. **Referencia 3 · Los huesos en el camino**: las losas al descubierto con huesos grises, limpios y viejos, esparcidos y medio hundidos entre ellas, nunca amontonados y sin cráneos de frente. **Solo para el fotograma final**: en el inicial no se adjunta. **Pendiente de generar: se genera antes con su propio prompt** (ver «Prompt previo», al final). [img:REF-76]

Además, adjunta como primera imagen el **fotograma inicial aprobado del camino bajo la luna**, para que el encuadre sea idéntico (así son cuatro). En el fotograma final, adjunta también el fotograma inicial aprobado de este conjunto.
## Guía de pose del atlas (no se adjunta)
- **L12-O06**: las losas grandes e irregulares que asoman entre la nieve. Solo como lectura del suelo, para el fotograma final. [pose:L12-O06]
## Cómo se usa, paso a paso
1. Si alguna imagen de la lista está pendiente, genérala antes con su **Prompt previo** (al final) y espera a que se apruebe. Sin ella no se genera este fotograma.
2. Pega el **Prompt A** y adjunta, en este orden, el fotograma inicial aprobado del camino bajo la luna, la hoja del camino de noche (recortada sin cielo) y la de la montaña de día gris; para el fotograma final, el Prompt A2 con el fotograma inicial aprobado de este conjunto, la hoja del camino de noche recortada y la de los huesos. Formato horizontal 16:9.
3. Revisa la imagen antes de darla por buena:
   - el encuadre es idéntico al del camino bajo la luna: pared a la derecha, abismo a la izquierda, cumbre arriba en el centro;
   - no hay luna, ni estrellas, ni sol: luz gris plana;
   - en el inicial, la nieve lo tapa todo y no se ve ningún hueso;
   - en el final, los huesos están esparcidos y medio hundidos, sin montones y sin cráneos de frente;
   - no hay nadie en cuadro.
   Si falla algo, repite la imagen.
4. Si la imagen se rechaza por el filtro, usa la **variante segura** del Prompt A.
5. Guarda la buena con su nombre y pásala a revisión del fotograma. El video se escribe después de aprobar la animática.
## Prompt A · Imagen del fotograma inicial
v1 (30 nov 2026).
```text
horizontal 16:9 cinematic anime frame, locked-off wide shot looking uphill along the road at eye level, slightly tilted up toward the summit, 24mm lens; the sheer black rock wall on the right, the open edge of the abyss on the left, the road climbing through the center toward the mountain; exactly the same framing as the moonlit shot of this road, only the light and the snow change.

SCENE: a dream, centuries later in an instant: the same empty ancient road on the lone black mountain, now in flat cold grey daylight, completely buried under smooth deep snow; nothing is visible on it yet; in a moment the snow will drain away like a receding tide.

LAYOUT: the same composition as the moonlit road: the road climbing straight ahead from the bottom of the frame, a smooth thick blanket of untouched snow covering the flagstones so only the faint shapes of the largest stones show as gentle bumps, the sheer black rock wall along the right edge, the open edge of the abyss on the left, the jagged black summit with its crooked horn-like peak and three smaller teeth at the top center.

ROAD: an empty ancient road paved with large irregular worn grey flagstones, climbing a black mountainside, seen looking uphill: a sheer black rock wall on the right and a bottomless black abyss on the left, the abyss edge completely open with no railing, no parapet and no low wall, a few plain weathered half-fallen stone markers without carvings at the edge, flat cold grey daylight with no direct sun, still air, no moon, no stars, the road completely covered in smooth deep snow.

MOUNTAIN: the same lone jagged black mountain, a sharp crooked main peak curving to the right like a horn with three smaller teeth along the right ridge, black basalt streaked with ice and snow, under a flat white-grey sky.

LIGHTING: flat cold grey daylight with no direct sun and no visible light source, no hard shadows, low contrast, the snow a pale even grey, the rock wall and the summit near-black.

PALETTE: grey day (#A7AEB5); snow pale grey; flagstones (#5E6268) barely showing; rock near-black (#1A1C22); no warm color, no moon blue.

ATMOSPHERE: still air, no wind, no snow falling, a frozen silence.

STYLE: dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows.

NEGATIVE: no moon, no stars, no night, no sun disc, no blue sky; no people, no figures, no footprints; no bones visible yet; no railing, no parapet; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
### Variante segura
El inicial no tiene riesgo de filtro; la variante solo quita la palabra «dream».
```text
horizontal 16:9 cinematic anime frame, locked-off wide shot looking uphill along the road at eye level, slightly tilted up toward the summit, 24mm lens; the sheer black rock wall on the right, the open edge of the abyss on the left, the road climbing through the center toward the mountain; exactly the same framing as the moonlit shot of this road, only the light and the snow change.

SCENE: centuries later in an instant: the same empty ancient road on the lone black mountain, now in flat cold grey daylight, completely buried under smooth deep snow; nothing is visible on it yet; in a moment the snow will drain away like a receding tide.

LAYOUT: the same composition as the moonlit road: the road climbing straight ahead from the bottom of the frame, a smooth thick blanket of untouched snow covering the flagstones so only the faint shapes of the largest stones show as gentle bumps, the sheer black rock wall along the right edge, the open edge of the abyss on the left, the jagged black summit with its crooked horn-like peak and three smaller teeth at the top center.

ROAD: an empty ancient road paved with large irregular worn grey flagstones, climbing a black mountainside, seen looking uphill: a sheer black rock wall on the right and a bottomless black abyss on the left, the abyss edge completely open with no railing, no parapet and no low wall, a few plain weathered half-fallen stone markers without carvings at the edge, flat cold grey daylight with no direct sun, still air, no moon, no stars, the road completely covered in smooth deep snow.

MOUNTAIN: the same lone jagged black mountain, a sharp crooked main peak curving to the right like a horn with three smaller teeth along the right ridge, black basalt streaked with ice and snow, under a flat white-grey sky.

LIGHTING: flat cold grey daylight with no direct sun and no visible light source, no hard shadows, low contrast, the snow a pale even grey, the rock wall and the summit near-black.

PALETTE: grey day (#A7AEB5); snow pale grey; flagstones (#5E6268) barely showing; rock near-black (#1A1C22); no warm color, no moon blue.

ATMOSPHERE: still air, no wind, no snow falling, a frozen silence.

STYLE: dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows.

NEGATIVE: no moon, no stars, no night, no sun disc, no blue sky; no people, no figures, no footprints; no bones visible yet; no railing, no parapet; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
## Prompt A2 · Imagen del fotograma final
v1 (30 nov 2026).
```text
horizontal 16:9 cinematic anime frame, locked-off wide shot looking uphill along the road at eye level, slightly tilted up toward the summit, 24mm lens; the sheer black rock wall on the right, the open edge of the abyss on the left, the road climbing through the center toward the mountain; exactly the same framing as the snow-covered grey-day shot of this road.

SCENE: a dream: the snow has drained off the ancient road, and the worn flagstones lie bare under a flat grey sky with ancient clean weathered grey bones scattered across them, half sunk between the stones; it is the end of centuries passing in an instant.

LAYOUT: the same composition: the bare road of large irregular worn grey flagstones climbing straight ahead from the bottom of the frame, a few thin strips of leftover snow only in the joints and against the foot of the rock wall, ancient grey bones scattered thinly across the stones from the foreground to the middle ground, ribs and long bones lying flat and half sunk between the flagstones, never piled up, none of them close to the lens, the sheer black rock wall on the right, the open edge of the abyss on the left, the summit at the top center.

ROAD: an empty ancient road paved with large irregular worn grey flagstones, climbing a black mountainside, seen looking uphill: a sheer black rock wall on the right and a bottomless black abyss on the left, the abyss edge completely open with no railing, no parapet and no low wall, a few plain weathered half-fallen stone markers without carvings at the edge, flat cold grey daylight with no direct sun, still air, no moon, no stars, the flagstones bared of snow with ancient clean weathered grey bones scattered thinly across them.

MOUNTAIN: the same lone jagged black mountain with its crooked horn-like peak and three smaller teeth on the right ridge, under a flat white-grey sky.

LIGHTING: flat cold grey daylight with no direct sun, no hard shadows, low contrast, the bones a dull pale grey that does not glow.

PALETTE: grey day (#A7AEB5); bones (#A39E93); flagstones (#5E6268); rock near-black (#1A1C22); muted and cold.

ATMOSPHERE: still air, a faint drift of frost dust between the stones, silence.

STYLE: dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows.

NEGATIVE: no skulls facing the camera, no piles of bones, no flesh, nothing graphic; no moon, no night, no sun disc; no people, no figures; no railing, no parapet; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
### Variante segura
Cambia los huesos por fragmentos de hueso «como madera de deriva». Úsala si el filtro rechaza la normal.
```text
horizontal 16:9 cinematic anime frame, locked-off wide shot looking uphill along the road at eye level, slightly tilted up toward the summit, 24mm lens; the sheer black rock wall on the right, the open edge of the abyss on the left, the road climbing through the center toward the mountain; exactly the same framing as the snow-covered grey-day shot of this road.

SCENE: a dream: the snow has drained off the ancient road, and the worn flagstones lie bare under a flat grey sky with pale weathered bone fragments like weathered driftwood scattered across them, half sunk between the stones; it is the end of centuries passing in an instant.

LAYOUT: the same composition: the bare road of large irregular worn grey flagstones climbing straight ahead from the bottom of the frame, a few thin strips of leftover snow only in the joints and against the foot of the rock wall, ancient grey bones scattered thinly across the stones from the foreground to the middle ground, the fragments lying flat and half sunk between the flagstones, never piled up, none of them close to the lens, the sheer black rock wall on the right, the open edge of the abyss on the left, the summit at the top center.

ROAD: an empty ancient road paved with large irregular worn grey flagstones, climbing a black mountainside, seen looking uphill: a sheer black rock wall on the right and a bottomless black abyss on the left, the abyss edge completely open with no railing, no parapet and no low wall, a few plain weathered half-fallen stone markers without carvings at the edge, flat cold grey daylight with no direct sun, still air, no moon, no stars, the flagstones bared of snow with pale weathered bone fragments like weathered driftwood scattered thinly across them.

MOUNTAIN: the same lone jagged black mountain with its crooked horn-like peak and three smaller teeth on the right ridge, under a flat white-grey sky.

LIGHTING: flat cold grey daylight with no direct sun, no hard shadows, low contrast, the fragments a dull pale grey that does not glow.

PALETTE: grey day (#A7AEB5); pale fragments (#A39E93); flagstones (#5E6268); rock near-black (#1A1C22); muted and cold.

ATMOSPHERE: still air, a faint drift of frost dust between the stones, silence.

STYLE: dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows.

NEGATIVE: nothing graphic, no piles; no moon, no night, no sun disc; no people, no figures; no railing, no parapet; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
**Prompt B · Video: se escribe después de aprobar la animática.**
## Prompt previo · las imágenes pendientes
### Los huesos en el camino (el sueño)
Adjunta, en este orden: el camino de noche ya aprobado (solo por las losas y la geografía; si la luna se cuela, recórtale el cielo) y la montaña negra de día gris (solo por la luz). Formato horizontal. Si el filtro lo rechaza, usa la variante segura de debajo, con fragmentos de hueso «como madera de deriva».
```text
low angle at ground level on an ancient road of large irregular worn grey flagstones bared of snow on a black mountainside, ancient clean weathered grey bones scattered across the stones, ribs and long bones, half sunk between the flagstones, never piled up, a sheer black rock wall on the right and the open edge of a black abyss on the left with no railing, flat cold grey daylight with no direct sun, still air, no snow falling, no people, dark cinematic anime, action manhwa style, clean linework, hard shadows
```
Variante segura:
```text
low angle at ground level on an ancient road of large irregular worn grey flagstones bared of snow on a black mountainside, pale weathered bone fragments and ribs like weathered driftwood scattered across the stones, half sunk between the flagstones, a sheer black rock wall on the right and the open edge of a black abyss on the left with no railing, flat cold grey daylight with no direct sun, still air, no people, dark cinematic anime, action manhwa style, clean linework, hard shadows
```

Crédito: *Shadow Slave*, de Guiltythree. Cita de la traducción al español de LatamNovels, Vol 01.
