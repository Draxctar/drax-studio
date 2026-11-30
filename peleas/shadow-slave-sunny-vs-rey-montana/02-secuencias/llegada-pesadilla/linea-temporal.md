# La llegada · Línea de tiempo y conjuntos por toma

*Shadow Slave*, de **Guiltythree**. La llegada de Sunny, del banco frente a la comisaría a la llegada al campamento: Vol 01 de LatamNovels, págs. 6–17 (cap. 1, cap. 2 y lo necesario del cap. 3). Todas las páginas son las del PDF del Vol 01.

- **Ficha:** `linea-temporal-llegada` · v1 · responsable **storyboard** · revisor **supervisor-calidad** (revisión 2, animática, junto con `fichas-llegada` y `atlas-revision-llegada`) · estado **pendiente**.
- **Todas las tarjetas (fichas por plano) de este archivo:** v1 · responsable storyboard · revisor supervisor-calidad · estado pendiente. Se citan por su conjunto (C01, C02…) y por su ID de plano.
- **Encargo de Luis:** poner cada imagen con su código en una línea de tiempo, en el orden del guion, para saber qué conjunto va en cada escena, qué fichas faltan y para que artista-prompts escriba un prompt profundo por conjunto. Las tomas son clips de unos 6 s que Luis genera uno a uno y el editor une.
- **Fuentes, por prioridad:**
  1. La novela: [`escena.md`](escena.md) (los 12 momentos), [`investigacion.md`](investigacion.md) §1 (los 38 momentos con cita y página).
  2. [`pelea.md`](../../01-guion/pelea.md): «Esqueleto (Guionista)» (puntos 0 y 1, N1–N5, D1, H0, H0b) y «Plano a plano» (`B0-P1`–`B0-P5`, `BL-P1`–`BL-P9`), con su lista de montaje.
  3. [`fichas.md`](fichas.md) y [`detalle-visual.md`](detalle-visual.md): fases, REF y luz por momento. Fichas de escenario: [`sueno-entrada`](../../../../biblioteca/escenarios/shadow-slave/sueno-entrada.md), [`camino-empedrado`](../../../../biblioteca/escenarios/shadow-slave/camino-empedrado.md), [`campamento-hoguera`](../../../../biblioteca/escenarios/shadow-slave/campamento-hoguera.md), [`mundo-real-sunny`](../../../../biblioteca/escenarios/shadow-slave/mundo-real-sunny.md).
  4. [`atlas-revision.md`](atlas-revision.md) (director-arte, 30 nov 2026): sus veredictos mandan sobre el atlas.
- **Marcas:** `[✓ pág. N]` lo dice la novela · `[◇]` diseño del estudio · **NUEVO** plano que no estaba en el storyboard v1 · **OPCIONAL** se puede quitar sin romper la historia · **CORREGIDO** plano del v1 que cambia para casar con la novela.

## Cómo se arma cada conjunto (reglas)

1. **Máximo 4 imágenes por toma** (límite de Higgsfield). Se adjuntan en el orden de la tarjeta.
2. **Imagen 1 = fotograma inicial** (`sunny-rey-<ID>-v1.png`), la imagen fija del plano. Se genera antes, con el prompt de imagen del plano. Es la convención de [`clips-video.md`](../../03-prompts/clips-video.md) y del piloto del bloque A.
3. **Imágenes 2 a 4 = REF aprobadas, marcadas DISEÑO.** La cara, el pelo, la ropa, el color y el fondo los manda siempre la REF de la ficha, nunca el atlas.
4. **Códigos del atlas = POSE** (pose, gesto, encuadre o lectura de un material). Por la regla 2 de `atlas-revision.md` **no se adjuntan**: van en el texto del prompt, sobre todo en el del fotograma inicial. Solo entran en las 4 imágenes cuando no hay otra forma de dar la pose. Entonces se recortan a la silueta y se marcan **POSE · silueta**. En toda la llegada solo pasa en C13.
5. **No se usan** L04 (salvo L04-P01) ni L13 (salvo los ángulos L13-G42 a G47), y nada que el director de arte haya descartado. Cada código de pose se cita con la fase de la ficha, y el plano se dibuja con la ropa de la REF.
6. **FX-01 (impact frame en blanco y negro) lo pone el editor.** En la llegada ningún golpe decide un giro: el latigazo lleva FX-02 (smear), como en el v1. Todo se genera en color.
7. **Filtro:** nada de sangre visible ni pies descalzos. Sunny y los prisioneros, de rodillas arriba o con los pies tapados por nieve o sombra. La sangre, como gotas de tinta oscura.
8. **No hay prompts aquí.** Los escribe artista-prompts, uno por conjunto, con esta tarjeta.

---

## A) Línea de tiempo general

Tiempo de montaje (lo que dura en el video), no el del clip generado: cada clip mide unos 6 s y el editor monta el tramo que se indica. Las tomas **OPCIONALES** no suman en el acumulado; si entran, se suman sus segundos.

| Escena | Págs. | Tomas (conjunto · ID) | Entra en | Dura | Acumulado |
|---|---|---|---|---|---|
| **1 · Mundo real** | 6–10 | C01 `B0-P1` · C02 `B0-P6` (OPCIONAL) · C03 `B0-P2` · C04 `B0-P3` (1/2) · C05 `B0-P3` (2/2) · C06 `B0-P4` · C07 `B0-P5` | 0:00 | 21 s (+3 s) | 0:21 |
| **2 · El sueño de entrada** (OPCIONAL entera: falta el sí del guionista) | 9–11 | C08 `BS-P1` · C09 `BS-P2` · C10 `BS-P3` · C11 `BS-P4` · C12 `BS-P5` · C13 `BS-P6` · C14 `BS-P7` | 0:21 | 30 s | 0:51 |
| **3 · La marcha** (hasta el latigazo y el regaño) | 11–14 | C15 `BL-P1` · C16 `BL-P2` · C17 `BL-P10` · C18 `BL-P3` · C19 `BL-P11` (OPC.) · C20 `BL-P4` · C21 `BL-P12` · C22 `BL-P13` (OPC.) · C23 `BL-P6` · C24 `BL-P5` · C25 `BL-P14` · C26 `BL-P15` · C27 `BL-P16` (OPC.) | 0:51 | 45 s (+12 s) | 1:36 |
| **4 · Anochecer y campamento** | 15–17 | C28 `BL-P17` (OPC.) · C29 `BL-P18` · C30 `BL-P7` · C31 `BL-P8` · C32 `BL-P9` | 1:36 | 17 s (+4 s) | **1:53** |

**Totales**
- **Con el sueño, sin opcionales:** 113 s (1:53) en montaje y 26 clips de 6 s (156 s generados). C07 no se genera.
- **Sin el sueño:** 83 s (1:23) y 19 clips (114 s generados). Si el sueño no entra, todo lo que va detrás adelanta 30 s.
- **Con todo:** 132 s (2:12) y 31 clips (186 s generados).
- **Antes:** en el storyboard v1, gancho y llegada sumaban 59 s (5 + 9 planos). La diferencia viene del sueño, de los momentos de la novela que el v1 no tenía (muñecas, tropiezo, espalda abierta, regaño, anochecer) y de partir B0-P3 en dos tomas. Lo decide la revisión 2.

### Orden por toma (cronológico, el de la novela)

| C | ID | Momento (pág.) | Monta | Entra en | 9:16 | Estado de imágenes |
|---|---|---|---|---|---|---|
| C01 | `B0-P1` | El banco y el café (6) | 3 s | 0:00 | V | Falta el vaso (sin REF) |
| C02 | `B0-P6` · NUEVO · OPC. | Se entrega; «Código Negro» (6–7) | 3 s | (+) | V | Faltan REF-73 y REF-75 |
| C03 | `B0-P2` · CORREGIDO | La puerta se abre y entra el policía viejo (7–8) | 4 s | 0:03 | — | Falta REF-74 (fondo) |
| C04 | `B0-P3` (1/2) | Revisa las correas y mira el reloj (8) | 4 s | 0:07 | V | Completo |
| C05 | `B0-P3` (2/2) | «No mueras» (9) | 4 s | 0:11 | V | Completo |
| C06 | `B0-P4` | Se duerme; la sala se oscurece (9) | 3 s | 0:15 | V | Completo |
| C07 | `B0-P5` | Negro; la voz del Hechizo, H0 (9–10) | 3 s | 0:18 | V | Lo hace el editor |
| C08 | `BS-P1` · NUEVO | La montaña bajo la luna (11) | 4 s | 0:21 | — | Completo |
| C09 | `BS-P2` · NUEVO | El camino: pared, abismo, viento (11) | 4 s | 0:25 | V | Completo |
| C10 | `BS-P3` · NUEVO | El tiempo al revés (11) | 5 s | 0:29 | — | Sin clip de SS-FX-10 |
| C11 | `BS-P4` · NUEVO | Los siglos; aparecen los huesos (11) | 4 s | 0:34 | — | Falta REF-76 |
| C12 | `BS-P5` · NUEVO | Los huesos, de cerca (11) | 3 s | 0:38 | V | Falta REF-76 |
| C13 | `BS-P6` · NUEVO | Los huesos se vuelven caravana (11) | 5 s | 0:41 | — | Falta REF-76 |
| C14 | `BS-P7` · NUEVO | El tiempo se para; H0b (11) | 5 s | 0:46 | — | Falta REF-77 |
| C15 | `BL-P1` · CORREGIDO | «Paso. Paso. Otro paso.» (11) | 4 s | 0:51 | V | Falta REF-77 |
| C16 | `BL-P2` · CORREGIDO | Entre el corpulento y Shifty (11) | 6 s | 0:55 | V | Faltan REF-72 y REF-77 |
| C17 | `BL-P10` · NUEVO | Los grilletes en las muñecas (11) | 3 s | 1:01 | V | Falta REF-72 |
| C18 | `BL-P3` · CORREGIDO | La cadena, docenas de esclavos (11) | 6 s | 1:04 | — | Completo |
| C19 | `BL-P11` · NUEVO · OPC. | Pasan los jinetes (11) | 4 s | (+) | V | Falta REF-77 |
| C20 | `BL-P4` | Las runas: Esclavo del Templo (12) | 6 s | 1:10 | V | Faltan REF-72 y una imagen de las runas |
| C21 | `BL-P12` · NUEVO | El tropiezo; el grito de Shifty (12) | 5 s | 1:16 | V | Falta REF-72 |
| C22 | `BL-P13` · NUEVO · OPC. | «La montaña lo matará»; Scholar (12–13) | 5 s | (+) | V | Completo |
| C23 | `BL-P6` · CORREGIDO | Héroe le ofrece la cantimplora a Sunny (13) | 4 s | 1:21 | V | Completo |
| C24 | `BL-P5` · CORREGIDO | El latigazo (13) | 3 s | 1:25 | V | Completo |
| C25 | `BL-P14` · NUEVO | La espalda abierta (13) | 3 s | 1:28 | V | Completo |
| C26 | `BL-P15` · NUEVO | El regaño del veterano (13–14) | 5 s | 1:31 | — | Falta REF-77 |
| C27 | `BL-P16` · NUEVO · OPC. | El juramento en silencio (14) | 3 s | (+) | V | Completo |
| C28 | `BL-P17` · NUEVO · OPC. | Tiran a los débiles al abismo (15) | 4 s | (+) | — | Falta REF-77 |
| C29 | `BL-P18` · NUEVO | Anochecer; fin del empedrado y las bayas (16–17) | 5 s | 1:36 | — | Falta REF-77 (momento C) |
| C30 | `BL-P7` · CORREGIDO | El campamento bajo la roca (16–17) | 5 s | 1:41 | — | Falta REF-12 v3 |
| C31 | `BL-P8` | Los ojos de Sunny (17) | 2 s | 1:46 | V | Falta REF-12 v3 |
| C32 | `BL-P9` · CORREGIDO | Reconoce el lugar de los huesos (17) | 4 s + 1 s | 1:48 | — | Faltan REF-76 y REF-12 v3 |

**Voz sobre la línea de tiempo** (textos en `pelea.md`, «Guion de voz final»): N1 sobre C01–C03 · D1 sobre C04–C05 (8 s, cabe justo) · H0 sobre C07 · el sueño sin narrador, H0b en C14 · N2 en C15 · N3 en C16 con cola sobre C17 · N4 de C18 a C20 («Inútil» al final de C20) · C21 a C29 sin narrador · N5 de C30 a C32. Ninguna voz cae sobre el latigazo (C24).

**IDs nuevos.** `BS` = sueño de entrada (cap. 2, pág. 11), un tramo nuevo entre `B0` y `BL`. `B0-P6` y `BL-P10` a `BL-P18` son planos nuevos que se numeran detrás de los del v1 para no mover los IDs que ya citan otros archivos. El orden de montaje lo da el número de conjunto, no el ID.

