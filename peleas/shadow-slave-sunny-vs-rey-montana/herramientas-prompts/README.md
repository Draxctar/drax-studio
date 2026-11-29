# Herramientas de prompts · Sunny vs. el Rey de la Montaña

Scripts del artista de prompts que generan `../prompts.md` y la copia de Luis para Higgsfield. Copian los bloques de las fichas (`personajes/`, `escenarios/`, `objetos/`, `biblioteca/efectos.md`) tal cual, y las duraciones y la narración del plano a plano de `../pelea.md`.

## Regenerar

```
cd peleas/shadow-slave-sunny-vs-rey-montana/herramientas-prompts
python3 build.py
```

Reescribe `../prompts.md` y `../clips-video.md`. Si existe `/mnt/project-files/drax-studio/`, escribe también allí `higgsfield-sunny-rey-montana.md` y `clips-video.md`; si no, avisa y sigue. Vuelve a ejecutarlo cada vez que cambie una ficha o el storyboard. Después, pasa el filtro de palabras prohibidas sobre los prompts.

## Archivos

- `shots.py`: un plano por línea `s(...)`, en orden de montaje: acción en inglés, fases, golpes, escenario, objetos, efectos, luz y movimiento.
- `gen.py`: qué bloque de cada ficha se copia para cada fase, escenario y objeto, las hojas de referencia y su orden, y cómo se compone cada plano.
- `clips.py`: los 51 clips de video en el orden del editor (lee la tabla de `../presupuesto-video.md`), con los prompts propios de los 13 clips compartidos.
- `build.py`: la cabecera (recuentos, reglas, pendientes) y la escritura de los dos archivos.
- `blocks.py` y `sb.py`: leen los bloques de las fichas y la tabla del storyboard.

## Cambiar la etiqueta VIDEO o IMAGEN FIJA de un plano

En `shots.py`, el cuarto campo de la línea del plano: `'V'` es [VIDEO] y `'F'` es [IMAGEN FIJA + movimiento en edición]. El último campo cambia de sentido con la etiqueta: con `'V'` es el prompt de imagen a video, en inglés; con `'F'` es la nota de movimiento para el editor, en español. Si cambias la etiqueta, reescribe también ese campo y vuelve a ejecutar `python3 build.py`. Los recuentos de la cabecera se actualizan solos.

## Prompts rechazados por Higgsfield

En `gen.py`, el diccionario `RECHAZADOS` (por título de la hoja): se guarda el prompt original marcado como rechazado, con su fecha, y debajo se da la variante segura.
