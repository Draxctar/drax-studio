# Herramientas de prompts · Sunny vs. el Rey de la Montaña

Scripts del artista de prompts que generan `../prompts.md` (el único archivo de prompts). Copian los bloques de las fichas (`biblioteca/personajes/`, `biblioteca/escenarios/`, `biblioteca/objetos/`, `biblioteca/efectos.md`) tal cual, y las duraciones y la narración del plano a plano de `../../01-guion/pelea.md`.

## Regenerar

```
cd peleas/shadow-slave-sunny-vs-rey-montana/03-prompts/herramientas
python3 build.py
```

Reescribe `../prompts.md`, `../clips-video.md` y los prompts de 6 s de `../../02-secuencias/piloto-bloque-a/clips-6s.md`. Ya no escribe copias fuera del repositorio: los archivos del proyecto son un reflejo exacto del repositorio. Vuelve a ejecutarlo cada vez que cambie una ficha o el storyboard. Después, pasa el filtro de palabras prohibidas sobre los prompts.

**Aviso (30 nov 2026):** hoy `build.py` se para con `KeyError` en `campamento-hoguera.md :: Fondo limpio`, porque la ficha del campamento cambió y ya no tiene ese bloque con ese nombre. Pasaba igual antes de reordenar las carpetas. `prompts.md` es el de la última ejecución buena (v17). Lo arregla artista-prompts.

## Archivos

- `shots.py`: un plano por línea `s(...)`, en orden de montaje: acción en inglés, fases, golpes, escenario, objetos, efectos, luz y movimiento.
- `gen.py`: qué bloque de cada ficha se copia para cada fase, escenario y objeto, las hojas de referencia y su orden, y cómo se compone cada plano.
- `clips.py`: los clips de video en el orden del editor (lee la tabla de `../../00-produccion/presupuesto-video.md`), con los prompts propios de los clips compartidos.
- `build.py`: la cabecera (recuentos, reglas, pendientes) y la escritura de los dos archivos.
- `blocks.py` y `sb.py`: leen los bloques de las fichas y la tabla del storyboard.

## Cambiar la etiqueta VIDEO o IMAGEN FIJA de un plano

En `shots.py`, el cuarto campo de la línea del plano: `'V'` es [VIDEO] y `'F'` es [IMAGEN FIJA + movimiento en edición]. El último campo cambia de sentido con la etiqueta: con `'V'` es el prompt de imagen a video, en inglés; con `'F'` es la nota de movimiento para el editor, en español. Si cambias la etiqueta, reescribe también ese campo y vuelve a ejecutar `python3 build.py`. Los recuentos de la cabecera se actualizan solos.

## Prompts rechazados por Higgsfield

En `gen.py`, el diccionario `RECHAZADOS` (por título de la hoja): se guarda el prompt original marcado como rechazado, con su fecha, y debajo se da la variante segura.
