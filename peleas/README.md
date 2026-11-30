# Peleas

Cada pelea va en su carpeta, `peleas/<obra>-<pelea>/`, con esta estructura por departamentos:

| Carpeta | Qué va | Quién la lleva |
|---|---|---|
| `00-produccion/` | `tablero.md` (estado de cada toma), `registro.md` (decisiones con fecha), `revisiones.md` (detalle de cada revisión), presupuesto e inventario | productor; supervisor-calidad en revisiones |
| `01-guion/` | `pelea.md`: ficha de la obra, esqueleto, coreografía, plano a plano y guion de voz | investigador-obra, guionista, director-accion, storyboard |
| `02-secuencias/<escena>/` | Una carpeta por escena: fichas de la escena, línea de tiempo, atlas de poses, `conjuntos/` (un PDF por conjunto), `fotogramas/`, animática | storyboard, director-arte, editor, sonido-voz |
| `03-prompts/` | `prompts.md` (uno solo), `clips-video.md` y `herramientas/` (el generador) | artista-prompts |

Los diseños (personajes, escenarios, objetos, efectos y sonidos) no se copian aquí: viven en `biblioteca/` y la pelea los cita por su ID.
