# Conjunto 15 · «Paso. Paso. Otro paso.»
## Ajustes
| Ajuste | Valor |
|---|---|
| Formato | **Horizontal 16:9**, fijado en los ajustes de la herramienta, no solo en el prompt |
| Nota de formato | Formato: horizontal 16:9. Los cortes verticales para TikTok y Shorts se hacen en edición. |
| Qué se genera | **Una sola imagen fija**: el fotograma inicial del plano. No es un video ni una hoja de varias viñetas |
| Imágenes de referencia | Las 2 de la lista de abajo, en ese orden, como referencias de diseño. Ninguna lámina del atlas se sube |
| Modelo | El mismo generador de imágenes con referencias para todos los fotogramas de la escena, para que no cambie el estilo. Si usas Gemini, sube las imágenes en el mismo orden y pon el formato en los ajustes |
| Resolución | La más alta que dé la herramienta; no se recorta después |
| Archivo de salida | `C15-<modelo>-t<n>.png`, por ejemplo `C15-gemini-t1.png`. Junto al archivo, una línea: «Prompt A normal» o «Prompt A variante segura» |
| Después | La imagen pasa la revisión del fotograma antes de que se escriba el video. No generes video con ella todavía |

## Resumen
| Campo | Valor |
|---|---|
| Momento | La marcha. Novela *Shadow Slave*, de Guiltythree, Vol 01, pág. 11: «Paso. Paso. Otro paso.»; los pies le sangran. Aquí se cuenta con el espejo de imagen: unas gotas oscuras, como tinta, en la nieve pisada, sin pies en cuadro. |
| Antes | Con el sueño: la caravana fantasma recupera el color y echa a andar cuesta arriba. Sin el sueño: fundido desde negro tras la voz del Hechizo. |
| Después | El protagonista caminando encadenado entre el hombre corpulento y el escurridizo, de derecha a izquierda, con la misma cadena. |
| Clip | 6 s; se usan 4 s. Horizontal 16:9. En el clip: caen tres gotas oscuras, la cadena entra por la derecha y se arrastra por encima hacia la izquierda, con escarcha en los eslabones, y la nieve de lado borra el borde de las gotas. |
| Qué fija esta imagen | El detalle en picado de la nieve pisada entre dos losas, las tres gotas negras y la cadena quieta en el borde izquierdo, con la luz gris de tarde. |
## Imágenes que se adjuntan (en este orden)
Lo que sale del Prompt A es la **imagen 1 del clip** (el fotograma inicial). [img:inicial]

1. **Referencia 1 · Los grilletes y la cadena, hoja de objeto**: los grilletes de hierro con cerradura de caja remachada, la cadena corta entre las muñecas y la cadena larga de eslabones ovalados. La IA debe copiar el hierro, la cerradura y los eslabones. [img:REF-17]
2. **Referencia 2 · El camino de tarde encapotada, fondo limpio**: el camino vacío de losas grandes, cuesta arriba, con la pared negra a la derecha, el abismo sin pretil a la izquierda y el cielo gris acero de tarde. La IA debe copiar el suelo, el borde y la luz. **Pendiente de generar: se genera antes con su propio prompt** (ver «Prompt previo», al final). [img:REF-77]
## Guía de pose del atlas (no se adjunta)
- **L03-D02**: la textura de la nieve pisada. Solo el material. [pose:L03-D02]
- **L12-O06**: las losas grandes con nieve entre las juntas. [pose:L12-O06]
- **L13-G46**: el ángulo: plano detalle. Solo el ángulo. [pose:L13-G46]
## Cómo se usa, paso a paso
1. Si alguna imagen de la lista está pendiente, genérala antes con su **Prompt previo** (al final) y espera a que se apruebe. Sin ella no se genera este fotograma.
2. Pega el **Prompt A** y adjunta, en este orden, la hoja de los grilletes y la cadena y la del camino de tarde encapotada (mientras no esté aprobada, el camino de noche ya aprobado vale solo como planta, recortado sin el cielo). Formato horizontal 16:9.
3. Revisa la imagen antes de darla por buena:
   - las gotas son negras como tinta, nunca rojas;
   - no hay pies, piernas ni personas;
   - la cadena es la de la referencia 1, con escarcha;
   - luz gris de tarde, sin sol ni luna.
   Si falla algo, repite la imagen.