---

## B) Tarjetas por toma

Campos de cada tarjeta: momento y página · duración · acción · encuadre y cámara · personajes con fase e ID de ficha · luz y hora · paleta · efecto · sonido y voz · **conjunto** (orden de adjunto, DISEÑO o POSE) · pose del atlas (en texto) · qué se mueve en los 6 s · fotograma inicial y final · continuidad.

### Escena 1 · Mundo real (págs. 6–10)

#### C01 · `sunny-rey-B0-P1` · El banco y el café
- **Momento:** «Sunny estaba sentado en un banco oxidado frente a la comisaría», con un café de verdad [✓ pág. 6]. **Duración:** clip 6 s, se montan 3 s (0,5–3,5). **9:16:** V.
- **Acción:** Sunny, pálido y ojeroso, sostiene el vaso de café con las dos manos mientras los oficinistas pasan deprisa.
- **Encuadre y cámara:** plano medio, normal; fija con una deriva lateral muy lenta (P 2,5 % en edición). Ángulo de referencia: L13-G43, plano medio.
- **Personajes:** Sunny `SUNNY-F0` ([sunny](../../../../biblioteca/personajes/shadow-slave/sunny.md)). Transeúntes sin ficha, desenfocados y sin cara reconocible.
- **Luz y hora:** mañana, sol frío y bajo entre torres, sombras largas, aliento apenas visible, neblina ligera de micropolvo.
- **Paleta:** cemento `#8C8C8E`, óxido `#B5652E`, verde del banco `#4F6B57`; Sunny en gris pardo `#5A524C`.
- **Efecto:** ninguno.
- **Sonido y voz:** SS-SND-32 (ciudad por la mañana). N1 desde 0,5 s. Rótulo de crédito «Basado en *Shadow Slave*, de Guiltythree» de 0:00,5 a 0:06,5.
- **Conjunto:**
  1. `sunny-rey-B0-P1-v1.png` · fotograma inicial · DISEÑO · por generar
  2. REF-42 v3 · `SUNNY-F0` · DISEÑO
  3. REF-43 v1 · mundo real, A parque · DISEÑO
  4. (libre) · el vaso de café no tiene REF: va en el texto (vaso de papel blanco con tapa marrón y sin logotipo)
- **Pose del atlas:** ninguna. L09-V01 (banco y comisaría) y L13-G55 (taza) están **descartados**: banco de madera, fachada neoclásica, rótulo «POLICE» y taza de cerámica.
- **Qué se mueve en 6 s:** 0–2: vapor del café, Sunny quieto y encogido. 2–4: bebe un sorbo despacio, con los ojos cerrados. 4–6: dos oficinistas altos cruzan por delante desenfocados; Sunny baja el vaso. La cámara apenas deriva.
- **Fotograma inicial / final:** inicial sí; final no hace falta.
- **Continuidad:** abre el video. Sunny mira hacia la comisaría, a la derecha de cuadro, la dirección por la que entra en C02 o C03.

#### C02 · `sunny-rey-B0-P6` · Se entrega; «Código Negro» · NUEVO · OPCIONAL
- **Momento:** «Estoy aquí para entregarme como portador del Hechizo de la Pesadilla» · «¡Código Negro en el vestíbulo!» [✓ págs. 6–7]. **Duración:** clip 6 s, se montan 3 s. **9:16:** V.
- **Acción:** el oficial cansado pulsa el botón de alarma; la baliza roja empieza a girar y Sunny, delante del mostrador, ni se mueve.
- **Encuadre y cámara:** plano medio por encima del mostrador, normal, fija.
- **Personajes:** Sunny `SUNNY-F0`; oficial `OFICIAL-F1` ([oficial-vestibulo](../../../../biblioteca/personajes/shadow-slave/oficial-vestibulo.md)).
- **Luz y hora:** fluorescente blanca y plana; al pulsar, la baliza roja que gira (la única luz roja de la llegada).
- **Paleta:** acero `#4A5560`, fluorescente `#E8F0F2`, alarma `#C4332E`; policía azul noche `#1E2A3A`.
- **Efecto:** ninguno. **Sonido:** SS-SND-23 (alarma). **Voz:** ninguna en el guion.
- **Conjunto:**
  1. `sunny-rey-B0-P6-v1.png` · fotograma inicial · DISEÑO · por generar
  2. REF-75 · vestíbulo · DISEÑO · **por generar**
  3. REF-73 · `OFICIAL-F1` · DISEÑO · **por generar**
  4. REF-42 v3 · `SUNNY-F0` · DISEÑO
- **Pose del atlas:** L09-D01 (trampilla de torreta retraída en el techo; se lee «mal escondida»), L09-D02 (desplegada) y L09-D04 (panel de blindaje remachado). Solo la forma; el color cálido de la lámina no vale.
- **Qué se mueve en 6 s:** 0–2: el oficial mira a Sunny con fastidio. 2–3: pulsa el botón. 3–6: la baliza gira y barre de rojo las placas y la cara de Sunny, que sigue quieto.
- **Continuidad:** con C03, la alarma no baja al sótano: en la sala no hay luz roja.
- **Por qué es opcional:** el v1 no lo tenía y sin REF-73 ni REF-75 no se puede generar. Si no entra, se quitan las dos REF de la lista de pendientes.

#### C03 · `sunny-rey-B0-P2` · La puerta se abre · CORREGIDO
- **Momento:** lo atan a «una silla voluminosa que parecía una extraña mezcla entre una cama de hospital y un dispositivo de tortura», con policías armados junto a las paredes [✓ pág. 7]; «la puerta blindada se abrió y entró un policía de cabello gris» [✓ pág. 8]. **Duración:** clip 6 s, se montan 4 s. **9:16:** —.
- **Acción:** Sunny, atado a la cama médica reforzada; la puerta redonda de bóveda se abre al fondo y entra el policía viejo.
- **Encuadre y cámara:** general, picado, grúa lenta hacia abajo (G en edición). Ángulo: L13-G45, picado.
- **Personajes:** Sunny `SUNNY-F0` (correas); policía viejo `POLICIA-F1` ([policia-viejo](../../../../biblioteca/personajes/shadow-slave/policia-viejo.md)); policías con rifle `POLICIAS-F1` ([policias-sala-blindada](../../../../biblioteca/personajes/shadow-slave/policias-sala-blindada.md)), en penumbra junto a las paredes.
- **Luz y hora:** cenital dura sobre la silla, paredes en penumbra. **Sin luz roja.**
- **Paleta:** acero `#4A5560`, azul noche `#1E2A3A`, penumbra `#14181E`; colchoneta negra.
- **Efecto:** ninguno.
- **Sonido y voz:** SS-SND-33 (sala), SS-SND-30 (puerta de bóveda: **se abre**, no se cierra). Sin SS-SND-23. Cola de N1.
- **Conjunto:**
  1. `sunny-rey-B0-P2-v2.png` · fotograma inicial · DISEÑO · por generar (la v1 llevaba alarma roja y la puerta cerrándose)
  2. REF-44 v1 · sala blindada · DISEÑO · con nota: colchoneta negra, no gris claro; quitar el lavanda en edición
  3. REF-39 v1 · `POLICIA-F1` · DISEÑO
  4. REF-42 v3 · `SUNNY-F0` · DISEÑO
- **No cabe:** REF-74 (`POLICIAS-F1`, por generar). Van pequeños y en penumbra: entran por el fotograma inicial.
- **Pose del atlas:** L06-P03 (entra por la puerta acorazada abierta), L09-V04 (encuadre de la puerta abierta con el pasillo detrás; la puerta es redonda como en L10-O99 y REF-44, no rectangular), L04-P01 (rifle bajo, cañón al suelo, para los policías de fondo).
- **Qué se mueve en 6 s:** 0–2: la grúa baja sobre Sunny atado; el volante de la puerta gira. 2–4: la puerta redonda se abre hacia dentro. 4–6: el policía viejo cruza el umbral; los policías de las paredes no se mueven.
- **Fotograma inicial / final:** inicial sí; final opcional (`-final.png` con el policía ya dentro).
- **Continuidad:** el policía entra por la izquierda de cuadro y en C04 está junto a la silla, en el mismo lado.

#### C04 · `sunny-rey-B0-P3` (toma 1 de 2) · Las correas y el reloj
- **Momento:** «después de revisar las ataduras», «miró rápidamente su reloj de pulsera» [✓ pág. 8]. **Duración:** clip 6 s, se montan 4 s (primera mitad del plano de 8 s). **9:16:** V.
- **Acción:** el policía viejo, de rodillas junto a la silla, aprieta una correa, se incorpora y mira su reloj.
- **Encuadre y cámara:** plano medio que acaba en primer plano; normal; empuje lento (E1).
- **Personajes:** `POLICIA-F1`; Sunny `SUNNY-F0` en el borde de cuadro (muñeca con correa).
- **Luz y hora:** cenital dura; la cara del policía, medio en sombra.
- **Paleta:** azul noche `#1E2A3A`, acero `#4A5560`, penumbra `#14181E`.
- **Efecto:** ninguno.
- **Sonido y voz:** SS-SND-33; D1 entra a 0,3 s.
- **Conjunto:**
  1. `sunny-rey-B0-P3-v1.png` · fotograma inicial · DISEÑO · por generar
  2. REF-39 v1 · `POLICIA-F1` (con el reloj de eslabones de acero) · DISEÑO
  3. REF-44 v1 · sala blindada · DISEÑO
  4. REF-42 v3 · `SUNNY-F0` · DISEÑO
- **Pose del atlas:** L06-P01 (de rodillas junto a una silla), L06-P02 (mira el reloj), L06-E01 (ceño marcado); reloj L10-O86 y L10-O91 (esfera clara; la correa es la de REF-39, de acero, no de cuero). Sin chaleco, rifle, abrigo largo ni rótulo «POLICE».
- **Qué se mueve en 6 s:** 0–2: aprieta la correa de la muñeca de Sunny. 2–4: se levanta. 4–6: gira la muñeca y mira el reloj; la cámara empuja.
- **Continuidad:** sigue a C03 (ya dentro). Termina en primer plano, donde empieza C05.

#### C05 · `sunny-rey-B0-P3` (toma 2 de 2) · «No mueras»
- **Momento:** «si mueres, abrirás una puerta para que una Criatura de la Pesadilla aparezca en el mundo real» · «por favor, no mueras, Sunless» [✓ pág. 9]. **Duración:** clip 6 s, se montan 4 s. **9:16:** V.
- **Acción:** el policía se inclina hacia Sunny y le habla bajo.
- **Encuadre y cámara:** primer plano, normal, empuje lento (E1, continúa C04).
- **Personajes:** `POLICIA-F1`.
- **Luz y hora:** cenital dura; ojos gris acero.
- **Paleta:** igual que C04.
- **Sonido y voz:** SS-SND-33; segunda mitad de D1, con su cola de 0,3 s sobre C06.
- **Conjunto:**
  1. `sunny-rey-B0-P3b-v1.png` · fotograma inicial · DISEÑO · por generar
  2. REF-39 v1 · `POLICIA-F1` · DISEÑO
  3. REF-44 v1 · sala blindada · DISEÑO (solo el fondo desenfocado)
- **Pose del atlas:** L06-E03 (mirada lateral, boca cerrada) y L06-E06 (cara curtida, ojos severos).
- **Qué se mueve en 6 s:** 0–3: se inclina, la cara entra en la luz cenital. 3–6: habla bajo y despacio, sin gestos; parpadea una vez. La boca se mueve poco: la voz va en edición.
- **Continuidad:** mira hacia la derecha de cuadro, donde está Sunny en C06.

#### C06 · `sunny-rey-B0-P4` · Se duerme
- **Momento:** «La habitación blindada se volvía más oscura» · «Sunny finalmente cayó en un sueño profundo. Todo se volvió negro.» [✓ pág. 9]. **Duración:** clip 6 s, se montan 3 s. **9:16:** V.
- **Acción:** Sunny, atado, cierra los ojos; la luz se cierra desde los bordes del cuadro.
- **Encuadre y cámara:** primer plano, normal, fija; viñeta a negro en edición.
- **Personajes:** Sunny `SUNNY-F0`.
- **Luz y hora:** cenital dura que se apaga desde los bordes, sin rojo.
- **Paleta:** acero `#4A5560`, penumbra `#14181E`, piel muy pálida.
- **Efecto:** FX-09 a la inversa (los ojos se cierran).
- **Sonido y voz:** SS-SND-33 y SND-09 hacia 1 s. Cola de D1.
- **Conjunto:**
  1. `sunny-rey-B0-P4-v1.png` · fotograma inicial · DISEÑO · por generar
  2. REF-42 v3 · `SUNNY-F0` · DISEÑO
  3. REF-20 v1 · expresiones de Sunny · DISEÑO (solo la cara: los ojos y las ojeras)
  4. REF-44 v1 · sala blindada · DISEÑO
