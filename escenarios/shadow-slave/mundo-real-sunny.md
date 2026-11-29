# Mundo real: el banco y la comisaría

Obra: *Shadow Slave*, de Guiltythree. Cap. 1. Escenario del gancho del video (Esqueleto, punto 0).
Marcas: `[✓ cap. N]` lo dice la novela · `[◇]` diseño del estudio.

---

## 1. Estado
| Qué | Estado |
|---|---|
| Referencia | **A · parque aprobado** (REF-43, 2026-11-29): [`ref-43-mundo-real-sunny-parque-v1.png`](referencias/ref-43-mundo-real-sunny-parque-v1.png). **C · sala blindada aprobada con nota** (REF-44, 2026-11-29): [`ref-44-mundo-real-sunny-sala-blindada-v1.png`](referencias/ref-44-mundo-real-sunny-sala-blindada-v1.png); el gris tira a lavanda: en edición, llevarlo al acero `#4A5560`. B · vestíbulo: sin referencia. |
| Establishing shots (3 zonas) | **Generar** si el gancho queda en el montaje. Prioridad media. |

## 2. En la obra
- Por la mañana, en una ciudad del futuro, zona rica. Sunny está en un **banco oxidado de un parque pequeño, frente a una comisaría**, con un café de verdad. Los ricos que van a trabajar lo miran raro; todos le parecen altísimos [✓ cap. 1].
- Dentro de la comisaría: **placas de blindaje en las paredes y nidos de torretas mal escondidos en el techo** [✓ cap. 1].
- En el sótano: sala de **paredes blindadas** con **puerta de bóveda**; una **silla voluminosa, mezcla de cama de hospital y aparato de tortura**, donde lo atan; **policías con rifles automáticos** junto a las paredes [✓ cap. 1].
- Sunny se duerme y todo se vuelve negro; la voz del Hechizo anuncia la Primera Prueba [✓ cap. 1].

## 3. Geografía y distribución
| Zona | Distribución |
|---|---|
| A · Parque | Parque pequeño de cemento y un árbol enfermo; el banco oxidado mira a la fachada de la comisaría al otro lado de una calle; torres de cristal detrás [✓ banco, parque, comisaría; resto ◇] |
| B · Vestíbulo | Mostrador con un policía; paredes forradas de placas de blindaje; en el techo, trampillas mal disimuladas de torretas [✓ cap. 1; disposición ◇] |
| C · Sala blindada | Sótano cuadrado y bajo; la silla en el centro bajo una luz cenital; puerta de bóveda redonda al fondo; policías con rifles en las paredes laterales [✓ cap. 1; disposición ◇] |

## 4. Elementos fijos
| Elemento | Detalle | Origen |
|---|---|---|
| Banco oxidado | Metal verde desconchado, óxido naranja en las patas | [✓ oxidado; color ◇] |
| Papelera | Junto al banco: Sunny falla al tirar el vaso y lo recoge | [✓ cap. 1] |
| Silla | Voluminosa: respaldo reclinable de camilla, correas acolchadas en muñecas, tobillos y pecho, brazos con cables y monitores | [✓ mezcla de cama y aparato de tortura; detalle ◇] |
| Puerta de bóveda | Redonda, de acero, con volante de cierre | [✓ puerta de bóveda; forma ◇] |
| Placas de blindaje | Paneles rectangulares de acero mate atornillados | [✓; forma ◇] |
| Torretas | Trampillas en el techo con cañones asomando | [✓ "nidos mal escondidos"] |

Personajes: [Sunny fase 0](../../personajes/shadow-slave/sunny.md), [policía viejo](../../personajes/shadow-slave/policia-viejo.md); policías con rifles: descritos aquí en los prompts.

## 5. Luz y clima por momento
| Momento | Luz | Clima |
|---|---|---|
| A · Parque, mañana | Sol de mañana frío y bajo, filtrado entre torres; sombras largas de la gente rica sobre Sunny [◇] | Despejado, gris claro [◇] |
| B · Vestíbulo | Fluorescente blanca y plana [◇] | — |
| C · Sala blindada | Una luz cenital dura sobre la silla, paredes en penumbra; luz roja de alarma girando ("Código Negro") [✓ alarma; luz ◇] | — |
| Fundido | Corte a negro total con la voz del Hechizo [✓ cap. 1] | — |

