# Tablero de planos · Sunny vs. el Rey de la Montaña

*Shadow Slave*, de Guiltythree. Una fila por toma, con su estado en cada paso. Es el único sitio donde se mira qué falta. El detalle de cada revisión sigue en [`registro.md`](registro.md) y [`revisiones.md`](revisiones.md).

- **Responsable:** productor. Lo actualiza cada vez que se aprueba, se rehace o se genera algo. Los demás puestos no escriben aquí: le pasan el cambio al productor.
- **Estados:** por generar · por revisar · aprobado · rehacer · lo hace el editor · —.
- **Columnas:** *Imágenes* = las REF que faltan para armar el conjunto (de la línea de tiempo). *Fotograma* = la imagen 1, que el supervisor aprueba antes de pasar a video. *Clip* = el video de 6 s. *Intentos* = clips generados para esa toma. El cupo es 2; al tercero se simplifica el plano en vez de insistir.
- **Códigos:** los mismos de siempre (C01…, `BL-P5`, REF-nn). No cambian.
- **Estado a fecha de:** 30 nov 2026, sacado de la línea de tiempo y del registro.

## Piloto · bloque A (10 planos, 32 s)

| ID | Fotograma | Clip | Intentos | Nota |
|---|---|---|---|---|
| `BA-P1` | rehacer | por generar | 0 | v2 de Luis por rehacer (revisión 2 · piloto). |
| `BA-P2` | rehacer | por generar | 0 | v1 por rehacer. |
| `BA-P3` | rehacer | por generar | 0 | v2 de Luis por rehacer. |
| `BA-P4` | aprobado | por generar | 0 | v1 aprobada. Es la imagen 1 de A6-1 ([`fotogramas/`](../02-secuencias/piloto-bloque-a/fotogramas/)). |
| `BA-P5` | rehacer | por generar | 0 | v1 por rehacer. |
| `BA-P6` | rehacer | por generar | 0 | v2 de Luis por rehacer. |
| `BA-P7` | rehacer | por generar | 0 | Falta su v2. |
| `BA-P8` | rehacer | por generar | 0 | Falta su v2. |
| `BA-P9` | rehacer | por generar | 0 | v1 por rehacer. |
| `BA-P10` | rehacer | por generar | 0 | Falta su v2. |

REF-12 v2 quedó aprobada con nota en la revisión 2 · piloto, pero Luis decidió el 30 nov que la noche del ataque es sin luna, así que REF-12, REF-65 y REF-66 se rehacen.

## La llegada (32 tomas)