- **Pose del atlas:** L01-E04 (cabeza inclinada, ojos cerrados), solo el gesto; el pelo es negro, no castaño.
- **Qué se mueve en 6 s:** 0–2: lucha por mantener los ojos abiertos. 2–4: los párpados caen; la cabeza se ladea un poco. 4–6: la sala se oscurece desde los bordes hasta dejar solo la cara.
- **Continuidad:** termina casi en negro y enlaza con C07.

#### C07 · `sunny-rey-B0-P5` · Negro y la voz · lo hace el editor
- **Momento:** «una voz débilmente familiar resonó: [Aspirante. Bienvenido al Hechizo de la Pesadilla. Prepárate para tu Primera Prueba…]» [✓ págs. 9–10]. **Duración:** 3 s. **9:16:** V.
- **No se genera.** Negro total; H0 con SS-SND-22 A. Runas SS-FX-03 al 20 % (opcional), en plata fría `#CFDAE8`.
- **Conjunto:** ninguno.
- **Continuidad:** con el sueño, corte a C08. Sin el sueño, fundido desde negro a C15.

### Escena 2 · El sueño de entrada (pág. 11) · OPCIONAL

Toda la escena depende de que el guionista meta el sueño (`fichas.md`, «Pendiente», punto 3). Sin narrador: solo imagen, viento y cadenas. **Sunny no sale en cuadro:** es quien sueña ([sueno-entrada](../../../../biblioteca/escenarios/shadow-slave/sueno-entrada.md) §4). C10, C11, C13 y C14 se ruedan con la **misma cámara fija C2**, cuesta arriba, para que se lea como tiempo y no como cambio de lugar: pared y oeste a la derecha, abismo y este a la izquierda.

#### C08 · `sunny-rey-BS-P1` · La montaña bajo la luna · NUEVO
- **Momento:** «Sunny soñó con una montaña […] Una luna radiante bañaba sus laderas con una luz fantasmal y pálida» [✓ pág. 11]; más alta que las otras cumbres, corta el cielo nocturno con sus bordes afilados. **Duración:** clip 6 s, se montan 4 s. **9:16:** —.
- **Acción:** la montaña negra, sola, más alta que la cordillera, bajo la luna llena.
- **Encuadre y cámara:** gran plano general, ligeramente contrapicado (domina la montaña); acercamiento muy lento. Cámara C1 de `sueno-entrada`. Ángulo: L13-G42.
- **Personajes:** ninguno.
- **Luz y hora:** noche, luna radiante, luz «fantasmal y pálida» desde el lado del abismo.
- **Paleta:** luna `#CFDAE8`, nieve `#B9C6D6`, nieve en sombra `#5C6B80`, roca `#1A1C22`.
- **Efecto:** nieve que el viento arranca de las crestas.
- **Sonido:** SS-SND-01 A (viento que «grita con ira impotente»).
- **Conjunto:**
  1. `sunny-rey-BS-P1-v1.png` · fotograma inicial · DISEÑO · por generar
  2. REF-46 v1 · montaña negra, luna · DISEÑO · con nota (silueta fija: pico en cuerno y tres dientes)
- **Pose del atlas:** ninguna. L03-V01 y L12-O01 a O04 están descartados: montaña gris y parda, otra silueta, cielo azul.
- **Qué se mueve en 6 s:** 0–6: penachos de nieve que vuelan de las crestas, nubes bajas que corren entre los picos menores; la cámara se acerca muy despacio. La luna no se mueve.
- **Continuidad:** corte a C09; la luna queda arriba a la izquierda, como en C2.

#### C09 · `sunny-rey-BS-P2` · El camino · NUEVO
- **Momento:** restos de un viejo camino entre la nieve; a la derecha un acantilado vertical, a la izquierda «un silencioso mar negro de la nada»; el viento choca una y otra vez [✓ pág. 11]. **Duración:** clip 6 s, se montan 4 s. **9:16:** V.
- **Acción:** el camino vacío bajo la luna, azotado por el viento.
- **Encuadre y cámara:** general, cuesta arriba, a la altura de los ojos; **cámara C2 fija**. Es el encuadre de C10, C11, C13 y C14.
- **Luz y hora:** noche, luna desde el lado del abismo, pared en semisombra, sombras duras y azuladas.
- **Paleta:** igual que C08; losas `#5E6268`.
- **Efecto:** nieve horizontal.
- **Sonido:** SS-SND-01 A.
- **Conjunto:**
  1. `sunny-rey-BS-P2-v1.png` · fotograma inicial · DISEÑO · por generar
  2. REF-45 v5 · camino empedrado, de noche · DISEÑO (solo vale para el sueño)
- **Pose y encuadre del atlas:** L03-V03, L03-V04 y L03-D06 (cornisa sin pretil, pared a la derecha, caída a la izquierda); L12-O10 (abismo sin fondo a la vista); L03-D05 (nieve que el viento arrastra a ras de suelo). Solo la geometría: la roca es negra y el suelo son losas.
- **Qué se mueve en 6 s:** 0–6: la nieve cruza el cuadro de lado en ráfagas; nieve suelta que corre sobre las losas. Cámara fija.
- **Fotograma final:** este fotograma inicial sirve también de inicio de C10.
- **Continuidad:** se fija el encuadre C2 para las tomas siguientes.

#### C10 · `sunny-rey-BS-P3` · El tiempo al revés · NUEVO
- **Momento:** la luna cae tras el horizonte; el sol sale por el oeste, cruza el cielo y se pone por el este; los copos saltan del suelo a las nubes [✓ pág. 11]. **Duración:** clip 6 s, se montan 5 s. **9:16:** —.
- **Acción:** en el mismo encuadre, los días y las noches pasan al revés cada vez más rápido.
- **Encuadre y cámara:** C2, fija (no se mueve ni un píxel).
- **Luz y hora:** ciclos cada vez más rápidos. La luna se hunde por la izquierda; un sol pálido, sin calor, sale por la derecha sobre la cresta y se pone por la izquierda; al final, parpadeo gris. Todo cruza **de derecha a izquierda**.
- **Paleta:** sol `#E9E6DC`, día gris `#A7AEB5`, luna `#CFDAE8`.
- **Efecto:** **SS-FX-10** (tiempo al revés).
- **Sonido:** SS-SND-01 A, que se acelera hasta un zumbido (pendiente de sonido-voz).
- **Conjunto:**
  1. `sunny-rey-BS-P2-v1.png` · fotograma inicial (el mismo de C09) · DISEÑO
  2. `sunny-rey-BS-P3-final.png` · fotograma final, el camino de día gris · DISEÑO · por generar
  3. REF-45 v5 · camino · DISEÑO
  4. REF-47 v3 · montaña de día gris · DISEÑO (luz del día gris)
- **Pose del atlas:** ninguna.
- **Qué se mueve en 6 s:** 0–2: la luna baja hacia el abismo y los copos suben del suelo al cielo. 2–4: sale el sol por la derecha y cruza; primer ciclo de día y noche; las nubes corren hacia atrás. 4–6: los ciclos se aceleran hasta parpadear y la luz se queda en gris de día.
- **Continuidad:** termina en el fotograma final, que es el inicio de C11.

#### C11 · `sunny-rey-BS-P4` · Los siglos · NUEVO
- **Momento:** en un instante pasan cientos de años; la nieve retrocede, deja al descubierto el camino y aparecen huesos humanos esparcidos [✓ pág. 11]. **Duración:** clip 6 s, se montan 4 s. **9:16:** —.
- **Acción:** la nieve se retira del camino como una marea y deja las losas y los huesos al descubierto.
- **Encuadre y cámara:** C2, fija.
- **Luz y hora:** el parpadeo se queda en gris de día frío, sin sol directo.
- **Paleta:** día gris `#A7AEB5`, huesos `#A39E93`, losas `#5E6268`.
- **Efecto:** **SS-FX-11** (siglos en un instante).
- **Sonido:** viento que se apaga; pendiente de sonido-voz.
- **Conjunto:**
  1. `sunny-rey-BS-P3-final.png` · fotograma inicial (el final de C10) · DISEÑO
  2. `sunny-rey-BS-P4-final.png` · fotograma final con los huesos · DISEÑO · por generar
  3. REF-76 · fondo C3, huesos en el camino · DISEÑO · **por generar**
  4. REF-45 v5 · camino · DISEÑO
- **Pose del atlas:** L12-O06 (losas grandes e irregulares que asoman), solo como lectura del suelo.
- **Qué se mueve en 6 s:** 0–3: la nieve se encoge hacia los bordes del camino en oleadas rápidas. 3–6: asoman las losas y, entre ellas, costillas, cráneos y huesos largos, grises y limpios, medio hundidos; nunca amontonados.
- **Continuidad:** el final es el inicio de C13. C12 va en medio como inserto.

#### C12 · `sunny-rey-BS-P5` · Los huesos, de cerca · NUEVO
- **Momento:** «Escalofríos recorrieron la espalda de Sunny al notar huesos humanos esparcidos por el suelo» [✓ pág. 11]. **Duración:** clip 6 s, se montan 3 s. **9:16:** V.
- **Acción:** inserto a ras de las losas: huesos entre las piedras, sin cráneos de frente.
- **Encuadre y cámara:** detalle, a ras del suelo (cámara C3 de `sueno-entrada`); deslizamiento lateral muy lento. Ángulo: L13-G46.
- **Luz y hora:** gris de día frío.
- **Paleta:** huesos `#A39E93`, losas `#5E6268`.
- **Efecto:** ninguno.
- **Sonido:** un soplo de viento frío; el escalofrío es sonido, no imagen (Sunny no sale).
- **Conjunto:**
  1. `sunny-rey-BS-P5-v1.png` · fotograma inicial · DISEÑO · por generar
  2. REF-76 · huesos en el camino · DISEÑO · **por generar**
- **Pose del atlas:** L12-O06 (empedrado).
- **Qué se mueve en 6 s:** 0–6: polvo de escarcha que el viento arrastra entre los huesos; la cámara se desliza a ras.
- **Continuidad:** **esta imagen se reutiliza en C32** (el recuerdo en el campamento).

#### C13 · `sunny-rey-BS-P6` · Los huesos se vuelven caravana · NUEVO
- **Momento:** los huesos desaparecen y en su lugar aparece una caravana de esclavos «moviéndose hacia atrás montaña abajo en el estruendo de cadenas» [✓ pág. 11]. **Duración:** clip 6 s, se montan 5 s. **9:16:** —.
- **Acción:** los huesos se borran y la caravana fantasma baja hacia cámara caminando de espaldas, unida por la línea de la cadena.
- **Encuadre y cámara:** C2, fija.
- **Personajes:** caravana fantasma `PRISIONEROS-F0` ([esclavos-caravana](../../../../biblioteca/personajes/shadow-slave/esclavos-caravana.md)): siluetas planas y oscuras, sin caras, que se ven siempre de espaldas.
- **Luz y hora:** el mismo gris; siluetas sin color.
- **Paleta:** silueta `#1C1F26`, huesos `#A39E93`, día gris `#A7AEB5`.
- **Efecto:** **SS-FX-12** (huesos que se vuelven caravana).
- **Sonido:** estruendo de cadenas (SS-SND-02) que crece; pendiente de sonido-voz.
- **Conjunto:**
  1. `sunny-rey-BS-P4-final.png` · fotograma inicial (el final de C11) · DISEÑO
  2. REF-76 · huesos en el camino · DISEÑO · **por generar**
  3. REF-45 v5 · camino · DISEÑO
  4. **L10-O64 · POSE · silueta** (marcha encorvada, cabeza baja), recortada a silueta negra plana sin ropa ni cara. Es el único caso de la llegada: `PRISIONEROS-F0` es un efecto sin lámina y no hay otra forma de dar el paso.
- **Pose del atlas (en texto):** L10-O61 (marcha con la cadena baja), L11-P05 (paso encorvado).
- **Qué se mueve en 6 s:** 0–2: los huesos se desvanecen. 2–4: en el fondo del camino, arriba, aparecen las siluetas en fila, una tras otra. 4–6: bajan hacia cámara caminando hacia atrás; la cadena se balancea entre ellas.
- **Continuidad:** el último cuadro es el inicio de C14.

