# La llegada · Revisión visual del guion y del desglose (director-arte)

*Shadow Slave*, de **Guiltythree**. Caps. 1–3 (Vol 01 de LatamNovels, págs. 6–17).

- **Ficha:** `revision-arte-llegada-v2` · v1 · responsable **director-arte** · revisor **supervisor-calidad** · estado **pendiente** · 30 nov 2026.
- **Qué se ha comparado, toma por toma:** el desglose (`produccion/herramientas/desglose/data.py` y `s.css`), los prompts de los 28 fotogramas (`prompts-fotogramas-v2.json`), los fotogramas de `fotogramas-ordenados/` (vistos uno a uno), las fichas de `biblioteca/` (personajes, escenarios, objetos y `efectos.md`, sobre todo la hoja de SS-FX-03 y SS-FX-10 a 13), las fichas de la secuencia (`fichas.md`, `detalle-visual.md`, `epoca-y-aspecto.md`, `linea-temporal.md`) y la novela (`novela-caps-1-3.txt`).
- **Regla de estilo:** la de C31. Una sola luz fuerte contra un casi negro, sombras duras, un borde frío, una paleta de 3 o 4 colores, encuadre cerrado con objetivo largo y un solo detalle pequeño muy cuidado.
- **Marcas:** **[✓ pág. N]** lo dice la novela · **[ficha]** lo decidió el estudio · **[◇ recomendado]** es una propuesta nueva mía.
- **Gravedad:** 🔴 hay que regenerar o el plano contradice la novela · 🟠 se arregla en montaje o etalonaje · 🟡 hay que corregir el texto del desglose.

---

## 0. Lo más importante (orden de trabajo)

1. 🔴 **C21:** las runas salen como rayos azules pegados a la pared y Sunny tiene los ojos en blanco, como si le brillaran. Rompe las dos reglas fijas del Hechizo y de Sunny. **Hay que regenerarlo.**
2. 🔴 **C22:** el Erudito sale con la cara a la vista y encadenado justo detrás de Sunny, que es el sitio de Shifty. Shifty no aparece, y el corpulento va detrás de Sunny cuando tiene que ir delante. Según la novela, Sunny ve al Erudito «por primera vez» en el campamento [✓ pág. 17], que es N6. **Hay que regenerarlo.** Mientras tanto, se puede recortar al corpulento solo.
3. 🔴 **C32:** tiene bancos, un tocón, un círculo de piedras, barriles y el carro. Además, el prompt se contradice: pide «sin fuego» y en la luz pide «la hoguera desde la derecha». **Hay que rehacerlo** (detalle en §3).
4. 🔴 **C20b (nueva, obligatoria):** el fotograma C20 no lleva runas, porque el prompt pedía «no runes yet». Sin un plano de las runas, el texto de C20 no tiene dónde ir.
5. 🟡 **El Hechizo en el desglose:** en `s.css`, la voz del Hechizo (`.kh`) y el cuadro «EN PANTALLA» (`.scr`) están en azul claro. Tienen que pasar a plata fría. El texto en pantalla de C20 y N2 tiene que copiar el formato de la novela: corchetes y mayúsculas normales, no todo en mayúsculas ni entre comillas (§2).
6. 🟡 **El encabezado de la Escena 3 dice «ATARDECER».** La marcha es de **tarde avanzada con el cielo encapotado**, y «atardecer» invita al motor a pintar una puesta de sol de colores, que las fichas prohíben. Las escenas 4 a 7 no tienen encabezado, y sin él no se sabe qué luz llevan (§4).
7. 🟠 **Etalonaje de toda la marcha:** hay que igualar el color de la túnica de Sunny, quitar los rayos de sol de C18, C26 y C28 y oscurecer los caballos castaños del veterano (§4).

---

## 1. Revisión escena por escena

### Escena 1 · El mundo real (C01–C07)
**Vestuario que falta en el desglose** (hoy solo dice «ropa barata»). Hay que copiar `SUNNY-F0` [ficha `sunny.md`, REF-42 v3]:
- sudadera con capucha, gris desteñida tirando a pardo `#5A524C`, capucha bajada, cordones claros con puntera metálica, bolsillo canguro y puños de canalé dados de sí;
- pantalón de tela negro pardo gastado en las rodillas;
- zapatillas de lona gris con puntera de goma blanca sucia y la suela despegada en la punta;
- vaso de papel blanco roto con tapa marrón, sin logotipo, cogido con las dos manos (REF-80).

**Policía:** azul noche `#1E2A3A`. **Policías armados:** chaleco gris oscuro, sin casco, con la cara a la vista y rifle negro sin marca (REF-74).

