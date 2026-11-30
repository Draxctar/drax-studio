# Drax Studio

Productora de videos de peleas legendarias (Shadow Slave, El Mecánico Legendario y otras) para YouTube, TikTok y Shorts. Tono épico y duro, fiel a la obra original, siempre con crédito al autor. Todo en español.

Cada puesto del estudio es un agente en `.claude/agents/`. Orden de trabajo:

1. productor
2. investigador-obra
3. guionista
4. director-accion
5. storyboard
6. director-arte
7. artista-prompts
8. (el motor de IA de Luis genera los planos)
9. editor
10. sonido-voz
11. marketing
12. supervisor-calidad

Revisiones obligatorias (las hace supervisor-calidad, las registra productor): 1) guion y continuidad, después de director-accion; 2) animática, después de director-arte; 3) plano terminado en secuencia, después de sonido-voz. Detalles, ficha por plano y registro en `produccion/flujo.md`.

Reutilizar antes de crear: los personajes, con sus golpes y poderes, viven en `personajes/<obra>/` y los efectos en `biblioteca/efectos.md`, cada uno con ID y prompt. Los planos citan esos IDs y copian sus bloques tal cual; solo se genera lo que no tenga referencia aprobada. Ver `personajes/README.md`.

Cada pelea vive en `peleas/<obra>-<pelea>/` y usa la plantilla de la guía de oficio: https://claude.ai/artifact/SLS3MUhuMk4s6fLcZuJuAd