#### C14 · `sunny-rey-BS-P7` · El tiempo se para · NUEVO
- **Momento:** «El tiempo se ralentizó, se detuvo y luego reanudó su ritmo habitual», y la voz repite el mensaje [✓ pág. 11]. **Duración:** clip 6 s, se montan 5 s. **9:16:** —.
- **Acción:** la caravana fantasma frena, se queda quieta y recupera el color; la luz pasa a la de la marcha y la fila empieza a subir, de espaldas a cámara.
- **Encuadre y cámara:** C2, fija.
- **Personajes:** `PRISIONEROS-F0` → `PRISIONEROS-F1` (recuperan el color).
- **Luz y hora:** del gris a la **tarde avanzada encapotada**: cielo gris acero, sol tapado por la cresta, luz difusa sin sombras duras. Desde aquí ya no hay luna.
- **Paleta:** cielo `#7A828C`, nieve `#C3C9CF`, losas `#5E6268`; prisioneros `#4C4C50`, `#5E5145`, `#55594F`.
- **Efecto:** **SS-FX-13** (el tiempo se detiene).
- **Sonido y voz:** cadenas que frenan, 1 s de silencio y el viento que vuelve. H0b (SS-SND-22 A).
- **Conjunto:**
  1. `sunny-rey-BS-P7-v1.png` · fotograma inicial: siluetas quietas en el camino gris · DISEÑO · por generar
  2. REF-77 · camino de tarde encapotada · DISEÑO · **por generar**
  3. REF-38 v1 · `PRISIONEROS-F1` · DISEÑO
  4. REF-45 v5 · camino · DISEÑO (solo la planta; la luz la da REF-77)
- **Pose del atlas:** L10-O61 (marcha con la cadena baja).
- **Qué se mueve en 6 s:** 0–2: las siluetas frenan y se quedan quietas; la nieve queda suspendida en el aire. 2–3: quietud total. 3–6: la luz cambia, las figuras recuperan el color y echan a andar hacia arriba, alejándose; la nieve vuelve a caer de lado.
- **Continuidad:** corte a C15, ya en la marcha. La caravana sube; es la dirección de toda la escena 3.
- **Duda de guion:** la novela pone aquí «¿Qué… qué demonios es esto?» [✓ pág. 11]. No está en el guion; lo decide el guionista.

### Escena 3 · La marcha (págs. 11–14)

**Luz de toda la escena:** tarde avanzada, cielo encapotado gris acero, sol tapado por la cresta, luz fría y difusa que entra por el lado del abismo, pared más oscura, viento cortante, nieve horizontal, aliento visible ([camino-empedrado](../../../../biblioteca/escenarios/shadow-slave/camino-empedrado.md) §5, momento B). **No es de noche ni hay luna:** corrige BL-P1 a BL-P6 del v1. Paleta base: cielo `#7A828C`, nieve `#C3C9CF`, losas `#5E6268`. **Sunny va en `SUNNY-F1a`** (túnica entera) hasta el latigazo (C24); desde C25, `SUNNY-F1b`. Dirección de pantalla: en planos laterales la caravana va de izquierda a derecha.

#### C15 · `sunny-rey-BL-P1` · «Paso. Paso. Otro paso.» · CORREGIDO
- **Momento:** «Paso. Paso. Otro paso.»; los pies le sangran [✓ pág. 11]. **Duración:** clip 6 s, se montan 4 s. **9:16:** V.
- **Acción:** el espejo de imagen: unas gotas oscuras, como tinta, caen en la nieve pisada del camino y la cadena pasa arrastrándose por encima. Sin pies en cuadro.
- **Encuadre y cámara:** detalle, picado; respiración (E2 100→104 % en edición). Ángulo: L13-G46.
- **Personajes:** solo la cadena de `SUNNY-F1a`.
- **Luz y hora:** tarde encapotada (antes, en el v1, «luna fría»).
- **Paleta:** nieve `#C3C9CF`, losas `#5E6268`, hierro `#6E7A86`; gotas casi negras, nunca rojas.
- **Efecto:** ninguno.
- **Sonido y voz:** SS-SND-01 A, SS-SND-02, SND-17. N2 desde 0,5 s (entra en el fundido desde negro si no hay sueño).
- **Conjunto:**
  1. `sunny-rey-BL-P1-v2.png` · fotograma inicial · DISEÑO · por generar (v1 era de noche)
  2. REF-17 v1 · grilletes y cadena · DISEÑO
  3. REF-77 · camino de tarde · DISEÑO · **por generar** (mientras tanto, REF-45 v5 solo como planta, recortando el cielo)
- **Pose del atlas:** L03-D02 (nieve pisada), L12-O06 (losas entre la nieve).
- **Qué se mueve en 6 s:** 0–2: tres gotas oscuras caen en la nieve. 2–5: la cadena larga entra por un lado y se arrastra sobre las gotas, con escarcha en los eslabones. 5–6: la nieve de lado borra el borde de las gotas.
- **Continuidad:** la cadena va de izquierda a derecha, como la caravana en C16.

#### C16 · `sunny-rey-BL-P2` · Entre el corpulento y Shifty · CORREGIDO
- **Momento:** dolor sordo en los pies, tirita de frío, «Su túnica deshilachada era casi inútil contra el viento cortante»; delante, un hombre de hombros anchos y espalda ensangrentada; detrás, un tipo escurridizo de ojos rápidos que maldice en un idioma que Sunny no conoce, pero entiende [✓ pág. 11]. **Duración:** clip 6 s, se montan 6 s (el v1 tenía 7; N3 sigue 1 s sobre C17). **9:16:** V.
- **Acción:** Sunny camina encadenado, encogido de frío, entre el corpulento y Shifty, que murmura maldiciones.
- **Encuadre y cámara:** plano medio de rodillas arriba, lateral (C2: desde el lado del abismo, pared detrás); travelling lateral (P en edición; imagen ancha 21:9). Ángulo: L13-G43.
- **Personajes:** Sunny `SUNNY-F1a` ([sunny](../../../../biblioteca/personajes/shadow-slave/sunny.md)); corpulento `CORPULENTO-F1` ([esclavo-corpulento](../../../../biblioteca/personajes/shadow-slave/esclavo-corpulento.md)), ya con la espalda ensangrentada; Shifty `SHIFTY-F1` ([shifty](../../../../biblioteca/personajes/shadow-slave/shifty.md)).
- **Luz y hora:** tarde encapotada; aliento visible.
- **Paleta:** Sunny `#121218` y hierro `#6E7A86`, túnica gris ceniza `#4A4A50`; Shifty pardo barro `#6B5A45`; corpulento gris oscuro `#3F3F45`.
- **Efecto:** aliento visible.
- **Sonido y voz:** SS-SND-01 A, SS-SND-02, SND-17, SS-SND-04 (Shifty) de fondo. Cola de N2 y N3.
- **Conjunto:**
  1. `sunny-rey-BL-P2-v2.png` · fotograma inicial · DISEÑO · por generar (la v1 llevaba la túnica rasgada)
  2. REF-72 · `SUNNY-F1a` · DISEÑO · **por generar**. Mientras no exista, REF-03 solo si la espalda de Sunny no se ve (la ficha de Sunny lo permite así)
  3. REF-36 v5 · `CORPULENTO-F1` · DISEÑO
  4. REF-25 v1 · `SHIFTY-F1` · DISEÑO
- **No cabe:** REF-17 (va en el fotograma inicial) ni REF-77 (fondo del fotograma).
- **Pose del atlas:** Sunny L01-P01 (paso corto con el torso inclinado) y L01-P03 (marcha con una mano en el pecho); L10-O61 (marcha con la cadena baja). Shifty L07-E01 y L07-E04 (mirada de lado, ojos muy abiertos). Espalda del corpulento: L02-V03 y L02-D08 (dónde cae la sangre); el trazo lo manda REF-36. Sin botas, cinturón de cuerda ni capucha. Pendiente de Luis: L01-E08 (brazos cruzados de frío) como gesto alternativo.
- **Qué se mueve en 6 s:** 0–2: los tres avanzan al mismo paso medido; Sunny tirita y se encoge. 2–4: la cadena tira de sus muñecas a cada paso; Shifty mueve los labios y mira a todos lados. 4–6: una ráfaga de nieve los golpea de lado; Sunny agacha la cabeza.
- **Continuidad:** viene de C15 (la misma cadena, de izquierda a derecha). La túnica de Sunny, entera por detrás.

#### C17 · `sunny-rey-BL-P10` · Los grilletes en las muñecas · NUEVO
- **Momento:** «Lo que más le dolía eran las muñecas, maltratadas por los grilletes de hierro»; cada roce del metal helado le da una punzada [✓ pág. 11]. **Duración:** clip 6 s, se montan 3 s. **9:16:** V.
- **Acción:** detalle de las manos de Sunny: el grillete helado golpea la piel irritada a cada paso y los dedos se encogen.
- **Encuadre y cámara:** detalle, normal, fija con respiración. Ángulo: L13-G46.
- **Personajes:** manos de Sunny `SUNNY-F1a`.
- **Luz y hora:** tarde encapotada; escarcha en el hierro.
- **Paleta:** hierro `#6E7A86`, piel muy pálida y enrojecida en la muñeca; sin sangre.
- **Efecto:** ninguno.
- **Sonido y voz:** SS-SND-02 (clic del hierro contra el hueso), SND-17. Cola de N3.
- **Conjunto:**
  1. `sunny-rey-BL-P10-v1.png` · fotograma inicial · DISEÑO · por generar
  2. REF-17 v1 · grilletes y cadena (cerradura de caja, cadena corta de 45 cm) · DISEÑO
  3. REF-72 · `SUNNY-F1a` · DISEÑO · **por generar** (vale REF-03: las manos son iguales)
- **Pose del atlas:** L11-D01 (manos sujetas con grilletes) y L11-D02 (grillete, muñeca y cadena): cómo cuelgan las manos. Eslabones: L10-O25 a O29. El grillete es el de REF-17, no el de bisagra de la lámina.
- **Qué se mueve en 6 s:** 0–3: las manos se balancean con el paso y la cadena corta tintinea. 3–6: el grillete golpea la muñeca, los dedos se cierran y se abren despacio; la escarcha brilla.
- **Continuidad:** mismo lado y misma luz que C16.

#### C18 · `sunny-rey-BL-P3` · La cadena y los jinetes · CORREGIDO
- **Momento:** «una larga cadena que serpenteaba por el camino, con docenas y docenas de personas de ojos hundidos» [✓ pág. 11]; jinetes con armaduras antiguas [✓ pág. 11]; Héroe en su caballo blanco con lanza y el veterano a caballo [✓ pág. 13]. **Duración:** clip 6 s, se montan 6 s. **9:16:** —.
- **Acción:** la caravana entera sube la ladera de la montaña negra: el carro a la cabeza con sus bueyes, la cadena larga con docenas de esclavos, jinetes a los dos extremos.
- **Encuadre y cámara:** gran plano general, picado (domina la montaña); grúa lenta que sube (G). Cámara C3 de `camino-empedrado`. Ángulos: L13-G42 y L13-G45.
- **Personajes:** `PRISIONEROS-F1`, `SOLDADOS-F1` a caballo, `HEROE-F1` + `CABALLO-F1` (con la lanza: solo en el cap. 2), `VETERANO-F1`, `ERUDITO-F1`, Sunny `SUNNY-F1a`. Todos pequeños.
- **Luz y hora:** tarde encapotada; la montaña de día gris, oscurecida en color. Antes, en el v1, «luna brillante alta»: corregido.
- **Paleta:** cielo `#7A828C`, nieve `#C3C9CF`, roca `#1A1C22`; Imperio verde oliva `#423F35`; prisioneros grises y pardos.
- **Efecto:** nieve que vuela de las crestas.
- **Sonido y voz:** SS-SND-01 A, SS-SND-02, SS-SND-05. Cola de N3 y N4.
- **Conjunto:**
  1. `sunny-rey-BL-P3-v2.png` · fotograma inicial · DISEÑO · por generar (la v1 era de noche)
  2. REF-47 v3 · montaña negra de día gris · DISEÑO (oscurecida en color)
  3. REF-38 v1 · `PRISIONEROS-F1` · DISEÑO
  4. REF-37 v1 · `SOLDADOS-F1` · DISEÑO · con nota
- **No caben:** REF-07, REF-40, REF-35, REF-13, REF-41 y REF-57. A esta distancia el fotograma inicial los lleva; el prompt los nombra.
- **Pose del atlas:** L11-V01 (solo la idea de jinetes en los dos extremos: el carro jaula detrás y la armadura de placas de la lámina, no); L12-O58 a O61 (ciclo de paso del caballo); L12-O67 (jinete erguido); L11-P01 a P05 (marcha encorvada); L12-O13 (perfil del desnivel).
- **Qué se mueve en 6 s:** 0–6: la fila avanza al paso, cuesta arriba; los jinetes, al paso a su lado; la nieve vuela de las crestas; la grúa sube y deja ver más montaña.
- **Continuidad:** el carro va **a la cabeza**, tirado por bueyes, con la cadena principal sujeta a él [✓ págs. 16 y 29]. Nunca detrás ni tirado por los esclavos.