| C | ID | Momento (pág.) | Monta | Imágenes | Fotograma | Clip | Intentos | Nota |
|---|---|---|---|---|---|---|---|---|
| C01 | `B0-P1` | El banco y el café (6) | 3 s | Falta el vaso (sin REF) | por generar | por generar | 0 |  |
| C02 | `B0-P6` · NUEVO · OPC. | Se entrega; «Código Negro» (6–7) | 3 s | Faltan REF-73 y REF-75 | por generar | por generar | 0 |  |
| C03 | `B0-P2` · CORREGIDO | La puerta se abre y entra el policía viejo (7–8) | 4 s | Falta REF-74 (fondo) | por generar | por generar | 0 |  |
| C04 | `B0-P3` (1/2) | Revisa las correas y mira el reloj (8) | 4 s | Completas | por generar | por generar | 0 |  |
| C05 | `B0-P3` (2/2) | «No mueras» (9) | 4 s | Completas | por generar | por generar | 0 |  |
| C06 | `B0-P4` | Se duerme; la sala se oscurece (9) | 3 s | Completas | por generar | por generar | 0 |  |
| C07 | `B0-P5` | Negro; la voz del Hechizo, H0 (9–10) | 3 s | Lo hace el editor | — | lo hace el editor | 0 |  |
| C08 | `BS-P1` · NUEVO | La montaña bajo la luna (11) | 4 s | Completas | por generar | por generar | 0 |  |
| C09 | `BS-P2` · NUEVO | El camino: pared, abismo, viento (11) | 4 s | Completas | por generar | por generar | 0 |  |
| C10 | `BS-P3` · NUEVO | El tiempo al revés (11) | 5 s | Sin clip de SS-FX-10 | por generar | por generar | 0 |  |
| C11 | `BS-P4` · NUEVO | Los siglos; aparecen los huesos (11) | 4 s | Falta REF-76 | por generar | por generar | 0 |  |
| C12 | `BS-P5` · NUEVO | Los huesos, de cerca (11) | 3 s | Falta REF-76 | por generar | por generar | 0 |  |
| C13 | `BS-P6` · NUEVO | Los huesos se vuelven caravana (11) | 5 s | Falta REF-76 | por generar | por generar | 0 |  |
| C14 | `BS-P7` · NUEVO | El tiempo se para; H0b (11) | 5 s | Falta REF-77 | por generar | por generar | 0 |  |
| C15 | `BL-P1` · CORREGIDO | «Paso. Paso. Otro paso.» (11) | 4 s | Falta REF-77 | por generar | por generar | 0 |  |
| C16 | `BL-P2` · CORREGIDO | Entre el corpulento y Shifty (11) | 6 s | Faltan REF-72 y REF-77 | por generar | por generar | 0 |  |
| C17 | `BL-P10` · NUEVO | Los grilletes en las muñecas (11) | 3 s | Falta REF-72 | por generar | por generar | 0 |  |
| C18 | `BL-P3` · CORREGIDO | La cadena, docenas de esclavos (11) | 6 s | Completas | por generar | por generar | 0 |  |
| C19 | `BL-P11` · NUEVO · OPC. | Pasan los jinetes (11) | 4 s | Falta REF-77 | por generar | por generar | 0 |  |
| C20 | `BL-P4` | Las runas: Esclavo del Templo (12) | 6 s | Faltan REF-72 y una imagen de las runas | por generar | por generar | 0 |  |
| C21 | `BL-P12` · NUEVO | El tropiezo; el grito de Shifty (12) | 5 s | Falta REF-72 | por generar | por generar | 0 |  |
| C22 | `BL-P13` · NUEVO · OPC. | «La montaña lo matará»; Scholar (12–13) | 5 s | Completas | por generar | por generar | 0 |  |
| C23 | `BL-P6` · CORREGIDO | Héroe le ofrece la cantimplora a Sunny (13) | 4 s | Completas | por generar | por generar | 0 |  |
| C24 | `BL-P5` · CORREGIDO | El latigazo (13) | 3 s | Completas | por revisar | rehacer | 1 | Tomas de Gemini sin tramo útil (revisiones.md, 30 nov). Prompt v2 listo en C24.pdf. |
| C25 | `BL-P14` · NUEVO | La espalda abierta (13) | 3 s | Completas | por generar | por generar | 0 |  |
| C26 | `BL-P15` · NUEVO | El regaño del veterano (13–14) | 5 s | Falta REF-77 | por generar | por generar | 0 |  |
| C27 | `BL-P16` · NUEVO · OPC. | El juramento en silencio (14) | 3 s | Completas | por generar | por generar | 0 |  |
| C28 | `BL-P17` · NUEVO · OPC. | Tiran a los débiles al abismo (15) | 4 s | Falta REF-77 | por generar | por generar | 0 |  |
| C29 | `BL-P18` · NUEVO | Anochecer; fin del empedrado y las bayas (16–17) | 5 s | Falta REF-77 (momento C) | por generar | por generar | 0 |  |
| C30 | `BL-P7` · CORREGIDO | El campamento bajo la roca (16–17) | 5 s | Falta REF-12 v3 | por generar | por generar | 0 |  |
| C31 | `BL-P8` | Los ojos de Sunny (17) | 2 s | Falta REF-12 v3 | por generar | por generar | 0 |  |
| C32 | `BL-P9` · CORREGIDO | Reconoce el lugar de los huesos (17) | 4 s + 1 s | Faltan REF-76 y REF-12 v3 | por generar | por generar | 0 |  |

## Animática

| Escena | Fotogramas puestos | Voz temporal | Estado |
|---|---|---|---|
| Piloto · bloque A | 1 de 10 | por hacer | por hacer |
| La llegada | 0 de 32 | por hacer | por hacer |
