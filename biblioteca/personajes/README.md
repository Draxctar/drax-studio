# Fichas técnicas de personaje y criatura

## Reutilizar antes de crear
Antes de escribir un prompt o gastar créditos en Higgsfield, busca si ya existe:
1. **Diseño del personaje:** su ficha aquí (descripción fija por fase y referencias aprobadas).
2. **Escenario u objeto:** [`biblioteca/escenarios/`](../escenarios/README.md) y [`biblioteca/objetos/`](../objetos/README.md).
3. **Golpe o poder:** la sección de golpes y poderes de la ficha, por ID (por ejemplo `SUNNY-G01`).
4. **Efecto:** [`biblioteca/efectos.md`](../efectos.md), por ID (por ejemplo `FX-01`).
Si hay un clip o imagen aprobada, se usa esa como referencia o se reutiliza tal cual. Solo se genera lo que no existe, y al aprobarlo se registra en la ficha.

Una ficha por personaje o criatura, separada de las peleas, para que su diseño no cambie entre planos ni entre videos. La escribe y la cuida el **director de arte**; las secciones de pelea, golpes, poderes y efectos las llena **director-accion**, y la de sonidos, **sonido-voz**.

- Viven en `biblioteca/personajes/<obra>/<slug>.md`, con sus imágenes aprobadas en `biblioteca/personajes/<obra>/referencias/`.
- Son las "hojas de la biblia visual" que cita la ficha por plano en [`produccion/flujo.md`](../../produccion/flujo.md), en el campo **Referencias aprobadas**.

## Formato de ficha (personaje o criatura)
Cada sección se puede usar por separado.
1. **Estado:** qué referencia hay aprobada y si hay que regenerarla.
2. **En la obra:** resumen con `[✓ cap. N]`.
3. **Cuerpo y proporciones:** altura en cabezas y comparada con los demás.
4. **Cabeza y cara.**
5. **Vestuario por fase:** una fase por cada cambio de ropa o de estado físico que diga la obra, con ID (`SUNNY-F3`) y tabla pieza / qué es / detalle / origen.
6. **Detalles pequeños:** marcas, cicatrices, desgaste, suciedad, heridas.
7. **Objetos y armas que lleva:** con enlace a su ficha de objeto.
8. **Color:** paleta con códigos hex y color propio.
9. **Expresiones:** tabla expresión / cuándo.
10. **Silueta y lenguaje corporal.**
11. **Estilo de pelea**, 12. **Golpes y movimientos**, 13. **Poderes**, 14. **Efectos propios:** director-accion.
15. **Sonidos propios:** sonido-voz.
16. **No hacer:** errores de continuidad.
17. **Bloques de prompt para Higgsfield** (inglés), cada uno por separado: cuerpo y cara; vestuario de cada fase; objetos; **descripción completa de cada fase** (la que se pega en los planos); hoja de vistas (frente, tres cuartos, perfil, espalda, una sola figura, fondo gris); hoja de expresiones.
18. **Referencias:** novela con capítulos, webcomic oficial (pendiente de revisar, sin copiar viñetas) y tabla de versiones aprobadas.

Marcas en todos los datos: `[✓ Vol X pág. Y]` lo dice la obra, con la página del PDF de la edición usada (la preferida desde el 30 nov 2026) · `[✓ cap. N]` lo dice la obra (marca antigua, vale) · `[◇]` diseño del estudio · `[◇ recomendado]` propuesta nueva para un hueco, con su motivo · `[◇ pendiente de PDF]` provisional.

**Variantes dentro de una fase:** si solo cambia un detalle por un suceso de la obra (por ejemplo, la túnica antes y después del latigazo), la fase se parte con letra (`SUNNY-F1a`, `SUNNY-F1b`) y la ficha dice cuál es la que vale sin letra.

**Sección 17:** la escribe **artista-prompts**. En una ficha nueva, el director de arte deja el encabezado con «Pendiente: artista-prompts».