## 6. Color
El mundo real es **frío y metálico** (azul noche, acero, blanco fluorescente) [◇], el polo opuesto a la montaña (negro, nieve, fuego).
| Uso | Hex |
|---|---|
| Acero y blindaje | `#4A5560` |
| Azul noche (uniformes) | `#1E2A3A` |
| Fluorescente | `#E8F0F2` |
| Alarma | `#C4332E` |
| Óxido del banco | `#B5652E` |

## 7. Sonido ambiente
IDs de [`biblioteca/sonidos.md`](../../biblioteca/sonidos.md). Es el único tramo sin viento de montaña.

| Momento | Base | Capas | Planos |
|---|---|---|---|
| A · Parque, mañana | **SS-SND-32** (ciudad lejana) | Pasos de la gente que pasa [◇] | sunny-rey-B0-P1 |
| B · Vestíbulo | SS-SND-33 sin alarma | — | (sin plano en v1) |
| C · Sala blindada | **SS-SND-33** (zumbido, aire cerrado) | SS-SND-30 (puerta de bóveda), SS-SND-23 (alarma de Código Negro [✓ cap. 1]), muy baja bajo D1; SND-09 al dormirse | sunny-rey-B0-P2 a P4 |
| Fundido | Silencio total; sobre el negro solo la voz del Hechizo (SS-SND-22 A, H0) [✓ cap. 1] | — | sunny-rey-B0-P5 |

## 8. No hacer
- Logos, insignias o rótulos de policías o ciudades reales; texto legible.
- Que la silla parezca una silla eléctrica real o un objeto de tortura explícito: es tecnológica y médica.
- Color cálido en este escenario: el fuego es de la montaña.
- En prompts: "prisoner", edad.

## 9. Bloques de prompt para Higgsfield
Estilo común: `dark cinematic anime, action manhwa style, clean linework, hard shadows`

**Establishing · A · parque**
```
a small concrete park in a rich futuristic city in the morning, a rusty peeling green metal bench facing an armored police station across the street, glass towers behind, cold low sunlight and long shadows, well-dressed commuters walking past
```

**Establishing · C · sala blindada**
```
an underground armored room with steel-plated walls and a round vault door, a bulky reclined chair in the center that looks like a mix of a hospital bed and a restraint device with padded straps and cables, one harsh overhead light, armed police officers with rifles standing along the walls in shadow, a red alarm light sweeping the room
```

**Fondo limpio · A · parque** (sin personajes)
```
a small empty concrete park in a futuristic city, a rusty peeling green metal bench and a trash bin facing an armored police station, glass towers behind, cold morning light, no people
```

**Fondo limpio · B · vestíbulo** (sin personajes)
```
an empty police station lobby with walls lined with matte steel armor plates and badly hidden turret hatches in the ceiling, a front desk, flat white fluorescent light, no people
```

**Fondo limpio · C · sala blindada** (sin personajes)
```
an empty underground armored room with steel-plated walls, a round vault door, a bulky reclined restraint chair like a hospital bed with straps and cables under one harsh overhead light, no people
```

## 10. Referencias
**Novela:** *Shadow Slave*, de Guiltythree. Cap. 1; datos del PDF §1.
**Webcomic oficial** (Aethon / Laurel Pursuit), eps. 1–13: pendiente de revisar como guía de diseño, sin copiar viñetas.

| Versión | Archivo | Fecha | Estado |
|---|---|---|---|
| v1 | Establishing A y C | — | Pendiente |
| v1 | Fondo limpio A · parque (REF-43): `referencias/ref-43-mundo-real-sunny-parque-v1.png` | 2026-11-29 | Aprobada |
| v1 | Fondo limpio C · sala blindada (REF-44): `referencias/ref-44-mundo-real-sunny-sala-blindada-v1.png` | 2026-11-29 | Aprobada con nota (quitar el lavanda en edición) |
