# Inventario visual · Piloto bloque A (`sunny-rey-BA-P1` a `P10`)

Aplica la norma [`produccion/inventario-visual.md`](../../../../produccion/inventario-visual.md) a los 10 planos del bloque A. **Director de arte**, 29 nov 2026, **v3, pendiente de revisión.** *Shadow Slave*, de Guiltythree.

**Cambio de la v3: el método de Luis.** Ya no se generan escenas con los personajes dentro. Cada fotograma final junta tres referencias: la **ficha** del personaje, la **pose recortada** de su hoja de poses y el **fondo vacío** de su cámara. Las acciones y las poses las define el director de acción en [`poses.md`](poses.md); los ID y el formato de las hojas, la norma («Hoja de poses»).

**Regla de Luis:** si una referencia no resuelve una decisión del guion o del dibujo, no hace falta buscarla todavía. Lo que la norma pide pero el bloque A no necesita va marcado **«No hace falta (regla de Luis)»**.

Créditos: **Sí** = lámina nueva generada en Higgsfield · **No** = ya existe o es texto.

## Resumen
- **Ya existe:** las fichas de personaje (12 REF aprobadas) y el fondo C3 (REF-12 v2).
- **Falta, y cuesta créditos: 6 láminas.**
  - Fondos: REF-65 (C1) y REF-66 (C2).
  - Hojas de poses: REF-68 (L1, Rey), REF-69 (L2, Sunny con el corpulento), REF-70 (L3, Sunny bajo las rocas) y REF-71 (L4, el corpulento se vuelve larva).
  - Los 10 fotogramas finales se generan después, sobre esas tres referencias.
- **REF-67, descartada:** la pose L1-1 (el bulto, con la silueta humana de escala) cubre lo que iba a resolver.
- **Sin créditos, ya hecho:** las cámaras C1, C2 y C3 están en la planta de §3 del campamento (no hace falta croquis aparte); la luz por cámara, en §5; los prompts de REF-65 y REF-66, en §9; las filas «por generar» de las 4 hojas, en las fichas.

## Orden de generación
| # | Lámina | Por qué en este orden | Referencias de imagen que se adjuntan |
|---|---|---|---|
| 1 | **REF-65** · fondo C1, hacia la pared | Lo usan 7 de los 10 planos (P1, P3–P8). Fija la luz (la hoguera de frente contra la roca) y la escala del suelo libre, que son las que tienen que respetar las poses de L1 y L2 | REF-12 v2 |
| 2 | **REF-66** · fondo C2, contraplano | Lo usan P9 y P10. Fija el contraluz de L4, que es **de la hoguera**: la noche es sin luna [✓ Vol 01 pág. 25]. **Pendiente de reescritura** (30 nov 2026); REF-65 también | REF-12 v3 (la v2 pasa a «regenerar» por la luna) |
| 3 | **REF-68** · L1, el Rey (6 poses) | La acción principal del bloque. Va antes que L2 porque P6–P8 ponen a Sunny a escala contra el Rey | REF-01 v5, REF-02 |
| 4 | **REF-69** · L2, Sunny encadenado al corpulento (5 poses) | P1, P6, P7 y P8 | REF-03, REF-36, REF-17 |
| 5 | **REF-70** · L3, Sunny bajo la lluvia de rocas (4 poses) | Solo P2 | REF-03, REF-17 |
| 6 | **REF-71** · L4, el corpulento se vuelve larva (5 poses) | **La última**, porque es la de más riesgo con el filtro: si la bloquea, no frena las demás. Solo P9 (y la silueta desenfocada de P10) | REF-36, REF-15 v5 |
| 7 | Fotogramas `BA-P1` a `BA-P10` | Cuando las seis láminas estén aprobadas. Cada uno con ficha, pose y fondo, según la tabla «Qué pose usa cada plano» de [`poses.md`](poses.md). `BA-P4` v1 ya está aprobada y no se rehace | — |

Cada lámina pasa por el supervisor sobre su PNG original antes de que la use la siguiente.

