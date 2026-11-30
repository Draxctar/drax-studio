# Drax Studio · Peleas Legendarias

Videos de las mejores peleas de manhwas y novelas para YouTube, TikTok y Shorts. El estudio trabaja como una productora de animación profesional: un agente de IA por puesto (`.claude/agents/`), un flujo con puertas de revisión (`produccion/flujo.md`) y el orden de trabajo en `CLAUDE.md`.

## Mapa de carpetas

Organizado como un estudio grande: una **biblioteca de diseños** compartida por todas las peleas (lo que en anime son las hojas de modelo o *settei*) y, aparte, **cada pelea por departamentos**, de la producción al montaje.

```
CLAUDE.md                      orden de trabajo
.claude/agents/                los 11 puestos del estudio
produccion/                    método común: flujo.md, inventario-visual.md
obras/<obra>/fuentes/          hechos verificados de la obra (notas de la novela)
biblioteca/                    diseños reutilizables, uno por archivo, con sus REF aprobadas
  personajes/<obra>/           fichas de personaje y criatura + referencias/
  escenarios/<obra>/           fichas de escenario + referencias/
  objetos/<obra>/              fichas de objeto + referencias/
  efectos.md                   FX-01…
  referencias-efectos/<obra>/  REF de las hojas de efecto (ej. ref-78-runas-hechizo-v1.png)
  sonidos.md                   sonidos por ID
peleas/<obra>-<pelea>/
  00-produccion/               tablero.md (estado de cada toma), registro.md, revisiones.md,
                               presupuesto-video.md, inventario.md
  01-guion/                    pelea.md: ficha, esqueleto, coreografía, plano a plano, voz
  02-secuencias/<escena>/      una carpeta por escena: fichas, línea de tiempo, atlas de poses,
                               conjuntos (PDF por conjunto), fotogramas/
  03-prompts/                  prompts.md (único), clips-video.md, herramientas/ (generador)
```

## Nombres de archivo

- **REF de la biblioteca:** `ref-<nn>-<slug>-v<versión>.png`, en la carpeta `referencias/` de su tipo; las de efectos, en `biblioteca/referencias-efectos/<obra>/`. Ejemplo: `ref-12-campamento-hoguera-v2.png`.
- **Fotograma de un plano:** `<pelea>-<ID>-v<versión>.png`, en `fotogramas/` de su escena. Ejemplo: `sunny-rey-BA-P4-v1.png`.
- **Poses del atlas:** el código de la lámina, `L08-P01`, en `atlas/` de su escena.
- **PDF de un conjunto:** `C<nn>.pdf`, en `conjuntos/` de su escena; solo la versión vigente. Las anteriores quedan en el historial del repositorio.
- **Versiones:** se sube la versión (v1, v2…) y nunca se cambia el código. Las versiones no aprobadas no se guardan como archivos sueltos: se quedan en el historial.

## Copias fuera del repositorio

- **Archivos del proyecto** (`drax-studio/`): reflejo exacto de este repositorio, sin archivos propios.
- **Google Drive** del proyecto: la «Biblioteca de referencias - Shadow Slave» (las REF por tipo), los volúmenes de la novela y las entregas de Luis por tanda. Lo que Luis sube a Drive se pasa al repositorio cuando se aprueba.