#### C19 · `sunny-rey-BL-P11` · Pasan los jinetes · NUEVO · OPCIONAL
- **Momento:** «jinetes armados con armaduras de estilo antiguo pasaban, lanzando miradas amenazantes» [✓ pág. 11]. **Duración:** clip 6 s, se montan 4 s. **9:16:** V.
- **Acción:** un jinete imperial pasa al paso, en primer término, por el lado del abismo y mira a los esclavos desde arriba.
- **Encuadre y cámara:** plano medio, contrapicado (domina el jinete); fija; el jinete cruza el cuadro.
- **Personajes:** `SOLDADOS-F1` a caballo ([soldados-imperiales](../../../../biblioteca/personajes/shadow-slave/soldados-imperiales.md)); `PRISIONEROS-F1` detrás.
- **Luz y hora:** tarde encapotada. **Paleta:** oliva `#423F35`, capucha de lana parda, caballos pardos.
- **Sonido:** SS-SND-05 (cascos y resoplido), SS-SND-02.
- **Conjunto:**
  1. `sunny-rey-BL-P11-v1.png` · fotograma inicial · DISEÑO · por generar
  2. REF-37 v1 · `SOLDADOS-F1` · DISEÑO
  3. REF-38 v1 · `PRISIONEROS-F1` · DISEÑO
  4. REF-77 · camino de tarde · DISEÑO · **por generar**
- **Pose del atlas:** L12-O67 y L12-O68 (jinete erguido e inclinado), L12-O58 a O61 (paso del caballo).
- **Qué se mueve en 6 s:** 0–6: el caballo entra al paso por un lado y sale por el otro; el jinete gira la cabeza hacia la fila; los esclavos bajan la mirada.
- **Continuidad:** el jinete va de derecha a izquierda, a contramano de la fila, y no se cruza con el eje de C16.

#### C20 · `sunny-rey-BL-P4` · Las runas
- **Momento:** se concentra en «estado», «yo mismo», «información»; «runas brillantes aparecieron en el aire frente a él», de un alfabeto que no conoce, pero entiende [✓ pág. 12]; su Aspecto, [Esclavo del Templo], «un miserable inútil»; pierde la compostura [✓ pág. 12]. **Duración:** clip 6 s, se montan 6 s (alargado en montaje). **9:16:** V.
- **Acción:** ojos de Sunny, que se concentra; las runas de plata fría aparecen en el aire delante de su cara; al leer su Aspecto, se le cae la cara.
- **Encuadre y cámara:** primer plano, normal; empuje lento (E1). Ojos antes del poder: el primer segundo, los ojos.
- **Personajes:** Sunny `SUNNY-F1a`.
- **Luz y hora:** tarde encapotada; plata tenue de las runas sobre la cara.
- **Paleta:** Hechizo plata fría `#CFDAE8`, Sunny `#121218`, cielo `#7A828C`. **Nada de azul de «Sistema»** (L12-O77 a O82 y L13-G29 a G36, descartados).
- **Efecto:** FX-09 (ojos, el primer segundo) y **SS-FX-03** (runas del Hechizo).
- **Sonido y voz:** SS-SND-01 A a -6 dB, SND-09 al principio. Final de N4: «Su Aspecto: Esclavo del Templo. // Inútil.», con 0,4 s de aire antes del corte.
- **Conjunto:**
  1. `sunny-rey-BL-P4-v2.png` · fotograma inicial · DISEÑO · por generar (v1 con la túnica de REF-03; aquí apenas se ve)
  2. REF-72 · `SUNNY-F1a` · DISEÑO · **por generar** (en primer plano vale REF-03)
  3. REF-20 v1 · expresiones de Sunny · DISEÑO
  4. (falta) imagen de referencia de las runas SS-FX-03: no existe (ver «Huecos»)
- **Pose del atlas:** L01-E02 y L01-E05 (cabeza alzada y boca abierta: pierde la compostura).
- **Qué se mueve en 6 s:** 0–1: los ojos se fijan en el aire. 1–3: las runas se encienden una a una, flotando. 3–5: las runas se ordenan en líneas; los ojos las leen. 5–6: la boca se abre y la cara se le cae.
- **Continuidad:** las runas solo las ve él: en C21 desaparecen.

#### C21 · `sunny-rey-BL-P12` · El tropiezo · NUEVO
- **Momento:** «perdió el ritmo de sus pasos y tropezó, tirando de la cadena»; el escurridizo le grita «¡Hijo de puta! ¡Mira por dónde andas!»; Sunny deshace las runas, «que solo eran visibles para él», y vuelve a tirar de la cadena sin querer [✓ pág. 12]. **Duración:** clip 6 s, se montan 5 s. **9:16:** V.
- **Acción:** Sunny tropieza, la cadena da un tirón, Shifty le grita detrás; Sunny apaga las runas con un gesto y recupera el paso.
- **Encuadre y cámara:** plano medio de rodillas arriba, normal; fija con una sacudida en el tirón. Ángulo: L13-G43.
- **Personajes:** Sunny `SUNNY-F1a`; Shifty `SHIFTY-F1`.
- **Luz y hora:** tarde encapotada; las últimas runas, en plata.
- **Paleta:** Sunny `#121218`, Shifty `#6B5A45`, Hechizo `#CFDAE8`.
- **Efecto:** SS-FX-03 que se apaga.
- **Sonido y voz:** SS-SND-02 (tirón de la cadena), SND-17, SS-SND-04 (el grito de Shifty). La línea no está en el guion (ver «Dudas»); mientras tanto va como murmullo sin subtítulo.
- **Conjunto:**
  1. `sunny-rey-BL-P12-v1.png` · fotograma inicial · DISEÑO · por generar
  2. REF-72 · `SUNNY-F1a` · DISEÑO · **por generar**
  3. REF-25 v1 · `SHIFTY-F1` · DISEÑO
  4. REF-64 v1 · expresiones de Shifty · DISEÑO
- **Pose del atlas:** L01-P05 y L10-O60 (caída sobre una rodilla, la mano al suelo), L11-P06 (de rodillas, manos apoyadas), solo hasta la rodilla: los pies, tapados por la nieve. Shifty: L07-E04 (ojos muy abiertos). Para el grito no hay código: lo da REF-64.
- **Qué se mueve en 6 s:** 0–2: Sunny pierde el paso y se va hacia delante. 2–3: la cadena se tensa con un tirón y Shifty se tambalea detrás. 3–5: Shifty le grita; Sunny barre las runas con la mano y se borran. 5–6: se levanta, recupera el paso y vuelve a dar un tirón sin querer.
- **Continuidad:** después de esto ya no hay runas en el aire.

#### C22 · `sunny-rey-BL-P13` · «La montaña lo matará» · NUEVO · OPCIONAL
- **Momento:** el corpulento: «El debilucho estará muerto al amanecer de todas formas. La montaña lo matará.» [✓ pág. 12]; Scholar, desde atrás: «¿No has visto las marcas en su piel? […] Un esclavo del templo» [✓ pág. 13]. **Duración:** clip 6 s, se montan 5 s. **9:16:** V.
- **Acción:** el corpulento habla sin girarse; Scholar, dos o tres puestos más atrás, alza la vista hacia Sunny.
- **Encuadre y cámara:** plano medio en profundidad, normal, fija.
- **Personajes:** `CORPULENTO-F1`, `ERUDITO-F1` ([erudito](../../../../biblioteca/personajes/shadow-slave/erudito.md)), Sunny `SUNNY-F1a` de espaldas (túnica entera).
- **Luz y hora:** tarde encapotada. **Paleta:** Scholar gris pizarra `#5A6470`; corpulento `#3F3F45`.
- **Sonido y voz:** SS-SND-01 A, SS-SND-02. Las dos líneas no están en el guion.
- **Conjunto:**
  1. `sunny-rey-BL-P13-v1.png` · fotograma inicial · DISEÑO · por generar
  2. REF-36 v5 · `CORPULENTO-F1` · DISEÑO
  3. REF-22 v1 · `ERUDITO-F1` · DISEÑO
  4. REF-63 v1 · expresiones de Scholar · DISEÑO
- **Pose del atlas:** L02-E04 (cabeza baja, mirada al suelo) y L02-E05 (dientes visibles). Para Scholar no hay ninguna: L13-V10 a P28 (gafas y libro) están descartados.
- **Qué se mueve en 6 s:** 0–3: el corpulento camina y habla sin volver la cabeza. 3–6: el foco pasa a Scholar, que levanta la vista hacia la nuca de Sunny.
- **Continuidad:** las marcas de la nuca no se ven aquí (no hay hoja de detalle).
- **Por qué es opcional:** no está en el guion. Prepara a Scholar y la idea del esclavo del templo, que vuelve en el altar.

#### C23 · `sunny-rey-BL-P6` · La cantimplora · CORREGIDO (va antes del látigo)
- **Momento:** «un joven soldado montado en un hermoso caballo blanco. Vestido con una simple coraza de cuero, armado con una lanza y una espada corta» le ofrece **a Sunny** su cantimplora [✓ pág. 13]. **Duración:** clip 6 s, se montan 4 s. **9:16:** V.
- **Acción:** Héroe se inclina desde la silla y le tiende la cantimplora a Sunny; Sunny alza las manos encadenadas.
- **Encuadre y cámara:** plano medio, normal (Héroe no domina: es amable), fija con respiración (E2).
- **Personajes:** `HEROE-F1` ([heroe](../../../../biblioteca/personajes/shadow-slave/heroe.md)) con lanza y espada corta; `CABALLO-F1` ([caballo-blanco-heroe](../../../../biblioteca/personajes/shadow-slave/caballo-blanco-heroe.md)); Sunny `SUNNY-F1a`.
- **Luz y hora:** tarde encapotada; el blanco del caballo apagado bajo el cielo gris.
- **Paleta:** Imperio oliva `#423F35`, coraza de cuero marrón, caballo blanco apagado; Sunny `#121218`.
- **Sonido:** SS-SND-05 (resoplido), SS-SND-02.
- **Conjunto:**
  1. `sunny-rey-BL-P6-v2.png` · fotograma inicial · DISEÑO · por generar (la v1 se la daba «a un esclavo», con luna)
  2. REF-07 v1 · `HEROE-F1` · DISEÑO
  3. REF-40 v1 · `CABALLO-F1` · DISEÑO
  4. REF-59 v1 · cantimploras · DISEÑO
- **No cabe:** REF-72 (Sunny va de espaldas o de perfil, en el fotograma inicial), REF-57 (lanza) ni REF-54 (espada).
- **Pose del atlas:** L12-O67 (jinete erguido sobre la montura), L05-P05 (solo el ángulo de la lanza vertical), L12-O58 a O61 (paso del caballo). Sin capa granate, armadura de placas, banderín azul ni pelo rubio.
- **Qué se mueve en 6 s:** 0–2: Héroe para el caballo junto a Sunny. 2–4: descuelga la cantimplora y se inclina. 4–6: se la tiende; Sunny levanta las manos encadenadas hacia ella.
- **Continuidad:** termina con las manos de Sunny a punto de tocarla: corte seco a C24.

#### C24 · `sunny-rey-BL-P5` · El latigazo · CORREGIDO
- **Momento:** «un látigo crujió en el aire»; «Otro soldado, este más viejo y más enojado, detuvo su caballo unos pasos atrás. El látigo que abrió la parte trasera de la túnica de Sunny […] le pertenecía» [✓ pág. 13]. **Duración:** clip 6 s, se montan 3 s (el golpe). **9:16:** V.
- **Acción:** el veterano, a caballo unos pasos detrás de Sunny, alza el látigo y lo descarga; el golpe cae fuera de cuadro.
- **Encuadre y cámara:** plano medio, **contrapicado (domina el veterano)**, fija; sacudida en el chasquido. Ángulo: L13-G44.
- **Personajes:** `VETERANO-F1` a caballo ([veterano-latigo](../../../../biblioteca/personajes/shadow-slave/veterano-latigo.md)), con su capa de piel (REF-06).
- **Luz y hora:** tarde encapotada, el cielo gris detrás del jinete (antes, «luna detrás»).
- **Paleta:** oliva `#423F35`, capa de piel pardo grisácea, cuero oscuro del látigo.
- **Efecto:** **FX-02** (smear) en el látigo. Sin FX-01: no es un golpe que decida un giro.
- **Sonido y voz:** SND-03 → SS-SND-03 (chasquido). Sin voz.
- **Conjunto:**
  1. `sunny-rey-BL-P5-v2.png` · fotograma inicial · DISEÑO · por generar
  2. REF-35 v1 · `VETERANO-F1` a caballo · DISEÑO
  3. REF-58 v3 · látigo del veterano · DISEÑO
  4. REF-06 v1 · capa de piel y botas · DISEÑO (es la que luego hereda Sunny)
