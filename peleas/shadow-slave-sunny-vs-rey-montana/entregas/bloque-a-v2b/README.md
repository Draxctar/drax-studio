# Entrega DS-BA-REV-20261129 · Bloque A v2b

29 de noviembre de 2026 · Shadow Slave, Guiltythree.

**Estado: candidatos y preanimática diagnóstica. G2 NO aprobada.** Este informe documenta trabajo ejecutado, no sustituye aprobaciones ni el registro histórico. Se añade solo a la rama de mejora.

## Fuentes y método

Producción contrastada en `aa6a0fabaddcc3847e4be886dc4ef44075fe3200`: `prompts.md` v10, `revisiones.md`, `registro.md`, `pelea.md` y `clips-video.md`, bajo `peleas/shadow-slave-sunny-vs-rey-montana/`. Configuración consultada en `2912c30ab6098ee5690423882d1ca0eb9c1d67ac`: perfiles de productor, director-arte, generador-imagenes, supervisor-calidad, editor, sonido-voz, archivista-assets, flujo y contexto de producción.

La sesión principal aplicó esos contratos mediante revisión interna. No se ejecutaron agentes independientes ni se autoaprobaron entregas. Se reutilizó antes de generar.

## Ejecución real

Se generaron en Higgsfield tres imágenes, una por plano, con GPT Image 2.6, `use_unlim=true`, `quality=low`, `resolution=1k`, PNG. Tamaño real: **1344 × 752**, no 1920 × 1080. Los prompts son las variantes no gráficas v2b del archivo vigente, con indicaciones de referencia y de fotograma fijo añadidas sin alterar los originales del repositorio.

| Plano | Job de Higgsfield | Bytes | SHA-256 |
|---|---|---:|---|
| BA-P7 v2b | `4781421b-3f85-441d-a32e-d7b5879a7d7e` | 1887140 | `b9c957b4bd5fb8b35b031ad9dda23e43a3ca416550af6a6facc4d80939ae5485` |
| BA-P8 v2b | `5d05b524-8455-4f40-87fa-7f74d780ac31` | 2100010 | `004674a6b77d789ca53f3b601aeae1c9dcb21887710a6d125a55092afd8e3f0d` |
| BA-P10 v2b | `7428ebcf-5473-4f2d-8181-e773ad4146d9` | 1560778 | `a7347ca2cc7ed560453480d2ccc1d10ffc1c130bb8ba2cc43f8902e8f4770f87` |

Se reutilizaron REF-12 candidata v2 y BA-P1/P3/P6 v2, generados previamente con la herramienta de imágenes del chat, y P2/P4/P5/P9 v1 del paquete anterior. No se atribuyen a Higgsfield. Los originales PNG se conservaron sin recorte ni recompresión.

## Presupuesto

**Saldo antes: 10 créditos. Saldo después: 10 créditos. Diferencia: 0 créditos de pago.**

La primera solicitud high/2k, aunque cotizada en cero, fue rechazada por cobertura ilimitada antes de crear trabajos. Se comprobó la configuración estándar y se volvió a cotizar low/1k, siempre con `use_unlim=true`. Solo se generaron los tres resultados de la tabla. No hubo compra, cambio de plan, fallback a pago, upscale de IA, voz o video generativo.

El límite sigue siendo **cero créditos sin autorización expresa de Luis**. Una cotización cero no prueba por sí sola que el servidor acepte la configuración ilimitada.

## Preanimática ejecutada

Se ensambló y exportó un MP4 de **32,00 segundos, 768 fotogramas, 24 fps, 1280 × 720**, con los diez planos ordenados. Se verificaron duración y características con ffprobe y se inspeccionaron fotogramas extraídos del archivo codificado.

Solo utiliza imágenes fijas y movimientos de edición. FX-01: dos fotogramas B/N, 432 y 433 en base cero, derivados del P7 nuevo, con regreso a color. SND-01: silencio exacto en la guía PCM de 17,5 a 18,0 s. Golpe guía a 18,0 s. N6/N7 están temporizados como texto y subtítulos, no grabados. No hay música ni voz; ambiente y golpe son señales sintéticas de trabajo, no mezcla final. La comprobación técnica no equivale a revisión auditiva ni aprobación artística.

