# La llegada v2 · Revisión de sonido y voz del guion completo

*Shadow Slave*, de **Guiltythree**. Capítulos 1 a 3 (y el arranque del 4 solo como referencia para el final).

- **Ficha:** `revision-sonido-voz-llegada-v2` · v1 · responsable **sonido-voz** · revisor **supervisor-calidad** · estado **pendiente** · 30 nov 2026.
- **Qué se revisó:** el guion y el desglose nuevos (`produccion/herramientas/desglose/data.py`, 7 escenas), contra la novela (`novela-caps-1-3.txt`), la norma `produccion/formato-guion.md`, `biblioteca/sonidos.md`, `biblioteca/efectos.md`, la línea de tiempo (`02-secuencias/llegada-pesadilla/linea-temporal.md`), `pelea.md` («Sonido y voz») y `produccion/actuacion-la-llegada.md`.
- **Qué no se hizo:** no se tocó ningún otro archivo, no se llamó a ElevenLabs y no se generó audio. Los códigos nuevos son **propuestas**: entran en `biblioteca/sonidos.md` solo cuando Luis las apruebe.
- **Marcas:** `[✓ cap. N]` lo dice la novela · `[◇]` diseño del estudio · **FALTA** no está en el desglose · **CORREGIR** está, pero mal o sin código · **NUEVO** código o variante que hay que abrir.

---

## 0. Resumen de lo importante

1. **Al desglose le faltan sonidos en todas las escenas.** Los más graves son estos: el carromato (SS-SND-11), que no aparece nunca; el clic del grillete cuando sueltan al esclavo (C28); el ruido de los caballos de fondo en la marcha; el murmullo de la fila; y el final. El final dice «trueno enorme y un golpe», pero en la novela, al cerrar el cap. 3, solo hay un **sonido atronador desde arriba** y algo que cae. El golpe es del cap. 4.
2. **No hay sonido para las runas ni para el sueño.** SS-FX-03 (runas), SS-FX-10 a 13 (tiempo al revés) siguen «pendientes: sonido-voz». Propongo 5 códigos nuevos (SS-SND-38 a 42) y 12 variantes de códigos que ya existen.
3. **El Hechizo y los pensamientos de Sunny pueden confundirse.** La biblioteca define el Hechizo en C07 y C14 como **SS-SND-22 A: seco, centrado y cercano**, y eso es casi lo que se planea para los pensamientos. Además, el piloto le puso al Hechizo un **eco simple**, que es justo lo que la norma pide para los pensamientos. Hay que separarlos (sección 2).
4. **De 11 voces, 7 no tienen voz asignada:** Escurridizo, Corpulento, Erudito, Soldado joven, Veterano, Soldado jefe y Narrador. Además, el acento chileno de Sunny tiene que decidirse para todo el reparto (sección 3).
5. **La norma y la biblioteca chocan en 6 puntos.** El más visible es el color del subtítulo del Hechizo: la norma dice azul claro y la biblioteca, plata fría `#CFDAE8`, con el azul de «Sistema» prohibido (sección 5).
6. **`pelea.md` (sonido y voz v1) se quedó atrás.** Dice que «Sunny no habla en todo el video», usa la narración N1 a N5 en la llegada y su casting no tiene a la mitad de los personajes nuevos. Lo mismo pasa con la «Voz sobre la línea de tiempo» de `linea-temporal.md`. Hay que actualizar las dos cosas cuando se apruebe el guion.

---

## 1. Escena por escena: sonidos y voces

Formato: **toma | sonido o voz | código | qué falta o se corrige**. Solo van las filas con algo que decir o que fijan un código. Lo que el desglose ya dice bien aparece con su código para que el editor lo encuentre.

### Escena 1 · El mundo real (C01 a C07)

