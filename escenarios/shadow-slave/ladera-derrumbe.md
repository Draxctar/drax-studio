# La ladera del derrumbe (la escalada y la caída de Shifty)

Obra: *Shadow Slave*, de Guiltythree. Caps. 9–10 (y vista desde arriba en el 11).
Marcas: `[✓ cap. N]` lo dice la novela · `[◇]` diseño del estudio.

---

## 1. Estado
| Qué | Estado |
|---|---|
| Referencia | Ninguna. |
| Establishing | **Generar.** Prioridad media (bloque G). |

## 2. En la obra
- Para llegar al sendero de los peregrinos hay que **escalar la ladera**: **empinada, helada e inestable** por un **derrumbe de rocas** que destruyó el camino [✓ cap. 9; datos finales §8]. Sunny deja aquí su espada corta porque pesa [✓ cap. 9].
- Al día siguiente de la guardia, **hacia el mediodía**, Shifty, débil, resbala en una **roca con hielo**, cae de espaldas, rueda ladera abajo y muere contra una **roca grande** [✓ cap. 10; datos finales §1].
- Siguen subiendo unas horas; desde el borde del sendero ven las **manchas en las rocas**, sin el cuerpo [✓ cap. 11].
- El aire es muy fino a esa altura [✓ cap. 11].

## 3. Geografía y distribución [◇ salvo lo marcado]
- Pendiente de unos 50° hecha de bloques sueltos del derrumbe, placas de nieve dura y losas con hielo negro [✓ empinada, helada, inestable].
- Restos del camino imperial roto asomando entre los bloques: losas como las del [camino empedrado](camino-empedrado.md) [✓ el derrumbe destruyó el camino; restos ◇].
- Arriba, el borde del [sendero](sendero-peregrinos.md); abajo, la **roca grande** negra donde termina la caída [✓].
- Se sube en fila, con las manos; Shifty va el último o penúltimo [◇].

## 4. Elementos fijos
| Elemento | Detalle | Origen |
|---|---|---|
| Bloques del derrumbe | Roca negra angulosa, suelta | [✓ cap. 9] |
| Roca con hielo | Losa lisa con hielo negro, a media ladera | [✓ cap. 10] |
| Roca grande | Bloque negro redondeado al pie | [✓ cap. 10] |
| Restos del camino | Losas rotas | [◇] |
| La espada corta de Sunny | Abandonada al pie de la escalada, cap. 9 | [✓ la deja; dónde ◇] |

## 5. Luz y clima por momento
| Momento | Luz | Clima |
|---|---|---|
| Inicio de la escalada (cap. 9–10, mañana) | Gris blanquecino, sol tapado | Frío extremo, aire fino |
| Caída de Shifty (cap. 10, hacia mediodía) | Gris blanco plano, sol alto tapado, sombras cortas | Ráfagas |
| Vista desde el sendero (cap. 11, tarde) | Luz de tarde gris | Viento fuerte |

## 6. Color
| Uso | Hex |
|---|---|
| Nieve de día | `#C9CED3` |
| Roca | `#1A1C22` |
| Hielo negro | `#2A3440` |
| Manchas (de lejos) | `#3E1F1C` |

## 7. Sonido ambiente
IDs de [`biblioteca/sonidos.md`](../../biblioteca/sonidos.md).

| Momento | Base | Capas | Planos |
|---|---|---|---|
| Escalada (caps. 9–10) | **SS-SND-01 C**: aire fino, ráfagas que silban, poco grave [✓ cap. 9–11: aire muy fino] | SS-SND-14 B (piedras sueltas del derrumbe [✓ cap. 9]), SND-17, SND-14 (respiración cansada) | sunny-rey-BR-P9, sunny-rey-BG-P9 |
| Caída de Shifty (cap. 10) | SS-SND-01 C en ráfagas | Sin música. SND-17 (pie que resbala), grito cortado por el viento, SND-04 y SND-12 (el choque, fuera de cuadro) | sunny-rey-BG-P10, P11 |
| Después | Solo SS-SND-01 C | nada | sunny-rey-BG-P12 |

## 8. No hacer
- Un acantilado vertical: es una ladera empinada por la que se rueda [✓ cap. 10].
- El golpe de Shifty contra la roca dentro de cuadro: se corta antes.
- El cuerpo de Shifty en la vista del cap. 11: ya no está [✓ cap. 11].
- Sendero tallado aquí: el sendero empieza arriba [✓ cap. 11].

## 9. Bloques de prompt para Higgsfield
Estilo común: `dark cinematic anime, action manhwa style, clean linework, hard shadows`

**Establishing**
```
a steep unstable slope of a rockslide on a jagged black mountain, loose angular black boulders, broken old paving stones of a destroyed road, hard snow and slabs of black ice, a large rounded black boulder at the bottom, four small figures climbing in a line using their hands, flat grey midday light, gusting wind
```

**Fondo limpio**
```
an empty steep unstable rockslide slope on a black mountain, loose angular boulders, broken paving stones, hard snow and black ice, a large rounded black boulder at the bottom, flat grey daylight, no people
```

**Fondo limpio · vista desde arriba (cap. 11)**
```
looking down from a narrow carved path at a steep rockslide slope below, a large black boulder at the bottom with dark stains on the nearby rocks and no one there, grey afternoon light
```

## 10. Referencias
**Novela:** *Shadow Slave*, de Guiltythree. Caps. 9–11; datos finales §1, §8, §9.
**Webcomic oficial** (Aethon / Laurel Pursuit), eps. 1–13: pendiente de revisar como guía de diseño, sin copiar viñetas.

| Versión | Archivo | Fecha | Estado |
|---|---|---|---|
| v1 | Establishing | — | Pendiente |
| v1 | Fondo limpio (REF-34): [`ref-34-ladera-derrumbe-v1.png`](referencias/ref-34-ladera-derrumbe-v1.png) | 2026-11-29 | Aprobada con nota: bloques sueltos, hielo negro, losas rotas y la roca grande al pie [✓ cap. 9–10]; la roca sale gris medio: en edición, bajarla al negro `#1A1C22` |
| v1 | Vista desde arriba, cap. 11 (REF-52): [`ref-52-ladera-derrumbe-desde-arriba-v1.png`](referencias/ref-52-ladera-derrumbe-desde-arriba-v1.png) | 2026-11-29 | Aprobada: el sendero estrecho a un lado, la roca grande con manchas oscuras y ningún cuerpo [✓ cap. 11] |
