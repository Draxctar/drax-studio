# Secciones de documento del guion v2 (decisiones, Hechizo, reparto, fotogramas, fichas)

# (tema, opción que queda en el guion = la recomendada por los revisores, alternativa(s), quién lo propone)
DECIS=[
('Luz de la marcha (escenas 3 a 6)','Luz pálida #D8D4C8 desde el lado del abismo, con sombras definidas (como los prompts v2 y la regla de C31): una luz direccional suave, compatible con el cielo encapotado de la decisión 2. La única luz cálida de la llegada es la hoguera.','Luz fría y difusa sin sombras duras, como dice hoy camino-empedrado.md §5 B (habría que regenerar o etalonar casi toda la marcha).','director-arte'),
('Cielo de la marcha','Tarde avanzada encapotada [ficha camino-empedrado.md], sin sol ni rayos; al anochecer (N3) una franja clara sobre la cresta, a la derecha, donde «el sol se escondió detrás de la montaña».','Quitar «encapotado» y dejar ver el sol (el investigador recuerda que la novela no dice «nublado»).','director-arte / investigador-obra'),
('Acento del reparto','(a) Reparto en español latino neutro y Sunny chileno muy suave, sin modismos, como marca de que viene de las afueras.','(b) Cambiar a Sunny por una voz neutra.','sonido-voz'),
('Final de La llegada (N7 → negro)','Corte a negro en el pico de la ráfaga, SIN golpe, y 1,5 s de silencio: el cap. 3 termina antes del impacto.','Corte a negro con el golpe (es del cap. 4: se adelantaría la caída del Rey).','sonido-voz / investigador-obra'),
('Narrador en C32 (única frase que no es de la novela)','Se queda: «Era el lugar de su sueño. Los huesos esperaban bajo la nieve.», marcada como adaptación.','(b) Versión más fiel: «El lugar donde, en su visión, los huesos estaban enterrados bajo la nieve. Y lo que los mató iba a suceder pronto.» · (c) Quitarla y contarlo solo con C32.','sonido-voz / investigador-obra'),
('Caída al abismo en C28','Se cuenta sin enseñarla: dos soldados desmontados sueltan al caído y lo empujan hacia el borde izquierdo, fuera de cuadro; Sunny mira. Sonido SND-18 muy lejos (-24 dB).','Solo el golpe sordo, sin SND-18. (Lo que no se puede es dejarlo atrás en el camino: la novela dice que los arrojan.)','sonido-voz / investigador-obra'),
('Receta de voz: Hechizo frente a pensamientos','Hechizo SS-SND-22 A: sin sala, ancho, con cola de brillo de 1,5–2 s. Pensamiento SS-SND-38: misma voz de Sunny, seca y cercana. Un efecto de sala solo lo lleva uno de los dos.','Dar eco audible a los pensamientos; entonces el Hechizo solo puede llevar brillo, nunca sala.','sonido-voz'),
('Subtítulo y rótulos del Hechizo','Plata fría #CFDAE8 (halo #8FA3BD), serif fina, con corchetes, sin caja y sin cursiva.','Cursiva en el subtítulo de voz del Hechizo (lo proponía sonido-voz). La norma vieja decía «azul claro»: queda descartado por la biblioteca.','director-arte / sonido-voz'),
('¿Quién elige las siete voces que faltan?','Sonido-voz preselecciona en ElevenLabs dos candidatas por personaje con los perfiles de la tabla de reparto (Escurridizo, Corpulento, Erudito, Soldado joven, Veterano, Narrador) y Luis escucha y elige. El Soldado jefe lo hace Ricardo.','Luis elige directamente las voces, sin preselección.','sonido-voz'),
('Dónde suena «¿Qué… qué demonios es esto?»','Sobre el primer cuadro de C15 (Sunny ya en la marcha), para cumplir la norma de pensamiento con Sunny en cuadro.','Dejarla en C14, sobre las siluetas, sin Sunny en cuadro.','sonido-voz / storyboard'),
('Momento en que habla el Hechizo en C14','Como la novela: el tiempo se para, vuelve a correr y luego habla el Hechizo, sobre silencio.','En el segundo de quietud, con el tiempo parado (lo pedían SS-FX-13 y sonido-voz).','supervisor-calidad / guionista'),
('Expresión de Héroe en N4 (mira la montaña con «una expresión complicada»)','Pensativo y serio, quieto, mirando la cumbre.','Inquieto, la mano en la lanza, como si esperara algo.','director-arte'),
('Recuerdo de los huesos en la escena 6','◇ Un destello de 6 fotogramas de C11 F cuando Sunny mira hacia arriba («Así que aún tenía una oportunidad»), en vez de una frase de narrador.','Sin destello: solo la mirada de Sunny hacia lo alto del camino.','guionista'),
('Baliza roja y alarma en C02','Se quedan como diseño (◇): la novela solo dice que pulsa deprisa un botón y grita.','Quitar baliza y alarma: solo el botón y el grito.','investigador-obra / director-arte'),
('Duración de la escena 1','Todo el diálogo hablado que pide la novela para entender la escena (5:19 estimados; la llegada entera, unos 13 min).','Si la animática queda lenta, se pueden recortar como decisión de montaje: «¿Tanto como cualquiera…?» / «No las tonterías…» y «Entonces no tenemos tiempo…» (filas 42–43 del investigador, marcadas «valorar»). No se pueden quitar: «pruebas, no ejecuciones», la puerta para la Criatura ni el Despertado «dentro de unas horas».','guionista / investigador-obra'),
('Códigos de sonido nuevos (SS-SND-38 a 42, 12 variantes y la receta nueva de SS-SND-22 A)','Aprobarlos en bloque, tal como se usan en el desglose con la marca «prop.», para que sonido-voz los pase a biblioteca/sonidos.md.','Revisarlos uno a uno antes de aprobarlos.','sonido-voz'),
]

