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