| Toma | Qué falla o falta | Corrección |
|---|---|---|
| C01 | 🟠 El pelo le tapa los ojos. La ficha dice que **no los tapa** en la Primera Pesadilla ni antes [ficha `sunny.md` §4; ✓ Vol 02 pág. 123]. Falta la gente rica y alta que pasa y lo mira raro [✓ pág. 6], y el vaso que tira y falla. **C01 no tiene prompt** en `prompts-fotogramas-v2.json`, así que no se puede comprobar con qué se generó | Se acepta como fotograma (luz, banco y vaso están bien). Hay que añadir el prompt de C01 al JSON (artista-prompts). Opcional: **C01b**, un plano de las piernas de la gente rica pasando delante del banco, con abrigos neutros limpios y desenfocados, mientras Sunny los mira desde abajo |
| C02 | 🟠 La baliza del techo está apagada, y el desglose dice que suena la alarma. Según la ficha, al pulsar el botón **la baliza roja gira** y es la única luz roja de la llegada. El uniforme sale casi negro | En montaje, añadir el giro rojo `#C4332E` sobre el techo y las paredes desde el golpe al botón. Subir el azul noche en el etalonaje. El resto encaja con `oficial-vestibulo.md`: chaqueta abierta, mancha de café, tarjeta torcida y café en la mesa |
| C03 | 🟡 El desglose dice «Sunny, esposado, está sujeto a una silla». La ficha dice que le quitan las esposas al atarlo y solo quedan las correas [ficha `sunny.md`, esposas]. 🟠 Uno de los policías de la izquierda tiene el pelo gris y se puede confundir con el oficial viejo, que todavía no ha entrado | Desglose: «atado con correas en muñecas, pecho y tobillos». Quitar «esposas» de los objetos de la sala o dejarlas solo para la bajada. Oscurecer en montaje la cabeza de ese policía |
| C04 | Bien: pelo gris, cara curtida, reloj de acero, correas y hebilla | 🟠 Subir el azul noche de la chaqueta (REF-39) |
| C05 | Bien. La sala que se oscurece poco a poco se hace en montaje | Viñeta que se cierra desde los bordes [✓ pág. 9]. **Sin luz roja** en el sótano |
| C06 | 🟠 Otra vez el pelo le tapa los ojos, y el iris sale castaño cálido. Tiene que ser gris casi negro `#2A2A30` | Etalonaje: enfriar los ojos. Si se regenera, poner «hair to his eyebrows, eyes visible» |
| C07 | 🟡 El desglose no dice cómo se ve el Hechizo sobre el negro | Negro total. Subtítulo del Hechizo en plata (§2). Si se quieren runas, al 20 % y sin generar: las pone el editor (hoja de SS-FX-03 §5) |

### Escena 2 · La visión de la montaña (C08–C14)
| Toma | Qué falla o falta | Corrección |
|---|---|---|
| C08 | Bien: luna llena sobre el abismo, pico en cuerno con tres dientes, pared a la derecha y sin pretil | 🟡 En «efectos», nombrar **SS-FX-10**: el sol sale **por la derecha**, sobre la cresta, y se pone **por la izquierda**, sobre el abismo [ficha `efectos.md`, corregido el 30 nov]. Color: plata `#CFDAE8`, gris azulado `#5C6B80` y negro roca `#1A1C22`, sin violeta ni dorado |
| C11 I | Bien, con el mismo encuadre que C08. El brillo del sol sobre el abismo vale para el día gris del sueño | 🟡 Efecto **SS-FX-11**: la nieve se va como una marea hacia el abismo |
| C11 F | Bien: hueso limpio y gris, sin carne y sin montones | — |
| C14 | 🟠 Hay muy pocas figuras (unas 5) para «una caravana», y la novela dice «docenas». La ficha pide que bajen **hacia cámara, de espaldas** (SS-FX-12), y en el fotograma no se sabe hacia dónde miran | En montaje, duplicar la fila al fondo, en pequeño. 🟡 Desglose: nombrar **SS-FX-12** y **SS-FX-13**. Al pararse el tiempo, los copos quedan quietos en el aire y, cuando el tiempo vuelve a correr, las siluetas recuperan el color. Mientras habla el Hechizo, los copos quietos pueden coger un brillo de plata `#CFDAE8` muy tenue [◇ recomendado], y sin runas: aquí Sunny no está |

### Escena 3 · Despertar encadenado (C15–C20)
**Encabezado:** 🟡 cambiar «ATARDECER» por **«TARDE AVANZADA, ENCAPOTADO (LA PESADILLA)»** [✓ págs. 13 y 16; ficha `camino-empedrado.md` §5 B].

**Vestuario pieza por pieza, para pegar en «Personajes y vestuario»:**
- **SUNNY `SUNNY-F1a` (antes del latigazo, túnica entera):**
  - túnica de lana basta gris ceniza `#4A4A50` hasta medio muslo, con el bajo deshilachado en picos y las mangas cortas rotas por encima del codo;
  - cuello en pico con un desgarrón corto;
  - sin cinturón;
  - pantalón ancho gris oscuro hasta el tobillo, en jirones;
  - pies envueltos en trapos pardos atados con cordel;
  - grilletes de hierro en las dos muñecas, con cerradura de caja remachada y una cadena corta fina;
  - rozaduras rojas en las muñecas, labios agrietados, nariz y orejas rojas de frío, escarcha en el pelo y aliento visible.