| Toma | Sonido / voz | Código | Qué falta o corrige |
|---|---|---|---|
| C01 | Ciudad de mañana: tráfico lejano, pasos de los ricos que pasan con prisa [✓ cap. 1] | SS-SND-32 | CORREGIR: el desglose dice «tráfico y pasos» sin código. Es SS-SND-32 |
| C01 | Sorbo de café, mueca; la bofetada para despertarse; la taza que **no entra** en el contenedor y cae al suelo, y después cae bien dentro [✓ cap. 1] | **SS-SND-41** (NUEVO) · taza, bofetada | FALTA. Es la comedia de la escena: la bofetada y la taza que falla piden sonido aunque el plano de la taza sea opcional |
| C01 | Voces de Sunny (5 líneas) | Voz: Sunny (Jorge Godoy) | Diálogo limpio. «(para sí)» en «Supongo que eso es…» **sigue siendo diálogo** (mueve la boca, la novela lo pone con raya), no pensamiento: sin tratamiento |
| C02 | Vestíbulo: zumbido de fluorescentes, aire de oficina blindada | SS-SND-33 · **vestíbulo** (variante NUEVA) | FALTA. SS-SND-33 hoy es solo la sala del sótano |
| C02 | Golpe al botón rojo en el terminal [✓ cap. 1: «presionó un botón»] | SS-SND-41 · botón | FALTA. Seco y plástico, justo antes de la alarma |
| C02 | Alarma de Código Negro | SS-SND-23 · **en sala** (variante NUEVA) | CORREGIR la pista de la biblioteca: dice `muffled through concrete`, pero en C02 la alarma suena **dentro** del vestíbulo, abierta y fuerte. Su «Usado en» (B0-P2, B0-P3) tampoco casa con la línea de tiempo, donde va solo en el vestíbulo |
| C02 | «¡Atención! ¡Código Negro…! ¡CÓDIGO NEGRO!» (gritando) | Voz: Policía (Ricardo) | La alarma entra **en el golpe del botón** y el grito va encima: alarma -10 dB bajo la voz. El último «¡CÓDIGO NEGRO!» puede quedarse un poco tapado: es intencionado |
| C03 | Sala blindada: aire cerrado, fluorescentes | SS-SND-33 | FALTA en el desglose (solo nombra la puerta). Sin alarma, como dice la línea de tiempo |
| C03 | Esposas que se cierran, correas que se abrochan, el equipo de los policías armados [✓ cap. 1: lo esposan, lo sujetan] | SS-SND-41 · esposas, correas | FALTA |
| C03 | Bostezo de Sunny | Voz: Sunny (bostezo grabado, sin texto) | FALTA en el guion de voz: es un sonido de voz y va en la pista de voces |
| C04 | La puerta acorazada **se abre** con un golpe metálico | SS-SND-30 · **se abre** (variante NUEVA) | CORREGIR: la biblioteca solo tiene «se cierra». La línea de tiempo la pone en C03 y el guion nuevo, en C04: manda el guion (C04) |
| C04 | El oficial revisa las correas | SS-SND-41 · correas | FALTA. Cuero y hebilla, cerca |
| C04 | Diálogo Sunny y Oficial viejo | Voz: Sunny · Oficial viejo (Crispectiva) | Sin efectos. El «(gruñe)» del oficial y el «(bosteza)» de Sunny se graban con la línea |
| C05 | La voz del viejo **cada vez más lejos**; la sala se oscurece [✓ cap. 1: «sonaba cada vez más lejana»] | SND-07 · **se duerme** (variante NUEVA) | FALTA como receta. Avanza línea a línea: 1.ª limpia; 2.ª paso bajo a 6 kHz, -3 dB; 3.ª a 3 kHz, -6 dB, reverberación corta; 4.ª («O, al menos…») a 1,5 kHz, -10 dB. SS-SND-33 baja con ella. Es una **excepción** a la norma («Diálogo: voz limpia, sin efectos»): hay que anotarla en el guion de voz |
| C06 | «¿Qué?» casi dormido | Voz: Sunny | Muy baja, sin aire. Después, el silencio que se apaga del desglose: todo baja a cero en 1 s |
| C07 | Negro total. «Aspirante. Bienvenido…» | SS-SND-22 **A** · Voz: Hechizo (Picaiola Pro) | CORREGIR el piloto: el eco simple no vale (ver sección 2). Nada más suena: ni sala ni música (mapa de silencios n.º 1). Si el editor pone las runas al 20 %, van **sin** el sonido de runas: aquí manda la voz |

### Escena 2 · La visión de la montaña (C08 a C14)

| Toma | Sonido / voz | Código | Qué falta o corrige |
|---|---|---|---|
| C08 | Viento que grita «con ira impotente» [✓ cap. 2] | SS-SND-01 **A** | CORREGIR: el desglose no pone código. Detalle [◇]: el viento choca contra la **pared** (derecha); el lado del abismo («un silencioso mar negro de la nada» [✓ cap. 2]) queda casi mudo. Panoramizar el viento a la derecha |
| C08 → C11 | El tiempo corre al revés: la luna cae, el sol cruza al revés, la nieve sube (SS-FX-10) | **SS-SND-40 · A acelera** (NUEVO) | FALTA el código. El desglose dice «un zumbido que se acelera»: un barrido grave invertido que sube de tono por ciclos, cada uno más corto, hasta parpadear; la nieve que sube suena como un siseo de nieve invertido. Es el sonido del parpadeo del corte C08 → C11 que pide la línea de tiempo |
| C11 I | Pasan siglos; la nieve se retira como una marea (SS-FX-11) | **SS-SND-40 · B marea de nieve** (NUEVO) | FALTA. Siseo de nieve que se escurre hacia el abismo (hacia la izquierda). El viento se apaga a SS-SND-01 **D** |
| C11 F | Los huesos al descubierto; el escalofrío de Sunny [✓ cap. 2: «escalofríos recorrieron la espalda de Sunny»] | SND-07 (solo el tono de cristal) | FALTA. Sunny no está en cuadro: el escalofrío no puede ser su respiración. Es un tono de cristal frío, muy bajo, que se queda colgado |
| C14 | Los huesos se deshacen en polvo de nieve (SS-FX-12) | SS-SND-24 · **C se deshacen** (variante NUEVA) | FALTA. Crujido seco y muy suave que acaba en un soplo de polvo. Sin crujido de hueso roto (no es SND-13) |
| C14 | «Estruendo de cadenas»: la caravana fantasma baja **hacia atrás** [✓ cap. 2] | SS-SND-02 · **estruendo al revés** (variante NUEVA) | CORREGIR: el desglose lo nombra sin código. Arrastre de cadena masivo, invertido (el ataque al final del sonido), que entra en el fundido C11 → C14 |
| C14 | El tiempo se frena, se para y vuelve (SS-FX-13) | **SS-SND-40 · C se detiene** (NUEVO) | FALTA. Frenazo de cinta: el estruendo y la música bajan de tono hasta pararse. **1 s de silencio total**. Luego vuelve el viento A y empieza la marcha |
| C14 | «Aspirante. Bienvenido…» (la segunda vez) | SS-SND-22 **A** | Entra en el segundo de quietud, como pide la línea de tiempo. Igual que C07 y con el mismo tratamiento: el público tiene que reconocer que es **la misma voz** |
| C14 | «¿Qué… qué demonios es esto?» (pensando) | SS-SND-38 (NUEVO) · Voz: Sunny | CORREGIR la colocación: la norma pide «Sunny en cuadro con la boca cerrada», pero en C14 Sunny no está en cuadro (solo hay siluetas). Propuesta: que suene sobre el **primer cuadro de C15** (cuando vuelve el sonido real), o dejarlo en C14 si storyboard lo acepta. Lo decide **storyboard** con el **guionista** |

### Escena 3 · Despertar encadenado (C15 a C20)

