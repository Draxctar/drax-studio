# Inventario visual de preproducción

Norma del estudio para saber **qué referencias visuales hacen falta antes de generar planos, y cuántas**. Parte de la propuesta de Luis (29 nov 2026) y la adapta a cómo trabaja Drax Studio. La aplica el director de arte en cada bloque o piloto; el supervisor de calidad revisa las láminas y el productor las registra (ver [`flujo.md`](flujo.md)).

## Regla de Luis
> **Si una referencia no resuelve una decisión del guion o del dibujo, no hace falta buscarla todavía.**

Las cantidades de abajo son un **máximo**, no un mínimo. Cada lámina o foto que se pida tiene que poder nombrar la decisión que resuelve y los planos a los que sirve. Si no, se marca «no hace falta todavía» y se deja para cuando un plano la necesite.

## Cómo trabajamos
1. **Reutilizar antes de crear.** Antes de pedir nada se busca en `biblioteca/personajes/<obra>/`, `biblioteca/escenarios/<obra>/`, `biblioteca/objetos/<obra>/` y `biblioteca/efectos.md`. Una REF aprobada de otra pelea de la misma obra vale tal cual. Solo se genera lo que no tenga referencia aprobada (ver [`biblioteca/personajes/README.md`](../biblioteca/personajes/README.md)).
2. **Las láminas son hojas de referencia generadas en Higgsfield.** El prompt va en inglés y sale de la ficha, que a su vez sale de la **novela** (y del **webcomic oficial**, que sirve como guía de diseño, sin copiar viñetas). Siguen las reglas del filtro: nadie va desnudo ni descalzo, no se dan edades ni se usan "boy", "teen", "child", "slave" ni "malnourished", y no hay sangre ni gore. Cada lámina **cuesta créditos**.
3. **Cada lámina lleva su ID `REF-NN`**, que es único en la obra y nunca se reutiliza. El archivo se llama `ref-NN-<slug>-vN.png` y se guarda en la carpeta `referencias/` de su ficha, con una fila (versión, fecha y estado) en la tabla de referencias de la ficha. Una versión nueva de la misma lámina mantiene el ID y sube la `vN`.
4. **Las fotos reales solo sirven para material, luz y textura.** Por ejemplo: cómo brilla el hierro oxidado con la luz de una hoguera, cómo queda la nieve pisada de noche o cómo es la roca negra mojada. **Nunca** se usan para la cara, el cuerpo ni el diseño de un personaje, ni de su vestuario como diseño, porque todo eso sale de la novela. Tampoco se suben como imagen de referencia de un personaje ni salen en el video. No llevan `REF`: se anotan en la ficha que las usa, con su fuente y la decisión que resuelven. No cuestan créditos, pero sí tiempo.
5. **Toda lámina pasa por revisión** sobre su PNG original, nunca sobre una hoja de contacto. Hasta que esté «Aprobada» o «Aprobada con nota» en la ficha y en `registro.md`, ningún plano la cita.

## Cantidades y cuándo aplican

### 1. Personajes
| Qué | Cantidad | Cuándo aplica |
|---|---|---|
| Lámina de vistas: cuerpo en 4 vistas (frente, 3/4, perfil y espalda) | 1 por **fase de vestuario** | Siempre, para todo personaje con nombre o que se vea en un plano medio o más cerca. Va antes del primer plano en que salga esa fase |
| Lámina de cara: expresiones | 1, con unas 6 expresiones de frente | Solo para los principales con primeros planos de cara en el guion. Los **3 ángulos** solo se añaden si algún primer plano va de perfil o en 3/4 |
| Hoja de poses de una acción | 1 por acción, con 4 a 6 poses | En el **fotograma compuesto** (ver «Hoja de poses»), una por cada acción que el director de acción defina en el bloque. Sustituye a la antigua lámina de 4 poses típicas |
| Lámina de detalle | 1 (cabeza, mano, arma natural) | Solo si hay un primer plano de esa parte y la lámina de vistas no la resuelve a ese tamaño |
| Lámina de escala | 1, con una silueta humana al lado | Solo para criaturas o personajes cuyo tamaño da la novela y que comparten plano con humanos |
| Secundario menor | 1 lámina con cuerpo y cara | Siempre que tenga un papel en un plano. Un grupo de figuras de fondo (prisioneros, soldados) lleva una sola hoja de grupo con 3 a 5 figuras |
| Fotos | **0 para la cara y el diseño.** Como mucho, 2 de material | Solo si un rasgo es un material (pelaje, hueso, metal) que la lámina no resuelve |