# El Hechizo: cómo se ve (director-arte §2) y cómo suena (sonido-voz §2)
HECH_VE=[
('Qué es','El Hechizo de la Pesadilla, nunca un «Sistema». Un solo color en todo el video, plata fría: voz, runas, texto y efectos del sueño. Ficha SS-FX-03 (biblioteca/efectos.md), hoja REF-78.'),
('Colores (ningún otro)','#CFDAE8 cuerpo del glifo y texto · #F2F5FA núcleo del trazo · #8FA3BD halo al 20–30 % · #B9C6D6 reflejo en la cara de Sunny · polvo #CFDAE8 → #5C6B80.'),
('Prohibido','Cian, azul eléctrico o azul de interfaz, violeta (sombras del dios), dorado, rojo (bayas) y verde.'),
('Escritura','Alfabeto antiguo inventado que Sunny no conoce pero entiende [✓ cap. 2]. Trazo fino de grosor constante, como cincelado, remates cortos en ángulo; cada glifo en un cuadrado. No es futhark, latín, números, hangul, kanji ni círculos mágicos.'),
('Disposición','Líneas de 4 a 12 glifos en 9 grupos (uno por dato del estado), en una columna estrecha. El grupo del Aspecto, algo separado, brilla más cuando Sunny lo encuentra. Sin marco, panel, ventana, rejilla, iconos, barras ni cursor.'),
('Dónde','En el aire, a un antebrazo de su cara (40–50 cm), un poco por debajo de los ojos. Nunca pegadas a la pared, en el suelo ni girando alrededor.'),
('Aparición y reposo','Se encienden de una en una desde un punto de luz, de arriba abajo, en 1–2 s. Casi quietas, brillan «ligeramente», sin parpadeo.'),
('Disipación','«disipó apresuradamente las runas» [✓ cap. 2]: polvo fino de plata que se apaga sin caer, en menos de 1 s; la mano de Sunny pasa a través.'),
('Luz y quién las ve','Luz muy débil solo en la cara de Sunny (pómulos, nariz, un punto en cada ojo). Sus ojos no brillan: reflejan. Solo él las ve [✓ cap. 2]: nadie las mira; en planos con más gente, solo en su subjetivo o por encima de su hombro.'),
('Texto en español','Lo pone el editor, no el motor de imagen: rótulo plata #CFDAE8 sin caja (si hace falta, viñeta #07080B al 40 %), halo #8FA3BD al 25 %, serif fina. Encima del grupo que traduce; entra y se va con su runa. Formato exacto de la novela: corchetes y mayúsculas normales. Mínimo 1 s por cada 15 caracteres (el estado de C20b, unos 6 s).'),
('Subtítulo de su voz (C07, C14)','Mismo plata, misma letra y corchetes, centrado en el tercio inferior, sin cursiva. Diálogo en blanco; pensamientos de Sunny en blanco cursiva.'),
('Dónde aparece','C07 negro (runas al 20 % opcionales, sin sonido de runas) · C14 justo después de que el tiempo vuelve a correr, sin runas (Sunny no está); ◇ brillo plata tenue en los copos durante la quietud · C20 → C20b los 9 grupos · C21 se deshacen; después no queda ninguna · N2 tres grupos (Atributos), con la tarde ya baja.'),
]
HECH_OYE=[
# (aspecto, Hechizo SS-SND-22 A, Pensamiento de Sunny SS-SND-38)
('Voz','Picaiola Pro. Neutra, tranquila, sin emoción y sin ser robótica; otra persona distinta a Sunny. «Una voz débilmente familiar» [✓ cap. 1]','Jorge Godoy, la misma voz que Sunny en diálogo'),
('Actuación','Lenta y uniforme; las dos veces exactamente igual','Rápida, sarcástica, con más emoción que su voz en voz alta'),
('Espacio','Sin sala, sin reverberación. Centrada y algo más ancha en estéreo','Centrada, mono y seca, cerca del micrófono. Como mucho, sala muy corta (< 0,4 s, 10 %)'),
('Firma','Brillo: una capa una octava arriba con coro a -18 dB y cola brillante de 1,5–2 s. Es la misma capa que suenan las runas (SS-SND-39)','Ninguna capa. Paso bajo suave (> 9 kHz) y -3 dB respecto a su diálogo'),
('Lo que la rodea','Silencio: fuera música y ambiente','El ambiente sigue y baja 4 dB'),
('Imagen','Negro o siluetas quietas; nadie mueve la boca','Sunny en cuadro con la boca cerrada'),
('Regla fija','Un efecto de sala solo puede llevarlo uno de los dos','Distancia de F.C. (Erudito, Soldado jefe) con volumen y viento, nunca con eco'),
]