| Toma | Sonido / voz | Código | Qué falta o corrige |
|---|---|---|---|
| C15 | «Paso. Paso. Otro paso.» [✓ cap. 2]: tres pasos en nieve pisada | SND-17 | Código que falta en el desglose. Los tres pasos van solos y secos, antes que todo lo demás |
| C15 | Tres gotas oscuras caen sobre la nieve | SS-SND-42 · gotas (NUEVO) | FALTA. Tres golpecitos sordos. Pista en inglés sin «blood»: `three soft drops falling onto packed snow` |
| C15 | La cadena pesada que se arrastra sobre las gotas | SS-SND-02 | Código que falta en el desglose |
| C15 | Viento cortante [✓ cap. 2] | SS-SND-01 A | Código que falta. Entra después de los tres pasos |
| C16 | Shifty maldice en voz baja | SS-SND-04 | CORREGIR el guion: va como línea D con el texto «(murmullo sin palabras claras)». Según la norma, el ruido de gente va **en la acción** y no se graba como línea. Además, la novela dice que es un idioma que Sunny **entiende** [✓ cap. 2]. El murmullo debe ser ininteligible por volumen, no por ser otra lengua, porque desde C21 Shifty habla en español claro (ver sección 5) |
| C16 | Murmullo y gemidos de la fila, toses, docenas de esclavos de ojos hundidos | Ambiente de gente (*walla*) | FALTA. Ya está pedido en `pelea.md` («Prisioneros: murmullo y gemidos»), pero no tiene código: se incluye en SS-SND-42 · *walla* de la fila |
| C16 | Sunny tirita | SND-14 · temblorosa | FALTA |
| C16 | Paso pesado y regular del Corpulento delante | SND-17 · pesado | FALTA. Contrasta con los pasos cortos de Sunny (ficha de actuación) |
| C16 – C18 | Jinetes que pasan «de vez en cuando» [✓ cap. 2] | SS-SND-05 (lejos) | FALTA en C16 y C18. Desde C16 se oyen cascos lejanos y se presenta al jinete antes de verlo en C19 |
| C17 | El grillete helado contra la muñeca en carne viva | SS-SND-02 (clic y roce del hierro) | Código que falta. Roce muy cerca, como un pinchazo |
| C17 | «¡¿En qué tipo de situación estoy?!» (pensando) | SS-SND-38 | Primer pensamiento con imagen de la escena. Las muñecas en cuadro, no la cara: aceptable, porque la boca no se ve |
| C18 | El carromato pesado al frente: ruedas que crujen, madera que gime | **SS-SND-11** | FALTA. El desglose no nombra el carro en ninguna escena, y su sonido importa: es el carro del cap. 6 y 7. Hay que presentarlo aquí |
| C18 | La cadena que serpentea por todo el camino | SS-SND-02 | Código que falta |
| C19 | Cascos y resoplido; cuero de la armadura antigua | SS-SND-05 + SND-17 · cuero (variante NUEVA de SND-17) | CORREGIR: el desglose dice «cascos de caballo» sin código. Falta el cuero de la armadura |
| C20 | Los ojos de Sunny antes de las runas (FX-09) | SND-09 | FALTA en el desglose; la línea de tiempo ya lo pide. El latido va primero y la voz después, nunca encima |
| C20 | «A ver… ¿cómo hago esto?» (pensando) | SS-SND-38 | Después del latido |
| C20 | Las runas aparecen una a una y se ordenan en 9 grupos; el del Aspecto brilla más | **SS-SND-39 · A aparecen** (NUEVO) | FALTA el código. El desglose dice «un brillo sonoro»: es la misma capa de brillo que lleva la voz del Hechizo (ver sección 2), sin voz. Un toque suave por grupo y uno algo más claro en el del Aspecto |
| C20 | «¡¿Qué?! ¡¿Qué demonios?!» y «¡Una mierda que no hay Aspectos inútiles!» | SS-SND-38 | Las dos más fuertes de los pensamientos, pero con el **mismo** tratamiento. La segunda es la que responde a C05: tiene que oírse limpia, con 0,5 s de aire antes |
| C20 | El viento, mientras lee | SS-SND-01 A a -6 dB | Así lo pide ya la línea de tiempo |

### Escena 4 · Los esclavos discuten (C21 a C23)

| Toma | Sonido / voz | Código | Qué falta o corrige |
|---|---|---|---|
| C21 | Tropieza y tira de la cadena **dos veces** [✓ cap. 2] | SND-11 (pequeño) + SS-SND-02 + SND-17 | CORREGIR: el desglose dice «tirón de la cadena» sin código y como si fuera uno. Son dos: el segundo, más corto |
| C21 | Las runas se deshacen en polvo de plata | **SS-SND-39 · B se disipan** (NUEVO) | FALTA. Menos de 1 s: el mismo brillo, invertido y apagándose |
| C21 | «¡Hijo de puta!…», «¡Pequeña mierda!…» | Voz: Escurridizo (sin voz asignada) | Gritos a la espalda de Sunny: limpios, en cuadro |
| C22 | El Corpulento ríe entre dientes y luego gruñe | Voz: Corpulento (sin voz asignada) | La risa y el gruñido van en su pista de voz, no como efectos |
| C22 | El Erudito habla «desde algún lugar más atrás» [✓ cap. 2] | Voz: Erudito (F.C.) | CORREGIR la receta: limpia (norma), pero **sin reverberación** y más atrás en la mezcla (-4 dB y un poco a un lado). Si se le pone eco para dar distancia, **se confunde con un pensamiento**. La distancia se da con volumen y con un poco de viento encima, no con eco |
| C22 | «Qué par encantador» (pensando) | SS-SND-38 | — |
| C23 | Caballo blanco que se acerca y frena junto a Sunny | SS-SND-05 · **se acerca** (variante NUEVA) + SS-SND-05 · frena | CORREGIR: el desglose dice «cascos que se acercan» sin código |
| C23 | La cantimplora: correa, agua que se mueve dentro [✓ cap. 2: la toma de su cinturón] | SS-SND-42 · cantimplora | FALTA |
| C23 | Soldado joven y Erudito | Voces sin asignar | La línea del Erudito en C23 sigue F.C. |

