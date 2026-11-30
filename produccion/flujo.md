# Flujo de producción de Drax Studio

Adaptado del flujo de un estudio de anime profesional (guion → diseño → storyboard y animática → layout y animación → acabado y composición → montaje, sonido y entrega) a un estudio pequeño con IA. La regla de fondo es la de los estudios grandes: **se corrige en lo barato antes de pagar lo caro**. Lo barato son el texto y las imágenes fijas; lo caro, los clips de video.

Versión 2 (30 nov 2026). Cambios frente a la v1 al final.

## Las etapas, en orden

| # | Etapa | Puesto | Entrega | Dónde vive |
|---|---|---|---|---|
| 1 | Apertura | productor | Orden de producción y tablero vacío | `peleas/<pelea>/00-produccion/` |
| 2 | Obra | investigador-obra | Hechos con página de la novela | `obras/<obra>/fuentes/` y la ficha de la pelea |
| 3 | Guion | guionista | 4 actos, giros, narración | `peleas/<pelea>/01-guion/` |
| 4 | Coreografía | director-accion | Intercambios por bloque | `peleas/<pelea>/01-guion/` |
| **R1** | **Revisión 1 · guion y continuidad** | supervisor-calidad | Visto bueno o correcciones | `00-produccion/registro.md` |
| 5 | Diseño (hojas de modelo) | director-arte | Fichas y REF aprobadas, guion de color | `biblioteca/` |
| 6 | Storyboard y línea de tiempo | storyboard | Tarjeta por toma y conjunto | `peleas/<pelea>/02-secuencias/<escena>/` |
| 7 | Prompts del fotograma | artista-prompts | Prompt de imagen por toma | `peleas/<pelea>/03-prompts/` |
| 8 | Fotogramas | Luis genera la imagen 1 de cada toma | PNG suelto con su ID y versión | carpeta `fotogramas/` de la escena |
| **R2a** | **Revisión del fotograma** | supervisor-calidad | Cada imagen 1 aprobada contra su ficha | `00-produccion/tablero.md` |
| 9 | Voz temporal | sonido-voz | Narración y diálogos con voz sintética | carpeta de la escena |
| 10 | Animática | storyboard la arma, editor la monta | La escena entera con fotogramas fijos, voz temporal y música de prueba | carpeta de la escena |
| **R2** | **Revisión 2 · animática** | supervisor-calidad con Luis | Tiempos congelados | `00-produccion/registro.md` |
| 11 | Prompts de video | artista-prompts | Prompt de video por toma, con la duración congelada | `peleas/<pelea>/03-prompts/` y el PDF del conjunto |
| 12 | Clips | Luis genera cada clip de 6 s | Video suelto con su ID y versión | carpeta de la escena |
| **R3a** | **Sesión de revisión de clips** | supervisor-calidad con Luis | Aprobado o rehacer, con un cambio concreto | `00-produccion/tablero.md` |
| 13 | Montaje y capa de color | editor | Corte final con la misma corrección de color en todos los clips | carpeta de la pelea |
| 14 | Voz final, música y efectos | sonido-voz | Pistas separadas | carpeta de la pelea |
| **R3** | **Revisión 3 · plano terminado en secuencia** | supervisor-calidad | Visto bueno | `00-produccion/registro.md` |
| 15 | Publicación | marketing | Título, miniatura, cortes verticales | carpeta de la pelea |

## Las puertas

Ninguna toma avanza sin pasar su puerta. Las hace el supervisor de calidad y las registra el productor.

