# DS-CTX-001 · Prueba con la producción existente

**Fecha:** 2026-11-29. **Base leída:** `0f2b850c7894a251f91b1b15361c135caef3ce8c`, rama `mejora/agentes-contexto-calidad-v2`. **Ejecución:** sesión principal con el conector GitHub y Python local; no subagentes independientes. **Resultado:** auditor implementado y probado; material con incidencias abiertas, no aprobado para video.

## Alcance real

Se leyeron la orden de producción y ficha inicial de `pelea.md`, el registro de aprobaciones, la tabla completa de 68 filas de `presupuesto-video.md` y sus instrucciones, la cabecera y tabla de 64 referencias de `prompts.md`, los diez prompts completos del bloque A, la prueba C03 y los primeros clips, los árboles de referencias de personajes, escenarios y objetos, la ficha inicial del Rey y la configuración de contexto relevante. Se contrastó con el material ya leído en la conversación. No se afirma lectura integral de los 154 prompts ni inspección de los píxeles de las 64 imágenes.

No fue posible clonar el repositorio en el contenedor por falta de resolución de red. Se trabajó por el conector, fijando commit y SHA de blobs, y se transcribieron los campos necesarios a `evidencia/DS-CTX-001.json`. El archivo declara esa extracción manual. No es un clon ni una copia íntegra de los documentos. Los hashes de imágenes son los informados por GitHub, no recalculados a partir de sus bytes en esta sesión.

## Pruebas ejecutadas

```sh
python -m unittest discover -s tests -v
python scripts/auditar_produccion.py --output /tmp/drax-auditoria.json
python -m py_compile scripts/auditar_produccion.py tests/test_auditar_produccion.py
```

**32 pruebas de código superadas; compilación correcta.** El auditor termina con **código 1**, correctamente, porque detecta material pendiente de corregir. Un test que comprueba que se detecta un error puede pasar sin que el material esté bien.

En una copia completa del repositorio, añadir `--checkout .` contrasta los 5 blobs documentales fuente y las 64 imágenes contra los hashes de la captura. Esa modalidad NO se ejecutó sobre una copia completa aquí. Si algo cambió, produce `CHECKOUT_STALE`; si falta, `CHECKOUT_MISSING`. Nunca convierte archivos ausentes en verificaciones positivas.

### Recuentos comprobados sobre la extracción

| Elemento | Resultado |
|---|---|
| Referencias inventariadas con ruta y SHA del árbol | 64 IDs, REF-01 a REF-64 |
| Planos de video en presupuesto y lista de prompts | 68 IDs coincidentes, sin duplicados |
| Clips únicos | 53; incluyen C27b y C50b |
| Montaje de los planos de video | 170 s |
| Generación nominal, sin repeticiones ni pruebas | 240 s: 34×4 + 14×5 + 3×6 + 2×8 |
| Bloque A | 10 planos, 32 s, 6 de video y 4 fijos; 10 referencias |
| Insertos editoriales | BK-P14: 1,5 s de clip + 12 fotogramas a 24 fps = 2 s |
| Anclas pendientes de render | 8 tramos dependen de un contacto o final todavía no medido |

Los 240 s no son un precio ni una estimación de tiempo de espera. No se consultaron precios actuales ni se compararon modelos generando clips.

## Hallazgos y corrección exigida

| ID | Ubicación | Evidencia / consecuencia | Responsable y cierre |
|---|---|---|---|
| DS-001 | C02 / BA-P5 | Alternativa de 6 s; tramo pedido 2,5–6,5 s. Se sale del archivo. | Editor + artista-prompts: mantener 8 s o rediseñar los tramos. La variante de 8 s se comprobó matemáticamente, no se generó. |
| DS-002 | C28 / BF-P6 | Clip ideal 8 s; se usa hasta 8 s, sin el margen final de 0,5 s exigido por la misma hoja. | Editor: usar la alternativa de 10 s o registrar una excepción al margen. No aumentar gasto automáticamente. |
| DS-003 | REF-62 | Tabla de prompts: falta visto bueno; registro: aprobada. El archivo v1 sí está en el árbol. | Archivista + director de arte + productor: reconciliar versión, variante y alcance de aprobación. No regenerar por defecto ni inventar una aprobación nueva. No afecta a las referencias del bloque A. |
| DS-004 | BA-P3 | La imagen debe estar inmóvil y plegada, pero el mismo prompt añade caída y despliegue. | Artista-prompts + storyboard: separar estado del fotograma de acción futura; propuesta en el paquete piloto. |
| DS-005 | BA-P10 | Coexisten `slow push-in` y `fast push-in`; el plano fijo ya tiene un movimiento editorial de 100 % a 112 % en 5 s. | Artista-prompts + editor: la imagen fija define composición; el movimiento queda en edición. |
| DS-006 | Prueba C03 | El criterio pide hoguera como única luz; el prompt del plano tiene hoguera y luna. Puede rechazar una generación fiel. | Investigador técnico + director de arte: comparar contra las luces realmente aprobadas, no contra un criterio contradictorio. |
| DS-007 | Índice de personajes / ficha del Rey §1 | Siguen diciendo generar o rehacer frente a aprobaciones posteriores. | Archivista + director de arte: reconciliar por ID y versión. No tocar canon, diseños o aprobaciones históricas. |
| DS-008 | C03 / BA-P7 | El prompt ya pide impact frame y el editor añade FX-01. Riesgo, no fallo de render observado, de duplicar el golpe. | VFX + editor: definir un único tratamiento del impacto final tras inspeccionar el clip. |

Los ocho tramos con ancla relativa NO son ocho clips defectuosos. Son BA-P7, BB-P4, BC-P4, BF-P9, BH-P4, BI-P12, BJ-P9 y BJ-P14. Se medirán en archivos reales; no se les asignan tiempos inventados.

## Qué permanece protegido

No se modificaron prompts originales, guion, imágenes, presupuesto ni el registro histórico. REF-49 v6 sigue limitada a capítulos 7–8, no capítulo 10. Los atributos pasivos de Sunny no se eliminan: la prohibición de inventar poderes de combate no significa quitar su visión en la oscuridad. Se mantiene la generación mixta y no se trata una propuesta de cuatro cortes como autorización.

G2 y G3 siguen pendientes según el registro. Una prueba de código no equivale a una animática aprobada. El auditor es informativo y de solo lectura: no intercepta herramientas externas ni puede conceder permisos de generación, gasto o publicación.

## Reanudación concreta

Leer `../contextos/piloto-bloque-a.md`. Resolver DS-004 y DS-005 en una variante revisada antes de producir sus imágenes. Reutilizar las diez referencias del bloque A; consultar las notas de REF-01, REF-15 y REF-37 antes de cualquier generación. Preparar el montaje de prueba de 32 s solo cuando estén accesibles las imágenes de plano. No se ha renderizado esa animática en esta sesión.

La reconciliación inicial de metadatos queda realizada; DS-CTX-001 no se cierra como aprobación artística ni como revisión completa del video. Las incidencias conservan responsables y pruebas de cierre.