### Escena 5 · El látigo (C24 a C27)

| Toma | Sonido / voz | Código | Qué falta o corrige |
|---|---|---|---|
| C24 | El veterano frena; el látigo gira; descarga; **chasquido**; eco en el abismo | SS-SND-05 frena · SND-03 látigo en vuelo · SS-SND-03 · SND-08 corta·abismo | Ya está en la hoja detallada de C24 (`linea-temporal.md`, «Sonido y voz · detalle»). El desglose dice solo «chasquido fuerte, seco». **Aviso:** la novela dice «de repente» [✓ cap. 2]. El silbido de anticipación (2,0 a 3,0 s) debe quedarse en -14 dB como mucho, o se pierde la sorpresa |
| C25 | La túnica que se abre | SND-17 · tela rota | Código que falta |
| C25 | Sunny tropieza; la cadena tira; Shifty maldice | SND-11 + SS-SND-02 · SS-SND-04 | CORREGIR: Shifty no tiene línea en el guion aquí, así que su maldición va como murmullo, sin subtítulo. Si el guionista quiere una palabra clara, debe escribirla |
| C25 | El dolor de Sunny | SND-14 · rota | FALTA. **Solo una inspiración cortada**: según la ficha de actuación, Sunny nunca grita. Sin quejido |
| C26 | Caballo que se agita; el veterano regaña | SS-SND-05 · se agita | Código que falta. El regaño ya está en el guion: **deja de ser «fondo sin subtítulo»** (como decía `pelea.md` y la línea de tiempo), y pasa a diálogo con voz asignada |
| C26 | El joven guarda la cantimplora | SS-SND-42 · cantimplora | FALTA |
| C26 | Restalla el látigo en el aire y se aleja | SS-SND-03 · **en el aire** (variante NUEVA: más ligero, sin golpe de tela) + SND-08 corta·abismo + SS-SND-05 · **se aleja** (variante NUEVA) | CORREGIR: el desglose dice «segundo restallido» y «caballos que se alejan» sin código. El segundo chasquido, -4 dB respecto al primero: es una amenaza, no un golpe |
| C27 | Juramento: «No sé cómo, pero veré cómo mueres primero.» / «Y a ti, segundo.» | SS-SND-38 | Antes de «Y a ti, segundo», 1 s de aire para el giro de cabeza (regla de ritmo de la norma) |

### Escena 6 · La subida hasta el anochecer (C28, N1 a N3)

| Toma | Sonido / voz | Código | Qué falta o corrige |
|---|---|---|---|
| C28 | Un esclavo cae de rodillas en la nieve | SND-12 (pequeño) + SND-17 | Código que falta |
| C28 | Los soldados **lo sueltan de la cadena** [✓ cap. 3] | SS-SND-02 · clic de la cerradura | FALTA. Es el sonido que cuenta la escena |
| C28 | Lo tiran al abismo [✓ cap. 3: «arrojados… hacia el abismo»] | SND-18 (muy lejos) | FALTA. El desglose dice «sin mostrar la caída al abismo», y la regla de la casa es «lo que no se ve, se oye». Propuesta: SND-18 a -24 dB, fuera de cuadro. Si Luis prefiere no contarlo, se quita y se queda solo el golpe sordo |
| N1 | Sunny respira hondo el aire limpio | SND-14 · **inhala hondo** (variante NUEVA: tranquila, con gusto) | FALTA. Debe ir antes de «Verdaderamente…» |
| N2 | Vuelve a llamar a las runas: los Atributos | SS-SND-39 · A aparecen | FALTA |
| N3 | Se pone el sol; Sunny ve en la oscuridad | — (no lleva sonido de poder) | Regla de `pelea.md`: «Sunny no tiene sonido de poder». Se cuenta con la música (se abre un poco) y con el viento, que baja. No hay que reutilizar SS-SND-21: está reservado al dios de las sombras |
| N3 | «Finalmente algo bueno. Me pregunto si…» | SS-SND-38 | El «si…» lo corta en seco la orden siguiente |
| N3 | «¡Alto la caravana! ¡Preparen el campamento!» | Voz: Soldado jefe (F.C., sin voz asignada) | Lejos, desde la cabeza de la fila. Igual que el Erudito: distancia con volumen y viento, **no con eco largo**. Como mucho, SND-08 · corta·abismo en la cola de «¡campamento!» |
| N3 | La caravana se para: la cadena se queda quieta, cascos, esclavos que caen al suelo | SS-SND-02 · **se para** (variante NUEVA) + SS-SND-05 + SND-12 | FALTA. La línea de tiempo ya lo pedía en C28 |
| toda | Viento, pasos cansados, cadena | SS-SND-01 A → más calmado al anochecer · SND-17 · SS-SND-02 | Códigos que faltan |

### Escena 7 · El campamento (C29 a C32, N4 a N7)