**Filtro de Higgsfield:** los prompts nunca dicen edades, "boy", "teen", "child", "slave", "malnourished", pies descalzos, sangre ni gore; los personajes van siempre vestidos. Muertes y heridas fuertes: fuera de cuadro, silueta o tinta negra.

Cuando un personaje cambia de ropa en otro arco, se añade una fase y una referencia nueva; no se crea otra ficha.

## Shadow Slave (Primera Pesadilla)
| Ficha | Tipo | Fases | Estado de referencia |
|---|---|---|---|
| [Sunny](shadow-slave/sunny.md) | Protagonista | F0 mundo real · F1a encadenado, antes del latigazo · F1b encadenado, después (= F1) · F2 sin grilletes · F3 capa y botas · F4 herido | F0, F1b, F2, F3, F4 y expresiones aprobadas; **F1a: generar** (REF-72) |
| [Héroe (Auro of the Nine)](shadow-slave/heroe.md) | Personaje | F1 impecable · F2 sucio y rayado · F3 envenenado | Aprobadas (F3 con nota) |
| [Erudito (Scholar)](shadow-slave/erudito.md) | Personaje | F1 encadenado · F2 liberado · F3 capa y arma | Aprobadas |
| [Shifty](shadow-slave/shifty.md) | Personaje | F1 encadenado · F2 liberado · F3 anillos, débil | Aprobadas |
| [Veterano del látigo](shadow-slave/veterano-latigo.md) | Personaje | F1 de servicio · F2 moribundo | F1 aprobada (REF-35); F2 en silueta |
| [Esclavo corpulento](shadow-slave/esclavo-corpulento.md) | Personaje | F1 encadenado | Aprobada (REF-36 v5) |
| [Prisioneros de la caravana](shadow-slave/esclavos-caravana.md) | Genérico | F0 caravana fantasma (sueño) · F1 encadenados | F1 aprobada (REF-38); F0 es efecto (SS-FX-12) |
| [Soldados imperiales](shadow-slave/soldados-imperiales.md) | Genérico | F1 escolta | Aprobada con nota (REF-37) |
| [Policía viejo](shadow-slave/policia-viejo.md) | Personaje (cap. 1) | F1 sala blindada | Aprobada (REF-39) |
| [Oficial del vestíbulo](shadow-slave/oficial-vestibulo.md) | Secundario menor (cap. 1) | F1 vestíbulo | Generar si el storyboard le da plano (REF-73) |
| [Policías de la sala blindada](shadow-slave/policias-sala-blindada.md) | Genérico (cap. 1) | F1 sala blindada | Generar (REF-74) |
| [El Rey de la Montaña](shadow-slave/rey-de-la-montana.md) | Criatura | F1 bulto de nieve · F2 desplegado · F3 tras la caída · F4 muerte | Generar (prioridad 1) |
| [Larva del Rey](shadow-slave/larva-rey-montana.md) | Criatura | F1 aturdida · F2 rápida | Generar |
| [Sombras del Dios de la Sombra](shadow-slave/sombras-del-dios.md) | Entidad | F1 quietas · F2 despiertan · F3 tentáculos · F4 vuelven | Generar |
| [Caballo blanco de Héroe](shadow-slave/caballo-blanco-heroe.md) | Criatura | F1 montado | Aprobada (REF-40) |
| [Bueyes del carro](shadow-slave/bueyes-carro.md) | Criatura | F1 uncidos · F2 muertos | Solo si hace falta |

Índice de la llegada a la Pesadilla (antes y después de entrar): [`peleas/shadow-slave-sunny-vs-rey-montana/02-secuencias/llegada-pesadilla/fichas.md`](../../peleas/shadow-slave-sunny-vs-rey-montana/02-secuencias/llegada-pesadilla/fichas.md).

Referencia grupal antigua: [`humanos-primera-pesadilla-v1.png`](shadow-slave/referencias/humanos-primera-pesadilla-v1.png) (29 nov 2026). **Superada** para Héroe, Erudito, Shifty y el vestuario de Sunny.
