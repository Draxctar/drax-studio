# Drax Studio · Contrato común de trabajo

Versión 2.0 · 2026-11-29. Estas reglas complementan `produccion/flujo.md`; no sustituyen las decisiones aprobadas de una pelea. Los perfiles están en `.claude/agents/`. El coordinador es la sesión principal; productor organiza encargos y dependencias. Una definición guardada no demuestra que un agente haya sido ejecutado.

## 1. Encargo y contexto antes de producir

Cada tarea tiene ID, objetivo verificable, alcance y exclusiones, responsable, revisores, rama y commit base, entradas con ruta y versión, decisiones vigentes, referencias aprobadas, dudas, puerta de revisión y criterio de cierre. Usa `produccion/agentes/plantillas.md`. Resume ese contexto en cinco líneas antes de actuar y comprueba los archivos necesarios. No vuelques todo el repositorio a todos: contexto común breve más el paquete específico del puesto, incluidos los planos vecinos cuando haya continuidad.

Recupera primero la información disponible. Si falta un dato crítico, identifica exactamente qué entrega lo bloquea y quién debe resolverlo; continúa solo las tareas independientes. Consulta a Luis únicamente por decisiones creativas, gasto, permisos o contradicciones que no puedan resolverse con las fuentes. Nunca conviertas una ausencia en un hecho.

Para retomar esta pelea, consulta `produccion/contextos/sunny-rey-montana.md` y vuelve a contrastarlo con su `registro.md`; el resumen no reemplaza el registro.

## 2. Evidencia y decisiones

Para hechos de la obra, manda el pasaje original comprobado y su contexto. Conserva las marcas existentes: `[✓ cap. N]` significa confirmado por la obra; `[◇]` es diseño del estudio; `[◇ pendiente de PDF]` sigue siendo provisional. Una wiki, otro agente o un resultado generado no confirma canon. Registra contradicciones en vez de escoger la versión más conveniente.

Para producción, manda la decisión específica aprobada y aplicable a la versión y fase, no una regla genérica ni el archivo con fecha más reciente. Si un índice contradice una aprobación posterior, registra el conflicto, comprueba su alcance y no regeneres automáticamente. No cambies aprobaciones, nombres, IDs ni bloques maestros sin autorización del propietario y revisión del impacto.

Distingue siempre: leído en documento, inspeccionado visualmente, ejecutado, verificado y aprobado. Un archivo listado no prueba su contenido; un prompt no es una imagen; una lista de montaje no es un video renderizado. Si la fuente no es accesible, declara qué parte queda sin comprobar.

## 3. Reutilizar antes de crear

Busca en `personajes/`, `escenarios/`, `objetos/`, `biblioteca/`, el inventario y los prompts de la pelea. Orden de decisión: reutilizar material aprobado compatible; adaptar una versión existente; investigar una referencia externa; crear solo la carencia justificada. Comprueba fase, vestuario, heridas, arma, luz, formato y uso autorizado, no solo el nombre.

Cada recurso nuevo o reutilizado conserva ID, ruta, versión o hash disponible, origen, autor, alcance de uso, estado de aprobación, restricciones y planos consumidores. No declares duplicados por el nombre ni borres originales. Una referencia externa útil no pasa automáticamente a ser material autorizado para publicar.

## 4. Especialización y colaboración

El titular responde por su entrega; sus pares revisan y proponen, no reescriben silenciosamente trabajo ajeno. No hay escritura simultánea en un mismo archivo. Productor prepara el encargo; la sesión principal realiza las delegaciones solo si dispone de una herramienta real para ello. Si un único asistente adopta varios roles, identifica la revisión como interna, no como ejecución independiente.

Cada entrega pasa al menos por un revisor del dominio y por el puesto receptor. Para las puertas obligatorias interviene supervisor-calidad. Usa los pares indicados en cada perfil. La crítica contiene ubicación o ID, evidencia, impacto, severidad, corrección propuesta y prueba de aceptación. No se aprueba por consenso, elogio, cantidad de agentes ni una puntuación sin sustento.

Tras dos ciclos sin resolver el mismo bloqueo, productor escala la discrepancia con opciones y consecuencias; no fuerza un visto bueno. Las mejoras probadas se registran como lecciones con evidencia y alcance, no como reglas universales tras una sola prueba. Cambiar una entrada invalida las revisiones de sus dependientes hasta comprobar el impacto.

## 5. Puertas de calidad

Mantén las tres puertas de `produccion/flujo.md`:
- G1: guion y continuidad, después de guion y acción.
- G2: animática revisada, con montaje y voz provisional, antes de la producción de video.
- G3: planos terminados en secuencia, montaje, sonido, subtítulos, créditos y paquete de publicación.

Una prueba técnica excepcional necesita alcance, coste máximo y autorización expresa registrada; no equivale a superar G2. Ninguna excepción se presupone. Publicar requiere G3 y autorización de Luis.

Estados operativos: pendiente, en trabajo, en revisión, aprobado, rehacer y bloqueado; respeta los estados históricos existentes. Aprobado con nota solo vale dentro de la restricción escrita. Severidades: crítico (canon, derechos, seguridad o continuidad esencial), mayor (falla el objetivo o la lectura), menor (acabado no bloqueante). Críticos y mayores impiden cerrar la entrega afectada; no impiden investigar tareas independientes. Toda aprobación identifica material, versión, prueba y revisor; no hay autoaprobación.

## 6. Herramientas, costes y honestidad

No inventes herramientas conectadas, ejecuciones, costes, benchmarks, renders ni comunicación entre agentes. Antes de ejecutar, verifica capacidad real, entradas disponibles, permisos y límite de gasto. No compres, publiques, consumas créditos ni actives tareas recurrentes por el mero hecho de tener un perfil. Mantén permisos normales; no eludas filtros ni restricciones. Usa una alternativa permitida y documentada cuando corresponda.

El modelo se hereda del entorno: el nombre de un perfil no certifica excelencia. Registra el modelo y la herramienta realmente usados cuando estén disponibles; evalúa resultados con pruebas del proyecto. Los investigadores se activan por carencias o decisiones concretas, no quedan trabajando en segundo plano por esta configuración.

## 7. Entrega y cierre

Documentación en español; prompts destinados a Higgsfield en inglés. Conserva el tono del estudio, la fidelidad y el crédito al autor. Entrega resultado utilizable, fuentes, reutilización, cambios, riesgos, pendientes, revisión solicitada y siguiente encargo. Usa rutas reales bajo `peleas/<obra>-<pelea>/`; los recursos compartidos permanecen en sus bibliotecas.

No reinicies una producción avanzada para acomodarla a una plantilla. Guarda el punto de reanudación y el siguiente paso verificable. No informes una tarea como terminada mientras falte su evidencia de cierre.
