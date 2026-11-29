# Sistema de especialistas · versión 2

Se conservan los once puestos originales, incluido marketing, y se añaden seis: investigador-visual, investigador-tecnico, archivista-assets, generador-imagenes, generador-video y especialista-vfx. Total: 17 perfiles. La coordinación corresponde a la sesión principal y al productor, no a un puesto adicional que duplique responsabilidades.

## Qué cambia

Cada perfil fija especialidad, entradas, método, entrega, prueba de aceptación y revisores. `AGENTS.md` establece contexto versionado, fuentes, reutilización, límites de ejecución, revisiones y reanudación. `plantillas.md` convierte esas reglas en encargos y entregas utilizables. El punto de partida de la pelea activa queda en `../contextos/sunny-rey-montana.md`.

No se sustituyen `produccion/flujo.md`, las bibliotecas ni los materiales de la pelea. Las tres puertas existentes siguen vigentes. Se corrige la omisión previa de marketing y se elimina la idea de que una lista de roles equivale a agentes ejecutándose.

## Uso y límites

Los perfiles usan Markdown con cabecera YAML en `.claude/agents/`, conforme a la documentación oficial de Claude Code consultada el 2026-11-29: https://code.claude.com/docs/en/sub-agents. La cabecera usa descripciones entre comillas, modelo heredado y permisos normales. Los puestos documentales tienen herramientas acotadas; supervisor-calidad es de lectura. Los ejecutores conservan las herramientas permitidas por el entorno, que deberán verificarse antes de usarlas.

No se añaden credenciales, conexiones a Higgsfield, tareas programadas ni ejecuciones persistentes. La configuración requiere un entorno compatible para invocar subagentes. En una conversación sin esa capacidad, los mismos contratos sirven como roles de revisión interna, sin atribuirles independencia.

Para empezar, el coordinador prepara un encargo con `plantillas.md` y dirige DS-CTX-001 del contexto activo. Debe registrar la invocación real o, en su ausencia, el trabajo realizado por la sesión principal. No iniciar los 17 puestos a la vez ni enviarles todo el repositorio.

## Comprobación

Ejecuta `python scripts/validar_agentes.py`. Comprueba estructura y contratos; no mide calidad artística, no prueba un motor de video y no certifica ejecución de subagentes. Los casos de aceptación operativa están en `pruebas.md`.

El modelo heredado no garantiza calidad por su nombre. El resultado se acepta por evidencia, continuidad y cumplimiento del encargo. La mejora mutua se conserva como lecciones verificadas y revisiones trazables, no como elogios entre agentes.