## 1. Personajes (fichas)
| Lo que pide la norma | Lo que ya existe (REF, versión, estado) | Lo que falta | ¿Créditos? |
|---|---|---|---|
| **Sunny**, lámina de vistas de `SUNNY-F1` | REF-03 v1, aprobada | — | No |
| Sunny, cara con expresiones | REF-20 v1, aprobada: 8 expresiones de frente, entre ellas el «cálculo» de P10 | — | No |
| Sunny, cara en 3 ángulos | — | **No hace falta (regla de Luis):** P10 va de frente | No |
| **Rey**, lámina de vistas de `REY-F2` | REF-01 v5, aprobada con nota (2,5 alturas en los planos con Sunny) | — | No |
| Rey, detalle de cabeza | REF-02 v1, aprobada (P4) | — | No |
| Rey, el bulto de `REY-F1` | Bloque en §17 de la ficha. P4 v1 se aprobó sin lámina | **REF-67, descartada:** el bulto y su escala (1,4 siluetas humanas, tan alto como un jinete montado [✓ cap. 4, pág. 18]) van en la pose L1-1 de REF-68 | No |
| **Corpulento**, 1 lámina con cuerpo y cara | REF-36 v5, aprobada (calvo, túnica rasgada en la espalda) | — | No |
| **Larva** | REF-15 v5, aprobada con nota. Sale calva, como pide `LARVA-F1` | — | No |
| **Prisioneros** y **soldados**, hojas de grupo | REF-38 v1, aprobada; REF-37 v1, aprobada con nota (en el campamento, a pie) | — | No |
| Shifty y Scholar (P8 es opcional) | REF-25 v1 y REF-22 v1, aprobadas | — | No |
| Fotos de personaje | — | **Nunca para la cara ni el diseño.** Las de material no hacen falta | No |

## 2. Hojas de poses
Formato común: el de «Hoja de poses» en la norma. En resumen: fondo gris neutro sin escenario, el mismo ángulo y la misma luz en todas las poses, poses separadas sin tocarse, sin texto ni números, el vestuario igual que la ficha y una silueta humana de escala a la izquierda.

| Hoja | Lo que ya existe | Lo que falta | ¿Créditos? |
|---|---|---|---|
| **REF-68 · L1, el Rey se despliega y ataca** (C1, contrapicado; L1-1 a L1-6) | Las poses, en `poses.md`; la ficha, en REF-01 y REF-02; la fila «por generar», en la ficha del Rey | Generarla. Escala: el bulto mide 1,4 siluetas; de pie, 2,5 | Sí |
| **REF-69 · L2, Sunny encadenado al corpulento** (C1, cámara baja; L2-1 a L2-5) | Poses, fichas (REF-03, REF-36, REF-17) y la fila en la ficha de Sunny | Generarla. Sunny y el corpulento forman una sola unidad por pose; Sunny siempre a la derecha. En la hoja, los pies van con trapos, como en REF-03; el fotograma los saca de cuadro (regla A–F) | Sí |
| **REF-70 · L3, Sunny bajo la lluvia de rocas** (C3, contrapicado; L3-1 a L3-4) | Poses, ficha y fila en la ficha de Sunny | Generarla. Las rocas no van en la hoja: son el fondo y FX-06 | Sí |
| **REF-71 · L4, el cadáver se vuelve larva** (C2, picado y a contraluz; L4-1 a L4-5) | Poses, fichas (REF-36, REF-15) y fila en la ficha de la larva; las reglas de lectura, en §17 de la ficha de la larva | Generarla la última (ver abajo) | Sí |
| Hoja propia del Rey en C2 (fondo de P10) | — | **No hace falta (regla de Luis):** P10 usa L1-4 en silueta desenfocada | No |
| Pose de P4 (la cara del Rey) y de P10 (la cara de Sunny) | REF-02 + L1-2; REF-20 + REF-03 | — | No |

**L4: cómo se lee sin ser gráfica** (en la línea de la variante segura v2b de P9; el detalle está en la ficha de la larva):
- Todo va a contraluz de la hoguera (noche sin luna [✓ Vol 01 pág. 25]), como silueta: cambian el contorno y el tamaño, nunca el interior.
- La cabeza calva, la túnica gris y los grilletes con la cadena no cambian en ninguna pose, y por ellos se reconoce al corpulento.
- Las púas y las garras «crecen», nunca «revientan». La boca (L4-4) va de perfil, con los colmillos solo insinuados en el borde.
- No hay líquidos, manchas ni heridas.
- En el prompt no se escribe corpse, flesh, tearing, bursting, blood ni gore. Sí se escribe `becoming a humanoid larval creature, unsettling but not graphic`.
- Si el filtro bloquea L4-4, la hoja se hace con 4 poses, y el storyboard y el editor deciden cómo llevar el clip de L4-3 a L4-5.