- **CORPULENTO:** calvo, cuello de toro, cejas pobladas, cicatriz en la frente. Túnica gris oscura `#3F3F45` sin mangas, con la espalda rasgada y ensangrentada **desde el principio** [✓ pág. 11]. Trapos en los pies. Va **delante** de Sunny.
- **ESCURRIDIZO (Shifty):** flaco, cara estrecha y huesuda, nariz torcida, ojos marrón claro que se mueven deprisa, pelo castaño ratón rapado a trasquilones, barba rala y cicatriz en la ceja izquierda. Túnica pardo barro `#6B5A45` sin mangas, rota en el costado. Va **detrás** de Sunny.
- **JINETES:** coraza de cuero endurecido con faldar de tiras, túnica verde oliva `#423F35`, capucha de lana parda, sin casco, lanza y espada corta. Caballos pardo oscuro `#4A3324` con manta oliva. Pasan **al paso por el lado del abismo**.
- **ESCLAVOS:** túnicas grises, pardas y gris verdosas, mantas raídas y escarcha en el pelo.

**Objetos que faltan en el desglose:** el carromato es de **cuatro ruedas macizas** de madera con llanta de hierro, con lona parda escarchada, tirado por **cuatro bueyes** [✓ cap. 7, pág. 29], con la cadena principal amarrada a una argolla del eje delantero. Faltan también los trapos de los pies y las tres gotas negras de C15.

| Toma | Qué falla o falta | Corrección |
|---|---|---|
| C15 | 🟠 Es el plano más claro de toda la marcha: la nieve sale casi blanca. Las gotas negras están bien | Bajar un paso de exposición para que case con C16 |
| C16 | 🟠 La túnica de Sunny sale gris verdosa. Lo demás está bien: el orden corpulento, Sunny, Shifty; la marcha de derecha a izquierda; la espalda del corpulento rasgada; la túnica de Sunny entera | Etalonaje: túnica a gris ceniza neutro |
| C17 | 🟠 Las mangas parecen llegar por debajo del codo, y la túnica cae como un hábito largo entre las manos. Los grilletes, con su ojo de cerradura, están bien | Aceptable en un plano detalle. Si se regenera: «sleeves torn above the elbows, only forearms bare» |
| C18 | 🔴/🟠 El carro tiene **ruedas de radios** y lo tiran **dos** bueyes, cuando la ficha pide cuatro ruedas macizas y cuatro bueyes. El prompt también decía «a pair of oxen». Se ven **rayos de sol** entre las nubes, que la ficha prohíbe. La caravana va de izquierda a derecha, al contrario que en C16 | Para un general de lejos se puede aceptar: los rayos se quitan en el etalonaje y las ruedas casi no se leen. Si se regenera, pedir cuatro bueyes, ruedas macizas y la fila hacia la izquierda. **No se puede voltear**, porque el cuerno del pico se curva a la derecha (REF-46) |
| C19 | Bien: capucha parda, coraza con faldar, oliva, caballo pardo y el lado del abismo | — |
| C20 | 🔴 No hay runas. El prompt dice «no runes yet» y el fotograma sale así. Tampoco está la luz de plata de las runas en la cara | Es el fotograma **inicial**, y está bien así. Las runas las pone el clip o el montaje, según §2. En el etalonaje, añadir el reflejo de plata `#B9C6D6` en pómulos, nariz y un punto en cada ojo cuando aparezcan. **Falta C20b** (§3) |

### Escena 4 · Los esclavos discuten (C21–C23)
| Toma | Qué falla o falta | Corrección |
|---|---|---|
| C21 | 🔴 Las runas están **pegadas a la pared de roca**, con forma de rayos azul eléctrico y **detrás** de Sunny, no a un antebrazo delante de su cara. Sunny tiene **los ojos en blanco, como si brillaran**, y la ficha dice que sus ojos «no brillan nunca». Además, Shifty parece llevar algo al cuello: hay que comprobarlo, porque ningún prisionero lleva collar | **Regenerar** con el fragmento largo de SS-FX-03 y REF-78 (hoja de efectos §8). Las runas se deshacen en polvo de plata. Ojos gris casi negro, con el iris a la vista. Si no se regenera a tiempo, borrar las runas de la pared en montaje y oscurecer los ojos |
| C22 | 🔴 Ver el punto 2 de §0. Al Erudito se le ve la cara y está encadenado justo detrás de Sunny. Shifty no aparece. El corpulento va detrás de Sunny y mira a la derecha, cuando según la novela camina **delante** «sin girar la cabeza» | **Regenerar** desde detrás del hombro de Sunny: en primer término, la nuca y el hombro de Sunny desenfocados; delante, la **espalda ensangrentada del corpulento** caminando con paso medido, sin girarse; sin Erudito en cuadro. Mientras tanto, recortar la mitad derecha (solo el corpulento) |
| C23 | Bien: Héroe (pelo castaño claro, coraza marrón, túnica oliva, lanza con tira oliva, espada corta), caballo blanco con manta oliva, cantimplora de cuero y la espalda de Sunny entera | 🟠 Igualar la túnica de Sunny al gris ceniza |
| (desglose) | 🟡 En «efectos» dice «Las runas se apagan (C21)» | Cambiarlo por «Las runas se deshacen en polvo de plata en menos de un segundo; la mano de Sunny pasa a través (SS-FX-03)» |

