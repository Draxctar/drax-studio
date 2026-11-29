# Inventario visual de preproducción

Norma del estudio para saber **qué referencias visuales hacen falta antes de generar planos, y cuántas**. Parte de la propuesta de Luis (29 nov 2026) y la adapta a cómo trabaja Drax Studio. La aplica el director de arte en cada bloque o piloto; el supervisor de calidad revisa las láminas y el productor las registra (ver [`flujo.md`](flujo.md)).

## Regla de Luis
> **Si una referencia no resuelve una decisión del guion o del dibujo, no hace falta buscarla todavía.**

Las cantidades de abajo son un **máximo**, no un mínimo. Cada lámina o foto que se pida tiene que poder nombrar la decisión que resuelve y los planos a los que sirve. Si no, se marca «no hace falta todavía» y se deja para cuando un plano la necesite.

## Cómo trabajamos
1. **Reutilizar antes de crear.** Antes de pedir nada se busca en `personajes/<obra>/`, `escenarios/<obra>/`, `objetos/<obra>/` y `biblioteca/efectos.md`. Una REF aprobada de otra pelea de la misma obra vale tal cual. Solo se genera lo que no tenga referencia aprobada (ver [`personajes/README.md`](../personajes/README.md)).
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
| Lámina de poses típicas | 1, con 4 poses | Solo si la coreografía repite una postura propia del personaje (una guardia, un gesto de poder) en 3 planos o más |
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
| Boceto por plano real | 1 | Es la **fila del storyboard** (encuadre, ángulo, eje y luz) más la imagen v1 del plano. No se dibuja un boceto aparte |
| Luz, ambiente y composición | 0 aparte | Los resuelven la biblia visual (luz por acto) y la tabla de luz de la ficha del escenario. Una foto de luz solo hace falta si un acto tiene una luz que ninguna REF resuelve |

## Cómo se pide una lámina nueva
1. Comprobar que no existe (paso 1 de «Cómo trabajamos»).
2. Nombrar la decisión que resuelve y los planos que la necesitan.
3. El director de arte escribe el bloque en la ficha (en inglés), con ID `REF-NN` propuesto.
4. El artista de prompts la pasa a `prompts.md` y Luis la genera en Higgsfield.
5. El supervisor la revisa sobre el PNG original y el productor la registra.

Ejemplo aplicado: [piloto del bloque A](../peleas/shadow-slave-sunny-vs-rey-montana/piloto-bloque-a/inventario.md).
