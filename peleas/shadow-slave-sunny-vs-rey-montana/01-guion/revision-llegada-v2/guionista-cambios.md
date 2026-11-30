# La llegada · guion v2: lista de cambios (guionista)

*Shadow Slave*, de **Guiltythree**. Capítulos 1 a 3.

- **Ficha:** `guion-llegada-v2` · v2 · responsable **guionista** · revisor **supervisor-calidad** · estado **pendiente de Luis** · 30 nov 2026.
- **Entregas:**
  - `entregas/la-llegada-v2/guion/La llegada - guion completo y desglose v2.pdf` (55 págs.).
  - `entregas/la-llegada-v2/guion/VOZ-LA-LLEGADA.tsv`.
  - Fuentes en `produccion/herramientas/desglose/`: `data.py`, `build.py`, `s.css`, y tres archivos nuevos: `extra_act.py` (actuación), `extra_snd.py` (sonido y música) y `extra_doc.py` (decisiones, Hechizo, reparto, fotogramas y fichas).
  - Norma: `produccion/formato-guion.md`, que pasa a la v2.
- **Cómo se genera:** se ejecuta `python3 build.py` en una carpeta con la novela (`novela-caps-1-3.txt`). Después, `google-chrome --headless … --print-to-pdf`. Si una línea marcada «literal» no está en la novela, si una frase de una línea abreviada no está en la novela o si el texto en pantalla no es literal, el script se para con un error.
- **Cómo se ha comprobado:**
  - Las 84 líneas «literal» aparecen en la novela. Se comprobó dos veces: en `build.py` y con un segundo script sobre el TSV. Hubo 0 fallos.
  - Las 2 líneas abreviadas se comprobaron frase a frase.
  - Las 12 líneas EN PANTALLA son literales.
  - Se revisaron las páginas renderizadas como imagen.
- **Referencias:**
  - **IO-n** = fila n de `investigador-obra.md`.
  - **DA §n** = sección de `director-arte.md`.
  - **SV §n** = sección de `sonido-voz.md`.
  - **SB** = `storyboard-actuacion.md`.

## Cifras

| | v1 | v2 |
|---|---|---|
| Líneas de voz | 80, incluido el murmullo de Shifty como línea; duración estimada 9:17 | **87** con texto: 62 de diálogo, 6 fuera de cuadro, 16 pensamientos, 2 del Hechizo y 1 del narrador |
| Sonidos de voz sin texto | — | 2: el bostezo de Sunny y el gruñido del Corpulento. El murmullo de Shifty pasa a la acción |
| Literales / abreviadas / adaptación | — | 84 / 2 / 1 (el narrador de C32) |
| Duración estimada | 9:17 | **13:24**. Por escenas: 1 → 5:19, 2 → 0:24, 3 → 1:06, 4 → 2:40, 5 → 1:05, 6 → 1:17, 7 → 1:30 |

---

## A. Cambios hechos

### Texto en pantalla y Hechizo
1. **C20 (ahora C20b):** la ficha de estado completa, con sus 9 campos y en el orden de la novela. La descripción del Aspecto va entre **corchetes** y sin punto final, en mayúsculas normales. → IO-1, IO-2, DA §2.
2. **N2:** el texto completo de los tres Atributos, con la etiqueta «Descripción del Atributo:» y las comillas de la novela. [Marca de la Divinidad] lleva su descripción. → IO-3, DA §2.
3. **Voz del Hechizo (C07 y C14):** el texto va entre corchetes, `[Aspirante. Bienvenido…]`. Coincide literalmente con la novela. → IO-59.
4. **El bloque EN PANTALLA:** se imprime línea a línea, con letra serif y en plata. `build.py` comprueba cada línea contra la novela. → IO-1 a 3.
5. **Sección nueva «El Hechizo: cómo se ve y cómo suena»:**
   - colores, prohibiciones, runas, aparición, disipación, luz, rótulos, subtítulos y dónde aparece (DA §2);
   - tabla del Hechizo (SS-SND-22 A) frente al pensamiento (SS-SND-38), con la regla «un efecto de sala solo lo lleva uno de los dos» (SV §2);
   - runas SS-SND-39.
