# El camino empedrado nevado

Obra: *Shadow Slave*, de Guiltythree. Cap. 2. La caravana sube de noche.
Marcas: `[✓ cap. N]` lo dice la novela · `[◇]` diseño del estudio.

---

## 1. Estado
| Qué | Estado |
|---|---|
| Referencia | Ninguna. |
| Establishing con la caravana | **Generar.** Prioridad media. |

## 2. En la obra
- Camino **antiguo, empedrado**, cubierto de nieve. **Pared de roca a la derecha** y **abismo negro sin fondo a la izquierda** (mirando cuesta arriba). Viento muy fuerte. Noche de luna brillante [✓ cap. 2].
- Por él sube la caravana: prisioneros encadenados, soldados, Héroe a caballo, el carro [✓ cap. 2–3].

## 3. Geografía y distribución
- Ancho: unos 3 m, lo justo para el carro [◇].
- **Regla de dirección de pantalla [◇]:** en planos laterales la caravana avanza de **izquierda a derecha**; así la pared queda **detrás** de ellos y el abismo **delante**, hacia cámara. En planos frontales (cuesta arriba) la pared va a la derecha de cuadro y el abismo a la izquierda, como en la novela.
- Losas grandes, irregulares, gastadas; asoman entre la nieve [✓ empedrado; forma ◇].

## 4. Elementos fijos
| Elemento | Detalle | Origen |
|---|---|---|
| Losas antiguas | Grises, gastadas, alguna rota | [✓ antiguo, empedrado] |
| Pared de roca | Basalto negro con hielo | [✓ cap. 2] |
| Abismo | Negro total, sin fondo visible, borde sin pretil | [✓ cap. 2] |
| Mojones de piedra | Cada tanto, viejos y medio caídos, en el borde del abismo | [◇] (insinúan que fue camino de peregrinos) |

## 5. Luz y clima por momento
| Momento | Luz | Clima |
|---|---|---|
| Cap. 2 · subida | **Luna desde el lado del abismo** (es el cielo abierto): ilumina las caras de cara al abismo y deja la pared en semisombra. Regla fija para todo el video en exteriores [◇] | Viento muy fuerte, nieve horizontal, aliento visible |

## 6. Color
| Uso | Hex |
|---|---|
| Losas | `#5E6268` |
| Pared | `#1A1C22` |
| Abismo | `#05070C` |
| Nieve bajo luna | `#B9C6D6` |

## 7. Sonido ambiente
IDs de [`biblioteca/sonidos.md`](../../biblioteca/sonidos.md).

| Momento | Base | Capas | Planos |
|---|---|---|---|
| Cap. 2 · subida | **SS-SND-01 A**: viento muy fuerte y racheado [✓ cap. 2]; entra más por el lado del abismo (izquierda) que por el de la pared [◇] | SS-SND-02 (la cadena larga, constante, al ritmo de los pasos), SND-17 (pasos en la nieve), SS-SND-05 (cascos), SS-SND-03 (látigo), SS-SND-04 (Shifty maldiciendo, de fondo) | sunny-rey-BL-P1 a P6 |

Las runas del Aspecto (sunny-rey-BL-P4) no tienen voz: el viento baja 6 dB mientras se leen [◇].

## 8. No hacer
- Pared y abismo cambiados de lado [✓ cap. 2].
- Huesos al borde del camino: la visión de huesos es bajo la nieve del campamento [✓ cap. 2–3].
- Barandillas, árboles, antorchas a lo largo del camino [◇].

## 9. Bloques de prompt para Higgsfield
Estilo común: `dark cinematic anime, action manhwa style, clean linework, hard shadows`

**Establishing**
```
an ancient snow-covered cobblestone road climbing a black mountain at night, a sheer black rock wall on one side and a bottomless black abyss on the other with no railing and no parapet, large irregular worn flagstones, plain weathered half-fallen stone markers without carvings at the edge, a long column of shackled figures in ragged clothes linked by an iron chain climbing it beside soldiers with spears and a rider on a white horse, fierce wind blowing snow sideways, bright moonlight from the abyss side
```

**Fondo limpio**
```
an empty ancient road paved with large irregular worn grey flagstones half covered in snow, climbing a black mountainside at night, seen looking uphill: a sheer black rock wall on the right and a bottomless black abyss on the left, the abyss edge completely open with no railing, no parapet and no low wall, a few plain weathered half-fallen stone markers without carvings at the edge, wind-blown snow, bright moonlight from the abyss side, no people
```

## 10. Referencias
**Novela:** *Shadow Slave*, de Guiltythree. Cap. 2.
**Webcomic oficial** (Aethon / Laurel Pursuit), eps. 1–13: pendiente de revisar como guía de diseño, sin copiar viñetas.

| Versión | Archivo | Fecha | Estado |
|---|---|---|---|
| v1 | Establishing | — | Pendiente |
| v1 | Fondo limpio (REF-45) | 2026-11-29 | **Rehacer**: pretil de piedra a todo lo largo del borde (el borde va sin pretil [✓ cap. 2]); pared y abismo cambiados de lado; adoquines pequeños en vez de losas grandes; mojones con símbolos tallados. El bloque de §9 ya está corregido |
| v3 | Fondo limpio (REF-45) | 2026-11-29 | **Rehacer**: es la misma imagen que la v1 (no se regeneró). Generar con el bloque corregido de §9 |
| v5 | Fondo limpio (REF-45): [`ref-45-camino-empedrado-v5.png`](referencias/ref-45-camino-empedrado-v5.png) | 2026-11-29 | **Aprobada, vigente**: losas grandes irregulares, borde abierto sin pretil [✓ cap. 2], pared a la derecha y abismo a la izquierda mirando cuesta arriba, mojones lisos medio caídos, luna del lado del abismo, nieve con viento [◇] |
