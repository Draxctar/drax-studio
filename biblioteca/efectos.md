# Biblioteca de efectos

Efectos visuales compartidos por todas las peleas. Cada uno tiene un ID, un fragmento de prompt en inglés para pegar tal cual y la lista de planos aprobados que ya lo usan. Antes de escribir un efecto nuevo, busca aquí. Fuente del oficio: la [guía de peleas](https://claude.ai/artifact/SLS3MUhuMk4s6fLcZuJuAd).

| ID | Efecto | Cuándo | Fragmento de prompt | Sonido | Usado en | Clip aprobado |
|---|---|---|---|---|---|---|
| FX-01 | Impact frame | Golpe que decide un giro | `impact frame, 1 to 3 frames of black and white high contrast, silhouettes` | SND-01 (medio segundo antes) → SND-02 | sunny-rey-BA-P7, sunny-rey-BB-P4, sunny-rey-BC-P4, sunny-rey-BE-P11, sunny-rey-BF-P6, sunny-rey-BI-P12, sunny-rey-BJ-P14, sunny-rey-BK-P14 | pendiente |
| FX-02 | Smear | Barridos de espada o garra, puños rápidos | `smear frames, stretched motion blur shapes along the swing` | SND-03 | sunny-rey-BL-P5, sunny-rey-BA-P7, sunny-rey-BC-P3, sunny-rey-BC-P4, sunny-rey-BC-P5, sunny-rey-BD-P5, sunny-rey-BE-P5, sunny-rey-BJ-P14 | pendiente |
| FX-03 | Líneas de velocidad | Embestidas, cargas, caídas | `anime speed lines streaking past the subject` | SND-04 | sunny-rey-BB-P2, sunny-rey-BC-P3, sunny-rey-BE-P5, sunny-rey-BE-P9, sunny-rey-BE-P10, sunny-rey-BF-P2, sunny-rey-BF-P7, sunny-rey-BF-P9, sunny-rey-BG-P11, sunny-rey-BH-P3 | pendiente |
| FX-04 | Chispas doradas | Acero contra garra o hueso | `bursts of golden sparks at the point of contact` | — (sin sonido: no se usa) | ninguno en sunny-rey v1 | pendiente |
| FX-05 | Destello en la hoja | Antes de un tajo o al desenvainar | `a glint of light running along the blade` | SND-05 | sunny-rey-BH-P3, sunny-rey-BJ-P2 | pendiente |
| FX-06 | Escombros en cubos | Explosiones, suelo o hielo que estalla | `debris breaking into angular cube-shaped chunks of ice and rock` | SND-06 (en sunny-rey-BA-P2, con SS-SND-07) | sunny-rey-BA-P2, sunny-rey-BF-P7, sunny-rey-BF-P9 | pendiente |
| FX-07 | Kagenashi | Flashback o shock | `flat colors with no shadows, kagenashi style` | SND-07 | sunny-rey-BI-P6, sunny-rey-BI-P7 | pendiente |
| FX-08 | Anillo de sonido | Un sonido que importa en la trama | `a visible ring of sound rippling outward across the ground` | El sonido de la trama + SND-08 (en sunny-rey: SS-SND-18) | sunny-rey-BJ-P6, sunny-rey-BJ-P7 | pendiente |
| FX-09 | Ojos antes del poder | Justo antes de liberar una técnica o una idea | `extreme close-up of the eyes, fast push-in` | SND-09 (salvo sunny-rey-BJ-P12: SS-SND-29; sunny-rey-BG-P8: SS-SND-01 bajo N12) | sunny-rey-B0-P4, sunny-rey-BL-P8, sunny-rey-BA-P10, sunny-rey-BD-P7, sunny-rey-BG-P2, sunny-rey-BG-P8, sunny-rey-BI-P5, sunny-rey-BJ-P4, sunny-rey-BJ-P12, sunny-rey-BK-P11 | pendiente |
| FX-10 | Sacudida de cámara | Cada impacto | `camera shake in the direction of the hit` | El del golpe que la provoca: SND-02, SND-12 o SND-13 | sunny-rey-BA-P2, sunny-rey-BA-P7, sunny-rey-BD-P3, sunny-rey-BE-P6, sunny-rey-BF-P2, sunny-rey-BF-P9, sunny-rey-BG-P11, sunny-rey-BH-P4, sunny-rey-BH-P5, sunny-rey-BI-P12, sunny-rey-BK-P14 | pendiente |
| FX-11 | Estela de brasas | Un objeto encendido que vuela (tizón, antorcha) | `a burning brand spinning through the air, leaving a trail of glowing embers` | SND-10 | sunny-rey-BE-P7 | pendiente |
| FX-12 | Cadena que se tensa | Una cadena que de golpe queda tirante (lazo, presa, arrastre) | `a heavy iron chain snapping taut, links vibrating, frost shaking off them` | SND-11 (en sunny-rey-BF-P9, con SS-SND-12) | sunny-rey-BB-P4, sunny-rey-BE-P11, sunny-rey-BF-P9 | pendiente |

## Shadow Slave

| ID | Efecto | Cuándo | Fragmento de prompt | Sonido | Usado en | Clip aprobado |
|---|---|---|---|---|---|---|
| SS-FX-01 | Sombras vivas | Poder de sombra (Sunny tras despertar, Dios de las Sombras) | `living shadows like black ink with violet edges` | SS-SND-21 | sunny-rey-BK-P12, sunny-rey-BK-P13 | pendiente |
| SS-FX-02 | Ojos del Rey en la oscuridad | Presencia del Rey de la Montaña | `five milky pupil-less eyes glowing pale in the darkness` | SS-SND-31 (salvo sunny-rey-BJ-P13: SS-SND-29, el Rey no suena) | sunny-rey-BA-P4, sunny-rey-BE-P8, sunny-rey-BF-P8, sunny-rey-BG-P6, sunny-rey-BJ-P13, sunny-rey-BK-P7 | pendiente |
| SS-FX-03 | Mensaje del Hechizo | Cuando el Hechizo habla o muestra el estado (muertes, recompensas) [✓ cap. 2, 4, 14; datos §7]. **Diseño fijo de las runas:** [hoja de SS-FX-03](#hoja-de-efecto--ss-fx-03--las-runas-del-hechizo), al final de este archivo (REF-78 por generar). Plata fría, sin marco ni panel: nunca un «Sistema» azul | `glowing ancient runes hanging in the air, faint silver light, an unknown alphabet` | SS-SND-22 (en sunny-rey-BL-P4 solo hay runas, sin voz) | sunny-rey-B0-P5, sunny-rey-BL-P4, sunny-rey-BB-P6, sunny-rey-BR-P4, sunny-rey-BK-P10, sunny-rey-BK-P15, sunny-rey-BZ-P3 | pendiente |
| SS-FX-04 | Bloodbane: las bayas | Solo el flashback de la siembra del veneno (bloque I); en la siembra del Respiro no se usa [✓ cap. 3, 8, 13] | `small red berries crushed between fingers, dark red juice dripping into a leather canteen` | SND-07 | sunny-rey-BI-P6 | pendiente |
| SS-FX-05 | Guardián invisible | Los guardianes sin forma del templo [✓ cap. 14; ◇ cómo se ve] | `the air rippling like heat haze around an invisible shapeless presence, snow swirling around it, then drifting away` | SS-SND-27 | sunny-rey-BK-P3 | pendiente |
| SS-FX-06 | El altar absorbe | La sangre que el altar de mármol negro absorbe [✓ cap. 14] | `dark droplets on a black marble altar sinking into the stone and vanishing, the surface left spotless` | SS-SND-20 y después silencio de sala SS-SND-35 | sunny-rey-BK-P9 | pendiente |
| SS-FX-07 | Tentáculos de sombra | Bendición del Dios de la Sombra: atrapan brazos y piernas y tiran en direcciones opuestas [✓ cap. 14]; borde violeta [◇]. No es poder de Sunny. Se pega junto a SS-FX-01 | `the shadows of the hall rising into long black ink tentacles with violet edges, wrapping around the arms and legs of a huge creature and pulling in opposite directions, its silhouette breaking apart into scattering black ink, nothing graphic` | SS-SND-21 → SS-SND-26 | sunny-rey-BK-P13, sunny-rey-BK-P14 | pendiente |
| SS-FX-08 | Recuerdo que aparece | Invocar y deshacer un Recuerdo (la Campana de Plata) [✓ cap. 8, 13: aparece de la nada y se desvanece; ◇ cómo se ve] | `a small silver bell appearing out of thin air in an open palm, faint motes of silver light, then fading away` | SS-SND-28 (salvo sunny-rey-BJ-P9: silencio SS-SND-29) | sunny-rey-BR-P5, sunny-rey-BJ-P5, sunny-rey-BJ-P9 | pendiente |
| SS-FX-09 | Efecto del veneno | Alguien envenenado se dobla; siempre sugerido, de espaldas a cámara (Héroe en la cueva, bloque I) [✓ cap. 13] | `a figure doubling over in the dark, face turned away from camera, dark ink droplets on the stone floor` | SND-16 | sunny-rey-BI-P9 | pendiente |
| SS-FX-10 | Tiempo al revés | Sueño de entrada: la luna se hunde, un sol pálido sale por el oeste y se pone por el este, y los copos suben del suelo a las nubes [✓ Vol 01 pág. 11]. **Cómo se ve [◇ recomendado]:** aceleración en un plano fijo (el camino de REF-45 v5 o la montaña de REF-46); cada ciclo de día y noche más rápido que el anterior, hasta que parpadea. Todo cruza el cuadro **de derecha a izquierda**: en C2 (cuesta arriba) el oeste es el lado de la pared, donde el sol se pone en la marcha [✓ Vol 01 pág. 16], así que el sol sale por la derecha, sobre la cresta, y se pone por la izquierda, sobre el abismo (corregido el 30 nov tras la revisión). **Aviso para artista-prompts:** el fragmento dice «rising on the left ... set on the right»; hay que invertirlo a «rising on the right above the ridge ... set on the left over the abyss». **Hecho (artista-prompts, 30 nov 2026; v anterior abajo).** Color: plata fría y gris azulado; sin violeta ni dorado. Escenario: [sueño de entrada](escenarios/shadow-slave/sueno-entrada.md) | `time running backwards in a locked-off shot, the moon sinking below the horizon on the left over the abyss, a pale sun rising on the right above the ridge and crossing the sky from right to left to set on the left over the abyss, snowflakes rising from the ground back up into the clouds, clouds racing backwards, each day and night cycle faster than the last until the light flickers, cold silver and blue-grey tones` | pendiente: sonido-voz | ninguno (el guion aún no tiene el sueño) | pendiente |
| SS-FX-11 | Siglos en un instante | Sueño de entrada: pasan cientos de años, la nieve se retira del camino y deja al descubierto huesos humanos esparcidos [✓ Vol 01 pág. 11]. **Cómo se ve [◇ recomendado]:** la nieve baja como una marea que se escurre hacia el abismo; las losas aparecen y, sobre ellas, costillas y cráneos grises, viejos y limpios, sin carne. Mismo encuadre fijo que SS-FX-10 | `centuries passing in an instant in a locked-off shot, the snow draining off the ancient road like a receding tide toward the abyss, worn flagstones emerging with ancient clean weathered grey bones scattered on them, flat cold grey daylight` | pendiente: sonido-voz | ninguno | pendiente |
| SS-FX-12 | Huesos que se vuelven caravana | Sueño de entrada: los huesos desaparecen y en su lugar aparece la caravana, que baja la montaña hacia atrás entre el estruendo de cadenas [✓ Vol 01 pág. 11]. **Cómo se ve [◇ recomendado]:** cada grupo de huesos se deshace en polvo de nieve y en su sitio se levanta una silueta oscura y plana (`#1C1F26`), sin cara ni color; la fila camina de espaldas, cuesta abajo, con la cadena trazando la línea. En C2 (cuesta arriba, cámara fija) baja desde el fondo del camino **hacia cámara**, enseñando las espaldas. **Aviso para artista-prompts:** añadir al fragmento que bajan hacia cámara, de espaldas a ella. **Hecho (artista-prompts, 30 nov 2026; v anterior abajo).** Nada de cadáveres ni de carne: hueso limpio → polvo → silueta | `each cluster of ancient bones crumbling into a puff of snow dust and a flat dark featureless silhouette rising in its place, a line of silhouettes linked by a thin chain walking backwards downhill toward camera, backs to camera, no faces, no color` | pendiente: sonido-voz | ninguno | pendiente |
| SS-FX-13 | El tiempo se detiene | Fin del sueño: el tiempo se frena, se para y recupera su ritmo; la voz del Hechizo repite el mensaje [✓ Vol 01 pág. 11]. **Cómo se ve [◇ recomendado]:** la caravana fantasma se frena, queda inmóvil un instante (copos suspendidos en el aire) y, al arrancar de nuevo hacia delante, recupera el color y la luz de la marcha (tarde encapotada). Se pega junto a SS-FX-03 para la voz | `time slowing down and stopping, the column freezing mid-step, snowflakes hanging motionless in the air, then time resuming its normal forward flow as the figures regain color under an overcast late-afternoon sky` | pendiente: sonido-voz (con SS-SND-22 A) | ninguno | pendiente |

**Color de los efectos del sueño (SS-FX-10 a SS-FX-13) [◇ recomendado]:** plata fría de luna `#CFDAE8`, gris azulado `#5C6B80` y negro roca `#1A1C22`. El violeta sigue reservado a las sombras del dios (SS-FX-01, SS-FX-07) y el dorado no aparece. Así el sueño se lee como obra del Hechizo, del mismo color que sus runas (SS-FX-03).

**Versiones anteriores (superadas), cambiadas tras la revisión del 30 nov 2026:**
- SS-FX-10 v1: ~~`… the moon sinking below the horizon, a pale sun rising on the left and crossing the sky to set on the right, …`~~ (orientación invertida: el oeste es la pared, a la derecha).
- SS-FX-12 v1: ~~`… a line of silhouettes linked by a thin chain walking backwards downhill, no faces, no color`~~ (faltaba que bajan hacia cámara, de espaldas).

**Fragmentos de SS-FX-10 a SS-FX-13** (artista-prompts, 30 nov 2026): van en inglés, se pegan detrás del fondo del plano (REF-45 v5 o REF-46; REF-76 para los huesos) y antes del estilo común. Ninguno lleva personas con cara, sangre ni carne: hueso limpio y siluetas planas. Variante segura de SS-FX-11 y SS-FX-12 si Higgsfield rechaza los huesos: cambiar `ancient clean weathered grey bones` y `each cluster of ancient bones` por `pale weathered bone fragments like weathered driftwood` y `each cluster of pale bone fragments`. Bloques de video por momento, con cámara y duración: [sueno-entrada](escenarios/shadow-slave/sueno-entrada.md), §9.

---

## Hoja de efecto · SS-FX-03 · Las runas del Hechizo

*Shadow Slave*, de **Guiltythree**. Diseño fijo de las runas que Sunny convoca para leer su estado. Va aquí, junto a su fila, porque es un efecto de la biblioteca y no un objeto. Sigue el formato de ficha de objeto ([`objetos/README.md`](objetos/README.md)), adaptado a un efecto. El fragmento de prompt de la tabla no cambia.

- **Ficha:** `hoja-ss-fx-03` · v1 · responsable **director-arte** · revisor **supervisor-calidad** (revisión 2, animática, junto con `fichas-llegada`) · estado **pendiente**.
- **Marcas:** `[✓ Vol 01 pág. N]` lo dice la novela (página del PDF de LatamNovels) · `[◇]` diseño del estudio · `[◇ recomendado]` propuesta nueva para un hueco.
- **Fecha:** 30 nov 2026.

### 1. Estado
| Qué | Estado |
|---|---|
| Hoja de efecto (REF-78) | **Generar.** Prioridad alta: sin ella, el motor pinta el «Sistema» azul de videojuego (L12-O77 a O82, L13-G29 a G36, descartados en [`atlas-revision.md`](../peleas/shadow-slave-sunny-vs-rey-montana/02-secuencias/llegada-pesadilla/atlas-revision.md)) |
| Clip | Pendiente, como toda la biblioteca de efectos |
| Tomas de la llegada | C20 (`BL-P4`, aparecen y las lee), C21 (`BL-P12`, las disipa), C07 (`B0-P5`, sobre negro al 20 %, opcional, no se genera) |

### 2. En la obra
- Sunny se concentra en palabras como «estado», «yo mismo» e «información» y **«runas brillantes aparecieron en el aire frente a él»**. Es un **«alfabeto antiguo»** que no conoce, pero cuyo significado entiende [✓ Vol 01 pág. 12].
- Busca entre ellas: **«encontró la runa que describía su Aspecto»** [✓ Vol 01 pág. 12]. Más adelante habla de «las líneas que describían su aspecto» [✓ Vol 01 pág. 58] y del «grupo de runas» de sus Recuerdos [✓ Vol 01 págs. 123 y 171]. Las runas van en **líneas** y en **grupos**, no sueltas.
- Lo que leen en la pág. 12: Nombre: Sunless · Nombre Verdadero: — · Rango: Aspirante · Núcleo del Alma: Latente · Recuerdos: — · Ecos: — · Atributos: [Destinado], [Marca de la Divinidad], [Hijo de las Sombras] · **Aspecto: [Esclavo del Templo]** · Descripción: «[Esclavo es un miserable inútil sin habilidades o capacidades que merezcan mencionarse. Un esclavo del templo es exactamente igual, solo que mucho más raro]» [✓ Vol 01 pág. 12]. Son nueve grupos.
- **«Solo eran visibles para él»**. Las **disipa** a toda prisa cuando tropieza [✓ Vol 01 pág. 12] y las vuelve a **convocar** en la marcha para leer los Atributos [✓ Vol 01 pág. 15].
- Brillan poco: «seguían allí, brillando ligeramente, como burlándose de él» [✓ Vol 01 pág. 63].
- Es una lengua escrita de verdad: el «idioma rúnico» tiene treinta palabras para «muerte» [✓ Vol 01 pág. 95]. Por eso los glifos tienen que parecer **una sola escritura coherente**, no adornos sueltos.
- Sunny no las mira con los ojos: «accedía a esa información con su mente», porque es una función del Hechizo [✓ Vol 01 pág. 309]. Por eso solo las ve él.
- **Nunca se habla de un «Sistema».** El dueño es el Hechizo [✓ Vol 01 pág. 11]. La mención de los «webtoons» es un recuerdo de Sunny (pág. 12), no una pista de diseño.

### 3. Forma, tamaño y disposición, pieza por pieza
| Pieza | Detalle | Origen |
|---|---|---|
| Glifo | Trazo fino de grosor casi constante, con remates cortos en ángulo, como una inscripción **grabada en piedra** y no escrita a pluma. Mezcla rectas y curvas abiertas. Cada glifo cabe en un cuadrado. Escritura **inventada**: no es futhark nórdico, ni latín, ni números, ni hangul, ni kanji | Runas de un alfabeto antiguo [✓ Vol 01 pág. 12]; trazo y forma [◇ recomendado] |
| Línea | De 4 a 12 glifos, en horizontal y con poco espacio entre ellos. Las líneas no están perfectamente alineadas: cada una flota un poco más adelante o más atrás que la de arriba | Líneas [✓ Vol 01 pág. 58]; desalineado [◇ recomendado] |
| Grupo | De 1 a 3 líneas. En C20 hay **9 grupos** en columna, uno por dato del estado. El del **Aspecto** queda un poco separado de los demás y brilla un poco más cuando Sunny lo encuentra | 9 datos y «la runa que describía su Aspecto» [✓ Vol 01 pág. 12]; separación y brillo [◇ recomendado] |
| Lo que hay entre los grupos | **Nada.** Aire vacío. Sin marco, panel, ventana, recuadro, rejilla, fondo de cristal ni líneas guía | Flotan «en el aire» [✓ Vol 01 pág. 12] |
| Posición | Delante de su cara, a unos **40–50 cm** (un antebrazo), un poco por debajo de los ojos, en una columna más estrecha que sus hombros. Las líneas están a profundidades un poco distintas, para que se note el paralaje cuando la cámara empuja | «Frente a él» [✓ Vol 01 pág. 12]; distancia [◇ recomendado] |
| Tamaño del glifo | Como la uña de un pulgar vista a esa distancia. En el primer plano de C20 cada línea mide más o menos lo que su ceja | [◇ recomendado] |
| Aparición | Se encienden **de una en una**, cada una desde un punto de brillo débil, y bajan de la línea de arriba a la de abajo. No se abre ninguna ventana, no hay líneas de escaneo y no se escribe con cursor | Aparecen en cuanto se concentra [✓ Vol 01 pág. 12]; cómo [◇ recomendado] |
| Disipación | Se deshacen en un **polvo fino de plata** que se apaga sin caer, en menos de un segundo. No se deslizan fuera de cuadro como una pestaña de móvil. Si el plano pide un gesto de mano (C21), la mano pasa a través y las runas se deshacen a su paso | «Disipó apresuradamente las runas» [✓ Vol 01 pág. 12]; cómo [◇ recomendado] |
| Movimiento en reposo | Casi quietas. Flotan con una deriva muy lenta, de pocos milímetros, y el brillo late apenas, sin parpadeo | Brillan «ligeramente» [✓ Vol 01 pág. 63]; latido [◇] |
| Luz que dan | Una luz **muy débil** que solo toca la cara de Sunny: pómulos, nariz y un punto en cada ojo. Nunca ilumina a otros personajes, la nieve ni la cadena | «Solo eran visibles para él» [✓ Vol 01 pág. 12]; luz [◇ recomendado] |
| Quién las ve | Solo Sunny. Nadie más las mira ni reacciona. En un plano con otros personajes, las runas solo aparecen en el subjetivo de Sunny o por encima de su hombro | [✓ Vol 01 pág. 12] |
| El texto en español | El motor **no escribe texto legible**. Si el video tiene que decir «Aspecto: [Esclavo del Templo]», lo pone el **editor** como rótulo aparte, en plata `#CFDAE8`, sin marco, con los corchetes de la novela, encima de la runa del Aspecto. N4 ya lo dice en voz | [◇ recomendado]; lo decide el editor |

### 4. Material y acabado
Luz pura, sin cuerpo: no es cristal, holograma, pantalla ni neón. El núcleo del trazo es casi blanco, el cuerpo es plata fría y tiene un halo corto y suave. No hay brillo que inunde la imagen, ni aberración cromática ni píxeles [◇ recomendado]. Sobre la tarde encapotada (C20, C21) se leen por contraste con la cara y el cielo gris, no porque deslumbren.

### 5. Quién la usa y cuándo
| Momento | Toma | Cómo |
|---|---|---|
| Voz del Hechizo sobre negro (págs. 9–10) | C07 `B0-P5` | Opcional, al 20 %, la pone el editor. No se genera |
| Convoca el estado y lee su Aspecto (pág. 12) | C20 `BL-P4` | Primer plano. Aparecen una a una, se ordenan en 9 grupos y el del Aspecto se enciende un poco más |
| Tropieza y las disipa (pág. 12) | C21 `BL-P12` | Se deshacen en polvo de plata. Después de esto no queda ninguna |
| Las convoca otra vez para leer los Atributos (pág. 15) | Ninguna hoy | Si storyboard la añade, vale esta hoja tal cual |
| Más adelante: la Campana de Plata (pág. 34), recompensas, el vacío de la evaluación | Bloques posteriores (`BR-P4`, `BK-P10`, `BK-P15`, `BZ-P3`) | La misma escritura y el mismo color. En la pág. 34 sale además una imagen pequeña de la campana con una línea de runas debajo |

### 6. Color
| Uso | Hex |
|---|---|
| Núcleo del trazo | `#F2F5FA` [◇ recomendado] |
| Cuerpo del glifo, el color del Hechizo | `#CFDAE8` [◇, el de siempre: voz, runas y sueño] |
| Halo, a baja opacidad | `#8FA3BD` [◇ recomendado] |
| Reflejo en la cara de Sunny | `#B9C6D6` [◇ recomendado, el mismo de la nieve bajo la luna] |
| Polvo de la disipación | `#CFDAE8` que se apaga hacia `#5C6B80` [◇ recomendado, el gris azulado de SS-FX-10 a 13] |

**Colores prohibidos:** cian o azul eléctrico de interfaz (el «Sistema» de L12 y L13), violeta (reservado a las sombras del dios, SS-FX-01 y SS-FX-07), dorado, rojo (solo para las bayas) y verde.

### 7. No hacer
- **Nada que parezca un «Sistema» de videojuego:** ventana, panel azul, marco con esquinas biseladas, iconos (triángulo de aviso, sobre, barras de señal), botones, barras de vida o de progreso, rejilla hexagonal, líneas de escaneo, cursor ni la palabra «SISTEMA» (es lo que pinta L13: «[SISTEMA] Has entrado en la Pesadilla»).
- Texto legible en cualquier idioma, números o letras latinas dentro de la imagen generada.
- Runas reales reconocibles (futhark), letras coreanas, japonesas o chinas, ni símbolos mágicos de fantasía genérica (pentagramas, círculos de invocación).
- Que ilumine la escena, a otros personajes o la nieve; que otro personaje las mire.
- Brillo fuerte, destellos de lente o bloom que tape la cara de Sunny. En C20 primero se ven sus ojos (FX-09) y luego las runas.
- Runas pegadas a una superficie, proyectadas en el suelo o girando alrededor de Sunny como un hechizo de ataque.
- Que sigan en el aire después de C21.

### 8. Bloques de prompt para Higgsfield
Escritos por **artista-prompts** el 30 nov 2026 (v1). El fragmento corto de la tabla sigue vigente; el largo es para los planos en que las runas se ven de cerca (C20, C21).

**Hoja de efecto** · REF-78 · `ref-78-runas-hechizo-v1.png` · v2
> **Hecho (artista-prompts, 30 nov 2026, tras la R2a):** v2 con el prompt de la revisión «R2a · las 9 referencias nuevas de "La llegada"»: trazo de grosor constante y cincelado, al menos 20 glifos distintos, sin secuencias repetidas y sin formas de letra o número. La t2 de la v1 se rechazó (pinceladas en punta, glifos como G, C, S, 6 o 3, solo 6 glifos repetidos). **No adjuntar la t2:** el modelo copiaría los glifos. De la t2 se conserva solo la maqueta de la hoja, el color y el polvo.
```
effect design sheet, no character, glowing ancient runes of one single invented writing system hanging in empty air, faint silver light, every glyph built from two to four thin strokes of exactly even width, straight lines and shallow open arcs, like lines chiselled into stone with a fine chisel, each stroke ending in a short flat angled serif, no brush strokes, no tapering points, no calligraphy, no hooks, no claw or blade shapes, each glyph fitting inside a square, at least twenty clearly different glyphs across the sheet, no glyph repeated next to itself and no repeating sequence between lines, no glyph resembling any letter or digit of any real script, no S, G, C, Z, 3 or 6 shapes, an unknown alphabet, not Norse runes, not Latin letters, not Greek, not Cyrillic, not numbers, not Asian characters, four parts on one sheet: a) a full block of nine short groups stacked in a narrow column, each group one to three lines of four to twelve tightly spaced glyphs, the lines floating at slightly different depths and not perfectly aligned, the ninth group set a little apart from the others and glowing slightly brighter; b) six large single glyphs in a row, all six different, to show the writing clearly; c) three steps of a line of runes lighting up one glyph at a time from a faint point of light; d) three steps of the runes breaking into fine silver dust that fades in the air without falling; a near-white core in every stroke, a cold silver body and a short soft halo, nothing between the groups, empty air, no frame, no panel, no window, no border, no grid, no glass, no hologram, no screen, no scan lines, no icons, no readable text, no cyan, no electric blue, no violet, no gold, no red, no green, plain dark neutral grey background, dark cinematic anime, action manhwa style, clean linework, hard shadows
```
v anterior (superada, v1): ~~`effect design sheet, no character, glowing ancient runes of one single invented writing system hanging in empty air, faint silver light, thin strokes of almost  …`~~
- **Adjuntar:** ninguna (no hay REF de efectos; el atlas no sirve, §9).
- **Color:** núcleo `#F2F5FA`, cuerpo `#CFDAE8`, halo `#8FA3BD`, fondo `#2A2C30` (§6).

**Fragmento largo para planos** · v1 (C20, C21; en los demás, el de la tabla)
```
glowing ancient runes of an unknown alphabet hanging in the empty air about a forearm's length in front of his face, slightly below his eyes, faint silver light, thin carved-looking strokes, short lines of glyphs grouped in a narrow column at slightly different depths, no frame, no panel, no window, no hologram, no readable text, the faint silver glow touching only his cheekbones, the bridge of his nose and a small point in each eye, nothing else lit by them
```

### 9. Referencias
**Novela:** *Shadow Slave*, de Guiltythree. Vol 01 (LatamNovels), págs. 11 (el Hechizo, no un «Sistema»), 12 (aparecen, las lee, las disipa, solo las ve él), 15 (las convoca otra vez), 34 (imagen y texto de un Recuerdo), 58 (líneas), 63 (brillo ligero), 95 (idioma rúnico), 123 y 171 (grupos), 309 (las lee con la mente).

| Versión | Archivo | Fecha | Estado |
|---|---|---|---|
| v1 · por generar | Hoja de efecto (REF-78): `ref-78-runas-hechizo-v1.png` | — | **Generar.** Sin personaje, sobre fondo gris oscuro neutro `#2A2C30`: a) un bloque completo de 9 grupos en columna, como en C20, con el grupo del Aspecto separado; b) seis glifos grandes, para fijar la escritura; c) tres pasos de la aparición; d) tres pasos de la disipación. **Carpeta:** `biblioteca/referencias-efectos/shadow-slave/` (fijada por el productor el 30 nov 2026; está en el mapa de `README.md`) |

**Atlas de poses de Luis.** Solo vale para pose, nunca para diseño:
- **L01-E02** y **L01-E05**: cabeza alzada y boca abierta, cuando lee su Aspecto y «perdió la compostura» [✓ Vol 01 pág. 12]. Con la cara de REF-03 o REF-72 y REF-20.
- **L13-G47** (plano subjetivo, «visión de Sunny»): el encuadre si storyboard quiere enseñar las runas desde sus ojos. **L13-G46** (plano detalle): el encuadre de un primer plano de los glifos.
- **No sirven ni como pose:** L12-O77 a O82 ni L13-G29 a G36. Su diseño es justo lo que este «No hacer» prohíbe, y su colocación (una ventana plana delante del cuerpo) también.
