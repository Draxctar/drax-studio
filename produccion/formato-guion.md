---
title: "Norma del estudio: formato del guion y de la voz"
subtitle: "Drax Studio · versión 3 · 30 de noviembre de 2026 (Luis aprueba las recetas de voz del Hechizo y del pensamiento, el subtítulo plata y los códigos de sonido nuevos: decisiones 7, 8 y 16 del guion v2 de La llegada)"
---

# Para qué sirve esta norma

Cada escena se escribe siempre de la misma manera, para que nadie confunda **lo que se ve** con **lo que se oye**, y para que ninguna frase llegue a grabarse sin estar revisada contra la novela. Esta norma la siguen todos los guiones del estudio, desde *La llegada* en adelante.

Está basada en el formato estándar de guion de cine y animación (el que usan Final Draft y los estudios de anime para sus guiones de producción) y en el orden de trabajo de los estudios: primero el guion, después la voz temporal, después la animática.

# Los cuatro documentos de cada escena, en orden

| Nº | Documento | Qué contiene | Quién lo usa |
|---|---|---|---|
| 1 | **Guion** (PDF, formato profesional) | Lo que se ve y lo que se dice, en el orden en que ocurre | Todos: es la fuente de verdad |
| 2 | **Guion de voz** (tabla) | Solo las líneas que se graban: quién, texto exacto, cómo, archivo de audio, capítulo de la novela | Grabación de voces |
| 3 | **Hoja de tomas** | Cada toma: código C##, imagen, duración, voces que suenan encima | Montaje de la animática |
| 4 | **Animática** (vídeo) | Las imágenes montadas sobre la voz, con subtítulos | Revisión de ritmo antes de generar vídeo |

Ningún documento se hace antes que el anterior esté aprobado por Luis. Si algo cambia en el guion, se cambia primero en el guion y después en los demás.

# El guion: cómo se escribe cada elemento

Fuente monoespaciada (tipo Courier, 12 puntos). Una página equivale más o menos a un minuto en pantalla.

| Elemento | Cómo se ve en la página | Qué significa |
|---|---|---|
| **Encabezado de escena** | `INT. SALA BLINDADA - DÍA`, en mayúsculas y negrita, a la izquierda | Dónde y cuándo. INT. = interior, EXT. = exterior |
| **Código de toma** | `[C03]` en gris, en el margen izquierdo | Qué fotograma del estudio corresponde a ese bloque |
| **Acción** | Párrafo normal, a todo el ancho, en presente | Solo lo que **se ve o se oye en pantalla**. Nunca pensamientos ni explicaciones |
| **Personaje** | NOMBRE en mayúsculas, centrado | Quién habla |
| **Acotación** | (entre paréntesis), debajo del nombre | Cómo lo dice o qué hace mientras habla: (bosteza), (gritando) |
| **Diálogo** | Columna estrecha y centrada, debajo del nombre | Lo que **se dice en voz alta**. Es lo único que se graba |
| **Transición** | `CORTE A:` o `FUNDIDO A NEGRO.` a la derecha | Cambio fuerte de lugar o de tiempo |
| **En pantalla** | `EN PANTALLA:` y el texto **exactamente con el formato de la novela**: corchetes `[ ]` y mayúsculas normales, sin comillas inventadas y sin TODO EN MAYÚSCULAS; todos los campos | Texto que el espectador lee: las runas del Hechizo. Lo rotula el editor en plata fría `#CFDAE8` (ficha SS-FX-03), sin caja, encima de las runas |

Reglas de la acción:

- Personajes nuevos en MAYÚSCULAS la primera vez que aparecen, con edad y dos o tres rasgos: `SUNNY (16, pálido, ojeras oscuras)`.
- Sonidos importantes en MAYÚSCULAS: `las cadenas TINTINEAN`, `el látigo CHASQUEA`.
- Frases cortas. Un párrafo por cada imagen que cambia.
- Lo que el personaje piensa o siente por dentro **no va en la acción**. Si importa, se convierte en algo visible (un gesto) o en un pensamiento con voz (ver abajo).

![Ejemplo: página 3 del guion de la Escena 1](formato-guion-ejemplo.png){width=78%}

# Las voces: quién habla y cómo suena