| Toma | Sonido / voz | Código | Qué falta o corrige |
|---|---|---|---|
| C29 | El viento cortado por la roca saliente | SS-SND-01 **B** | Código que falta |
| C29 | Encienden la gran hoguera | SS-SND-06 (con un arranque: yesca y llama que prende [◇]) | Código que falta. El crepitar sigue bajo toda la escena |
| C29 | Empujan el carromato para tapar el viento [✓ cap. 3] | **SS-SND-11** | FALTA |
| C29 | Atienden a los caballos; los esclavos se dejan caer | SS-SND-05 · SND-12 + SND-17 | FALTA |
| N4 | «Qué bicho raro.» | SS-SND-38 | — |
| C30 | El Corpulento intenta acercarse al fuego y la cadena no lo deja | SS-SND-02 + SND-11 (pequeño) | FALTA. Es el chiste visual de la novela: se oye la cadena que lo frena |
| C30 | «¡Malditos Imperiales!» (sisea) | Voz: Corpulento | — |
| N5 | Sorbos de agua helada; pan duro «como una piedra» que cruje [✓ cap. 3] | SS-SND-42 · agua, pan | FALTA |
| N5 | Escupitajo de Shifty; se arrastra a cuatro patas por la nieve | SS-SND-42 · escupitajo + SND-17 · rodillas + SS-SND-02 | CORREGIR: el desglose lo dice sin códigos |
| N5 | «Te aconsejaría que no comieras esas, amigo.» | Voz: Erudito | CORREGIR el tipo de voz: en el guion es `d` (en cuadro), pero Sunny **se gira y lo ve por primera vez después** (N6) [✓ cap. 3]. Según la norma y la ficha del Erudito («hasta C30 solo se le oye»), esta línea es **F.C.**, y las siguientes, `d`. Lo corrige el **guionista** |
| N6 → | Diálogo de las bayas | Voces: Escurridizo, Erudito | «(sonríe, disculpándose)» y «(suspira)»: la sonrisa tiene que **oírse** en la voz |
| C31 | Sunny reconoce el lugar | SND-09 | FALTA en el desglose; la línea de tiempo lo tiene (latido antes de la voz) |
| C32 | Recuerdo: el mismo claro, frío, con los huesos | SND-07 (sordina de recuerdo) + SS-SND-01 D | FALTA. La línea de tiempo pone solo el viento quieto. Propongo además SND-07, el código de la casa para los flashbacks, sobre todo porque se pinta con el mismo filtro que el sueño |
| C32 | «Era el lugar de su sueño. Los huesos esperaban bajo la nieve.» | Voz: Narrador (sin voz asignada) | El único narrador de La llegada (norma). Seco, sin tratamiento. Después, 1 s de pausa |
| N7 | «Un **sonido atronador** resonó desde arriba» [✓ cap. 3] | SS-SND-07 · **atronador desde arriba** (variante NUEVA) + SND-08 · eco largo | CORREGIR: el desglose dice «un trueno enorme». No es un trueno de tormenta: es el estruendo de rocas y hielo que se desprenden arriba (cap. 4, la lluvia de rocas). Es un estruendo grave que rebota en la montaña, con capa de 150 a 400 Hz para el móvil |
| N7 | «Algo enorme cae del cielo» | SND-04 (ráfaga que crece) | FALTA. Una masa de aire que baja hacia la cámara |
| N7 → negro | CORTE A NEGRO | Silencio total | CORREGIR: el desglose dice «al final… un golpe». En la novela, **el cap. 3 termina antes del golpe**. El golpe del Rey al caer es del cap. 4 (SS-SND-07 + SND-06 en BA-P2). Propuesta: cortar a negro en el pico de la ráfaga, **sin** golpe, y dejar 1,5 s de silencio. No se usa SND-02: está reservado a FX-01 |

---

## 2. La voz del Hechizo frente a los pensamientos de Sunny

### Qué dice cada fuente

| Fuente | Hechizo | Pensamiento de Sunny |
|---|---|---|
| Novela | «Una voz **débilmente familiar** resonó» [✓ cap. 1]. En el cap. 2 repite el mensaje palabra por palabra | Entre comillas simples; Sunny no dice nada en voz alta [✓ cap. 2] |
| `sonidos.md` SS-SND-22 | C07 y C14 = **A · mente: seca, centrada, cercana, brillo sutil** (`intimate, dry, subtle shimmer`). B susurro, C templo y D universo son para más adelante | No tiene código |
| `efectos.md` | SS-FX-13 (C14) va «con SS-SND-22 A». C07: runas opcionales al 20 % | — |
| `formato-guion.md` | «Eco **más fuerte**, como dentro de la cabeza» | «Más baja, cercana, con **un poco de eco**» |
| Piloto de la escena 1 | **Eco simple** | (Planeado) más baja, cercana, un poco de reverberación |

**El problema:** si al Hechizo se le pone eco (piloto y norma) y a Sunny también se le pone un poco, solo se diferencian en la cantidad, y en un teléfono eso no se nota. Y si se sigue la biblioteca al pie de la letra (Hechizo «seco y cercano»), el Hechizo suena como el pensamiento que planeamos.

### Propuesta: dos firmas que no se pisan

| | **Hechizo · SS-SND-22 A** (C07, C14) | **Pensamiento · SS-SND-38** (NUEVO, todas las líneas `p`) |
|---|---|---|
| Voz | Picaiola Pro. Neutra, tranquila, sin emoción y sin ser robótica; **otra persona** distinta a Sunny | Jorge Godoy, **la misma voz** que Sunny en diálogo. El público lo reconoce por el timbre |
| Actuación | Lenta y uniforme; las dos veces igual, sin cambiar ni una inflexión (el mensaje se repite) | Rápida, sarcástica, con mucha más emoción que su voz en voz alta (ficha de actuación) |
| Espacio | **Sin sala**: nada de reverberación de habitación. Centrada y algo más **ancha** en estéreo, como si viniera de todas partes | Centrada, mono y **seca**. Cerca del micrófono (más grave por proximidad). Como mucho, una sala muy corta (menos de 0,4 s, al 10 %) para separarla del diálogo |
| Firma | **Brillo**: una capa una octava por encima, con coro, a -18 dB, y una cola brillante de 1,5 a 2 s. Esa cola es lo que la norma llama «eco más fuerte»: suena dentro de la cabeza sin ser un eco de sala. Es la **misma capa** que suenan las runas (SS-SND-39): el Hechizo suena igual cuando habla y cuando escribe | Ninguna capa. Solo un paso bajo suave (por encima de 9 kHz) y -3 dB respecto a su diálogo |
| Lo que la rodea | **Silencio:** fuera música y ambiente (C07: nada; C14: el segundo de quietud) | El ambiente de la escena sigue (viento, cadena, fuego) y baja 4 dB |
| Imagen | Negro, o siluetas quietas; nadie mueve la boca | Sunny en cuadro con la boca cerrada (plano cerrado de la cara o los ojos) |
| Subtítulo | *Cursiva*, color del Hechizo (ver sección 5), sin nombre o «HECHIZO» | *Cursiva*, blanco, «SUNNY (piensa)» |