# Reparto: (personaje, líneas, escenas, perfil, voz asignada)
CAST=[
('SUNNY','d + p (ver totales)','1–7','16 años, frágil, con sueño. Hacia fuera: seco, plano, corto. Por dentro: rápido y sarcástico. Que suene a 16 y no a 25.','Jorge Godoy (chileno muy suave, sin modismos; aprobado por Luis el 30-nov-2026, decisión 3)'),
('POLICÍA del vestíbulo','d','1','35–50, cansado y malhumorado que pasa a alarmado; se acelera en «Mierda» y en el grito.','Ricardo'),
('OFICIAL VIEJO','d','1','55–65, grave, ronco, severo pero humano; lento y deliberado. Que no se parezca al Veterano ni al Narrador.','Crispectiva'),
('HECHIZO','h','1, 2','Sin edad, neutra, ni claramente de hombre ni de mujer; lenta y uniforme. Comprobar de oído que Picaiola Pro es neutra.','Picaiola Pro'),
('ESCURRIDIZO (Shifty)','d + murmullo','3, 4, 7','30–40. Agudo, chillón, algo nasal, rápido, sin aire; explota y se encoge. `wiry nervous man in his thirties, high-pitched nasal raspy voice, fast, desperate, breathless`','por asignar'),
('CORPULENTO','d + risa y gruñido','4, 7','35–45. Bajo profundo, lento, áspero, burla cansada y fatalista. `big heavyset man around forty, very deep gravelly slow voice, mocking and fatalistic, low chuckle`','por asignar'),
('ERUDITO (Scholar)','fc + d','4, 7','Unos 40. Barítono suave, culto, dicción limpia, sin prisa (2,3 palabras/s), sonrisa audible. Nunca sube la voz. `refined middle-aged male voice, soft, intelligent, aristocratic, unhurried and persuasive`','por asignar'),
('SOLDADO JOVEN (Héroe)','d','4, 5','18–21. Clara, cálida, educada, serena, algo preocupada. Contraste directo de Sunny. `youthful adult male voice, clear and warm, polite and composed`','por asignar'),
('VETERANO','d','5','45–55. Dura, alta y cortante, en staccato; nunca duda. «¡Cierra la boca!» pisa el «Pero…». `gruff commanding male voice in his fifties, harsh, loud and clipped, contemptuous`','por asignar'),
('SOLDADO JEFE','fc','6','40–50. Voz de mando que se proyecta desde lejos. Una sola línea.','por asignar (puede ser Ricardo; nunca la del Veterano)'),
('NARRADOR','n','7','Hombre, barítono grave, español neutro, 2,5 palabras/s, seco y sobrio. Es la voz de todo el video.','por asignar'),
('Walla (fila, soldados)','—','3–7','Murmullo, toses, gemidos, órdenes sin palabras claras. Sin subtítulo; pista de ambiente SS-SND-42.','—'),
]