| Tipo de voz | Cómo se escribe en el guion | Cómo suena en el audio | Cómo se ve | Subtítulo en la animática |
|---|---|---|---|---|
| **Diálogo** | `SUNNY` + diálogo | Voz limpia, sin efectos (excepción: un tratamiento de distancia anotado en el guion de voz, como la voz del oficial que se aleja en C05; nunca reverberación) | El personaje en cuadro, con la boca moviéndose | Nombre en color + texto normal |
| **Fuera de cuadro** | `POLICÍA (F.C.)` | Voz limpia; si está lejos, la distancia se da con volumen y ambiente, **nunca con eco** (el eco es del pensamiento) | El que habla no está en el plano; se ve al que escucha | Igual que el diálogo |
| **Pensamiento de Sunny** | `SUNNY (V.O.)` + acotación `(pensando)` | **SS-SND-38 (aprobada por Luis el 30-nov-2026, decisiones 7 y 16):** la misma voz de Sunny, seca, mono y cercana, -3 dB y un paso bajo suave; como mucho una sala muy corta (menos de 0,4 s, al 10 %). El ambiente sigue y baja 4 dB | Sunny en cuadro **con la boca cerrada**; normalmente un plano cerrado de la cara o los ojos | *Cursiva*, nombre "SUNNY (piensa)" |
| **El Hechizo** | `HECHIZO (V.O.)` | **SS-SND-22 A (receta nueva, aprobada por Luis el 30-nov-2026, decisiones 7 y 16):** otra voz, neutra y uniforme; **sin eco de sala**, centrada y algo ancha, con una capa de brillo y una cola brillante de 1,5 a 2 s (la misma capa que las runas, SS-SND-39). Alrededor, silencio | Negro, siluetas quietas o runas de plata; nadie mueve la boca | Plata fría `#CFDAE8` (halo `#8FA3BD`), serif fina, con corchetes como en la novela, sin caja y sin cursiva (aprobado por Luis el 30-nov-2026, decisión 8). Nunca azul ni cian: el «Sistema» azul está prohibido |
| **Narrador** | `NARRADOR (V.O.)` | Voz limpia, fuera de la escena | Solo imagen | *Cursiva*, color gris |
| **Ruido de gente** | En la acción: `murmullos de los esclavos` (también una maldición sin palabras claras, como la de Shifty en C16); nunca como línea de diálogo | Fondo, sin palabras claras | — | No lleva subtítulo |

**Regla de sonido (aprobada por Luis el 30-nov-2026, decisión 7):** un efecto de sala solo puede llevarlo uno de los dos, el Hechizo o el pensamiento. Con las recetas aprobadas no lo lleva ninguno: el Hechizo se distingue por su brillo y el pensamiento por ser seco y cercano. Las recetas SS-SND-22 A, SS-SND-38 y SS-SND-39 están aprobadas y viven en `biblioteca/sonidos.md` (decisión 16).

Criterios de adaptación (los mismos que siguen las adaptaciones de novela a anime):

- Los pensamientos de Sunny se dejan **solo cuando definen al personaje o preparan algo** (por ejemplo, "¡Una mierda que no hay Aspectos inútiles!" en C20, que responde al consejo del policía en C05). Lo demás se cuenta con la imagen.
- El narrador solo se usa cuando no hay otra manera de contar algo. En *La llegada*, solo en C32 (frase de adaptación, aprobada por Luis el 30-nov-2026, decisión 5).
- El texto en pantalla del Hechizo se copia **literal** de la novela, con su formato. Si el montaje necesita abreviarlo, se decide a propósito y se anota; las runas siguen siendo las de la ficha completa.
- Se conserva todo el diálogo hablado de la novela que el espectador necesita para entender la escena o conocer al personaje. Si se corta o se abrevia una frase, se anota en el guion de voz.

# Para que no haya equivocaciones: la revisión de cada línea

Antes de grabar una sola voz, cada línea pasa estas cinco comprobaciones, y el guion de voz lleva una columna con el resultado:

1. **Quién lo dice.** Se comprueba en la novela quién dice la frase (ejemplo de error ya corregido: "¿Hace una semana?" lo dice Sunny, no el policía).
2. **Texto exacto.** Se copia de la novela. Si se abrevia, se marca *abreviado* y se escribe el original al lado.
3. **Capítulo.** Se anota de qué capítulo sale.
4. **Tipo de voz.** Diálogo, fuera de cuadro, pensamiento, Hechizo o narrador, según la tabla de arriba.
5. **Toma.** En qué código C## suena y si el que habla está en cuadro.

Después de grabar se revisa cada audio: que la voz sea la del personaje correcto, que diga el texto completo y que el archivo tenga el nombre correcto. Una línea que no pasa la revisión no entra en la animática.

# Nombres de archivos

- Guion: `GUION-ESCENA-<n>.pdf`
- Guion de voz: `VOZ-ESCENA-<n>.txt` (o `VOZ-<SECUENCIA>.tsv` para una secuencia completa, con las columnas de las cinco comprobaciones)
- Audio de cada línea: `llegada-E<escena>-<nº de línea>_<toma>_<personaje>.mp3` (ejemplo: `llegada-E1-03_C02_sunny.mp3`). Si una línea se regraba, se añade `_v2`.
- Animática: `La llegada - Escena <n> animatica.mp4`

Todo se guarda en `La llegada v2\03 Animatica\` en el PC de Luis, y una copia en los archivos del proyecto.

# Reglas de ritmo en la animática

- El audio se monta primero; las imágenes van encima.
- Antes de la primera voz de cada plano, entre 1 y 2 segundos de imagen sola.
- Entre frases de personajes distintos, medio segundo de aire; después de una respuesta importante, un segundo para la reacción.
- Los planos de presentación de un lugar nuevo duran por lo menos 2 segundos sin voz.
- Cada plano lleva arriba a la izquierda su código, su duración y el minuto en que empieza.

# Orden de trabajo y aprobaciones

1. Guion de la escena → **Luis aprueba**.
2. Guion de voz con las cinco comprobaciones → **Luis aprueba** (solo entonces se gastan caracteres de ElevenLabs).
3. Grabación de la voz temporal y revisión de cada audio.
4. Hoja de tomas y animática de la escena → **Luis revisa el ritmo**.
5. Con todas las escenas aprobadas: se bloquean las duraciones y se escriben los prompts de vídeo.