**Qué hay que rehacer del piloto:** solo el tratamiento del Hechizo en C07, no la grabación. Se quita el eco simple y se aplica la receta A de arriba. Los pensamientos se dejan **casi secos**: el «poco de eco» de la norma, como mucho la sala de 0,4 s al 10 %. Si Luis prefiere que los pensamientos tengan un eco que se note, entonces la cola del Hechizo tiene que ser de brillo y nunca de sala. La regla que no se puede romper es esta: **un efecto de sala solo puede llevarlo uno de los dos.**

**Runas (C20, C21, N2):** no tienen código. SS-SND-28 (el tintineo del Recuerdo) no sirve, porque es el sonido de la Campana más adelante y repetirlo aquí lo gastaría. Propongo **SS-SND-39 · Runas del Hechizo**, hecho con la capa de brillo de SS-SND-22 A y **sin voz**: A · aparecen (C20, N2), un toque suave por grupo; B · se disipan (C21), el brillo invertido que se apaga en menos de 1 s. En C07 no suena aunque el editor ponga las runas al 20 %.

---

## 3. Reparto de voces

### Personajes que hablan en el guion y su voz

| Personaje | Líneas (tipo) | Escenas | Voz temporal asignada | Perfil propuesto (edad · tono · ritmo) | Cómo distinguirlo |
|---|---|---|---|---|---|
| **SUNNY** | ~22 (`d`) + 18 (`p`) | 1 a 7 | **Jorge Godoy · Chileno** | 16 años, frágil, con sueño. Hacia fuera: seco, plano, corto («Ah.», «No hay nadie.»). Por dentro: rápido y sarcástico | Comprobar que suena a 16 años y no a 25. El acento chileno es una decisión para todo el reparto (ver abajo) |
| **POLICÍA** del vestíbulo | 5 (`d`) | 1 | **Ricardo** | 35 a 50, cansado y malhumorado que pasa a alarmado. Medio, y se acelera en «Mierda» y en el grito | — |
| **OFICIAL VIEJO** | 11 (`d`) | 1 | **Crispectiva** | 55 a 65, grave, ronco, severo pero humano (`pelea.md`). Lento y deliberado; baja la voz al final | No puede parecerse al Veterano ni al Narrador |
| **HECHIZO** | 2 (`h`) | 1, 2 | **Picaiola Pro** | Sin edad, neutra, «débilmente familiar», ni claramente de hombre ni de mujer (`pelea.md`). Lenta y uniforme | Hay que comprobar de oído que Picaiola Pro es neutra. Si suena claramente femenina o masculina, se acepta solo si Luis lo decide: la biblioteca pide neutra |
| **ESCURRIDIZO** (Shifty) | 9 (`d`) + murmullo | 3, 4, 7 | **Sin asignar** | 30 a 40 años. **Agudo, chillón y algo nasal**, rápido, con respiración agitada; insultos atropellados que se cortan. Explota y se encoge igual de rápido. Pista: `wiry nervous man in his thirties, high-pitched nasal raspy voice, fast, desperate, breathless` | El más agudo y el más rápido del reparto. Nunca tranquilo |
| **CORPULENTO** | 5 (`d`) + risa y gruñido | 4, 7 | **Sin asignar** | 35 a 45 años. **Bajo profundo**, lento, áspero, con una burla cansada; cree que va a morir. Ríe entre dientes sin abrir la boca; sisea. Pista: `big heavyset man around forty, very deep gravelly slow voice, mocking and fatalistic, low chuckle` | El más grave y el más lento de los esclavos. Que no se parezca al Veterano (este no grita) |
| **ERUDITO** (Scholar) | 9 (5 `fc` + 4 `d`) | 4, 7 | **Sin asignar** | Unos 40 años. **Barítono suave**, culto, dicción limpia, sin prisa (unas 2,3 palabras por segundo), sonrisa audible. Bajo la amabilidad hay algo frío. Pista (de `pelea.md`): `refined middle-aged male voice, soft, intelligent, aristocratic, unhurried and persuasive` | El único esclavo que nunca sube la voz. Que no se parezca al Narrador: más ligero y más amable |
| **SOLDADO JOVEN** (Héroe) | 4 (`d`) | 4, 5 | **Sin asignar** | 18 a 21 años («no eres mucho mayor que yo» [✓ cap. 2]). **Clara, cálida y educada**, serena, algo preocupada. Ritmo medio. Pista (de `pelea.md`): `youthful adult male voice, clear and warm, polite and composed` | Es el contraste directo de Sunny en el mismo plano: más brillante, más noble y con más cuerpo que la voz de Godoy. Es un personaje del resto del video: hay que elegirla bien ya |
| **VETERANO** | 5 (`d`) | 5 | **Sin asignar** | 45 a 55 años. **Dura, alta y cortante**, en staccato; grita sin quebrarse y sin perder el aire. Nunca duda. Pista: `gruff commanding male voice in his fifties, harsh, loud and clipped, contemptuous` | Mayor que el Soldado joven y más áspero que el Oficial viejo (que es humano y tranquilo). Interrumpe: «¡Cierra la boca!» entra **pisando** el «Pero…» |
| **SOLDADO JEFE** | 1 (`fc`, gritando) | 6 | **Sin asignar** | 40 a 50 años. Voz de mando que se proyecta y llega de lejos. Una sola línea | Si hay que ahorrar, puede hacerlo **Ricardo** (el policía del vestíbulo): pasan casi 90 s y está lejos en la mezcla. No puede hacerlo la voz del Veterano |
| **NARRADOR** | 1 (`n`) | 7 (C32) | **Sin asignar** | Hombre, barítono grave, **español neutro**, unas 2,5 palabras por segundo, seco, cerca del micrófono, sobrio (`pelea.md`) | Es la voz de todo el video, no solo de esta línea: hay que elegirla con todo el guion de narración en mente |
| *Walla* (fila, soldados) | — | 3 a 7 | — | Murmullo, toses, gemidos, órdenes sueltas sin palabras claras | No lleva subtítulo (norma). Va en la pista de ambiente (SS-SND-42), no en la de voces |