## 3. Vestuario y estados
| Lo que pide la norma | Lo que ya existe | Lo que falta | ¿Créditos? |
|---|---|---|---|
| Conjuntos `SUNNY-F1`, `CORPULENTO-F1`, `PRISIONEROS-F1` y `SOLDADOS-F1` (a pie) | REF-03, REF-36, REF-38 y REF-37 (la lámina de vistas es la del conjunto) | — | No |
| Prendas separadas y detalles | Grilletes y cadena en REF-17, y puestos en REF-03, REF-36 y REF-15 | **No hace falta (regla de Luis)** | No |
| Estados: hollín en la cara de Sunny (P10), el corpulento tendido (L2-4, L2-5, L4-1) | Fragmentos en las fichas | **No hace falta lámina:** son estados del mismo conjunto | No |
| Fotos de material | — | **No hace falta (regla de Luis)** | No |

## 4. Escenario: entornos vacíos del campamento
| Lo que pide la norma | Lo que ya existe | Lo que falta | ¿Créditos? |
|---|---|---|---|
| Planta o croquis con las cámaras | §3 de [`campamento-hoguera.md`](../../../../biblioteca/escenarios/shadow-slave/campamento-hoguera.md): distribución, cámaras C1, C2 y C3, y una tabla de qué se ve, la luz, la lámina y los planos de cada una | — (**no hace falta un croquis aparte**) | No |
| Fondo C3, a lo largo de la plataforma (P2) | **REF-12 v2**, pasa a **regenerar** (30 nov 2026: tiene luna y la noche es sin luna [✓ Vol 01 pág. 25]); se genera la v3 con el «Fondo limpio» corregido de `campamento-hoguera.md` §9 | REF-12 v3 | Sí |
| **Fondo C1, hacia la pared** (P1, P3–P8) | Prompt en §9 del campamento, «Fondo C1», con REF-12 v2 como referencia de imagen. La luz: la hoguera de frente contra la roca negra; sin luna [✓ Vol 01 pág. 25], el único frío es el resplandor de la nieve [◇ recomendado] | **REF-65**, pendiente de reescritura (30 nov 2026): no generar hasta que artista-prompts corrija el bloque y se apruebe REF-12 v3. Sigue siendo la primera de la cola | Sí |
| **Fondo C2, contraplano hacia el abismo** (P9, P10) | Prompt en §9 del campamento, «Fondo C2», con REF-12 v2 como referencia de imagen. La luz: contraluz de la hoguera, con el abismo y el cielo negro cubierto detrás, sin luna ni estrellas [✓ sin luna, Vol 01 pág. 25; resto ◇ recomendado] | **REF-66**, pendiente de reescritura (30 nov 2026) | Sí |
| Más fondos, variantes y fotos | REF-49 v6 (tras la masacre, caps. 7–8) | **No hace falta (regla de Luis)** en el bloque A | No |

## 5. Objetos
| Lo que pide la norma | Lo que ya existe | Lo que falta | ¿Créditos? |
|---|---|---|---|
| Grilletes y cadena; puestos | REF-17 v1; puestos en REF-03, REF-36 y REF-15 | — | No |
| Carro con cuñas (en los fondos) | REF-13 v1, y dentro de REF-12 v2 | — | No |
| Bloodbane (en los fondos) | REF-60 v1, con nota (matas pequeñas), y dentro de REF-12 v2 | — | No |

## 6. Escena y plano
| Lo que pide la norma | Lo que ya existe | Lo que falta | ¿Créditos? |
|---|---|---|---|
| 1 boceto por plano real (10) | Las filas `BA-P1` a `BA-P10` de `pelea.md` (con el fondo de cada una en la columna Escenario) y la tabla «Qué pose usa cada plano» de `poses.md` | — | No |
| Fotograma final (10) | `BA-P4` v1, aprobada | Los otros 9, con ficha, pose y fondo, al final de la cola | Sí (cuando lleguen) |
| Luz, ambiente y composición | La tabla de luz por cámara (§5 del campamento) y la biblia visual | **No hace falta (regla de Luis)** | No |

## Lo que falta, por puesto
| Puesto | Qué | ¿Créditos? |
|---|---|---|
| artista-prompts | Escribir los prompts de REF-68 a REF-71 con el bloque de formato de la norma y las reglas de L4; ya tiene los de REF-65 y REF-66. Quitar REF-67 de la cola de `prompts.md` | No |
| Luis | Generar, en este orden: REF-65, REF-66, REF-68, REF-69, REF-70 y REF-71. Después, los fotogramas | Sí: 6 láminas, más los 9 fotogramas |
| supervisor-calidad y productor | Revisar cada lámina sobre su PNG antes de la siguiente, y registrarla | No |
| director-accion | Confirmar que en REF-69 los pies de Sunny van con trapos (en `poses.md` dice «fuera de cuadro o tapados»; en la hoja no hay nieve que los tape) | No |
| director-arte | Revisar la luz y la escala de cada hoja contra REF-65 y REF-66 cuando lleguen | No |