1. **R1 · Guion y continuidad.** Se entiende quién va ganando en cada momento, cada giro cambia la situación, nada contradice la obra y hay crédito al autor.
2. **R2a · Fotograma.** Antes de convertir una imagen en video, se compara con su ficha: cara, pelo, ropa pieza por pieza, color, luz de la escena y filtro (sin sangre visible ni pies descalzos). Se revisa siempre el PNG original, nunca una hoja de contacto.
3. **R2 · Animática.** Se ve la escena entera con fotogramas fijos y voz temporal. Aquí se quitan tomas que sobran y se ajustan pausas. Al aprobarla, **las duraciones quedan congeladas** y el artista de prompts escribe cada prompt de video con esa duración.
4. **R3a · Sesión de revisión de clips.** Después de cada tanda, una lista corta: por cada toma, aprobado o rehacer con un cambio concreto. **Cupo: 2 intentos por toma.** Al tercero no se insiste: el storyboard simplifica el plano (menos personajes, cámara fija, partirlo en dos) o se monta como imagen fija con movimiento en edición.
5. **R3 · Plano terminado en secuencia.** Cada plano junto a los de al lado: mismo personaje, mismo vestuario y arma, la luz del mismo lado, nada patina, y el sonido cae en el golpe.

## Ficha por plano

Cada toma tiene una tarjeta en la línea de tiempo de su escena (la crea el storyboard) y una fila en el tablero (la lleva el productor).

| Campo | Qué va |
| --- | --- |
| ID | `<pelea>-B<bloque>-P<plano>` o el conjunto `C<nn>`; nunca se renumera |
| Duración | Segundos; quedan congelados en la R2 |
| Acción | Qué pasa, en una frase |
| Cámara | Encuadre, ángulo, movimiento y transición |
| Referencias aprobadas | REF de la biblioteca y códigos de pose del atlas |
| Sonido | Golpes, ambiente, música y narración |
| Versión | v1, v2… (sube cada vez que se regenera o cambia) |
| Responsable y revisor | Puesto que lo hizo y puesto que lo aprueba |
| Estado | En el tablero: por generar, por revisar, aprobado, rehacer |

## Dónde se apunta cada cosa (un solo sitio por dato)

- **Estado de cada toma:** `00-produccion/tablero.md`. Nadie copia el estado en otro archivo.
- **Decisiones y aprobaciones, con fecha:** `00-produccion/registro.md`, una línea por decisión.
- **Detalle de cada revisión:** `00-produccion/revisiones.md`.
- **Diseño de personajes, escenarios, objetos, efectos y sonidos:** `biblioteca/`. Una pelea nunca copia una ficha: la cita por su ID.
- **Prompts:** un solo archivo por pelea, `03-prompts/prompts.md`, generado por `03-prompts/herramientas/build.py`. No hay copias aparte para Luis: la copia de los archivos del proyecto es un reflejo exacto del repositorio.

## Cada puesto recibe solo lo que necesita

El productor guarda la guía completa, el registro y el tablero. A cada puesto le pasa solo su entrada: por ejemplo, el artista de prompts recibe las tarjetas de sus tomas y las fichas que esas tarjetas citan, no el guion entero.

## Entrega

Guardar voces, música y efectos en pistas separadas para poder doblar después sin rehacer el sonido. Antes de publicar, revisar subtítulos, créditos y permisos de los materiales.

## Cambios frente a la v1 (30 nov 2026)

1. **Animática de verdad antes del video.** En la v1 la revisión 2 existía en el papel, pero los clips se generaban antes de tenerla. Ahora el video espera a la animática.
2. **Voz temporal a cargo de sonido-voz**, antes de la animática. Cerraba la «decisión abierta 1» del registro (quién pone la voz provisional), que tenía parada la revisión 2.
3. **Puerta nueva R2a:** el fotograma se aprueba antes de gastar en video.
4. **Puerta nueva R3a con cupo de 2 intentos por toma.**
5. **Tablero único de estado** en lugar de buscar el estado en el registro, en `clips-video.md` y en cada ficha.
6. **Guion de color** del director de arte y **capa de color común** del editor.
7. **Un solo archivo de prompts** (se quitó la copia `higgsfield-sunny-rey-montana.md`, igual a `prompts.md`).