6. **`s.css`:** `.kh` (voz del Hechizo) y `.scr` (EN PANTALLA) pasan de azul claro a plata fría:
   - fondo `#EEF2F7`;
   - borde `#8FA3BD`;
   - barra lateral `#CFDAE8`;
   - texto oscuro `#1E2733`.
   La leyenda dice ahora «Hechizo (plata)». → DA §2 punto 1, SV §5 conflicto 1.
7. **Efectos de las escenas 3, 4 y 6:** la redacción de SS-FX-03 de DA §2 (plata, sin marco, a un antebrazo, solo él las ve). En C21, la disipación en polvo y la mano que pasa a través. En N2, «tres grupos». → DA §1 (escena 4, desglose) y DA §2 punto 2.

### Diálogo restaurado (ahora literal, salvo dos líneas abreviadas)
8. **Erudito:** se restaura la frase completa de las marcas: «No es como nosotros…» y «los Imperiales destruyeron el último templo del Dios de las Sombras… así es como el chico terminó aquí». → IO-4.
9. **Erudito:** se restaura «El Imperio está protegido por el poderoso Dios de la Guerra. Por supuesto que no temen quemar unos cuantos templos.» → IO-5.
10. **Oficial:** la frase de la puerta se restaura completa, con «Si sobrevives…», la Criatura que aparece en el mundo real y «mis colegas y yo». → IO-6.
11. **Oficial:** se restaura «El Despertado más cercano no podrá llegar aquí hasta dentro de unas horas…», que provoca el «¿Qué?». → IO-7.
12. **Oficial:** se recupera el discurso de «pruebas, no ejecuciones» y la respuesta de Sunny, «Ajá». El discurso va **abreviado**, con el original en el guion de voz: se quitan dos frases intermedias. → IO-8, SV §7.
13. **Oficial:** se restaura «Si obtienes un Aspecto orientado al combate, algo como Espadachín o Arquero, las cosas serán más fáciles.», en una sola línea literal con «Recuerda: lo primero…». → IO-9.
14. **Oficial:** se restauran «Las Pesadillas son pruebas creadas por el Hechizo. Una vez dentro…» y «ilusiones conjuradas para ponerte a prueba» (antes decía «Allí»). → IO-44.
15. **Sunny:** «…para completar la Primera Pesadilla…», literal. **Oficial:** «Así que hazte un favor y considéralos ilusiones.», literal. → IO-45.
16. **Oficial:** «Si tienes mala suerte y tu Aspecto…» queda **abreviado**, con el original. Se quitan la frase de la hechicería y «Así que haz todo lo que esté a tu alcance…». → IO-9, SV §7.
17. **Sunny y Oficial:** se recuperan «¿Tanto como cualquiera, supongo?…» y «No las tonterías que ves en los dramas…». → IO-42. Se recupera «Entonces no tenemos tiempo para el procedimiento completo…». → IO-43. Si la escena 1 queda larga, recortarlas es decisión de Luis: está en las decisiones pendientes.
18. **Corpulento:** se restaura «Realmente no sé qué piensan los Imperiales, obligándonos a pasar este frío.». → IO-21, SV §7.
19. **Escurridizo:** se restaura «¡Y la mayoría de nosotros, hombres inocentes en la mazmorra… la horca también!», después del escupitajo. → IO-22, SV §7.
20. **Erudito:** se restaura «Este viaje es realmente demasiado duro para alguien tan joven.». → IO-46.
21. **Erudito:** se restaura «Por eso siempre hay muchas a lo largo de las rutas de comercio de esclavos.». → IO-47.
22. **Pensamiento nuevo de Sunny en N2:** «¡Supongo que así es como logré recibir uno de los Aspectos inútiles súper raros — y una variante extraña, además!». Se incluye porque es el remate cómico del Aspecto. → IO-23.