# Fotogramas: (código, estado, una línea)
FRAMES_OK=[
('C01','Vale. Etalonar: el pelo no debe tapar los ojos. Falta su prompt en el JSON (artista-prompts).'),
('C02','Vale. En montaje, giro rojo #C4332E de la baliza ◇; subir el azul noche del uniforme.'),
('C03','Vale. Oscurecer la cabeza del policía de pelo gris (se confunde con el oficial viejo).'),
('C04, C05','Valen. C05: viñeta que se cierra en montaje, sin luz roja.'),
('C06','Vale. Etalonar los ojos a gris casi negro #2A2A30.'),
('C07','Negro (lo hace el montaje) con el subtítulo plata del Hechizo.'),
('C08, C11 I, C11 F','Valen (SS-FX-10, SS-FX-11).'),
('C14','Vale. En montaje, duplicar la fila al fondo: «docenas», no cinco figuras (SS-FX-12, SS-FX-13).'),
('C15','Vale. Bajar un paso de exposición. La luz viene de la derecha (prompt): igualarla al lado del abismo en el etalonaje o al regenerar.'),
('C16','Vale. Etalonar la túnica de Sunny a gris ceniza #4A4A50 y la del Corpulento a #3F3F45 (sale pardo grisácea aquí y casi negra en C22).'),
('C17','Vale. Túnica a gris ceniza. La luz viene de la derecha (prompt): igualarla al lado del abismo en el etalonaje o al regenerar.'),
('C18','Aceptable de lejos: ruedas de radios y dos bueyes en vez de cuatro ruedas macizas y cuatro bueyes; quitar rayos de sol. Si se regenera: «four oxen», «solid wheels», fila hacia la izquierda (no voltear).'),
('C19','Vale.'),
('C20','Vale como fotograma inicial (sin runas); reflejo plata #B9C6D6 en la cara cuando aparecen.'),
('C23','Vale. Igualar la túnica de Sunny.'),
('C24B','Vale (sustituye a C24, que no existe). Oscurecer el caballo a pardo #4A3324.'),
('C25','Vale. Túnica a gris ceniza.'),
('C26','Vale. Quitar rayos de sol, oscurecer el caballo, manchas a óxido #3E1F1C (nunca rojo).'),
('C27','Vale. Prompt de vídeo: solo se aleja el veterano; el joven se queda atrás (C26b).'),
('Todas (prompts nuevos)','Túnica de Sunny #4A4A50 (no #8A8A86, como piden los prompts v2). Luz siempre desde el lado del abismo.'),
('C28','Vale. Enfriar el cielo y bajar medio paso.'),
('C29','Vale: es la llegada, antes del fuego.'),
('C30','Vale, movida al gateo de Shifty hacia las bayas (ruedas y barriles del fondo se aceptan).'),
('C31','Vale. Es la referencia de estilo.'),
]
FRAMES_REGEN=[
('C21','Las runas salen como rayos azul eléctrico pegados a la pared, detrás de Sunny, y Sunny tiene los ojos en blanco (sus ojos no brillan nunca). Regenerar con SS-FX-03 y REF-78: runas plata a un antebrazo que se deshacen en polvo. Comprobar el «collar» de Shifty. La luz viene de la derecha en el prompt: al regenerar, desde el lado del abismo.'),
('C22','El Erudito sale con la cara a la vista y encadenado en el sitio de Shifty; el Corpulento va detrás de Sunny. Regenerar desde detrás del hombro de Sunny: la espalda ensangrentada del Corpulento delante, sin girarse, sin Erudito. Mientras tanto, recortar al Corpulento solo.'),
('C32','Tiene bancos, tocón, círculo de piedras, barriles y carro; los huesos están sobre la nieve; el prompt se contradice (sin fuego / luz de la hoguera). Rehacer: el claro vacío como en la visión, roca saliente con carámbanos, pared a la derecha, huesos que asoman bajo la nieve, luz gris de C11 F.'),
]
FRAMES_NEW=[
('C20b','Obligatoria','Subjetivo de Sunny: los 9 grupos de runas plata a un antebrazo, delante de la nuca del Corpulento y el camino encapotado, desenfocados. Sin marco ni texto legible (el texto lo pone el editor).'),
('C21b','Sí','Plano medio corto de Shifty por encima del hombro de Sunny, cadena tensa delante, cara torcida de rabia, boca abierta en «¡Te voy a matar!». Sin runas.'),
('C22b','Sí','El Corpulento gira la cabeza por encima del hombro, ceño fruncido, espalda rasgada a la vista, mirando más allá de Sunny hacia la voz del Erudito (fuera de cuadro).'),
('C26b','Sí','Héroe en el caballo blanco, parado y quedándose atrás, cabeza gacha, la cantimplora ya en el cinturón; visto por encima del hombro rasgado de Sunny.'),
('N1','Sí','Primer plano de Sunny, ojos cerrados, barbilla alzada, aspirando hondo; nube de aliento; media sonrisa; escarcha en el pelo.'),
('N2','Sí','Por encima del hombro de Sunny (con el rasgón): tres grupos de runas plata y la fila desenfocada delante, que no mira. Luz más baja que en C20.'),
('N3','Sí','Una imagen en dos grados: el subjetivo de la fila, primero casi negro y azulado (el sol tras la cresta, derecha) y después nítido con luz gris de día plana. Sin brillo en los ojos, ni verde ni violeta.'),
('N4','Sí','Héroe a pie junto a los caballos, de perfil, mirando la cumbre oscura; expresión «Pensativo» (aprobada 30-nov-2026, decisión 12); la primera luz de la hoguera por un lado.'),
('N5','Sí','Detalle de las manos encadenadas de Sunny con un pan oscuro duro como una piedra y moho gris verdoso; una cantimplora de cuero que se retira; el fuego lejos.'),
('N6','Sí','Primer plano del Erudito, primera vez que se le ve la cara: alto, unos 40, delgado, extrañamente apuesto, ojos gris pálido, canas peinadas atrás, barba corta, túnica gris pizarra con cordón, grilletes, sin capa; sonrisa de disculpa.'),
('N7','Sí','Estilo C31: la cara de Sunny se alza hacia el cielo negro sin luna, la hoguera desde abajo, borde frío, ojos muy abiertos sin brillo; caen copos y polvo de hielo.'),
('N8','Sí (nueva)','Borde del círculo: los fuertes junto al fuego en naranja; delante, Sunny y el Corpulento con la espalda en gris azulado y la cadena tirante; el Corpulento sisea mirando a las llamas.'),
('N9','Recomendada (nueva)','Contrapicado del cielo negro: una silueta enorme sin detalle cae entre bloques de roca y hielo, iluminada desde abajo por la hoguera. Sin enseñar el diseño del Rey. Corte a negro.'),
('C01b / C02b / C22c','Opcionales','Piernas de la gente rica pasando ante el banco · la mano en el botón y la baliza · detalle de las marcas pálidas en la nuca de Sunny (túnica entera).'),
]