- **Pose del atlas:** L08-P01 (látigo alzado sobre la cabeza; en el plano, a caballo); L10-O31 a O34 (fases del golpe en la mano, para el smear); L12-O28 a O32 (curvas del látigo); L08-D05 (trenzado y empuñadura); L08-E01 (ceño). Sin espuelas (L08-D07) ni capa de tela rota.
- **Qué se mueve en 6 s:** 0–2: el veterano para el caballo y alza el brazo. 2–3: el látigo dibuja la curva por encima de su cabeza. 3–4: lo descarga de arriba abajo, smear, chasquido y sacudida de cámara. 4–6: recoge el látigo; el caballo se agita.
- **Montaje:** el corte cae en el chasquido (3,0–4,0 s del clip).
- **Continuidad:** el golpe va de su derecha hacia la izquierda de cuadro, donde está Sunny en C25.

##### Sonido y voz · detalle (sonido-voz)
- **Ficha:** `sunny-rey-BL-P5` sonido · v1 · responsable **sonido-voz** · revisor **supervisor-calidad** (revisión 3, plano terminado en secuencia) · estado **pendiente**. Es el ejemplo que pidió Luis. Es **provisional** mientras la revisión 2 de esta línea de tiempo siga pendiente: si cambia el tramo montado, se ajustan los tiempos.
- **Qué dice la novela** [✓ Vol 01 pág. 13]: Sunny «estaba a punto de tomar la cantimplora cuando un látigo crujió en el aire, y de repente Sunny estaba en un mundo de dolor». El veterano «detuvo su caballo unos pasos atrás». **El golpe llega por sorpresa**: no hay aviso ni pausa antes. Después del golpe, Sunny tropieza, tira de la cadena y Shifty maldice; eso pasa en C25.
- **Corte de montaje:** el chasquido cae en el último cuadro del smear, hacia **3,4 s**. El cuadro manda, no el reloj. El editor corta a C25 dos cuadros después, hacia **3,5 s** (dentro de la ventana de 3,0 a 4,0 s de la tarjeta). El tramo montado va de 0,5 a 3,5 s (3 s). Si el editor mueve el corte, el chasquido se queda pegado al smear y el eco va detrás de él.
- **Volumen:** en dB respecto a la referencia del narrador (0 dB, -14 LUFS integrado; ver `pelea.md`, «Mezcla»). C24 no lleva narración, pero la referencia se mantiene para que el plano case con los de al lado.

| Seg. del clip | Pista | Qué se oye | ID | Vol. | Respecto al corte (3,5 s) |
|---|---|---|---|---|---|
| 0,0–6,0 | 6 · ambiente | Viento de la montaña, racheado; entra más por el lado del abismo [✓ pág. 11, 13: viento y frío; ◇ lado] | SS-SND-01 A | -12 dB; baja a -16 de 2,0 a 3,4 para dejar sitio al silbido | Antes y después: cruza el corte sin salto y sigue igual en C25 |
| 0,0–6,0 | 6 · ambiente | La cadena larga de la fila, que arrastra al ritmo de los pasos, de fondo | SS-SND-02 (arrastre) | -20 dB | Cruza el corte; en C25 pasa a primer plano (la cadena de Sunny) |
| 0,0–6,0 | 6 · ambiente | Pasos de la caravana en la nieve pisada, de fondo | SND-17 (pasos) | -22 dB | Cruza el corte |
| 0,0–1,5 | 5 · efectos | El veterano frena el caballo: los cascos raspan la losa nevada y se paran [✓ pág. 13] | SS-SND-05 · frena | -10 dB | Antes del corte (en el montaje, desde 0,5 s) |
| 1,5–2,0 | 5 · efectos | Resoplido corto del caballo; la capa de piel roza cuando alza el brazo | SS-SND-05 + SND-17 (capa) | -14 dB / -20 dB | Antes del corte |
| 2,0–3,0 | 5 · efectos | **Silbido** del látigo, que gira sobre su cabeza y sube de tono [◇] | SND-03 · látigo en vuelo | De -24 a -8 dB, en crescendo | Antes del corte: es la única anticipación del plano |
| 3,0–3,4 | 5 · efectos | La descarga: barrido rápido de arriba abajo | SND-03 | -6 dB | Antes del corte |
| **3,4** | 5 · efectos | **Chasquido**: seco, alto, sin cuerpo grave. Lo acompaña la sacudida de cámara [✓ pág. 13: «crujió en el aire»] | SS-SND-03 | **Pico -3 dBFS** (+3 dB sobre la referencia): lo más fuerte del conjunto. SND-02 (-1 dBTP) queda reservado a los FX-01 | Dos cuadros antes del corte: se oye sobre el smear de C24 |
| 3,45–5,0 | 5 · efectos | **Eco en el abismo**: dos rebotes rápidos y se pierde, abierto hacia el lado del abismo [◇] | SND-08 · corta · abismo | De -14 a -40 dB | **Cruza el corte** (L-cut): la cola suena sobre los primeros 1,5 s de C25, debajo de la reacción de Sunny |
| 3,5 | — | **CORTE a C25** | — | — | — |
| 3,5–6,0 | 5 · efectos | El látigo vuelve a la mano y roza la nieve | SS-SND-03 · recogido | -18 dB | Fuera del montaje: va en la pista de efectos por si el editor alarga el plano |
| 4,0–6,0 | 5 · efectos | El caballo se agita: patea y resopla | SS-SND-05 · se agita | -12 dB | Fuera del montaje (igual) |
| 0,0–6,0 | 4 · música | **T1 la montaña**, nivel **bajo**: cuerdas graves sostenidas (la tabla de BL, «Música por bloque») | T1 | -18 dB; -3 dB más de 2,0 a 3,4, y vuelve en 600 ms tras el chasquido | El chasquido no lleva acento musical: el golpe lo da el látigo solo. Cruza el corte sin cambiar |

- **Voces y respiración: ninguna.** Ninguna voz cae sobre el latigazo (línea de tiempo general). El veterano no gruñe ni respira al golpear [◇]: el golpe no le cuesta nada. Sunny está fuera de cuadro; su respiración entrecortada (SND-14) va en C25. Las pistas 1, 2 y 3 (narrador, diálogos y Hechizo) quedan vacías en este conjunto.
- **Silencio dramático: no aplica.** Este golpe no decide un giro (sin FX-01), así que no lleva SND-01. Además, la novela lo cuenta como sorpresa («de repente»), y un silencio delante lo anunciaría. El silbido de 2,0 a 3,0 s y la bajada de viento y música son la única preparación.
- **Lo que pasa justo después del golpe** [✓ pág. 13] va en el detalle de C25 (sonido-voz), no aquí: el tirón de la cadena de Sunny al tropezar (SS-SND-02, tirón) y la maldición de Shifty (SS-SND-04), hacia 0,3 s de C25, sobre la cola del eco.
- **Móvil:** el chasquido y el silbido son medios y agudos, y se oyen en el altavoz de un teléfono sin capa extra. No hay graves en este conjunto.
- **Pistas separadas** (`produccion/flujo.md`, Entrega): 4 · música (T1), 5 · efectos (caballo, látigo, eco), 6 · ambiente (viento, cadenas, pasos). El audio que genere el modelo de video sirve solo de guía: en la mezcla final cada ID sale de su propia pista.
- **Audio cues for video model:** strong gusting mountain wind; faint iron chains dragging and footsteps crunching in snow in the background; a horse reined to a halt on stone with a short snort; a leather whip whirls overhead with a rising airy whistle, then one loud sharp whip crack at about 3.4 s with a camera shake, followed by a short echo fading into a deep chasm; afterwards the horse stamps restlessly. No music, no speech, no voices.

#### C25 · `sunny-rey-BL-P14` · La espalda abierta · NUEVO
- **Momento:** el látigo «abrió la parte trasera de la túnica de Sunny e hizo brotar sangre» [✓ pág. 13]. **Duración:** clip 6 s, se montan 3 s. **9:16:** V.
- **Acción:** Sunny, de espaldas, se encoge; la túnica queda abierta en diagonal; la cantimplora se aleja del cuadro.
- **Encuadre y cámara:** plano medio de espaldas, normal, fija.
- **Personajes:** Sunny **cambia de fase**: `SUNNY-F1a` → `SUNNY-F1b` (la primera vez que vale REF-03).
- **Luz y hora:** tarde encapotada.
- **Paleta:** túnica gris ceniza `#4A4A50`; el rasgón, con manchas como tinta oscura, nunca rojo.
- **Efecto:** ninguno.
- **Sonido:** SND-17 (tela rota), SS-SND-02; respiración entrecortada de Sunny.
- **Conjunto:**
  1. `sunny-rey-BL-P14-v1.png` · fotograma inicial, ya con el rasgón · DISEÑO · por generar
  2. REF-03 v1 · `SUNNY-F1b` · DISEÑO
  3. REF-20 v1 · expresiones de Sunny · DISEÑO (perfil de dolor contenido)
- **Pose del atlas:** L01-E07 (ojos cerrados, hombros elevados), solo el gesto.
- **Qué se mueve en 6 s:** 0–2: los hombros se le suben de golpe. 2–4: la túnica se abre despacio por el rasgón con el viento. 4–6: la mano de Héroe con la cantimplora sale de cuadro por arriba.
- **Continuidad:** desde aquí y hasta el final de la llegada, Sunny va en `SUNNY-F1b`. El rasgón va del hombro derecho a la cintura izquierda.

#### C26 · `sunny-rey-BL-P15` · El regaño · NUEVO
- **Momento:** el veterano regaña a Héroe de cerca: «Estos esclavos no son tus amigos. ¿Entendido? Ni siquiera son personas.»; Héroe guarda la cantimplora; el veterano hace restallar el látigo en el aire y pasa [✓ págs. 13–14]. **Duración:** clip 6 s, se montan 5 s. **9:16:** —.
- **Acción:** los dos jinetes, cara a cara; el veterano señala la fila, Héroe guarda la cantimplora en silencio; el veterano restalla el látigo y sigue.
- **Encuadre y cámara:** plano general corto (el general después de la ráfaga del látigo): los dos jinetes, Sunny encogido y la fila; normal; fija.
- **Personajes:** `VETERANO-F1`, `HEROE-F1` + `CABALLO-F1`, Sunny `SUNNY-F1b`, `PRISIONEROS-F1`.
- **Luz y hora:** tarde encapotada. **Paleta:** oliva `#423F35`; caballo blanco y caballo pardo oscuro.
- **Sonido y voz:** SS-SND-05, SS-SND-03 (restallido en el aire). El regaño no está en el guion: hoy va de fondo sin subtítulo (`pelea.md`, «Casting y tono de voz», «Fondo»).
- **Conjunto:**
  1. `sunny-rey-BL-P15-v1.png` · fotograma inicial · DISEÑO · por generar
  2. REF-35 v1 · `VETERANO-F1` · DISEÑO
  3. REF-07 v1 · `HEROE-F1` · DISEÑO
  4. REF-40 v1 · `CABALLO-F1` · DISEÑO
- **No cabe:** REF-03 ni REF-77 (los lleva el fotograma inicial).
- **Pose del atlas:** L08-P03 (brazo que señala) y L08-E02 (boca muy abierta, ceño marcado) para el regaño; L08-P04 (látigo recogido) para el restallido; L08-E06 (mirada baja con ceño).
- **Qué se mueve en 6 s:** 0–3: el veterano habla y señala la fila. 3–4: Héroe cuelga la cantimplora. 4–6: el veterano restalla el látigo en el aire y arranca al paso.
- **Continuidad:** el veterano sale por el borde por el que entró en C24.

#### C27 · `sunny-rey-BL-P16` · El juramento · NUEVO · OPCIONAL
- **Momento:** «No sé cómo, pero veré cómo mueres primero. […] Y a ti, segundo.» [✓ pág. 14]. **Duración:** clip 6 s, se montan 3 s. **9:16:** V.
- **Acción:** primer plano de Sunny, que mira a los dos jinetes alejarse.
- **Encuadre y cámara:** primer plano, normal, empuje lento.
- **Personajes:** `SUNNY-F1b`.
- **Luz y hora:** tarde encapotada. **Paleta:** Sunny `#121218`.
- **Efecto:** FX-09 (ojos antes de la idea), suave.
- **Sonido:** SND-09; viento.
- **Conjunto:**
  1. `sunny-rey-BL-P16-v1.png` · fotograma inicial · DISEÑO · por generar
  2. REF-03 v1 · `SUNNY-F1b` · DISEÑO
  3. REF-20 v1 · expresiones de Sunny · DISEÑO
- **Pose del atlas:** L01-E06 (cabeza baja, mirada al frente: desconfiado).
- **Qué se mueve en 6 s:** 0–6: la mirada sigue a los jinetes; la mandíbula se aprieta; el viento le mueve el pelo.
- **Por qué es opcional:** el juramento no está en el guion. Prepara la muerte del veterano (cap. 8) y la de Héroe (cap. 14).

### Escena 4 · Anochecer y campamento (págs. 15–17)