### Escena 5 · El látigo (C24–C27)
**Vestuario:** desde **C25**, Sunny pasa a `SUNNY-F1b`, con el rasgón diagonal del hombro derecho a la cintura izquierda y manchas oscuras, nunca rojas. **Veterano:** cara ancha curtida, cicatriz en el labio, ojos grises, pelo y barba grises cortos, capa de piel pardo grisácea `#6B5B4B` hasta media pantorrilla cerrada con cordón, coraza de cuero con placa de bronce verdigrís, túnica oliva, botas de oficial, látigo trenzado y caballo **pardo oscuro** con manta oliva.

| Toma | Qué falla o falta | Corrección |
|---|---|---|
| C24 | 🟡 En los ítems del desglose pone `('T','C24')`, pero el fotograma que existe es **C24 B**. El JSON tiene el prompt de C24 (contrapicado), y ese fotograma no está | Cambiar a `C24B` en los ítems o generar C24. C24 B vale |
| C24 B | 🟠 El caballo sale **castaño rojizo**, cuando la ficha lo quiere pardo oscuro `#4A3324`. Las montañas del fondo son una cordillera cualquiera, no la Montaña Negra en cuerno | Oscurecer el caballo en el etalonaje. El fondo se acepta |
| C25 | Bien: rasgón del hombro derecho a la cintura izquierda, la mano retira la cantimplora y la espalda sale de espaldas | 🟠 La túnica sale beige. Igualarla a gris ceniza |
| C26 | 🟠 Hay **rayos de sol** arriba a la izquierda. El caballo del veterano es castaño rojizo con lucero. Las manchas de la túnica de Sunny tiran a rojo, cuando la ficha pide «nunca rojo». A Héroe no se le ve la lanza | Etalonaje: quitar los rayos, oscurecer el caballo y llevar las manchas a óxido oscuro `#3E1F1C`. La lanza se acepta |
| C27 | Bien. Ojos gris casi negro y pelo que no tapa los ojos | — |
| (falta) | **C26b**, confirmada (§3) | — |

### Escena 6 · La subida hasta el anochecer (C28, N1–N3)
**Encabezado que falta:** «EXT. CAMINO DE LA MONTAÑA, TARDE QUE CAE → ANOCHECER». **Vestuario:** Sunny `SUNNY-F1b` (en los planos de espalda se ve el rasgón). Soldados a pie, con el mismo uniforme que los jinetes.

| Toma | Qué falla o falta | Corrección |
|---|---|---|
| C28 | 🟠 El cielo tiene un **brillo cálido** (en el prompt, sol bajo `#D9B98A`), y la ficha del anochecer no admite colores de puesta. Lo demás está bien: de rodillas junto al abismo, sin caída a la vista y con soldados a pie | Enfriar el cielo. Bajar medio paso de exposición respecto a C27: es la «tarde que cae» |
| (orden) | 🟡 En la novela, Sunny respira el aire (N1) **antes** de ver caer a los esclavos (C28) [✓ pág. 15] | Proponerle al guionista el orden N1 → C28 → N2 |
| N1–N3 | Faltan. Ver §3 | — |
| (desglose) | 🟡 En «efectos» dice «el plano se oscurece y luego se ve nítido en tonos fríos» | Completarlo así: «sin efecto en los ojos (no brillan); sin verde de visión nocturna ni violeta; el subjetivo se ve con luz gris de día, plana y algo desaturada» [ficha `sunny.md` SUNNY-P01; `camino-empedrado.md` §5b] |

### Escena 7 · El campamento (C29–C32, N4–N7)
**Encabezado que falta:** «EXT. CLARO BAJO LA ROCA SALIENTE, NOCHE SIN LUNA» [✓ pág. 25; ficha `campamento-hoguera.md`]. **Planta:** pared y roca saliente con carámbanos a la derecha mirando cuesta arriba; carro en el extremo alto, de lado, con el frente a la pared y la trasera al abismo; bayas donde acaba el empedrado. **Entre el círculo y la pared, suelo libre:** sin bancos, sin carga y sin tiendas.