### Decisiones de reparto que hay que tomar

1. **Acento.** Sunny es chileno. `pelea.md` pide al Narrador «español neutro, sin modismos de un país». En la Pesadilla todos hablan el mismo idioma [✓ cap. 2], así que hay dos caminos: (a) un reparto **latino neutro** y Sunny chileno muy suave, como marca de que viene «de las afueras»; o (b) cambiar a Sunny por una voz neutra. Recomiendo (a), siempre que Godoy no use modismos (el guion ya no los tiene). **Lo decide Luis.**
2. **Ninguna voz se repite entre personajes que hablan en la misma escena.** La única que se puede repetir es la del Soldado jefe (ver tabla).
3. **Antes de gastar caracteres:** el guion de voz con las cinco comprobaciones de la norma y la aprobación de Luis. Este documento no lo sustituye.

---

## 4. Música, ambiente y silencios por escena

Temas de `pelea.md` («Música por bloque»): **T1 la montaña** (cuerdas graves y coro lejano), **T2 Sunny** (motivo de tres notas en violonchelo). Niveles: **bajo** = -18 dB respecto a la voz · **medio** = -10 dB.

| Escena | Ambiente | Música | Silencios |
|---|---|---|---|
| **1 · Mundo real** | SS-SND-32 (parque) → SS-SND-33 · vestíbulo + SS-SND-23 → SS-SND-33 (sala) | **Ninguna**, como en `pelea.md` (B0 sin música). CORREGIR el desglose: el «tono grave cuando suena la alarma» debe ser **la propia alarma** (SS-SND-23 es grave y rítmica), no una música | C05–C06: todo se apaga con SND-07 · se duerme. **C07: negro, solo el Hechizo, 3 s** (silencio n.º 1) |
| **2 · Visión** | SS-SND-01 A → D (C11) → silencio → A | **Sin tema nuevo** [◇]: T1 deformado, con el coro lejano invertido (el ataque al final), que crece con SS-SND-40 A. **Corte en seco** cuando el tiempo se para | **C14: 1 s de silencio total** antes del Hechizo. Después, el viento vuelve sin música |
| **3 · Encadenado** | SS-SND-01 A, SS-SND-02, SND-17, SS-SND-05 lejos, SS-SND-11, *walla* | **T1 bajo** desde C15 (como `BL-P1` en `pelea.md`). En «¡¿Qué?!» (C20): **golpe seco musical**, una nota grave corta de cuerdas y timbal, **no SND-02**. Después, 0,5 s sin música | 0,5 s de aire antes de «¡Una mierda que no hay Aspectos inútiles!» |
| **4 · Discuten** | Igual que la 3, con SS-SND-05 del caballo blanco | **T1 bajo**, o más bajo aún (-22 dB): son ocho intervenciones seguidas; la voz manda | Ninguno. Medio segundo entre personajes y 1 s tras «¿De verdad quieres arriesgarte a enfurecer a un dios?» (norma de ritmo) |
| **5 · El látigo** | Viento, cadena, pasos, caballo | **T1 se corta en el chasquido** (como pide el desglose: «silencio justo después del latigazo») y no vuelve en C25–C26. **C27: primera entrada de T2**, una nota grave sostenida de violonchelo y el motivo de tres notas bajo el juramento. CORREGIR la hoja de C24 (provisional, mía): allí T1 cruzaba el corte sin cambiar. Manda este plan | **C25–C26 sin música:** solo viento, el dolor y el regaño |
| **6 · Anochecer** | SS-SND-01 A, que se calma; pasos cansados; cadena | **T1 bajo, frío y lento.** En «Finalmente algo bueno» (N3), T2 sube un poco (medio) en un registro más claro; lo corta la orden del soldado jefe | Tras la caída del esclavo (C28), 1 s sin música |
| **7 · Campamento** | SS-SND-01 B, SS-SND-06, cadena, *walla* baja | **Casi nada** mientras hablan (T1 a -24 dB o nada). Desde C31, un bordón de T1 que crece. C32: el tono de cristal de SND-07 en lugar de música. N7: la tensión llega a medio con el estruendo | C32: 1 s de pausa tras el narrador. **Final: corte a negro y 1,5 s de silencio total** |

---

## 5. La norma contra la biblioteca: conflictos