#### C28 · `sunny-rey-BL-P17` · Los que no pueden andar · NUEVO · OPCIONAL
- **Momento:** los que ya no pueden andar «fueron retirados de la cadena y arrojados sin ceremonia fuera del camino, hacia el abismo» [✓ pág. 15]. **Duración:** clip 6 s, se montan 4 s. **9:16:** —.
- **Acción:** de lejos, dos soldados sueltan a un esclavo caído; la caída, fuera de cuadro.
- **Encuadre y cámara:** general, picado, fija. La muerte no se ve.
- **Personajes:** `SOLDADOS-F1` a pie, `PRISIONEROS-F1`.
- **Luz y hora:** tarde que se apaga. **Paleta:** cielo `#7A828C` hacia `#3E4756`.
- **Sonido:** viento; ningún grito.
- **Conjunto:**
  1. `sunny-rey-BL-P17-v1.png` · fotograma inicial · DISEÑO · por generar
  2. REF-77 · camino de tarde · DISEÑO · **por generar**
  3. REF-38 v1 · `PRISIONEROS-F1` · DISEÑO
  4. REF-37 v1 · `SOLDADOS-F1` · DISEÑO
- **Pose del atlas:** L11-P06 a P10 (caídas de rodillas, cabeza muy baja), L10-O60.
- **Qué se mueve en 6 s:** 0–3: un esclavo cae de rodillas y no se levanta. 3–6: los soldados lo sueltan de la cadena y lo arrastran hacia el borde; corte antes del borde.
- **Por qué es opcional:** es duro y no está en el guion. N3 ya cuenta que Sunny no llegará a los diecisiete.

#### C29 · `sunny-rey-BL-P18` · Anochecer; el fin del empedrado · NUEVO
- **Momento:** el sol se esconde detrás de la montaña [✓ pág. 16]; las losas se acaban donde empiezan «las rocas afiladas»; bayas rojas «agrupándose aquí y allá a lo largo del camino» [✓ pág. 17]. **Duración:** clip 6 s, se montan 5 s. **9:16:** —.
- **Acción:** la fila sale del empedrado a las rocas mientras la luz se apaga; al pie de la pared, matas de bayas rojas sobre la nieve.
- **Encuadre y cámara:** general, cuesta arriba (C1 de `camino-empedrado`: pared a la derecha, abismo a la izquierda), normal; fija con respiración.
- **Personajes:** `PRISIONEROS-F1`, Sunny `SUNNY-F1b` pequeño en la fila, `SOLDADOS-F1`.
- **Luz y hora:** **anochecer** (momento C): gris azulado que se apaga, sin colores de puesta de sol.
- **Paleta:** `#3E4756`; bayas `#B3122E` (el único rojo saturado).
- **Efecto:** ninguno.
- **Sonido:** SS-SND-01 A, que se va calmando; SS-SND-02.
- **Conjunto:**
  1. `sunny-rey-BL-P18-v1.png` · fotograma inicial · DISEÑO · por generar
  2. REF-77 · camino, momento C anochecer · DISEÑO · **por generar** (no hay REF del anochecer: ver «Fichas que faltan»)
  3. REF-60 v1 · bayas rojas · DISEÑO · con nota
  4. REF-38 v1 · `PRISIONEROS-F1` · DISEÑO
- **Pose del atlas:** L12-O05 (composición del suelo: losas con nieve en las juntas), L11-P05 y L10-O64 (marcha encorvada, cansada). Variante a comprobar en la pág. 17: Shifty a cuatro patas hacia las bayas (L07-P04, REF-25).
- **Qué se mueve en 6 s:** 0–6: la luz baja poco a poco; la fila pasa de las losas a las rocas afiladas; el viento sacude las matas de bayas; la cámara no se mueve.
- **Continuidad:** las bayas quedan a la izquierda del final del empedrado, como en C1 del campamento. Corte a la hoguera.

#### C30 · `sunny-rey-BL-P7` · El campamento · CORREGIDO
- **Momento:** acampan bajo la roca saliente con una gran hoguera; los esclavos se dejan caer en círculo; Sunny, de los débiles, queda por fuera [✓ págs. 16–17]. **Duración:** clip 6 s, se montan 5 s. **9:16:** —.
- **Acción:** la gran hoguera bajo la roca; los esclavos caen al suelo en círculo; Sunny, en el borde, al frío.
- **Encuadre y cámara:** general, normal, fija con respiración (E2). Cámara C1 de `campamento-hoguera`.
- **Personajes:** `SUNNY-F1b`, `PRISIONEROS-F1`, `SOLDADOS-F1` a pie, el carro al fondo.
- **Luz y hora:** noche **sin luna**: la hoguera es la única luz cálida; los bordes, en el resplandor gris azulado de la nieve.
- **Paleta:** fuego `#E8742A`, brasas `#FF9A3C`, resplandor de la nieve `#3A4658`, cielo y abismo `#07080B`, roca `#1A1C22`.
- **Efecto:** chispas de la hoguera.
- **Sonido y voz:** SS-SND-06, SS-SND-01 B, SS-SND-02. N5 (inicio).
- **Conjunto:**
  1. `sunny-rey-BL-P7-v2.png` · fotograma inicial · DISEÑO · por generar
  2. REF-12 v3 · campamento sin luna · DISEÑO · **por generar** (la v2, solo como planta, recortando la luna)
  3. REF-03 v1 · `SUNNY-F1b` · DISEÑO
  4. REF-38 v1 · `PRISIONEROS-F1` · DISEÑO
- **Pose del atlas:** L02-P05 (de rodillas, manos al suelo: caen al acampar), L11-P06 y L11-P07 (caídas), L11-E01 a E05 (caras de fondo, dentro de la gama de REF-38).
- **Qué se mueve en 6 s:** 0–6: llamas y chispas; los esclavos se dejan caer junto al fuego uno tras otro; Sunny se sienta en el borde, de espaldas a la oscuridad, y se abraza las rodillas.
- **Continuidad:** es la plataforma del ataque del bloque A: los mismos ejes (C1 hacia la pared).

#### C31 · `sunny-rey-BL-P8` · Los ojos
- **Momento:** «finalmente reconoció el lugar del campamento» [✓ pág. 17]. **Duración:** clip 6 s, se montan 2 s. **9:16:** V.
- **Acción:** los ojos de Sunny se abren del todo: reconoce el sitio.
- **Encuadre y cámara:** primer plano extremo, normal; empuje rápido (E3).
- **Personajes:** `SUNNY-F1b`.
- **Luz y hora:** naranja de la hoguera en los ojos.
- **Paleta:** fuego `#E8742A` sobre ojos gris casi negro.
- **Efecto:** **FX-09**.
- **Sonido y voz:** SS-SND-06, SS-SND-01 B, SND-09 (antes de la voz). N5.
- **Conjunto:**
  1. `sunny-rey-BL-P8-v2.png` · fotograma inicial · DISEÑO · por generar
  2. REF-20 v1 · expresiones de Sunny · DISEÑO
  3. REF-03 v1 · `SUNNY-F1b` · DISEÑO
- **Pose del atlas:** ninguna (ángulo L13-G46).
- **Qué se mueve en 6 s:** 0–3: mirada perdida en el fuego. 3–5: los ojos se abren y se mueven hacia el suelo de la plataforma. 5–6: quietos.
- **Continuidad:** mira al suelo, donde aparecen los huesos en C32.

#### C32 · `sunny-rey-BL-P9` · Los huesos de su sueño · CORREGIDO
- **Momento:** «reconoció el lugar del campamento como el lugar donde, en su visión al comienzo de la Pesadilla, los huesos de los esclavos estaban enterrados bajo la nieve» [✓ pág. 17]. **No es una visión nueva: es un recuerdo.** **Duración:** clip 6 s, se montan 4 s + 1 s de pausa. **9:16:** —.
- **Acción:** sobre el suelo del campamento se funde la imagen de los huesos bajo la nieve, desaturada y sin fuego.
- **Encuadre y cámara:** general, picado, fija.
- **Luz y hora:** frío y desaturado, sin fuego.
- **Paleta:** visión desaturada `#8E959C`, huesos `#A39E93`.
- **Efecto:** fundido cruzado de 12 fotogramas que desatura (editor).
- **Sonido y voz:** SS-SND-01 D (viento quieto). Final de N5 y 1 s de pausa.
- **Conjunto:**
  1. `sunny-rey-BL-P9-v2.png` · fotograma inicial: la plataforma del campamento con los huesos bajo la nieve · DISEÑO · por generar
  2. REF-76 · huesos · DISEÑO · **por generar** (si entra el sueño, reutilizar también `sunny-rey-BS-P5-v1.png`)
  3. REF-12 v3 · campamento · DISEÑO · **por generar**
- **Pose del atlas:** ninguna (ángulo L13-G45).
- **Qué se mueve en 6 s:** 0–6: la nieve se mueve apenas sobre los huesos. Casi fija: puede ir como imagen fija con el movimiento en edición.
- **Continuidad:** cierra la llegada y abre el bloque A (`BA-P1`), en el mismo sitio.

---

## C) Tabla inversa por código

### REF aprobadas y por generar

| REF | Qué | Tomas |
|---|---|---|
| REF-03 v1 | `SUNNY-F1b` | C25, C27, C30, C31 · interina de REF-72 (sin espalda a la vista) en C16, C17, C20 |
| REF-06 v1 | Capa de piel y botas | C24 |
| REF-07 v1 | `HEROE-F1` | C23, C26 |
| REF-17 v1 | Grilletes y cadena | C15, C17 |
| REF-20 v1 | Expresiones de Sunny | C06, C20, C25, C27, C31 |
| REF-22 v1 | `ERUDITO-F1` | C22 |
| REF-25 v1 | `SHIFTY-F1` | C16, C21 (C29, variante) |
| REF-35 v1 | `VETERANO-F1` a caballo | C24, C26 |
| REF-36 v5 | `CORPULENTO-F1` | C16, C22 |
| REF-37 v1 | `SOLDADOS-F1` | C18, C19, C28 |
| REF-38 v1 | `PRISIONEROS-F1` | C14, C18, C19, C28, C29, C30 |
| REF-39 v1 | `POLICIA-F1` | C03, C04, C05 |
| REF-40 v1 | `CABALLO-F1` | C23, C26 |
| REF-42 v3 | `SUNNY-F0` | C01, C02, C03, C04, C06 |
| REF-43 v1 | Parque | C01 |
| REF-44 v1 | Sala blindada | C03, C04, C05, C06 |
| REF-45 v5 | Camino de noche (sueño) | C09, C10, C11, C13, C14 · solo planta en C15 |
| REF-46 v1 | Montaña con luna | C08 |
| REF-47 v3 | Montaña de día gris | C10, C18 |
| REF-58 v3 | Látigo | C24 |
| REF-59 v1 | Cantimploras | C23 |
| REF-60 v1 | Bayas | C29 |
| REF-63 v1 | Expresiones de Scholar | C22 |
| REF-64 v1 | Expresiones de Shifty | C21 |
| REF-12 v3 · **por generar** | Campamento sin luna | C30, C32 (C31 por fondo) |
| REF-72 · **por generar** | `SUNNY-F1a` | C16, C17, C20, C21 |
| REF-73 · **por generar** | `OFICIAL-F1` | C02 |
| REF-74 · **por generar** | `POLICIAS-F1` | C03 (no cabe; va en el fotograma) |
| REF-75 · **por generar** | Vestíbulo | C02 |
| REF-76 · **por generar** | Huesos en el camino | C11, C12, C13, C32 |
| REF-77 · **por generar** | Camino de tarde (y anochecer) | C14, C15, C19, C28, C29 (fondo del fotograma en C16 a C27) |

Las aprobadas que no salen en la llegada aunque la ficha las cita: REF-13 (carro), REF-41 (bueyes), REF-54 (espada), REF-57 (lanza). Van pequeñas en C18 y C23 y las lleva el fotograma inicial; si artista-prompts necesita una de ellas, sustituye a la de menor prioridad de esa tarjeta.

### Códigos del atlas usados (todos POSE; C13 es la única silueta adjunta)