| Toma | Qué falla o falta | Corrección |
|---|---|---|
| C29 | Bien: anochecer azul, bayas como único color, sin fuego, losas que se acaban y roca saliente | 🟡 La acción del desglose («los soldados encienden la hoguera y empujan el carro») no se ve en C29. Basta con que C29 sea «la llegada» y el fuego entre en C30 |
| C30 | 🟠 El carro tiene **ruedas de radios**, cuando tienen que ser macizas, y hay barriles en el suelo. 🔴 Hay un problema de orden: C30 ya enseña a **Shifty gateando hacia las bayas**, pero en el guion C30 va antes de N5 (el pan) y antes de la queja de Shifty. Además, el corpulento dice su frase en cuadro («¡Malditos Imperiales!») y en C30 no se le distingue | Mover C30 al momento del gateo, después de «¡incluso en las mazmorras…!». Para el círculo y el siseo del corpulento, generar **N8** (§3). Ruedas y barriles: se aceptan en el fondo, porque casi no se leen |
| C31 | Bien. Es la referencia de estilo | — |
| C32 | 🔴 Rehacer. Hay bancos, un tocón, un anillo de piedras, barriles y el carro. Los huesos están sobre la nieve en vez de **enterrados bajo la nieve** [✓ pág. 17]. El prompt se contradice («fire unlit» y, en la luz, «the bonfire from frame right»). La cámara picada y abierta no tiene nada del estilo de C31 | Ver §3 |
| N4–N7 | Faltan. Ver §3 | — |
| (desglose) | 🟡 «Algo enorme cae del cielo» no tiene imagen | **N9**, opcional pero recomendada (§3) |

---

## 2. El Hechizo: cómo se ve
*(Listo para pegar en el desglose, en una sección propia y en «Efectos y texto en pantalla» de las escenas 1, 2, 3, 4 y 6.)*

**Qué es.** Es el Hechizo de la Pesadilla, nunca un «Sistema» [✓ pág. 9–11]. Tiene un solo color en todo el video, **plata fría**: voz, runas, texto en pantalla y efectos del sueño. Ficha: SS-FX-03 en `biblioteca/efectos.md`, con la hoja REF-78.

**Colores (no se usa ningún otro):**
| Uso | Hex |
|---|---|
| Cuerpo del glifo y color del texto en pantalla | `#CFDAE8` |
| Núcleo del trazo | `#F2F5FA` |
| Halo, a baja opacidad (20–30 %) | `#8FA3BD` |
| Reflejo en la cara de Sunny | `#B9C6D6` |
| Polvo al disiparse | `#CFDAE8` que se apaga hacia `#5C6B80` |

**Prohibido:** cian, azul eléctrico o azul claro de interfaz, violeta (es de las sombras del dios), dorado, rojo (es de las bayas) y verde.

**Las runas, pieza por pieza:**
- **Escritura:** un alfabeto antiguo inventado [✓ pág. 12]. Trazo fino de grosor constante, como cincelado en piedra, con remates cortos en ángulo. Cada glifo cabe en un cuadrado. No es futhark, ni latín, ni números, ni hangul o kanji, ni círculos mágicos.
- **Disposición:** líneas de 4 a 12 glifos, agrupadas en **9 grupos** en una columna estrecha, uno por cada dato del estado [✓ pág. 12]. Las líneas flotan a profundidades un poco distintas. El grupo del **Aspecto** va algo separado y brilla un poco más cuando Sunny lo encuentra.
- **Entre los grupos no hay nada:** ni marco, ni panel, ni ventana, ni rejilla, ni cristal, ni iconos, ni barras, ni cursor, ni líneas de escaneo.
- **Dónde:** en el aire, **a un antebrazo de su cara** (40–50 cm), un poco por debajo de los ojos y en una columna más estrecha que sus hombros. **Nunca** pegadas a la pared, proyectadas en el suelo ni girando a su alrededor.
- **Aparición:** se encienden **de una en una**, cada una desde un punto de luz débil, de arriba abajo, en 1–2 s. No se abre ninguna ventana ni se escribe a máquina.
- **En reposo:** casi quietas. Derivan unos milímetros y el brillo late apenas, sin parpadeo. Brillan «ligeramente» [✓ pág. 63].
- **Disipación:** «las disipó apresuradamente» [✓ pág. 12]. Se deshacen en **polvo fino de plata que se apaga sin caer**, en menos de 1 s. La mano de Sunny pasa a través y las va borrando. No se deslizan fuera de cuadro.
- **Luz que dan:** muy débil, **solo en la cara de Sunny**: pómulos, nariz y un punto en cada ojo. No ilumina a nadie más, ni la nieve ni la cadena. Sus ojos **no brillan**: solo reflejan.
- **Quién las ve:** **solo Sunny** («solo eran visibles para él» [✓ pág. 12]). Nadie las mira ni reacciona. En un plano con más gente, las runas solo salen en el subjetivo de Sunny o por encima de su hombro.

