# Tablero de planos · Sunny vs. el Rey de la Montaña

*Shadow Slave*, de Guiltythree. Una fila por toma, con su estado en cada paso. Es el único sitio donde se mira qué falta. El detalle de cada revisión sigue en [`registro.md`](registro.md) y [`revisiones.md`](revisiones.md).

- **Responsable:** productor. Lo actualiza cada vez que se aprueba, se rehace o se genera algo. Los demás puestos no escriben aquí: le pasan el cambio al productor.
- **Estados:** por generar · por revisar · aprobado · sirve con retoque (aprobado para montaje con el retoque que dice la revisión; lo hace el editor) · rehacer · lo hace el editor · retirado · —.
- **Columnas:** *Entra en* = minuto de entrada en el montaje de la llegada; (+) = opcional, no suma. *Imágenes* = las REF que faltan para armar el conjunto (de la línea de tiempo). *Prompt A* = el prompt del fotograma, revisado por el supervisor. *Fotograma* = la imagen 1, que el supervisor aprueba antes de pasar a video. *Clip* = el video de 6 s. *Intentos* = clips generados para esa toma. El cupo es 2; al tercero se simplifica el plano en vez de insistir.
- **Códigos:** los mismos de siempre (C01…, `BL-P5`, REF-nn). No cambian.
- **Estado a fecha de:** 30 nov 2026, sacado de [`linea-temporal.md`](../02-secuencias/llegada-pesadilla/linea-temporal.md) (versión con el sueño corto), de [`revisiones.md`](revisiones.md) y del registro.

## Piloto · bloque A (10 planos, 32 s)

| ID | Fotograma | Clip | Intentos | Nota |
|---|---|---|---|---|
| `BA-P1` | rehacer | por generar | 0 | v2 de Luis por rehacer (revisión 2 · piloto). |
| `BA-P2` | rehacer | por generar | 0 | v1 por rehacer. |
| `BA-P3` | rehacer | por generar | 0 | v2 de Luis por rehacer. |
| `BA-P4` | aprobado | por generar | 0 | v1 aprobada; se voltea en horizontal en edición (planta reflejada). Es la imagen 1 de A6-1 ([`fotogramas/`](../02-secuencias/piloto-bloque-a/fotogramas/)). |
| `BA-P5` | rehacer | por generar | 0 | v1 por rehacer. |
| `BA-P6` | rehacer | por generar | 0 | v2 de Luis por rehacer. |
| `BA-P7` | rehacer | por generar | 0 | Falta su v2. |
| `BA-P8` | rehacer | por generar | 0 | Falta su v2. |
| `BA-P9` | rehacer | por generar | 0 | v1 por rehacer. |
| `BA-P10` | rehacer | por generar | 0 | Falta su v2. |

REF-12 v2 quedó aprobada con nota en la revisión 2 · piloto, pero Luis decidió el 30 nov que la noche del ataque es sin luna, así que REF-12, REF-65 y REF-66 se rehacen. Además, la planta del campamento está reflejada (pared a la derecha mirando cuesta arriba): hasta que llegue REF-12 v3, la v2 se adjunta volteada en horizontal, y `BA-P4` v1 se voltea en edición.

## La llegada (22 tomas + 5 opcionales)

Versión que decidió Luis el 30 nov: **sueño corto** (3 clips, 12 s). C09, C10, C12 y C13 quedan **retirados** (fusionados en C08 y C11) y no se renumeran.
**Total:** 95 s (1:35) de montaje y 22 clips de 6 s; con los 5 opcionales, 114 s (1:54) y 27 clips. C07 no se genera.
**Formato:** todo en horizontal 16:9, fotogramas y clips (decisión de Luis, 30 nov). Los cortes verticales se hacen en edición. **Se está aplicando:** artista-prompts cambia el formato en las 17 entregas que decían 9:16, y C16 deja el 21:9.
**Prompt A v1** (el prompt del fotograma) de los 26 conjuntos: aprobado por supervisor-calidad, 17 sin cambios y 9 con cambios ya hechos (revisiones.md, «Revisión · prompts de fotograma de la llegada»). Los fotogramas quedan **por generar**.

