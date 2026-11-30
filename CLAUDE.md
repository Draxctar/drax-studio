# Drax Studio

Productora de videos de peleas legendarias (Shadow Slave, El Mecánico Legendario y otras) para YouTube, TikTok y Shorts. Tono épico y duro, fiel a la obra original, siempre con crédito al autor. Todo en español; lo que va al motor de IA, en inglés.

Cada puesto del estudio es un agente en `.claude/agents/`. Orden de trabajo (flujo v2, detalle en `produccion/flujo.md`):

1. productor (abre la pelea y lleva el tablero)
2. investigador-obra
3. guionista
4. director-accion
5. **Revisión 1** · guion y continuidad (supervisor-calidad)
6. director-arte (fichas, REF y guion de color)
7. storyboard (línea de tiempo y tarjetas)
8. artista-prompts (prompt del fotograma)
9. Luis genera los fotogramas → **R2a** · visto bueno del fotograma (supervisor-calidad)
10. sonido-voz (voz temporal)
11. storyboard + editor (animática) → **Revisión 2** · animática; las duraciones quedan congeladas
12. artista-prompts (prompt de video, con la duración congelada)
13. Luis genera los clips → **R3a** · sesión de revisión, cupo de 2 intentos por toma
14. editor (montaje y capa de color común)
15. sonido-voz (voz final, música y efectos)
16. **Revisión 3** · plano terminado en secuencia (supervisor-calidad)
17. marketing

Un solo sitio por dato: el estado de cada toma en `peleas/<pelea>/00-produccion/tablero.md`; las decisiones en `registro.md`; el detalle de las revisiones en `revisiones.md`.

Reutilizar antes de crear: personajes, escenarios, objetos, efectos y sonidos viven en `biblioteca/`, cada uno con ID, REF aprobadas y prompt. Los planos citan esos IDs y copian sus bloques tal cual; solo se genera lo que no tenga referencia aprobada. Ver `biblioteca/personajes/README.md`.

Los códigos (REF-nn, L01-P01, C01, `BA-P4`, FX-01, SUNNY-G01…) no se renumeran nunca: son la forma de ubicar cada imagen.

Mapa de carpetas y nombres de archivo: `README.md`. Cada pelea vive en `peleas/<obra>-<pelea>/` con la estructura de `peleas/README.md` y la plantilla de la guía de oficio: https://claude.ai/artifact/SLS3MUhuMk4s6fLcZuJuAd