**El texto en español lo pone el editor, no el motor de imagen:**
- Rótulo en plata `#CFDAE8`, **sin caja ni fondo**. Si hace falta para leerlo, una viñeta oscura suave `#07080B` al 40 %, nunca un rectángulo. Halo `#8FA3BD` al 25 % con 4–6 px de desenfoque.
- **Tipo de letra:** una serif fina de trazo uniforme. Nada de letras de ordenador o de videojuego, ni monoespaciadas ni futuristas.
- Se coloca **encima del grupo de runas al que traduce**. Entra línea a línea con su runa y se va con ella, deshecho en el mismo polvo.
- **Formato de la novela:** corchetes y mayúsculas normales, sin comillas inventadas y sin TODO EN MAYÚSCULAS.
- **Duración mínima en pantalla:** 1 s por cada 15 caracteres. El estado de C20 necesita unos 6 s.
- **Los subtítulos de la voz del Hechizo** (C07 y C14) usan el mismo plata, la misma letra y los mismos corchetes, centrados en el tercio inferior. Así se distinguen de los diálogos (blanco) y de los pensamientos de Sunny (blanco en cursiva). El Hechizo no lleva cursiva.

**Dónde aparece en el guion:**
| Toma | Qué se ve | Texto en pantalla (literal de la novela) |
|---|---|---|
| C07 | Negro total. Opcional: unas pocas runas al 20 %, puestas por el editor y sin generar | Subtítulo: `[Aspirante. Bienvenido al Hechizo de la Pesadilla. Prepárate para tu Primera Prueba…]` [✓ pág. 10] |
| C14 | El tiempo se para (SS-FX-13). Sin runas, porque Sunny no está en el plano. Opcional: un brillo de plata en los copos quietos | El mismo subtítulo, repetido [✓ pág. 11] |
| C20 → C20b | C20: los ojos se fijan (FX-09) y empieza la luz de plata en la cara. C20b: el subjetivo con los 9 grupos | Ver el bloque de abajo |
| C21 | Las últimas runas, delante de su cara, se deshacen en polvo mientras tropieza. **Después de C21 no queda ninguna** | Ninguno: el rótulo se va con las runas |
| N2 | Las vuelve a convocar [✓ pág. 15]: tres grupos (los Atributos) en el subjetivo o por encima del hombro, con la tarde ya baja | Ver el bloque de abajo |

**Texto de C20b** (sustituye al `P` actual del desglose, que va todo en mayúsculas y entre comillas):
```
Nombre: Sunless.
Nombre Verdadero: —
Rango: Aspirante.
Núcleo del Alma: Latente.
Recuerdos: —
Ecos: —
Atributos: [Destinado], [Marca de la Divinidad], [Hijo de las Sombras].
Aspecto: [Esclavo del Templo].
Descripción del Aspecto: [Esclavo es un miserable inútil sin habilidades o capacidades que merezcan mencionarse. Un esclavo del templo es exactamente igual, solo que mucho más raro]
```
Son nueve grupos, uno por runa [✓ pág. 12]. Si el montaje necesita abreviar, se quedan las líneas 1, 3, 8 y 9, pero las runas siguen siendo nueve.

**Texto de N2** (el desglose corta la descripción de [Destinado] y se salta la de [Marca de la Divinidad]):
```
[Destinado] Descripción del Atributo: "Las cuerdas del destino se enrollan firmemente a tu alrededor. Eventos improbables, tanto buenos como malos, son atraídos por tu presencia. Hay quienes son bendecidos, y hay quienes son malditos… pero raramente ambos."
[Marca de la Divinidad] Descripción del Atributo: "Llevas un tenue aroma de divinidad, como si alguien hubiera estado brevemente en contacto con ella una vez, hace mucho tiempo."
[Hijo de las Sombras] Descripción del Atributo: "Las sombras te reconocen como uno de los suyos."
```
(Aquí las comillas sí son de la novela [✓ pág. 15–16].)

**Qué hay que cambiar en el desglose:**
1. **`s.css`:** la voz del Hechizo (`.kh`, hoy `#e6f2ff` / `#8ab8e8`) y «EN PANTALLA» (`.scr`, hoy `#eef4ff` / `#5b8bd9`) están en **azul claro**. Proponer `.kh{background:#F2F5FA;border:1px solid #8FA3BD}` y `.scr{border:1px dashed #8FA3BD;background:#F2F5FA}`, y en la leyenda de la portada, «Hechizo (plata)».
2. **`data.py`:**
   - en C20 y N2, el texto `P` de arriba;
   - en «efectos» de la Escena 3: «Runas del Hechizo (SS-FX-03): plata fría `#CFDAE8`, sin marco ni panel, a un antebrazo de su cara, solo las ve él. El texto en español lo pone el editor encima de las runas. Nunca un "Sistema" azul»;
   - en la Escena 4: la disipación en polvo;
   - en la Escena 6: «Runas de Atributos (N2), las mismas de C20, tres grupos».
3. **Faltan:** cambiar «se puede hacer en montaje encima de C20» por **C20b obligatoria**. Con un primer plano de la cara no hay sitio para leer nueve grupos.

---

## 3. Tomas que faltan