# Correcciones de marcas en las fichas de actuación del piloto (investigador-obra filas 27–41), para storyboard
FICHAS=[
('SOLDADO JOVEN · nunca hace','Quitar el ✅ de «gritar, mancharse»: más adelante sí grita y se mancha. Queda ◇ «en los caps. 2–3 no grita». ✅ solo: tras el primer ataque no tiene ni una mancha (cap. 5).','27'),
('SUNNY · forma de caminar','El «paso medido» es del Corpulento. ✅ solo: tropieza y tira de la cadena, y luego camina con firmeza. Su paso medido hacia atrás es del cap. 4.','28'),
('SUNNY · nunca hace','◇ en general. ✅ solo «en la caravana se calla lo que piensa» («Por supuesto, no dijo nada en voz alta»). En el cap. 1 sí habla en voz alta.','29'),
('SUNNY · cómo reacciona','Ojos y mandíbula son ◇. ✅ solo «disimula» (malicia bien disimulada) y la calma ante el peligro (cap. 4).','30'),
('SUNNY · estatus / voz','Pasan a ◇. Lo que tiene base: pensamientos sarcásticos y que espera «algo bueno».','31'),
('CORPULENTO · prompt / postura / caminar','Prompt: «broad-shouldered», sin «huge» ni «never turns to look back» (en C22b mira atrás). ✅ solo paso medido y espalda ensangrentada.','32'),
('CORPULENTO · estatus','✅ el fatalismo. «Quiere que lo dejen en paz» es ◇.','33'),
('ERUDITO · estatus','«Frío y calculador»: ✅ más adelante (cap. 11), no actuarlo aquí. «Quiere controlar» es ◇.','34'),
('SOLDADO JOVEN · estatus','«Hacer lo correcto» es ◇. Que es Despertado: ✅ cap. 13, no telegrafiar. La «expresión complicada» mira a la montaña.','35'),
('SOLDADO JOVEN · postura','✅ «digno y noble». «Muy recto» es ◇.','36'),
('VETERANO · gestos','No señala. ✅ «no mira a los esclavos mientras regaña» (no «ni una vez»).','37'),
('VETERANO · estatus','«Manda sobre el soldado joven» ✅. No es el jefe de la caravana: la orden de acampar es del SOLDADO JEFE.','38'),
('OFICIAL VIEJO · postura / voz / prompt','«Se inclina» y «grave» son ◇; quitar «quietly» del prompt: su voz suena lejos porque Sunny se duerme. ✅ suspira.','39'),
('Tabla esc. 4 · C22–C23','✅ solo «dudan» y «gruñe». «Bajan la mirada» y «vuelve a mirar al frente» son ◇.','40'),
('POLICÍA DEL VESTÍBULO · prompt','«hastily presses a button», sin «red» ni «slams». ✅ «desaliñado».','41'),
]