### 2. Vestuario y estados
| Qué | Cantidad | Cuándo aplica |
|---|---|---|
| Lámina del conjunto: frente y espalda | 1 por conjunto que salga en el guion | En el estudio, **la lámina de vistas de cada fase ya es la lámina del conjunto**: no se hace otra. Se empieza por el conjunto base |
| Prendas separadas y detalles | Dentro de la misma lámina | Solo si un detalle se lee en plano y tiene que quedar fijo: un desgarro, una insignia, un arma al cinto |
| Estados (sucio, mojado, hollín, rayado) | **0 láminas**: un fragmento de prompt en la ficha | Es el mismo conjunto. Solo pide lámina propia si el estado cambia la silueta o se ve de cerca en 3 planos o más (por ejemplo, `HEROE-F2`) |
| Fotos | 2 a 4 por material | Solo si el material (lana, cuero, hierro) es una decisión abierta |

### 3. Escenario
| Qué | Cantidad | Cuándo aplica |
|---|---|---|
| Planta o croquis (texto, en §3 de la ficha) | 1 por lugar | Siempre. Además de la distribución, lleva **las posiciones de cámara** y qué fondo usa cada una. No se hace un croquis aparte si la planta de §3 ya lo dice |
| Lámina de establishing o fondo limpio | 1 por lugar | Siempre que el lugar salga en un plano |
| Fondos por dirección de cámara | Hasta 5 por lugar | Uno por cada dirección de cámara que use el storyboard. El **contraplano** es obligatorio en los lugares recurrentes donde la cámara cambia de eje. Antes de pedir un fondo se mira si el establishing ya lo resuelve |
| Variantes de hora o de estado (noche, día, tras la masacre) | 1 por variante | Solo si el guion pasa por ese momento en ese lugar |
| Fotos | Hasta 6 (2 de material, 2 de luz y 2 de ambiente) | Solo si una decisión de material o de luz no la resuelve ninguna REF. Las panorámicas, calles, fachadas e interiores de la propuesta de Luis solo aplican a lugares del mundo real (la ciudad de Sunny), y ahí con un máximo de 12 |

### 4. Objetos
| Qué | Cantidad | Cuándo aplica |
|---|---|---|
| Lámina de objeto: frente, lado y detalle | 1 por objeto | Siempre que el objeto tenga un papel en un plano o en un golpe |
| Cómo se ve en la mano o puesto | Dentro de la misma lámina, o en la lámina del personaje | Solo si se manipula en plano. Si ya se ve puesto en la lámina del personaje (por ejemplo, los grilletes), no hace falta otra |
| Variantes de estado (roto, enfundado) | 1 por variante | Solo si el guion la muestra |
| Fotos | 1 o 2 de material | Solo si el material es una decisión abierta |

### 5. Escena y plano
| Qué | Cantidad | Cuándo aplica |
|---|---|---|
| Boceto por plano real | 1 | Es la **fila del storyboard** (encuadre, ángulo, eje y luz) más la tabla «qué pose usa cada plano» del director de acción. No se dibuja un boceto aparte |
| Fotograma final | 1 por plano | Junta **tres referencias**: la ficha del personaje (lámina de vistas), la pose recortada de su hoja de poses y el fondo vacío de la cámara (ver «Hoja de poses») |
| Luz, ambiente y composición | 0 aparte | Los resuelven la biblia visual (luz por acto) y la tabla de luz de la ficha del escenario. Una foto de luz solo hace falta si un acto tiene una luz que ninguna REF resuelve |