4. Si la imagen se rechaza por el filtro, usa la **variante segura** del Prompt A.
5. Guarda la buena con su nombre y pásala a revisión del fotograma. El video se escribe después de aprobar la animática.
## Prompt A · Imagen del fotograma inicial
v3 (30 nov 2026): sentido de la marcha corregido (con la cámara del lado del abismo, la fila va de derecha a izquierda). v2: formato horizontal 16:9.
```text
horizontal 16:9 cinematic anime frame, extreme close detail shot looking down at the snowy road surface, high angle, 50mm macro feel, shallow depth of field.

SCENE: late afternoon on an ancient snow-covered mountain road during a march; three dark drops have just fallen onto the trampled snow between the flagstones, and a long heavy iron chain is about to drag across them; nobody is in frame.

LAYOUT: trampled grey snow and the edge of two large worn flagstones filling the frame, three small dark drops like spots of black ink on the snow in the center, the first links of a long thick iron chain lying slack along the right edge, entering from frame right, about to be pulled across toward the left; no feet, no legs, no people in frame.

CHAIN: heavy iron shackles on both wrists joined by a short thin iron chain, fixed to a long thick iron chain linking the line; here only the long thick chain is in frame, frost on its oval links.

GROUND: large irregular worn grey flagstones half covered in trampled snow, snow packed in the joints, from an ancient road climbing a black mountainside in the late afternoon.

LIGHTING: soft cold diffuse daylight from an overcast steel-grey sky in the late afternoon, coming from the abyss side, the low sun hidden behind the ridge, no direct sun, no hard cast shadows, low contrast, the rock wall darker, every face and every piece of cloth still readable.

PALETTE: overcast sky steel grey (#7A828C); snow pale cool grey (#C3C9CF); flagstones (#5E6268); rock wall near-black (#1A1C22); iron (#6E7A86); the drops nearly black, never red.

ATMOSPHERE: wind-blown snow grains skittering across the surface from left to right, a few fine flakes in the air, bitter cold.

STYLE: dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows.

NEGATIVE: no red drops, the drops are black like ink; no feet, no legs, no people; no moon, no stars, no night sky, no sunset colors, no blue sky, no visible sun, no sun disc; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
### Variante segura
Las gotas pasan a «manchitas» oscuras y se quita la mención del rojo. El resto, igual.
```text
horizontal 16:9 cinematic anime frame, extreme close detail shot looking down at the snowy road surface, high angle, 50mm macro feel, shallow depth of field.

SCENE: late afternoon on an ancient snow-covered mountain road during a march; three dark specks have appeared onto the trampled snow between the flagstones, and a long heavy iron chain is about to drag across them; nobody is in frame.

LAYOUT: trampled grey snow and the edge of two large worn flagstones filling the frame, three small dark specks like spots of black ink on the snow in the center, the first links of a long thick iron chain lying slack along the right edge, entering from frame right, about to be pulled across toward the left; no feet, no legs, no people in frame.

CHAIN: heavy iron shackles on both wrists joined by a short thin iron chain, fixed to a long thick iron chain linking the line; here only the long thick chain is in frame, frost on its oval links.

GROUND: large irregular worn grey flagstones half covered in trampled snow, snow packed in the joints, from an ancient road climbing a black mountainside in the late afternoon.

LIGHTING: soft cold diffuse daylight from an overcast steel-grey sky in the late afternoon, coming from the abyss side, the low sun hidden behind the ridge, no direct sun, no hard cast shadows, low contrast, the rock wall darker, every face and every piece of cloth still readable.

PALETTE: overcast sky steel grey (#7A828C); snow pale cool grey (#C3C9CF); flagstones (#5E6268); rock wall near-black (#1A1C22); iron (#6E7A86); the specks nearly black.

ATMOSPHERE: wind-blown snow grains skittering across the surface from left to right, a few fine flakes in the air, bitter cold.

STYLE: dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows.

NEGATIVE: no red; no feet, no legs, no people; no moon, no stars, no night sky, no sunset colors, no blue sky, no visible sun, no sun disc; no text, no logo, no watermark, no frame border, a single image, not a grid, not a sheet, not a comic page.
```
**Prompt B · Video: se escribe después de aprobar la animática.**
## Prompt previo · las imágenes pendientes
### El camino de tarde encapotada
Adjunta, en este orden: el camino de noche ya aprobado (por el encuadre y la geografía: cuesta arriba, pared a la derecha, abismo a la izquierda, losas grandes, sin pretil) y la montaña negra de día gris (por la luz). Si la luna del camino de noche se cuela, adjúntalo recortado sin el cielo. Formato horizontal.
```text
an empty ancient road paved with large irregular worn grey flagstones half covered in snow, climbing a black mountainside in the late afternoon, seen looking uphill: a sheer black rock wall on the right and a bottomless black abyss on the left, the abyss edge completely open with no railing, no parapet and no low wall, a few plain weathered half-fallen stone markers without carvings at the edge, a trampled grey strip of snow down the middle, wind-blown snow, overcast steel-grey sky, the low sun hidden behind the ridge, cold diffuse light with no hard shadows coming from the abyss side, the rock wall darker, no moon, no stars, no people, dark cinematic anime, action manhwa style, clean linework, soft diffuse shadows
```

Crédito: *Shadow Slave*, de Guiltythree. Cita de la traducción al español de LatamNovels, Vol 01.
