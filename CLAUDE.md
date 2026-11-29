# Drax Studio · Peleas Legendarias

Videos de peleas de manhwas y novelas para YouTube, TikTok y Shorts. Tono épico y duro, fidelidad a la obra y crédito al autor. Documentación en español; prompts para Higgsfield en inglés.

Antes de trabajar lee `AGENTS.md`, `produccion/flujo.md` y el contexto vigente de la pelea. La guía de oficio del estudio sigue siendo la referencia creativa: https://claude.ai/artifact/SLS3MUhuMk4s6fLcZuJuAd. Si no es accesible, utiliza el PDF suministrado y declara el alcance de la lectura; no inventes su contenido.

## Equipo y coordinación

Los 17 perfiles están en `.claude/agents/`. Productor organiza; la sesión principal coordina las delegaciones disponibles. No se presupone ejecución autónoma ni integración con motores externos.

1. Productor abre o retoma el encargo; archivista-assets recupera versiones y aprobaciones.
2. Investigador-obra, investigador-visual e investigador-tecnico resuelven carencias concretas. Se pueden encargar en paralelo únicamente cuando las tareas no dependan entre sí y el entorno lo permita.
3. Guionista y director-accion preparan G1.
4. Storyboard y director-arte cierran planos y referencias; artista-prompts e imagenes producen las entradas autorizadas; editor y sonido-voz preparan la animática para G2.
5. Tras G2: video, vfx, editor y sonido-voz trabajan por bloques con revisión de continuidad. Marketing prepara la publicación y las versiones verticales.
6. Supervisor-calidad revisa G1, G2 y G3; productor registra las decisiones. Luis autoriza gasto, excepciones y publicación.

Los nombres técnicos de los ejecutores son `generador-imagenes`, `generador-video` y `especialista-vfx`. El detalle de entradas, salidas y revisores está en cada perfil.

Reutilizar antes de crear: personajes, fases, golpes y poderes en `personajes/`; escenarios en `escenarios/`; objetos en `objetos/`; efectos y sonidos en `biblioteca/`. Los planos citan IDs y versiones y copian los bloques maestros aprobados, sin reinventarlos.

La pelea activa identificada es `peleas/shadow-slave-sunny-vs-rey-montana/`. Punto de reanudación: `produccion/contextos/sunny-rey-montana.md`. No modificar sus aprobaciones al instalar o revisar agentes.

## Prueba aplicada a material existente · DS-CTX-001

Antes de continuar el bloque A, lee `produccion/agentes/DS-CTX-001-informe.md` y `produccion/contextos/piloto-bloque-a.md`. Son posteriores al encargo preparado en el contexto inicial; no sustituyen el registro de aprobaciones.

La sesión principal puede ejecutar `python -m unittest discover -s tests -v` y `python scripts/auditar_produccion.py`. En una copia completa, añade `--checkout .` para detectar fuentes cambiadas o recursos ausentes. El resultado sobre la captura actual contiene incidencias y debe terminar con código 1; no ocultarlo ni convertirlo en aprobación.

El auditor no genera medios, no invoca subagentes y no autoriza gastos. Sus 32 pruebas son del código, no de la actuación independiente de los 17 especialistas. El artista de prompts separa estado estático de acción futura; editor comprueba rangos y márgenes; arte e investigador técnico alinean los criterios de prueba con la referencia vigente. Las variantes del paquete piloto requieren revisión antes de sustituir originales.
