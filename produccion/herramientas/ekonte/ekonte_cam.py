# Storyboard por columnas (ekonte) de La llegada · decisiones de cámara y ritmo del storyboard.
# Todo lo que está aquí es propuesta del storyboard (◇): lo que no dice el guion ni la tabla de actuación.
# Clave: nombre del «momento» de la tabla de actuación (extra_act.py).

# ◇ Añadidos de cámara (se escriben detrás de la cámara que da la tabla de actuación)
CAM_ADD = {
 'C01 envidia': 'Paneo corto que acompaña la taza en el aire hasta el contenedor.',
 'C02 insiste': 'Contraplano de Sunny sin fotograma propio: recorte de C02 (Sunny de pie ante el mostrador) o toma opcional.',
 'C02 una semana': 'Plano/contraplano con recortes de C02; no pide fotograma nuevo.',
 'C02 alarma': 'La baliza roja barre el cuadro desde arriba (montaje, decisión 14).',
 'C04 nombre': 'Los PMC/PP de Sunny en C04 salen de una variación de C06 (Sunny en la silla); los PP del viejo, del encuadre de C05.',
 'C08 tiempo al revés': 'Encuadre bloqueado en cámara rápida: el cielo da la vuelta en unos 5 s, la nieve sube.',
 'C18 la caravana': 'Paneo lento de derecha a izquierda siguiendo la cadena hasta el carromato.',
 'C19 el jinete': 'El jinete cruza al paso; paneo corto que lo acompaña y lo deja salir de cuadro.',
 'C20 → C20b runas': 'Fijo: las runas se encienden de arriba abajo en 1–2 s; foco en ellas, el camino desenfocado detrás.',
 'C22 réplica': 'Sin fotograma propio: reutilizar el encuadre de C21b (Shifty por encima del hombro de Sunny).',
 'C22 Erudito': 'Se mantiene C22 (espalda del Corpulento); la voz entra por detrás, un poco a un lado.',
 'C22 "¿Por qué?"': 'El Escurridizo queda fuera de cuadro en este plano (ver nota de voz).',
 'C23 llegada': 'El caballo blanco entra en cuadro y frena junto a Sunny; después, fijo.',
 'C24B la mano': 'Corte seco al PG justo en el chasquido del látigo.',
 'C26 amenaza': 'Paneo que acompaña al veterano hasta que sale de cuadro.',
 'N3 oscuridad': 'Fijo; el paso de casi negro a nítido es un fundido dentro del plano de 1 s.',
 'C29 llegada': 'Paneo lento de izquierda a derecha: caballos → círculo → carromato contra el viento.',
 'N8 el círculo': 'PM a ras de suelo desde fuera del círculo: espaldas de Sunny y del Corpulento en gris azulado, el fuego al fondo.',
 'N5 queja': 'Sin fotograma: el PM del Escurridizo pide un encuadre propio (propuesta N5b) o un recorte de C30.',
 'N6 la cara': 'Empuje lento al PP del Erudito cuando Sunny se da la vuelta.',
 'N6 protesta': 'Réplicas del Escurridizo: recorte de C30 (a cuatro patas junto a las bayas).',
 'C32 flash': 'Entra y sale por corte seco, con el filtro del sueño; casi foto fija.',
 'N7 el trueno': 'Empuje lento hacia la cara mientras alza la vista.',
}

# Cámara que sustituye a la de la tabla (cuando la fila de la tabla describe otro corte)
CAM_SET = {
 'C27 → C26b segundo juramento': 'PM por encima del hombro rasgado de Sunny: el soldado joven se queda atrás, cabeza gacha (anexo de fotogramas). Fijo.',
}

# Respuestas importantes: 1 s de aire después (norma de ritmo). ◇ selección del storyboard.
IMPORTANT = [
 '¿Hace una semana?',
 'No hay nadie. No te molestes.',
 'Puede que tengas que matarlos, chico.',
 'por favor, no mueras, Sunless.',
 '¡Una mierda que no hay Aspectos inútiles!',
 'No sé cómo, pero veré cómo mueres primero.',
 'Y a ti, segundo.',
 '¿No has visto las marcas en su piel?',
 'El Veneno de Sangre es venenoso.',
 'Era el lugar de su sueño.',
]