### Orden
23. **Escena 6:** primero N1 («Verdaderamente…»), después C28 («Pobres tipos…»). Detrás de N1 va la queja del frío como acción visible. → IO-10, DA §1 (escena 6, orden).
24. **C04:** «¿Cómo lo sabes?» → el policía lo mira fijamente → «Quiero decir, nadie entiende qué es el Hechizo ni cómo funciona…». La réplica se parte en dos, con su texto literal. → IO-11.
25. **C01:** Sunny termina el café, se levanta, mira con envidia, lanza la taza, dice la frase mientras vuela y la taza falla. → IO-12. El suspiro pasa a «se obliga a beber más». → IO-48.
26. **Escena 3:** el orden de la novela, C15 → C17 (con el pensamiento) → C16 → C18 → C19. → IO-51.
27. **Escena 7:** C29 → N4 → **N8** (el círculo y «¡Malditos Imperiales!») → N5 (el pan y la queja) → **C30** (el gateo hacia las bayas) → N6… C30 se mueve al momento que de verdad enseña. → DA §1 (C30), DA §5.
28. **Escena 7:** la primera línea del Erudito («Te aconsejaría que no comieras esas…») pasa a **F.C.**: Sunny lo ve por primera vez después, en N6. → SV §1 (N5), SV §7, DA §5.
29. **«¿Qué… qué demonios es esto?»:** suena sobre el primer cuadro de C15 (escena 3), no en C14, porque la norma pide a Sunny en cuadro. Queda como decisión pendiente para storyboard y Luis. → SV §1 (C14), SV §7.

### Hechos y detalles inventados
30. **Encabezados en las 7 escenas:**
    - escena 1: tres encabezados de MAÑANA;
    - escena 2: «NOCHE → DÍA (SUEÑO…)»;
    - escenas 3 a 5: «TARDE AVANZADA, ENCAPOTADO» (las escenas 4 y 5 con «CONTINÚA»);
    - escena 6: «TARDE QUE CAE → ANOCHECER»;
    - escena 7: «EXT. CLARO BAJO LA ROCA SALIENTE - ANOCHECER → NOCHE SIN LUNA».
    Desaparece «ATARDECER». → IO-13, DA §0 punto 6, DA §1.
31. **«Pies vendados con trapos»:** se mantiene como diseño de la ficha, marcado ◇ y con la aclaración de que la novela solo dice «sangrantes». → IO-14.
32. **Soldados:** van a caballo durante la subida. En C28 desmontan solo para soltar al caído. Se quita «soldados a pie» de la actuación y del prompt. → IO-16.
33. **C28:** a los esclavos los sueltan de la cadena y los arrojan hacia el abismo de la izquierda, sin que se vea: el cuerpo sale de cuadro por el borde y Sunny mira. Suena el clic del grillete. SND-18 muy lejos (con o sin, decide Luis). → IO-17, SV §1 (escena 6), SB aviso 3.
34. **C02:** «pulsa deprisa un botón». La baliza roja y la alarma quedan como diseño ◇, marcadas en la acción y en el sonido. Se quitan «rojo» y «golpea» del prompt. → IO-18, IO-41, DA §1 (C02).
35. **Carro:** cuatro ruedas macizas, lona, la cadena principal amarrada y **cuatro bueyes** [notas, cap. 7]. Va en C18, en los objetos y en la actuación. → IO-19, DA §1 (escena 3, objetos).
36. **C29:** primero atienden a los caballos, después juntan a los esclavos en un círculo apretado, encienden la hoguera en el centro y empujan el carro. El carro lleva comida, agua y carga. → IO-20.
37. **Narrador de C32:** marcado como adaptación en el guion de voz, con la idea de la novela en la nota. Se lleva a las decisiones, con una alternativa más fiel. → IO-25.
38. **C31:** «mira a su alrededor» (novela) y la mirada termina en el fuego (◇, por el fotograma C31). → IO-25, SB aviso 4.
39. **«¿Por qué?»:** se atribuye al Escurridizo con la nota «la novela no lo dice». Se añade «Sunny gira ligeramente la cabeza, escuchando». → IO-26.
40. **C26:** el veterano se detiene «unos pasos atrás». El joven mira a Sunny antes de bajar la cabeza y guarda la cantimplora en su cinturón. C26b va en «Y a ti, segundo». → IO-55, DA §3, SB aviso 2.
41. **Sangre en C25:** se anota que en la novela sí se ve y que aquí se sugiere por una decisión técnica. → IO-56.
42. **N5:** «…y se queda tan hambriento como antes». → IO-57.
43. **Escena 7:** «El Escurridizo retrocede y fulmina con la mirada al Erudito». → IO-58.
44. **C20:** Sunny se concentra en «estado», «yo mismo» e «información». Alfabeto antiguo, solo lo ve él, lo disipa a voluntad. → IO-54.
45. **«¡Una mierda…!»:** la acotación pasa a «(incrédulo, luego indignado)», y se añade «Sin palabras, Sunny mira las runas…». → IO-53.
46. **Escena 2:**
    - se quitan «MONTAÑA NEGRA» del encabezado, «nieve profunda» y «día gris» (la luz gris del sueño queda como ◇);
    - se añaden «piedras desgastadas a través de la nieve» y la dirección del sol de SS-FX-10.
    → IO-49, IO-50, DA §1 (C08).