| Toma | ¿Hace falta? | Qué tiene que salir (una línea) |
|---|---|---|
| **C20b** (nueva) | **Sí, obligatoria** | Subjetivo de Sunny (ángulo L13-G47): los 9 grupos de runas de plata flotando a un antebrazo, delante de la nuca ensangrentada del corpulento y del camino encapotado, desenfocados. Sin marco y sin texto legible. REF-78 |
| **C21b** | Sí | Plano medio corto de Shifty por encima del hombro de Sunny, con la cadena tensa en primer término, la cara torcida de rabia y la boca abierta en el segundo grito («¡Te voy a matar!»). Ya sin runas en el aire |
| **C22b** | Sí | El corpulento gira la cabeza por encima del hombro, con el ceño fruncido y la espalda rasgada y ensangrentada a la vista, y mira más allá de Sunny, hacia la voz del Erudito, que queda fuera de cuadro |
| **C26b** | Sí | Héroe en el caballo blanco, parado y quedándose atrás, con la cabeza gacha, cuelga la cantimplora en el cinturón. Visto por Sunny, por encima de su hombro con el rasgón, contra el cielo gris |
| **N1** | Sí | Primer plano de Sunny con los ojos cerrados y la barbilla un poco alzada, aspirando hondo; el aliento sale en una nube; media sonrisa a pesar del frío; tarde encapotada y escarcha en el pelo |
| **N2** | Sí | Por encima del hombro de Sunny (con el rasgón): tres grupos de runas de plata en el aire y la fila desenfocada delante, que no mira. La luz ya está más baja que en C20 |
| **N3** | Sí | Una sola imagen en dos grados: el mismo subjetivo de la fila subiendo, primero casi negro y azulado (el sol se ha ido tras la cresta, a la derecha) y después nítido, con luz gris de día plana y desaturada. Sin brillo en los ojos ni verde ni violeta |
| **N4** | Sí | Héroe a pie junto a los caballos, de perfil, mirando hacia la cumbre oscura con la expresión «Pensativo» (sin fijar, pendiente de Luis: L05-E05); la primera luz de la hoguera le da en la cara por un lado y el otro lado queda en negro |
| **N5** | Sí | Detalle de las manos encadenadas de Sunny con un trozo de pan oscuro duro como una piedra y manchas de moho gris verdoso, y una cantimplora de cuero que se retira; el borde del círculo, con el fuego lejos |
| **N6** | Sí | Primer plano del Erudito, el primero en el que se le ve la cara: alto, de unos 40, delgado y extrañamente apuesto, ojos gris pálido, pelo castaño oscuro con canas peinado hacia atrás, barba corta perfilada, túnica gris pizarra ceñida con cordón, grilletes, **sin capa**, sin gafas ni libro, sonrisa de disculpa, la hoguera de lado |
| **N7** | Sí | Al estilo de C31: la cara de Sunny se alza de golpe hacia el cielo negro sin luna, con la hoguera desde abajo, el borde frío y los ojos muy abiertos sin brillo; caen unos copos y polvo de hielo |
| **C32** (rehacer) | Sí | El mismo claro del campamento, **vacío como en el sueño**: sin carro, sin hoguera ni círculo de piedras, sin bancos ni barriles. Solo la roca saliente con carámbanos, la pared a la derecha y costillas y huesos largos grises que asoman **bajo la nieve**. Con la luz gris de día del sueño, la de C11 F (`#D8D4C8`, `#0E1217`, huesos `#A39E93`), para que se lea como la misma visión |
| **N8** (nueva) | Sí | Plano medio del borde del círculo: los fuertes, junto al fuego, en naranja; en primer término, Sunny y el corpulento con la espalda en gris azulado y la cadena tirante; el corpulento sisea mirando a las llamas. Va donde hoy está C30, y C30 se mueve al gateo de Shifty |
| **N9** (nueva) | Recomendada | Contrapicado del cielo negro: una silueta enorme sin detalle cae entre bloques de roca y hielo, iluminada solo desde abajo por la hoguera. **Sin enseñar el diseño del Rey** (nada de ojos ni de pelaje). Corte a negro |
| C01b | Opcional | Piernas y abrigos limpios de la gente rica pasando delante del banco, vistos desde la altura de Sunny |
| C02b | Opcional (vale el montaje) | El puño del oficial golpeando el botón rojo y la baliza que empieza a girar |
| C22c | Opcional | Detalle de la nuca de Sunny bajo el pelo: tres símbolos pálidos y finos, como cicatrices antiguas (bloque «Detalle · marcas en la nuca» de `sunny.md`). Va con «¿No has visto las marcas en su piel?». La túnica sigue entera (F1a) |

---

## 4. Continuidad

**Caras.**
- **Sunny:** coincide en C16, C20, C23, C25, C27 y C31 (pelo negro hasta las cejas y ojos gris casi negro). Fallos en C01 y C06 (el pelo le tapa los ojos; en C06, iris castaño) y en **C21** (ojos en blanco).
- **Héroe:** coincide en C23 y C26.
- **Veterano:** coincide en C24 B y C26.
- **Shifty:** coincide en C16, C21 y C30.
- **El corpulento:** cambia el color de la túnica (pardo grisáceo en C16, casi negro en C22). Hay que igualarla a `#3F3F45`.
- **El Erudito:** **no puede salir antes de N6** (C22).

