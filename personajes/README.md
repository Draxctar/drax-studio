# Fichas técnicas de personaje

## Reutilizar antes de crear
Antes de escribir un prompt o gastar créditos en Higgsfield, busca si ya existe:
1. **Diseño del personaje:** su ficha aquí (descripción fija y referencias aprobadas).
2. **Golpe o poder:** la sección de golpes y poderes de su ficha, por ID (por ejemplo `SUNNY-G01`).
3. **Efecto:** [`biblioteca/efectos.md`](../biblioteca/efectos.md), por ID (por ejemplo `FX-01`).
Si hay un clip o imagen aprobada, se usa esa como referencia o se reutiliza tal cual. Solo se genera lo que no existe, y al aprobarlo se registra en la ficha o en la biblioteca.

Una ficha por personaje, separada de las peleas, para que su diseño no cambie entre planos ni entre videos. La escribe y la cuida el **director de arte**.

- Viven en `personajes/<obra>/<personaje>.md`, con sus imágenes aprobadas en `personajes/<obra>/referencias/`.
- Cada ficha trae: estado, estilo de pelea, golpes y poderes con ID y prompt, datos de la obra, silueta y proporciones, rasgos fijos, vestuario por arco, objetos y armas, color, expresiones, cómo se mueve, qué no hacer, prompts para Higgsfield (en inglés) y la tabla de referencias aprobadas por versión.
- Son las "hojas de la biblia visual" que cita la ficha por plano en [`produccion/flujo.md`](../produccion/flujo.md), en el campo **Referencias aprobadas**.
- Cuando un personaje cambia de ropa en otro arco, se añade una línea en **Vestuario por arco** y una referencia nueva; no se crea otra ficha.
- Los prompts no dicen edades ni "slave" y muestran a los personajes vestidos: el filtro de Higgsfield rechaza lo contrario.

## Shadow Slave
- [Sunny](shadow-slave/sunny.md)
- [Héroe](shadow-slave/heroe.md)
- [Erudito](shadow-slave/erudito.md)
- [Shifty](shadow-slave/shifty.md)
- [El Rey de la Montaña](shadow-slave/rey-de-la-montana.md)