| C | ID | Momento (pág.) | Monta | Entra en | Imágenes | Prompt A | Fotograma | Clip | Intentos | Nota |
|---|---|---|---|---|---|---|---|---|---|---|
| C01 | `B0-P1` | El banco y el café (6) | 3 s | 0:00 | Falta REF-80 (vaso) | v1 aprobado | por generar | por generar | 0 | Ficha nueva del vaso de café entregada (director-arte, 30 nov). |
| C02 | `B0-P6` · NUEVO · OPC. | Se entrega; «Código Negro» (6–7) | 3 s | (+) | Faltan REF-73 y REF-75 | v1 aprobado | por generar | por generar | 0 |  |
| C03 | `B0-P2` · CORREGIDO | La puerta se abre y entra el policía viejo (7–8) | 4 s | 0:03 | Falta REF-74 (fondo) | v1 aprobado | por generar | por generar | 0 |  |
| C04 | `B0-P3` (1/2) | Revisa las correas y mira el reloj (8) | 4 s | 0:07 | Completas | v1 aprobado | por generar | por generar | 0 |  |
| C05 | `B0-P3` (2/2) | «No mueras» (9) | 4 s | 0:11 | Completas | v1 aprobado | por generar | por generar | 0 |  |
| C06 | `B0-P4` | Se duerme; la sala se oscurece (9) | 3 s | 0:15 | Completas | v1 aprobado | por generar | por generar | 0 |  |
| C07 | `B0-P5` | Negro; la voz del Hechizo, H0 (9–10) | 3 s | 0:18 | Lo hace el editor | — | — | lo hace el editor | 0 |  |
| C08 | `BS-P1` · NUEVO | La montaña y el camino bajo la luna (11) | 3 s | 0:21 | Completas | v1 aprobado | por generar | por generar | 0 | Fotograma `sunny-rey-BS-P1-v2.png`. Fusiona C09 y C10. **SS-FX-10** (el tiempo al revés) lo hace el editor en el corte C08 → C11. |
| C09 | — | Retirado: fusionado en C08 | — | — | — | — | — | — | — | Sueño corto (decisión de Luis, 30 nov). |
| C10 | — | Retirado: fusionado en C08 | — | — | — | — | — | — | — | Sueño corto. SS-FX-10 pasa al corte C08 → C11 (editor). |
| C11 | `BS-P4` · NUEVO | Los siglos: aparecen los huesos (11) | 4 s | 0:24 | Falta REF-76 | v1 aprobado | por generar | por generar | 0 | Fotogramas `sunny-rey-BS-P4-v1.png` (inicial) y `sunny-rey-BS-P4-final.png` (final, se reutiliza en C32). Fusiona C12 y C13. **SS-FX-12** (huesos → caravana) lo hace el editor en el corte C11 → C14. |
| C12 | — | Retirado: fusionado en C11 | — | — | — | — | — | — | — | Sueño corto. |
| C13 | — | Retirado: fusionado en C11 | — | — | — | — | — | — | — | Sueño corto. SS-FX-12 pasa al corte C11 → C14 (editor). |
| C14 | `BS-P7` · NUEVO | La caravana fantasma; el tiempo se para; H0b (11) | 5 s | 0:28 | Faltan REF-76 (para el fotograma) y REF-77 | v1 aprobado con cambios | por generar | por generar | 0 | Fotograma `sunny-rey-BS-P7-v2.png`. **Recortes del atlas por rehacer** (storyboard): L10-O64, que tiene que ser silueta negra plana. |
| C15 | `BL-P1` · CORREGIDO | «Paso. Paso. Otro paso.» (11) | 4 s | 0:33 | Falta REF-77 | v1 aprobado | por generar | por generar | 0 |  |
| C16 | `BL-P2` · CORREGIDO | Entre el corpulento y Shifty (11) | 6 s | 0:37 | Faltan REF-72 y REF-77 | v1 aprobado con cambios | por generar | por generar | 0 |  |
| C17 | `BL-P10` · NUEVO | Los grilletes en las muñecas (11) | 3 s | 0:43 | Falta REF-72 | v1 aprobado con cambios | por generar | por generar | 0 |  |
| C18 | `BL-P3` · CORREGIDO | La cadena, docenas de esclavos (11) | 6 s | 0:46 | Completas | v1 aprobado | por generar | por generar | 0 | **Recortes del atlas por rehacer** (storyboard): L11-P01, L11-V01 y L12-O13. |
| C19 | `BL-P11` · NUEVO · OPC. | Pasan los jinetes (11) | 4 s | (+) | Falta REF-77 | v1 aprobado | por generar | por generar | 0 |  |
| C20 | `BL-P4` | Las runas: Esclavo del Templo (12) | 6 s | 0:52 | Faltan REF-72 y REF-78 (runas) | v1 aprobado con cambios | por generar | por generar | 0 | Ficha nueva de las runas (SS-FX-03) entregada (director-arte, 30 nov). |
| C21 | `BL-P12` · NUEVO | El tropiezo; el grito de Shifty (12) | 5 s | 0:58 | Falta REF-72 | v1 aprobado | por generar | por generar | 0 | También salen las runas (REF-78, en el texto del prompt). |
| C22 | `BL-P13` · NUEVO · OPC. | «La montaña lo matará»; Scholar (12–13) | 5 s | (+) | Completas | v1 aprobado | por generar | por generar | 0 |  |
| C23 | `BL-P6` · CORREGIDO | Héroe le ofrece la cantimplora a Sunny (13) | 4 s | 1:03 | Completas | v1 aprobado | por generar | por generar | 0 |  |
| C24 | `BL-P5` · CORREGIDO | El latigazo (13) | 3 s | 1:07 | Completas | v1 aprobado con cambios (revisión del C24); Prompt B v2 para Gemini | por revisar | **sirve con retoque** | 4 (prueba previa al cupo) | Toma t3 de Gemini (vertical): tramo útil **2,0–5,0 s**; el editor acerca el encuadre un 12–15 % para quitar la figura del borde izquierdo, corta en el destello y añade la sacudida. t1 y t4: rehacer. t2: no es de Shadow Slave (descartada; Luis tiene que decir de dónde sale). Los 4 intentos son anteriores a la regla del cupo de 2. Prompt B v2 para Gemini listo en `C24.pdf`. Detalle: revisiones.md, «Revisión · videos Gemini del conjunto 24». **Con el 16:9:** t3 es vertical; para el video largo hace falta una toma horizontal (t1 tiene una reserva de 1,8 a 3,5 s). Lo tiene que decidir el supervisor. |
| C25 | `BL-P14` · NUEVO | La espalda abierta (13) | 3 s | 1:10 | Completas | v1 aprobado con cambios | por generar | por generar | 0 |  |
| C26 | `BL-P15` · NUEVO | El regaño del veterano (13–14) | 5 s | 1:13 | Falta REF-77 | v1 aprobado con cambios | por generar | por generar | 0 |  |
| C27 | `BL-P16` · NUEVO · OPC. | El juramento en silencio (14) | 3 s | (+) | Completas | v1 aprobado con cambios | por generar | por generar | 0 |  |
| C28 | `BL-P17` · NUEVO · OPC. | Tiran a los débiles al abismo (15) | 4 s | (+) | Falta REF-77 | v1 aprobado | por generar | por generar | 0 | **Recortes del atlas por rehacer** (storyboard): L11-P08 a P10. |
| C29 | `BL-P18` · NUEVO | Anochecer: «¡Alto la caravana!» (16) | 5 s | 1:18 | Faltan REF-77 y REF-79 (anochecer, después de REF-77) | v1 aprobado | por generar | por generar | 0 | Ficha nueva del camino al anochecer entregada (director-arte, 30 nov). REF-79 se genera después de REF-77. **Recortes del atlas por rehacer** (storyboard): L11-P05 y L11-P06. |
| C30 | `BL-P7` · CORREGIDO | El campamento; fin del empedrado, las bayas y Shifty (16–17) | 5 s | 1:23 | Falta REF-12 v3 | v1 aprobado con cambios | por generar | por generar | 0 | **Recortes del atlas por rehacer** (storyboard): L11-E03 a E05. **Depende de la pared:** la planta del campamento está reflejada (pared a la derecha); esperar a que artista-prompts actualice sus bloques. |
| C31 | `BL-P8` | Los ojos de Sunny (17) | 2 s | 1:28 | Falta REF-12 v3 | v1 aprobado con cambios | por generar | por generar | 0 |  |
| C32 | `BL-P9` · CORREGIDO | Reconoce el lugar de los huesos (17) | 4 s + 1 s | 1:30 | Faltan REF-76 y REF-12 v3 | v1 aprobado | por generar | por generar | 0 | Reutiliza `sunny-rey-BS-P4-final.png` (C11). Termina en 1:35. **Depende de la pared:** la planta del campamento está reflejada (pared a la derecha); esperar a que artista-prompts actualice sus bloques. |