MP4: 12075932 bytes; SHA-256 `27617046deb6cb1ab7f1de2b0d3b96d2ec9cd6b1b36d26df85499974c61fa8b2`.

Paquete de diez PNG, REF-12 y documentación, con MP4 separado: 28240133 bytes; SHA-256 `ae5dc2198e4b9f21dde9bf77eee8a3b799f302e43647df9f2cada51626d106c0`. Contiene manifiesto, timeline, SRT, prompts, comprobaciones y script. Los archivos de fuentes tipográficas no se distribuyen.

## Hallazgos abiertos

| ID | Evidencia | Acción de cierre | Responsable previsto |
|---|---|---|---|
| BA-QA-01 | Los PNG P2/P5/P9 v1 entregados muestran jinetes; P5 presenta al Rey a escala mucho mayor que P6. | Reconciliar el archivo exacto con la aprobación histórica y resolver continuidad. No se regeneraron aquí. | Arte y supervisor |
| BA-QA-02 | P6 muestra Sunny izquierda/corpulento derecha; P7 los invierte; P8 vuelve al orden anterior. | Comprobar eje espacial, dirección de evasión y enlace de montaje antes de aprobar. | Acción, storyboard y editor |
| BA-QA-03 | P8 v2b reconoce al corpulento calvo tendido, sin un duplicado vivo equivalente; el Rey aparece lejos entre extras. | Validar escala con P5/P6. | Arte y supervisor |
| BA-QA-04 | P10 v2b mantiene al Rey sólido desenfocado y a la larva fuera de cuadro, conforme a la revisión vigente. | Comprobar mirada y enlace con P9. No añadir larva gusano ni reintroducir una instrucción anterior. | Storyboard y supervisor |
| BA-QA-05 | N6/N7 no tienen voz grabada; el registro deja la elección a Luis. | Incorporar voz autorizada y revisar ritmo audible. | Sonido-voz y Luis |
| BA-QA-06 | El cierre N7 necesita enlace L sobre BB-P1. | Verificar con el siguiente bloque; el corte aislado no demuestra ese enlace. | Editor |

REF-12/P1/P3/P6 muestran las correcciones principales en los candidatos inspeccionados; no reciben aprobación definitiva por este informe. Las aprobaciones históricas no fueron borradas ni trasladadas a otros archivos por compartir ID.

## Archivo y acceso

- [Carpeta de candidatos e índice en Drive](https://drive.google.com/drive/folders/19d7cPQyFzDe-mxxdf1l-tEqMS6Us4USk).
- [Manifiesto de versiones, hashes y enlaces](https://drive.google.com/file/d/15xCmwmi1ejNcG-kigg_I8AtbJxAbqL3t/view?usp=drivesdk).
- [Carpeta Animatica](https://drive.google.com/drive/folders/1xV3pBJ2s9hR1A-9atKnYVGxYLGnFGR0G), donde se añade `00_ACCESO_PREANIMATICA_BLOQUE_A.md`.

Drive contiene copias binarias de REF-12 candidata, P1/P3/P6 v2 y los documentos de entrega. Los PNG v1 conservan su carpeta anterior. **Los tres PNG nuevos, el MP4 y el ZIP están exportados en Higgsfield; sus enlaces están en el índice privado de Drive, pero su copia binaria a Drive sigue pendiente.** La transferencia directa desde las URL de Higgsfield fue rechazada por el conector, que requiere referencias de archivo compatibles. No confundir índice con archivo subido. No se publican aquí las URL directas del almacenamiento de Higgsfield.

El primer intento de ZIP conjunto con el MP4 devolvió error de subida y no quedó confirmado; fue sustituido por el ZIP de PNG/documentación confirmado y el MP4 separado. No se modificaron permisos de Drive, guion, referencias aprobadas, presupuesto ni registro histórico.

## Reanudación

Supervisar por ID, versión y hash; resolver las incidencias de continuidad y la voz pendiente; luego presentar la animática a G2. No iniciar C03 ni la producción de clips por esta entrega. Mantener cero créditos de pago hasta autorización explícita. No fusionar esta rama ni publicar el video automáticamente.