## Hoja de poses (fotograma compuesto)
**Método de Luis (29 nov 2026).** Ya no se generan escenas con los personajes dentro. Se generan por separado:
1. los **entornos vacíos**, uno por posición de cámara (fondo sin gente);
2. las **fichas de personaje** (las láminas de vistas que ya hay);
3. las **hojas de poses**.

Cada fotograma final junta tres referencias: **ficha + pose recortada + fondo**. Las acciones y sus poses las define el director de acción (en `piloto-<bloque>/poses.md` o en la coreografía). El director de arte da los ID y fija el formato.

**ID.** Cada hoja es una lámina más: lleva su `REF-NN` de la numeración de la obra y una fila en la ficha del personaje principal de la hoja (y en la del otro, si sale uno). Las poses se citan como `REF-NN · L1-3` (hoja y pose del director de acción). Archivo: `ref-NN-<personaje>-poses-<bloque>-vN.png`, en la carpeta `referencias/` de la ficha.

**Formato visual (obligatorio en todas las hojas):**
| Regla | Qué quiere decir |
|---|---|
| Fondo neutro sin escenario | Gris plano y liso. Sin suelo dibujado, sin nieve, sin cielo y sin objetos del lugar, salvo los que lleva el personaje (cadena, grilletes). Sin sombras proyectadas, para que la pose se recorte limpia |
| Mismo ángulo en todas las poses | La cámara de la hoja (C1, C2 o C3 del escenario: altura, picado o contrapicado, distancia) es la misma de la primera a la última pose. Nada de cambiar de plano ni de lado |
| Luz de la cámara de destino | La luz es la del fondo donde se va a pegar la pose, y es la misma en toda la hoja. Por ejemplo, en C1, la hoguera de frente y desde abajo; en C2, contraluz de luna. Así el recorte encaja sin repintar |
| Poses separadas | En fila, de izquierda a derecha y en el orden de la acción, con aire entre una y otra. **Ninguna pose toca ni tapa a otra**, y ninguna se sale del cuadro. Si una pose tiene dos figuras (por ejemplo, Sunny y el corpulento), las dos forman una sola unidad: pueden tocarse entre sí, pero no con otra unidad |
| Sin texto | Sin números, rótulos, flechas, rejillas ni marcas de agua. El número de cada pose está en la ficha, no en la imagen |
| Vestuario igual que la ficha | La fase de vestuario de la lámina de vistas aprobada (pelo, ropa, grilletes, cadena, estado), idéntica en todas las poses |
| Escala marcada | Una **silueta humana gris y plana**, de pie y de frente, de 1,75 m, en el borde izquierdo, a la misma altura de suelo que las poses y sin tocarlas. Con ella se comprueban la altura de cada pose y la proporción con el fondo |
| Formato | 16:9, PNG suelto a resolución completa, sin recortar |
| Filtro | Las mismas reglas que todas las láminas: todos vestidos, sin pies descalzos, sin sangre ni gore, y las muertes y metamorfosis en silueta |

**Bloque de formato** (va al final del prompt de cada hoja, antes del estilo común):
```
pose sheet, a single row of separate full-body poses from left to right in story order, the exact same camera angle and the same lighting in every pose, poses evenly spaced and not touching or overlapping, every pose fully inside the frame, outfit identical to the reference character sheet in every pose, a plain flat grey standing human silhouette at the far left edge for scale, plain flat neutral grey background, no ground, no scenery, no cast shadows, no text, no numbers, no labels, no arrows
```

## Cómo se pide una lámina nueva
1. Comprobar que no existe (paso 1 de «Cómo trabajamos»).
2. Nombrar la decisión que resuelve y los planos que la necesitan.
3. El director de arte escribe el bloque en la ficha (en inglés), con ID `REF-NN` propuesto.
4. El artista de prompts la pasa a `prompts.md` y Luis la genera en Higgsfield.
5. El supervisor la revisa sobre el PNG original y el productor la registra.

Ejemplo aplicado: [piloto del bloque A](../peleas/shadow-slave-sunny-vs-rey-montana/02-secuencias/piloto-bloque-a/inventario.md).