**Ropa.**
- 🟠 **La túnica de Sunny cambia de color en cada toma:** gris verdosa en C16, parda en C21, gris en C23, beige en C25 y C26. La ficha dice gris ceniza `#4A4A50`, pero los prompts piden `#8A8A86`, más claro. **Fijar `#4A4A50`** en el etalonaje y avisar a artista-prompts de que cambie el hex en los próximos prompts.
- Los grilletes son iguales en todas las tomas. Los trapos de los pies casi no se ven, y está bien.

**Túnica rota solo desde C25.** ✓ Se cumple: entera en C16, C21, C22 y C23; rota en C25 y C26. En C27, C28, C29 y C30 no se le ve la espalda. Todas las nuevas desde C26b llevan `SUNNY-F1b`. C22c, si entra, lleva F1a.

**Lados y dirección de pantalla.** La pared va siempre a la derecha de quien sube. En los planos laterales, la fila avanza **de derecha a izquierda**: C16 y C21 lo cumplen y C18 no (§1). En el campamento, el carro va a la izquierda y las bayas a la derecha (cámara C1): C30 lo cumple.

**Luz: de la tarde al anochecer y a la noche.**
| Tramo | Tomas | Luz que tiene que tener | Estado |
|---|---|---|---|
| Mundo real | C01–C06 | Mañana fría entre torres; fluorescente; cenital dura que se cierra | ✓ |
| Sueño | C08–C14 | Luna, luego día gris del sueño | ✓ |
| Tarde avanzada, encapotada | C15–C27, C20b, C21b, C22b, C26b | Una sola luz pálida `#D8D4C8` desde el lado abierto del abismo, la pared siempre más oscura, borde frío `#7C8C9C`. **Sin sol ni rayos** | 🟠 C15 está demasiado clara; C18 y C26 tienen rayos; el lado de la luz salta de izquierda a derecha según la toma (en los prompts de C15, C17 y C21 la luz viene de la derecha y en los demás de la izquierda). Se arregla en el etalonaje: las figuras más claras que la pared |
| Tarde que cae | C28, N1, N2 | Medio paso más oscuro, sin calor | 🟠 C28 tiene un brillo cálido |
| Anochecer | N3, C29 | Gris azulado que se apaga, una franja clara sobre la cresta a la derecha y las bayas como único color | ✓ C29 |
| Noche sin luna, hoguera | N4, C30, N8, N5, N6, C31, N7, N9 | Fuego `#E8742A` como única luz cálida, negro y resplandor frío de la nieve | ✓ |
| Recuerdo | C32 | La luz gris de día del sueño, fría y desaturada, sin fuego | 🔴 rehacer |

**Contradicción entre la biblioteca y los prompts (la decide Luis).** `camino-empedrado.md` §5 B pide para la marcha «luz fría y difusa, sin sombras duras». Los prompts de la v2, siguiendo la regla de estilo de C31, piden «una luz dominante y sombras duras», y así salen los fotogramas. **Recomiendo** quedarse con lo de los prompts (luz pálida `#D8D4C8`, nunca cálida, desde el lado del abismo y con sombras definidas) y corregir la ficha. La única luz cálida de toda la llegada es el fuego, y eso hace que llegar a la hoguera pese.

---

## 5. Pendiente de otros puestos
1. **guionista** (en `data.py`):
   - encabezados de las escenas 3 a 7 (§1);
   - textos `P` de C20b y N2 (§2);
   - C24 → C24B;
   - C03 sin «esposado»;
   - orden N1 → C28;
   - C30 detrás del gateo, con N8 en su sitio;
   - el Erudito, solo voz hasta N6.
2. **Maquetación del desglose (`s.css`):** el azul de `.kh` y `.scr` pasa a plata (§2).
3. **artista-prompts:**
   - prompt de C01 en el JSON;
   - regenerar C21 y C22 y rehacer C32 (§3);
   - prompts de C20b, C21b, C22b, C26b, N1–N9 y C22c;
   - túnica a `#4A4A50`;
   - en los prompts con carro, «four oxen» y «solid wheels».
4. **editor:**
   - rótulos y subtítulos del Hechizo (§2);
   - baliza roja en C02;
   - viñeta de C05 y C06;
   - el doble grado de N3;
   - etalonaje de la marcha (§4).
5. **Luis:** la expresión «Pensativo» de Héroe (N4) y la luz de la marcha (§4).
6. **director-arte (yo, siguiente tanda):**
   - en la hoja de SS-FX-03 §5, añadir N2, C20b y el estilo de los subtítulos;
   - ficha del pan mohoso (N5);
   - corregir §5 B de `camino-empedrado.md` si Luis lo aprueba.

Crédito: *Shadow Slave*, de Guiltythree. Citas de la traducción al español de LatamNovels, Vol 01.
