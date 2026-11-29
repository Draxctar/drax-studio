# Piloto · Bloque A, El Rey cae

**Estado:** paquete de prueba documental; no es una orden de gastar créditos ni una aprobación G2. Base: `0f2b850`, `prompts.md` v7, capítulo 4. Obra: *Shadow Slave*, de Guiltythree. Trabajo de la sesión principal, sin invocación independiente de agentes.

## Material que se reutiliza

REF-01 v5 (Rey), REF-02 v1 (cabeza), REF-03 v1 (Sunny encadenado), REF-12 v1 (campamento), REF-15 v5 (larva), REF-17 v1 (cadena), REF-20 v1 (expresiones), REF-36 v5 (corpulento), REF-37 v1 (soldados), REF-38 v1 (caravana). Las rutas y SHA están en `../agentes/evidencia/DS-CTX-001.json`. Se comprobó su presencia en los árboles de GitHub, no su apariencia. Consultar las notas aplicables de REF-01, REF-15 y REF-37 antes de generar.

## Montaje de prueba previsto

| Plano | Segundos | Destino final | Referencias |
|---|---:|---|---|
| BA-P1 | 5 | Fija | 12, 03, 38, 36, 37, 17 |
| BA-P2 | 2 | Video | 12, 38 |
| BA-P3 | 3 | Fija | 01, 12 |
| BA-P4 | 2 | Video | 02, 01 |
| BA-P5 | 4 | Video | 01, 12 |
| BA-P6 | 2 | Video | 01, 03, 36, 17 |
| BA-P7 | 1 | Video | 03, 36, 17, 01 |
| BA-P8 | 4 | Fija | 12, 03, 01, 38 |
| BA-P9 | 4 | Video | 15, 12 |
| BA-P10 | 5 | Fija | 03, 20, 01 |

Total: 32 s, 768 fotogramas a 24 fps. Para la animática se usan imágenes fijas de los diez planos; la columna Video no autoriza generar clips todavía. Narración N6 y N7 según storyboard, sin escribir texto nuevo ni atribuir al canon una propuesta. Imagen y audio reales siguen pendientes de disponibilidad y revisión.

## Cambios propuestos, separados del original

### BA-P3 · Un solo estado de imagen

Variante de prueba [◇], pendiente de storyboard y director de arte. Conserva REY-F1, tamaño, pelaje, campamento y encuadre; elimina la acción futura que compite con el estado plegado. No sustituye silenciosamente el bloque maestro ni el prompt v7.

```text
Wide shot, low angle, single still frame: a huge folded mound of dirty snow-covered fur, the size of a rider on horseback, resting motionless in the middle of the camp. The body remains fully folded, crusted with ice, with the tip of one long bone claw showing. The fall has finished. No unfolding or standing pose. Set: a night camp in a clearing on a black mountainside, an overhanging black rock ledge with icicles, a great bonfire in the center, a heavy wooden cart parked sideways at the high end with its back to a bottomless black abyss, red berry bushes in the snow by the rock wall, warm firelight and cold moonlight. Light and color: churned firelight from below, smoke. dark cinematic anime, action manhwa style, clean linework, hard shadows, 16:9
```

Prueba de cierre: la imagen muestra el bulto REY-F1, no al monstruo desplegado ni una secuencia de poses; enlace visual coherente entre BA-P2 y BA-P4. Verificarlo exige inspeccionar la imagen real.

### BA-P10 · Cámara de la fija

Mantener descripción de personajes, luz y lectura táctica. Quitar de la instrucción de imagen las dos velocidades de cámara incompatibles. El editor conserva el empuje documentado 100 % → 112 % durante 5 s; no añadir un movimiento generativo. La variante completa debe revisarla el artista de prompts con el storyboard; no se declara ya corregido el original.

### C02, C28 y C03 · Prueba técnica posterior

C02: 8 s conserva los tramos 0,5–2,5 y 2,5–6,5 con margen. La alternativa de 6 s no es utilizable con ese montaje. C28: la alternativa ya documentada de 10 s conserva el margen al usar hasta 8 s. Ambas son propuestas verificadas aritméticamente, no cambios aprobados de presupuesto.

C03: comparar modelo y resultado contra la iluminación aprobada de hoguera y luna. Decidir entre editor y VFX cómo aplicar FX-01 sin duplicarlo. Igualar imagen inicial, prompt, duración y ajustes admitidos para cualquier comparación real; registrar archivos y parámetros, no puntuaciones inventadas. Los modelos citados en la documentación son candidatos históricos, no recomendaciones actuales verificadas.

## Colaboración y cierre

Archivista entrega la correspondencia de versiones; arte valida notas y continuidad; storyboard y prompts resuelven estados incompatibles; editor verifica duración y ritmo; sonido aporta voz provisional; calidad revisa los archivos reales. Productor registra decisiones, no autoaprobaciones.

En esta sesión se han aplicado internamente esas responsabilidades a la revisión documental. No se atribuye una revisión independiente a los perfiles guardados. El informe `../agentes/DS-CTX-001-informe.md` y sus resultados de Python son el punto de reanudación.