| # | Punto | `formato-guion.md` dice | La biblioteca u otra fuente dice | Propuesta | Quién lo cambia |
|---|---|---|---|---|---|
| 1 | **Color del subtítulo del Hechizo** | «Cursiva, **color azul claro**» | `efectos.md`: el color del Hechizo es **plata fría `#CFDAE8`** «de siempre: voz, runas y sueño»; está **prohibido** el «cian o azul eléctrico de interfaz» y «nunca un Sistema azul» | La norma debe decir «plata fría `#CFDAE8`». Ese tono tiene algo de azul, pero si se escribe «azul claro», el editor puede elegir un cian y volver al «Sistema» que el estudio ya descartó | Luis (la norma es suya) |
| 2 | **Tratamiento del Hechizo** | «Eco más fuerte» | SS-SND-22 A: «seca, centrada, cercana, brillo sutil» | Receta de la sección 2: sin sala y con cola de **brillo**. La norma diría «sin eco de sala, con cola brillante» | Luis (norma) y sonido-voz (biblioteca) |
| 3 | **Pensamiento de Sunny** | «Un poco de eco» | Sin código en la biblioteca | Abrir **SS-SND-38** con la receta de la sección 2 y que la norma lo cite. El efecto de sala solo puede llevarlo uno de los dos (Hechizo o pensamiento) | sonido-voz (al aprobarse) |
| 4 | **Diálogo y F.C. «voz limpia, sin efectos»** | Sin excepciones | El guion pide la voz del viejo «cada vez más lejos» (C05); el Erudito habla «desde más atrás» y el Soldado jefe grita desde lejos | Añadir a la norma: «salvo un tratamiento de distancia (volumen, paso bajo) anotado en el guion de voz; **nunca reverberación**, que es del pensamiento» | Luis |
| 5 | **Ruido de gente** | «En la acción… sin palabras claras; no lleva subtítulo» | El guion pone el murmullo de Shifty (C16) como línea `D` con texto. SS-SND-04 dice que Shifty habla un idioma inventado, pero desde C21 habla en español claro | Pasar C16 a acción. Actualizar SS-SND-04: «murmullo ininteligible por volumen en C16; desde C21, voz con texto (actor del Escurridizo)» | Guionista (guion), sonido-voz (biblioteca) |
| 6 | **Narrador y Sunny en `pelea.md`** | «Narrador solo en C32»; Sunny habla y piensa | `pelea.md`: «Sunny no habla en todo el video», guion de voz N1 a N5 en la llegada. `linea-temporal.md`: «Voz sobre la línea de tiempo» con N1 a N5 | Marcar como superadas esas partes para la llegada y rehacer el casting de `pelea.md` con la tabla de la sección 3 | sonido-voz (`pelea.md`, sección suya), storyboard (línea de tiempo) |

**Otras correcciones que encontré en la biblioteca (para cuando se apruebe):**
- SS-SND-30: solo tiene «se cierra», pero en la novela se **abre** [✓ cap. 1].
- SS-SND-23: dice «a través del hormigón» y se usa en B0-P2 y B0-P3, pero en el guion suena dentro del vestíbulo y solo en C02.
- SS-SND-04: ver el conflicto 5.

---

## 6. Códigos nuevos y variantes propuestos (pendientes de aprobación)

Primero se reutiliza. Solo se abre un código cuando no hay ninguno parecido.

| Código | Nombre | Para qué | Pista en inglés |
|---|---|---|---|
| **SS-SND-38** | Pensamiento de Sunny (tratamiento de voz) | Todas las líneas `p` | `same actor, close dry intimate inner voice, slight proximity warmth, no reverb, subtle high cut` |
| **SS-SND-39** | Runas del Hechizo · A aparecen · B se disipan | C20, C21, N2 | A: `soft cold silver shimmer swelling in, glassy airy sparkle, delicate` · B: `same shimmer reversed and fading to nothing in under a second` |
| **SS-SND-40** | El sueño del Hechizo · A acelera · B marea de nieve · C se detiene | C08 → C11, C11, C14 (SS-FX-10, 11, 13) | A: `reversed whoosh rising in pitch in accelerating cycles, flickering` · B: `snow sliding away like a receding tide, airy hiss` · C: `tape-stop slowdown to complete silence` |
| **SS-SND-41** | Foley del mundo real | C01 a C04: sorbo, bofetada, taza que cae al suelo y luego en la basura, botón, esposas, correas | `paper cup dropping on pavement` · `light face slap` · `handcuffs ratcheting closed` · `leather strap and buckle tightening` |
| **SS-SND-42** | Foley y *walla* de la caravana | Gotas (C15), cantimplora (C23, C26), agua y pan (N5), escupitajo (N5), murmullo de la fila (C16 en adelante) | `three soft drops onto packed snow` · `water sloshing in a leather canteen` · `hard stale bread cracking` · `crowd of exhausted people muttering and coughing in the cold, unintelligible` |

**Variantes en códigos existentes:** SS-SND-02 · estruendo al revés, se para · SS-SND-03 · en el aire · SS-SND-05 · se acerca, se aleja · SS-SND-07 · atronador desde arriba · SS-SND-23 · en sala · SS-SND-24 · C se deshacen · SS-SND-30 · se abre · SS-SND-33 · vestíbulo · SND-07 · se duerme · SND-14 · inhala hondo · SND-17 · cuero, pesado.

---

## 7. Para otros puestos

- **Guionista:** pasar a acción el murmullo de Shifty (C16). Cambiar a F.C. la primera línea del Erudito en la escena 7. Cambiar «trueno enorme y un golpe» por «sonido atronador desde arriba» y cortar sin golpe. Marcar como *abreviadas* en el guion de voz las líneas recortadas: el Corpulento («Realmente no sé qué piensan los Imperiales…»), el Erudito (la deuda y los templos del Dios de las Sombras, el Dios de la Guerra), Shifty («¡Y la mayoría de nosotros… la horca!») y la explicación larga del oficial. Así lo pide la norma, comprobación 2.
- **Storyboard:** decidir dónde suena «¿Qué… qué demonios es esto?» (C14 sin Sunny o al principio de C15). Actualizar la «Voz sobre la línea de tiempo» y la puerta acorazada (C04, no C03).
- **Editor:** el color del subtítulo del Hechizo (plata `#CFDAE8`, conflicto 1). Cortar a negro en el pico del final. C07 sin sonido de runas.
- **Luis:** el acento del reparto, el color del subtítulo, la receta del Hechizo frente al pensamiento, la caída al abismo en C28 (sí o no) y las siete voces sin asignar.

Crédito: *Shadow Slave*, de Guiltythree.