## Fichas nuevas (director-arte, 30 nov)

Las pedía la línea de tiempo («Fichas técnicas que faltan»). Fichas entregadas; sus REF están por generar (Luis) y, al llegar, pasan a revisión del supervisor. Las REF de efectos se guardan en `biblioteca/referencias-efectos/shadow-slave/` (decisión del productor, ver registro).

| Ficha | REF | Tomas | Estado |
|---|---|---|---|
| Runas del Hechizo (SS-FX-03), en plata fría `#CFDAE8` ([`efectos.md`](../../../biblioteca/efectos.md)) | REF-78 | C07, C20, C21 | ficha entregada · REF por generar |
| Camino al anochecer, momento C ([`camino-empedrado.md`](../../../biblioteca/escenarios/shadow-slave/camino-empedrado.md)) | REF-79 (después de REF-77) | C29 | ficha entregada · REF por generar |
| Vaso de café de `SUNNY-F0` ([`vaso-cafe.md`](../../../biblioteca/objetos/shadow-slave/vaso-cafe.md)) | REF-80 | C01 | ficha entregada · REF por generar |

## Animática

| Escena | Fotogramas puestos | Voz temporal | Estado |
|---|---|---|---|
| Piloto · bloque A | 1 de 10 | por hacer | por hacer |
| La llegada | 0 de 22 (27 con los opcionales) | por hacer | por hacer |