| Código | Qué | Tomas |
|---|---|---|
| L01-P01 · L01-P03 | Paso corto encogido; mano en el pecho | C16 |
| L01-P05 | De rodillas, apoyado en las manos | C21 |
| L01-E02 · L01-E05 | Cabeza alzada, boca abierta | C20 |
| L01-E04 | Cabeza inclinada, ojos cerrados | C06 |
| L01-E06 | Cabeza baja, mirada al frente | C27 |
| L01-E07 | Ojos cerrados, hombros elevados | C25 |
| L02-V03 · L02-D08 | Espalda ensangrentada (dónde cae) | C16 |
| L02-E04 · L02-E05 | Cabeza baja; dientes visibles | C22 |
| L02-P05 | De rodillas, manos en el suelo | C30 |
| L03-V03 · L03-V04 · L03-D06 | Cornisa, pared, borde | C09, C10 |
| L03-D02 | Nieve pisada | C15 |
| L03-D05 | Nieve arrastrada | C09 |
| L04-P01 | Rifle bajo | C03 |
| L05-P05 | Lanza vertical (solo el ángulo) | C23 |
| L06-P01 · L06-P02 | De rodillas junto a la silla; mira el reloj | C04 |
| L06-P03 | Entra por la puerta acorazada | C03 |
| L06-E01 | Ceño marcado | C04 |
| L06-E03 · L06-E06 | Cara curtida, ojos severos | C05 |
| L07-E01 · L07-E04 | Ojos rápidos | C16, C21 (E04) |
| L07-P04 | A cuatro patas (variante a comprobar) | C29 |
| L08-P01 | Látigo alzado | C24 |
| L08-P03 · L08-E02 | Señala; boca abierta | C26 |
| L08-P04 · L08-E06 | Látigo recogido; ceño | C26 |
| L08-E01 · L08-D05 | Ceño; trenzado del látigo | C24 |
| L09-D01 · L09-D02 · L09-D04 | Torretas del techo; blindaje | C02 |
| L09-V04 | Puerta acorazada abierta (encuadre) | C03 |
| L10-O25 a O29 | Eslabones | C17 |
| L10-O31 a O34 | Látigo en la mano | C24 |
| L10-O60 | Arrodillada, mano en el suelo | C21, C28 |
| L10-O61 | Marcha con la cadena baja | C13, C14, C16 |
| L10-O64 | Marcha encorvada | **C13 (POSE · silueta, adjunta)**, C29 |
| L10-O86 · L10-O91 | Reloj y esfera | C04 |
| L10-O99 | Puerta circular | C03 |
| L11-V01 | Jinetes en los dos extremos (solo la idea) | C18 |
| L11-P01 a P05 | Marcha encorvada | C13 (P05), C18, C29 (P05) |
| L11-P06 · L11-P07 | Caídas de rodillas | C21 (P06), C28, C30 |
| L11-P08 a P10 | Caídas | C28 |
| L11-E01 a E05 | Caras de fondo | C30 |
| L11-D01 · L11-D02 | Manos con grilletes | C17 |
| L12-O05 | Composición del suelo | C16, C29 |
| L12-O06 | Detalle del empedrado | C11, C12, C15 |
| L12-O10 | Abismo | C09 |
| L12-O13 | Perfil del desnivel | C18 |
| L12-O28 a O32 | Curvas del látigo | C24 |
| L12-O58 a O61 | Paso del caballo | C18, C19, C23 |
| L12-O67 | Jinete erguido | C18, C19, C23 |
| L12-O68 | Jinete inclinado | C19 |
| L13-G42 | Plano general | C08, C18 |
| L13-G43 | Plano medio | C01, C16, C21 |
| L13-G44 | Contrapicado | C24 |
| L13-G45 | Picado | C03, C18, C32 |
| L13-G46 | Plano detalle | C12, C15, C17, C31 |

**Pendientes de Luis, no usados todavía:** L01-E08 (gesto de frío de `SUNNY-F1a`, alternativa en C16) y L05-E05 («Pensativo» de Héroe, pág. 16; entraría en un plano de Héroe al acampar, que hoy no existe).

### Códigos del atlas que no se usan en la llegada, y por qué

De los 570 códigos se usan 93. El resto, por grupos:

| Grupo | Códigos | Por qué no |
|---|---|---|
| L04 entero salvo P01 | L04-V, E, P02–P05, D | DESCARTADO por el director de arte: pánico, barro, insignias, apunta con el rifle |
| L13 entero salvo los ángulos | L13-V, E, P, D, G01–G41, G48–G59 | DESCARTADO: Rey como larva, «Sistema», Sunny descalzo, Erudito con libro, carro de prisioneros, grilletes de tobillo. G37–G41 solo confirman los lados (pared a la derecha, abismo a la izquierda) |
| Vistas y detalles de diseño de personajes | L01-V01–V03, D01–D07 · L02-V01–V02, D01–D07 · L05-V, D · L06-V, D · L07-V, D · L08-V, D (salvo D05) | La ropa, el pelo y el color chocan con las REF (botas, cinturón de cuerda, capa granate, «POLICE», capa de tela rota, espuelas). El diseño lo dan las REF |
| Poses que chocan con la novela | L02-P01–P04 (tiran de la cadena) · L05-P02 (pelea con la lanza) · L06-P04, P05 (gesto de alarma, rifle) · L04-P05 | Nadie tira de la cadena, que va sujeta al carro; Héroe no pelea con la lanza; el policía viejo no lleva rifle |
| Poses y gestos que no tienen momento en la llegada | L01-E01, E03, P02, P04 · L05-E01–E04, E06, P01 (P01 es para bloques posteriores), P03, P04 · L06-E02, E04, E05 · L07-E02, E03, E05, E06, P01–P03, P05 · L08-E03–E05, P02, P05 | Sirven para otros bloques o para nada; no hay plano de la llegada que los pida |
| Escenarios con otro color o geometría | L03-V01, V02, V05, V06, D01, D03, D04 · L12-O01–O04, O07–O09, O11, O12 | Roca parda, camino de tierra, valle con río, cielo azul; la montaña no es la de REF-46 |
| Comisaría | L09-V01–V03, V05, D03, D05–D09 | Tono sepia, rótulo «POLICE», silla de cuero vertical, puerta rectangular, banco de madera |
| Vestuario y objetos que contradicen las fichas | L10-O01–O24, O39–O56, O65–O85, O87–O90, O92–O98, O100, O101 | Túnica beige, botas, grilletes de bisagra, cabezada blanca, carromato jaula, silla de aros, rifle gris con visor rojo, torre exenta |
| Caravana: vistas y equipo | L11-V02–V11, D03, D04, O01–O07 | Todos con botas y túnica beige; carromato jaula con ruedas de radios |
| Equipo y fantasía de L12 | L12-O14–O27, O33–O57, O62–O66, O69–O91 | Carromato jaula, grilletes de pasador, armadura de placas con águila, capa con capucha, caballo con manta azul, banderín azul, espada dorada, «Sistema» azul, criatura de sombra |

---

## D) Huecos: lo que ningún código ni REF cubre

| Toma | Qué falta | Sin eso… |
|---|---|---|
| C01 | El vaso de café (`SUNNY-F0`): no hay REF; REF-42 lleva las manos vacías | Va solo en texto; el motor puede ponerle logotipo o forma de taza |
| C02 | REF-73 (oficial) y REF-75 (vestíbulo) | No se puede generar. Es opcional |
| C03 | REF-74 (policías con rifle) | Salen del fotograma inicial, sin hoja que los fije |
| C10, C11, C13, C14 | Clip o imagen de SS-FX-10 a SS-FX-13 y su sonido | Solo hay fragmento de prompt; el efecto se juega en la primera toma |
| C11, C12, C13, C32 | REF-76 (huesos en el camino) | No hay sueño ni recuerdo que generar |
| C13 | Lámina de `PRISIONEROS-F0` (siluetas) | Se cubre con L10-O64 recortado a silueta. Es el único código del atlas que entra en las 4 imágenes |
| C14 a C29 | REF-77 (camino de tarde encapotada) | Toda la marcha queda sin fondo aprobado; REF-45 v5 es de noche con luna y solo vale como planta |
| C29 | REF del camino al **anochecer** (momento C): no existe ni está propuesta | Se saca de REF-77 oscurecida, sin hoja propia |
| C16, C17, C20, C21 | REF-72 (`SUNNY-F1a`, túnica entera) | REF-03 solo vale si no se ve la espalda; en C21 (cae hacia delante) se puede ver |
| C20, C21 | Imagen de referencia de las runas del Hechizo (SS-FX-03): no hay hoja ni clip | El motor tiende al «Sistema» azul holográfico (lo que pinta el atlas). Hace falta una hoja en plata fría `#CFDAE8` |
| C22 | Detalle de las marcas de la nuca (sin hoja) | No se ven en esta toma; hace falta si algún plano las enseña |
| C30, C31, C32 | REF-12 v3 (campamento sin luna) | La v2 tiene luna: solo como planta |

---

## Fichas técnicas que faltan

Personaje, prenda, escenario, objeto o efecto que alguna toma necesita y que no tiene ficha, o que la tiene sin REF aprobada ni código del atlas.

| Qué | Tipo | Hoy | Tomas | De qué puesto |
|---|---|---|---|---|
| `SUNNY-F1a` (túnica entera) | Personaje, fase | Ficha sí; REF-72 por generar; el atlas no sirve (L01 trae la espalda rota) | C16, C17, C20, C21 | director-arte y artista-prompts |
| Camino de tarde encapotada (momento B) | Escenario | Ficha sí; REF-77 por generar; L03 solo como guía de luz | C14–C29 | director-arte y artista-prompts |
| Camino al anochecer (momento C) | Escenario | Ficha sí (§5); **ninguna REF propuesta** | C29 | director-arte (decidir si basta REF-77 oscurecida) |
| Huesos en el camino (sueño, fondo C3) | Escenario | Ficha sí; REF-76 por generar | C11–C13, C32 | director-arte y artista-prompts (y antes, el sí del guionista) |
| Campamento sin luna | Escenario | Ficha sí; REF-12 v3 por generar | C30–C32 | artista-prompts |
| Oficial del vestíbulo | Personaje | Ficha sí; REF-73 por generar | C02 | director-arte, solo si C02 entra |
| Vestíbulo | Escenario | Ficha sí; REF-75 por generar; L09-D01, D02, D04 de guía | C02 | director-arte, solo si C02 entra |
| Policías de la sala | Personaje | Ficha sí; REF-74 por generar; L04-P01 de pose | C03 | artista-prompts |
| Vaso de café | Objeto | Descrito en `sunny.md` (F0); **sin REF** | C01 | director-arte |
| Runas del Hechizo (SS-FX-03) | Efecto | Fila en `efectos.md`; **sin hoja ni clip** | C07, C20, C21 | director-arte (hoja) y artista-prompts |
| SS-FX-10 a SS-FX-13 | Efecto | Fragmento de prompt; sin clip ni sonido | C10, C11, C13, C14 | artista-prompts (prueba) y sonido-voz |
| `PRISIONEROS-F0` (caravana fantasma) | Personaje, fase | Es un efecto, sin lámina; se cubre con L10-O64 en silueta | C13, C14 | director-arte (confirmar el recorte) |
| Marcas de la nuca de Sunny | Detalle | Bloque de prompt en `sunny.md`; sin hoja; decisión 10c de Luis | Ninguna hoy (C22 si se enseñan) | director-arte |
| Esposas de policía | Objeto | **Sin ficha** | Ninguna: en C03 ya está atado con correas | Solo si se añade un plano de las esposas |
| Expresión «Pensativo» de Héroe (L05-E05) | Gesto | Pendiente de Luis | Ninguna hoy | Luis, luego director-arte |

## Pendiente de otros puestos

1. **guionista:** decidir si entra el sueño (C08–C14). Corregir N4, que dice «de noche» cuando la marcha es de tarde [✓ págs. 13 y 16], y N5, que dice «vio lo que iba a pasar» cuando lo que hace es reconocer el lugar [✓ pág. 17]. Decidir si entran las líneas de la novela que hoy no tienen texto: «¿Qué… qué demonios es esto?» (C14), el grito de Shifty (C21), el corpulento y Scholar (C22), el regaño (C26) y el juramento (C27).
2. **director-arte:** las fichas de «Fichas técnicas que faltan». Una hoja de las runas en plata fría. Confirmar que L10-O64 recortado a silueta vale para `PRISIONEROS-F0` (C13).
3. **artista-prompts:** un prompt de imagen (fotograma inicial) y uno de video por conjunto, con el orden de adjunto de cada tarjeta. Las v2 de `B0-P2`, `BL-P1` a `BL-P9` cambian de luz (tarde encapotada, campamento sin luna) y de fase (`SUNNY-F1a`).
4. **sonido-voz:** SS-SND-30 se abre, no se cierra (C03). Sonido de SS-FX-10 a 13. SS-SND-23 queda solo en el vestíbulo (C02).
5. **editor:** el montaje de la llegada cambia de 59 s a 83 s (sin sueño) o 113 s (con sueño). El orden cantimplora → latigazo se invierte respecto al v1 (BL-P6 antes que BL-P5). BL-P9 ya no es una visión: es un recuerdo.
6. **supervisor-calidad:** revisión 2 (animática) de esta línea de tiempo, junto con `fichas-llegada` y `atlas-revision-llegada`.

Crédito: *Shadow Slave*, de Guiltythree. Citas de la traducción al español de LatamNovels, Vol 01. Láminas del atlas: material aportado por Luis.