# Duración mínima (s) de paneles que son sobre todo imagen o efecto. ◇
MIN_DUR = {
 'C01 el aroma': 4.0,
 'C03 la silla': 3.0,
 'C04 entra el viejo': 4.0,
 'C08 la montaña': 4.0,
 'C08 tiempo al revés': 5.0,
 'C11 I / C11 F huesos': 3.0,
 'C14 la caravana': 6.0,
 'C15 pasos': 3.0,
 'C18 la caravana': 4.0,
 'C19 el jinete': 3.0,
 'C24B la mano': 3.0,
 'C28 cae uno': 6.0,
 'C29 llegada': 7.0,
 'N9 algo cae': 3.0,
 'C16 la fila (Sunny mira arriba y abajo)': 4.0,
 'C25 el golpe': 3.0,
 'C31 reconoce': 3.0,
 'N7 el trueno': 3.0,
}

# Palabras por segundo por voz (norma: diálogo 2,5; Hechizo 2; Erudito 2,3 según el reparto)
WPS_DEFAULT = 2.5
WPS = {'HECHIZO': 2.0, 'ERUDITO': 2.3}

# Las 16 decisiones del guion v2, aprobadas por Luis el 30-nov-2026 con la opción recomendada (resumen para la portada)
DEC_SHORT = [
 'Luz de la marcha (esc. 3–6): pálida #D8D4C8 desde el abismo, sombras definidas; la única luz cálida es la hoguera.',
 'Cielo de la marcha: tarde encapotada, sin sol ni rayos; en N3, franja clara sobre la cresta (derecha).',
 'Reparto en español latino neutro; Sunny chileno muy suave.',
 'Final: corte a negro en el pico de la ráfaga (N9), sin golpe, y 1,5 s de silencio.',
 'Narrador en C32: «Era el lugar de su sueño. Los huesos esperaban bajo la nieve.» (adaptación).',
 'C28: la caída al abismo no se ve; el cuerpo sale de cuadro por la izquierda; SND-18 a -24 dB.',
 'Voz: Hechizo SS-SND-22 A (sin sala, cola de brillo); pensamiento SS-SND-38 (seco y cercano).',
 'Rótulos y subtítulo del Hechizo: plata fría #CFDAE8, serif fina, corchetes, sin caja ni cursiva.',
 'Sonido-voz preselecciona dos voces por personaje y Luis elige; el Soldado jefe lo hace Ricardo.',
 '«¿Qué… qué demonios es esto?» suena sobre el primer cuadro de C15.',
 'C14: el Hechizo habla después de que el tiempo vuelve a correr, sobre silencio.',
 'N4: Héroe pensativo y serio, quieto, mirando la cumbre.',
 'Escena 6: destello de 6 fotogramas de C11 F cuando Sunny mira hacia arriba.',
 'C02: baliza roja y alarma de Código Negro (◇ diseño).',
 'Escena 1: se mantiene todo el diálogo hablado (los recortes posibles quedan para el montaje).',
 'Códigos de sonido nuevos (SS-SND-38 a 42 y SS-SND-22 A) aprobados en bloque: ya no llevan «prop.».',
]

# Textos del guion que decían «pendiente» y ya están decididos (se muestran actualizados)
UPD = [
 (', pendiente de Luis)', ', decisión 13 aprobada)'),
 ('(◇, pendiente de Luis)', '(◇, decisión aprobada)'),
 ('Pendiente de Luis: con SND-18 o solo el golpe sordo.', 'Con SND-18 (decisión 6).'),
 ('(pendiente: storyboard)', '(decisión 10)'),
 ('(pendiente de storyboard)', '(decisión 10)'),
 ('expresión «Pensativo» (pendiente de Luis)', 'expresión pensativa (decisión 12)'),
 ('(pendiente de Luis)', '(aprobado)'),
]