47. **Bayas sembradas en C18** (al borde del camino), como en la novela («las había notado antes»). → IO-47.
48. **Túnica:** «gris» pasa a ser diseño de la ficha (#4A4A50, SUNNY-F1a); la novela solo dice «deshilachada». → IO-52, DA §4.
49. **C03:** «lo han esposado y sujetado con correas (muñecas, pecho y tobillos)». Se mantiene «esposado» porque lo dice la novela (l.75); el choque con la ficha sunny.md lo resuelve director-arte. → DA §1 (C03).
50. **C24 → C24B,** que es el fotograma que existe. → DA §1 (escena 5).
51. **Erudito:** solo voz hasta N6. C22 se marca para regenerar. → DA §0 punto 2, DA §4.
52. **Final:** «un SONIDO ATRONADOR resuena desde arriba» → N9, algo masivo cae → «CORTE A NEGRO (SIN GOLPE)». Ya no hay «trueno enorme y un golpe». → SV §1 (N7), SV §7.
53. **Shifty en C16:** su murmullo deja de ser una línea D y pasa a la acción, sin subtítulo. → SV §5 conflicto 5, SV §7.
54. **C05:** la voz del oficial se aleja línea a línea (SND-07 · se duerme, pasos 1 a 4). La excepción se anota en la columna «tratamiento» del TSV. → SV §1 (C05), SV §5 conflicto 4.
55. **Sonidos de voz sin texto en la pista de voces:** el bostezo de Sunny (C03) y el gruñido del Corpulento (C22b). → SV §1.
56. **Héroe:** «19» y «digno y noble». El Veterano no es el jefe: la orden de acampar es del SOLDADO JEFE. → IO-35, IO-36, IO-38.

### Lo que se añade a cada escena del PDF
57. **Actuación:** la tabla de storyboard («Qué quiere cada uno» y las filas, con ✓ verde y ◇) y las líneas en inglés para el prompt de vídeo. Corregida con las filas 27 a 41 de IO y con el orden v2:
    - filas partidas o nuevas en C04 (las réplicas restauradas);
    - el orden C15 → C17 → C16 en la escena 3;
    - C21b, C22b y C26b;
    - el orden N1 → C28 en la escena 6, con las filas del frío, de la oportunidad y del Destinado;
    - el orden de la escena 7, con N8 y N9.
    → SB, IO-27 a 41.
58. **Prompts EN corregidos:**
    - CORPULENTO: «broad-shouldered», sin «huge» ni «never turns to look back» (IO-32);
    - OFICIAL VIEJO: sin «leans in… quietly» (IO-39);
    - POLICÍA: «hastily presses a button» (IO-41);
    - VETERANO: sin «points» y con «does not glance at the slaves while scolding» (IO-37);
    - SOLDADOS: a caballo, y desmontan para soltar al caído (IO-16, IO-17);
    - SUNNY: «careful steps» en vez de «measured steps» (IO-28).
59. **Sonidos por toma con su código SS-SND/SND.** Los propuestos llevan «prop.». Se añaden el plan de ambiente, música y silencios por escena (SV §1, §4) y el mapa de silencios: C07, C14, C25–C26 y el final. → SV §1, SV §4.
60. **«Lo que se ve»** con referencias de biblioteca:
    - vestuario SUNNY-F0/F1a/F1b, con los hex;
    - fichas de escenario (`camino-empedrado.md`, `campamento-hoguera.md`, `sueno-entrada.md`);
    - SS-FX-03 y 10 a 13, y las REF;
    - luz por tramo;
    - fila «Fotogramas que hay que regenerar».
    → DA §1 a §4.
61. **Secciones de documento nuevas:**
    - «Decisiones pendientes para Luis», al principio, con 15 puntos;
    - «Reparto de voces», con los 11 personajes y la *walla*, el número de líneas calculado del guion, el perfil y la voz asignada o «por asignar»;
    - «Correcciones a las fichas de actuación del piloto»;
    - «Fotogramas»: los que hay que regenerar (C21, C22, C32, con el motivo), los que faltan (C20b, C21b, C22b, C26b, N1–N9 y los opcionales), y los que existen y valen, con su ajuste de etalonaje.
    → tarea de Luis, DA §3, DA §4, SV §3.
62. **Anexo del guion de voz:** columna nueva «En cuadro» (comprobación 5); las abreviadas van en ámbar y la adaptación en rojo. **TSV:** las 8 columnas de siempre más `en_cuadro` y `tratamiento`, al final para no romper lo que ya lo lee.

### Norma (`produccion/formato-guion.md`, pasa a la v2)
63. **EN PANTALLA:** formato exacto de la novela (corchetes, mayúsculas normales, todos los campos), rotulado en plata `#CFDAE8`. Antes decía «en mayúsculas». → IO-1, DA §2.
64. **Hechizo:**
    - tratamiento SS-SND-22 A, sin eco de sala y con cola de brillo;
    - subtítulo plata `#CFDAE8`, serif, con corchetes y sin cursiva (pendiente de Luis);
    - «azul claro» queda prohibido.
    → SV §5 conflictos 1 y 2, DA §2.
65. **Pensamiento:** SS-SND-38, seco y cercano (como mucho una sala de 0,4 s al 10 %). Se añade la regla «un efecto de sala solo lo lleva uno de los dos». → SV §5 conflicto 3, SV §2.
66. **Diálogo y F.C.:** excepción para el tratamiento de distancia anotado, nunca con reverberación. → SV §5 conflicto 4.
67. **Ruido de gente:** se pone como ejemplo la maldición de Shifty en C16, nunca como línea. → SV §5 conflicto 5.
68. **Otras reglas:** narrador de C32 «pendiente de Luis»; EN PANTALLA literal; el TSV de secuencia se admite como guion de voz.

---

## B. Hallazgos que NO se aplicaron, o que se aplicaron a medias, y por qué

1. **IO-15 («quitar nublado»):** no se aplica. Las fichas de la biblioteca (`camino-empedrado.md` §5 B) y DA piden una tarde encapotada, y la novela no lo contradice. Va como decisión de Luis, con la alternativa del sol visible.
2. **IO-13 («TARDE» a secas):** se aplica como «TARDE AVANZADA» (la redacción de DA). El matiz «encapotado» está en el punto anterior.
3. **IO-25 y narrador de C32:** se mantiene la frase de adaptación, que es la opción recomendada por SV y está prevista en la norma. Se marca y va a decisiones, con la versión más fiel y la opción de quitarla.
4. **IO-24 («Así que aún tenía una oportunidad»):** no se pone narrador, porque la norma solo admite narrador en C32. En su lugar va una acción visible: Sunny mira hacia arriba, con un destello ◇ de C11 F. Es propuesta mía y está en decisiones.
5. **IO-27 a 31 y 33 a 36 (fichas del piloto en `produccion/actuacion-la-llegada.md`):** ese archivo es de storyboard y no lo he tocado. Las correcciones están aplicadas en las tablas y los prompts de este guion, y listadas en el PDF («Correcciones a las fichas…») para que storyboard las pase a la ficha.
6. **IO-49 (montaña negra):** se quita del encabezado. La roca negra queda como diseño ◇ en el desglose, porque tiene base en el cap. 4.
7. **Oficial, «Sobre esos poderes mágicos…» (l.138–140):** no se restaura. Ningún revisor lo pidió y no hace falta para entender la escena. La escena 1 ya es la más larga (5:19).
8. **Novela l.320 («En general, estaba de buen humor») y otros pasajes de prosa interior:** no se convierten en voz, porque la norma dice que lo interior no va en la acción. Se cuentan con gestos en la tabla de actuación.
9. **DA, prompts y artistas** (prompt de C01 en el JSON; regenerar C21, C22 y C32; prompts de C20b, C21b, C22b, C26b, N1–N9 y C22c; túnica `#4A4A50`; «four oxen / solid wheels»): no es trabajo del guionista. Están listados en la tabla de fotogramas para **artista-prompts**.
10. **DA, editor** (baliza en montaje, viñetas, doble grado de N3, etalonaje, rótulos del Hechizo): están en el desglose, pero los hace el **editor**.
11. **DA §4, contradicción de la luz de la marcha** (`camino-empedrado.md` §5 B frente a los prompts): no se decide aquí. Está en decisiones (recomendada: luz dura pálida). Corregir la ficha le toca a **director-arte** cuando Luis apruebe.
12. **DA §1 (escena 6), «soldados a pie»:** no se aplica, porque la novela gana: son jinetes (IO-16). En C28 desmontan para soltar al caído, así que el fotograma C28, con soldados a pie, sigue valiendo.
13. **DA §1 (C29), «que el fuego entre en C30»:** se aplica a medias. La acción de C29 sigue la novela, que enciende la hoguera ahí, pero el plano C29 enseña la llegada y el fuego se ve desde N4 y N8 (C30 se movió al gateo).
14. **DA, C18** (ruedas de radios, dos bueyes): se acepta de lejos, con etalonaje, como recomienda DA. Si se regenera, las indicaciones están en la tabla de fotogramas.
15. **SV, códigos nuevos SS-SND-38 a 42 y variantes:** se usan en el desglose con la marca «prop.», pero **no** se han añadido a `biblioteca/sonidos.md`. Eso le toca a sonido-voz cuando Luis los apruebe. Tampoco toqué las correcciones de SS-SND-04, 23 y 30 en la biblioteca.
16. **SV §5 conflicto 6** (`pelea.md` y «Voz sobre la línea de tiempo» de `linea-temporal.md`, que se quedaron atrás): no son archivos del guionista. Los actualizan **sonido-voz** y **storyboard**.
17. **SV, subtítulo del Hechizo en cursiva:** no se aplica. Se sigue a DA (sin cursiva), que es quien define la imagen. Queda como decisión de Luis.
18. **SB aviso 1** (Erudito al fondo en C22): queda resuelto con la regeneración de C22, sin Erudito. **SB aviso 2** (prompt de C27, solo se aleja el veterano): le toca a **artista-prompts**; el guion ya lo cuenta así, con C26b. **SB aviso 3:** ya no hace falta, porque el guion cuenta la caída fuera de cuadro.
19. **IO-56 y DA (sangre):** la sangre sigue sugerida por la limitación técnica (Higgsfield). Queda anotado que la novela la muestra.
20. **Escena 2, «¿Qué… qué demonios es esto?»:** la cambio a C15 como propuesta. Dónde suena lo deciden **storyboard** y Luis. Está en decisiones.

Crédito: *Shadow Slave*, de Guiltythree. Citas de la traducción al español de LatamNovels, Vol 01.

## C. Correcciones de supervisor-calidad (R1)

Aplicadas las 20 correcciones de `revision/supervisor-calidad.md` (4 importantes y 16 menores).

1. **C14, orden del Hechizo:** como en la novela, el tiempo se ralentiza, se detiene y **vuelve a su ritmo**, y solo después habla el Hechizo. Sonido (SS-SND-22 A) movido detrás de la reanudación. Queda también como **decisión 11** para Luis (recomendado: como la novela; alternativa: que hable en la quietud).
2. **Luz que cambia de lado (C15, C17, C21):** recuperada la nota de director-arte en la tabla de fotogramas: C15 y C17 con la luz desde la derecha, C21 se regenera con la luz corregida.
3. **✅ sin respaldo en la novela:** «el Corpulento quiere que lo dejen en paz» pasa a ◇. Revisados los demás: también pasan a ◇ o se quitan «le costó la mayor parte de sus ahorros», «a Sunny solo le importa dormir», «el frío no lo matará», los ojos que se suavizan (C05), la mandíbula (C23), las gotas, los huesos limpios, «los demás tropiezan» y «junto a los caballos» (N4).
4. **Norma v2 (`formato-guion.md`):** las filas de Pensamiento y Hechizo y la regla de sonido quedan como **propuesta, pendiente de Luis (decisión 7)**; SS-SND-22 A, SS-SND-38 y SS-SND-39 marcados «prop.». Decisiones 9, 11 y 15 de la v1 reescritas o quitadas para que solo queden decisiones reales con alternativas; renumeradas (ahora 16).
5. **Total de duración:** ahora se suma con los valores redondeados de cada escena. Total nuevo **13:19** (antes ponía 13:21; baja por los cambios de contenido).
6. **El Erudito en C03:** quitado «hasta la escena 7»; queda «Es el ERUDITO, fuera de cuadro».
7. **Cambio 49:** corregido; se mantiene «esposado» porque lo dice la novela (l.75), y el choque con la ficha `sunny.md` lo resuelve director-arte.
8. **Bostezo y gruñido sin texto:** salen como acción con la nota «sonido de voz grabado, sin texto; va en la pista de voces», no como diálogo.
9. **Tabla de actuación:** citas del Hechizo y del veneno completas, como en la novela.
10. **C06:** nota sobre la raya y el pensamiento.
11. **C22b:** acotación del gruñido: «(gruñe, sin querer responder)».
12. **C24B:** añadidos SS-SND-05 (frena), SS-SND-03 y el látigo en vuelo.
13. **Plan de música:** silencios del Hechizo revisados en la escena 2.
14. **Disipación:** cita exacta «disipó apresuradamente las runas».
15. **Walla:** marcado «(prop.)».
16. **Fotogramas:** C16 Corpulento `#3F3F45`; prompts nuevos con túnica `#4A4A50`; nota del prompt de C27.
17. **Tratamientos de voz:** las etiquetas dicen «prop.» o «decisión de Luis»; el anexo de voz muestra el tratamiento cuando cambia.
18. **Decisión 1:** nota de compatibilidad con la escena 2.
19. **Orden del PDF:** Fotogramas y Fichas pasan a anexos al final.
20. **Índice:** índice de páginas en la portada (Decisiones p.1, Hechizo 4, Reparto 6, escenas 7 a 41, Guion de voz 47, Fotogramas 53, Fichas 55).

**Resultado:** PDF de 55 páginas; 87 líneas + 2 sonidos sin texto; comprobación de literalidad repetida sobre el TSV: 84 literales encontradas en la novela, 2 abreviadas (con su original), 1 frase de adaptación (C32, pendiente de Luis), 0 errores.
