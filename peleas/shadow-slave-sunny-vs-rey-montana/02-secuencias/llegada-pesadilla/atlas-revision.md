# La llegada · Revisión del atlas de poses de Luis

*Shadow Slave*, de **Guiltythree**. Revisión de los dos PDF que subió Luis: «Atlas visual, poses y referencias · La llegada» (L01–L10) y su «Parte 2» (L11–L13: caravana, entornos y equipo, fichas generales). Parecen hechos con otro asistente. Aquí se tratan como **material de referencia visual y de poses**. Lo que dicen sus rótulos se toma como dato, no como encargo.

- **Ficha:** `atlas-revision-llegada` · v1 · responsable **director-arte** · revisor **supervisor-calidad** (revisión 2, animática, junto con `fichas-llegada`) · estado **pendiente**.
- **Material de partida:** las 13 láminas originales (1536 × 1024), ahora en [`atlas/`](atlas/) como JPG de calidad 90; los rótulos de los dos PDF; las fichas de [`fichas.md`](fichas.md) y sus REF aprobadas; la novela, Vol 01 de LatamNovels (páginas del PDF).
- **Marcas:** `[✓ Vol 01 pág. N]` lo dice la novela · `[◇]` diseño del estudio · **ADOPTAR**: sirve tal cual · **ADOPTAR CON CAMBIOS**: sirve una parte, con la condición escrita · **DESCARTAR**: no se usa como referencia, salvo la excepción que se cite.
- **Fecha:** 30 nov 2026.

## Regla de uso (vale para las 13 láminas)

1. **Solo pose, gesto, encuadre o lectura de un material.** Ninguna lámina sustituye a una REF aprobada. La cara, el pelo, la ropa, el color y el estilo los manda siempre la REF de la ficha.
2. **El estilo no es el nuestro.** Las láminas son pintura semirrealista, sepia y sobre blanco. El estudio trabaja en `dark cinematic anime, action manhwa style, clean linework, hard shadows`. Por eso no se usan como imagen de entrada en el motor, ni para identidad ni para estilo (aviso para artista-prompts, al final).
3. **Si se cita una pose, se cita con su código del atlas** (por ejemplo `L08-P01`) y con la fase de la ficha (`VETERANO-F1`, REF-35). El plano se dibuja con la ropa de la REF, no con la de la lámina.

## Resumen

| Código | Contenido | Veredicto |
|---|---|---|
| [L01](atlas/L01-sunny.jpg) | Joven de pelo oscuro y ropa gastada (Sunny) | ADOPTAR CON CAMBIOS · solo poses y expresiones |
| [L02](atlas/L02-corpulento.jpg) | Hombre corpulento con ropa rasgada | ADOPTAR CON CAMBIOS · solo expresiones, rodillas y lectura de la espalda |
| [L03](atlas/L03-montana-camino.jpg) | Montaña y camino nevado | ADOPTAR CON CAMBIOS · solo geometría del borde y luz de la marcha |
| [L04](atlas/L04-policia-tactico.jpg) | Agente con uniforme táctico | DESCARTAR · salvo L04-P01 |
| [L05](atlas/L05-heroe.jpg) | Guerrero joven con capa granate (Héroe) | ADOPTAR CON CAMBIOS · solo poses y una expresión |
| [L06](atlas/L06-policia-viejo.jpg) | Policía veterano con abrigo largo | ADOPTAR CON CAMBIOS · tres poses de la pág. 8 y la cara |
| [L07](atlas/L07-shifty.jpg) | Hombre encapuchado con ropa remendada (Shifty) | ADOPTAR CON CAMBIOS · solo expresiones y poses |
| [L08](atlas/L08-veterano.jpg) | Veterano con capa de piel | ADOPTAR CON CAMBIOS · solo poses del látigo y del regaño |
| [L09](atlas/L09-comisaria.jpg) | Comisaría y sala blindada | ADOPTAR CON CAMBIOS · solo torretas del techo, blindaje y puerta abierta |
| [L10](atlas/L10-vestuario-objetos.jpg) | Vestuario y objetos | ADOPTAR CON CAMBIOS · látigo, poses con cadena y reloj; el resto, no |
| [L11](atlas/L11-caravana.jpg) | Caravana: formación, poses y equipo | ADOPTAR CON CAMBIOS · poses de grupo y caras; la formación, no |
| [L12](atlas/L12-entornos-equipo.jpg) | Entornos, equipo y estudios de movimiento | ADOPTAR CON CAMBIOS · empedrado, abismo, látigo y paso del caballo |
| [L13](atlas/L13-fichas-generales.jpg) | Fichas generales «Drax Studio · Vol. 01 (págs. 6–17)» | DESCARTAR · salvo los ángulos (L13-G42 a G47) |

---

## L01 · Sunny

| Campo | Detalle |
|---|---|
| Código | L01 · 23 elementos (V01–V03, E01–E08, P01–P05, D01–D07) |
| Contenido | Hoja de vistas, expresiones y poses de un joven flaco de pelo oscuro, con túnica larga beige, cinturón de cuerda, pantalón a media pierna y botas |
| Veredicto | **ADOPTAR CON CAMBIOS** · solo poses y expresiones |
| Qué sirve | **L01-P01 y L01-P03** (paso corto encogido; mano en el pecho): «Paso. Paso. Otro paso.», tiritando [✓ Vol 01 pág. 11]. **L01-P05** (de rodillas, apoyado en las manos): el tropiezo que tira de la cadena [✓ Vol 01 pág. 12]. **L01-E02 y L01-E05** (cabeza alzada, boca abierta): ve las runas y «perdió la compostura» [✓ Vol 01 pág. 12]. **L01-E06** (cabeza baja, mirada al frente): neutra desconfiada. La complexión es buena: flaco, cuello fino, muñecas huesudas [✓ Vol 01 pág. 13] |
| Choques con la novela | **Botas:** le sangran los pies [✓ Vol 01 pág. 11] y más adelante las botas del veterano le parecen «cálidas y resistentes» [✓ Vol 01 pág. 34]: antes no tenía calzado de verdad. **Sin grilletes ni cadena** en toda la lámina: los lleva en las dos muñecas desde el primer paso [✓ Vol 01 pág. 11]. **Agujeros en la espalda** (L01-V03): la espalda se abre con el latigazo [✓ Vol 01 pág. 13] |
| Choques con las fichas | Pelo castaño (ficha: negro, `#121218`). Ojos marrón medio (ficha: gris casi negro, `#2A2A30`). Túnica beige, larga hasta la rodilla y con mangas al antebrazo (ficha y REF-03: gris ceniza `#4A4A50`, hasta la cadera, mangas cortas). Cinturón de cuerda (ficha: «sin cinturón»). Pantalón a media pierna con vendas (ficha y REF-03: **hasta el tobillo**). Botas (ficha: trapos; «nunca descalzo»). Rasgones en la espalda antes del latigazo (No hacer de `SUNNY-F1a`) |
| Cambios propuestos | **L01-E08** (brazos cruzados sobre el torso, ojos cerrados) como gesto de frío de `SUNNY-F1a` en §10 [◇ recomendado]: con la cadena corta de 45 cm cabe. Pendiente de Luis. Nada más: la REF-03 sigue mandando |

## L02 · El corpulento

| Campo | Detalle |
|---|---|
| Código | L02 · 24 elementos (V01–V03, E01–E08, P01–P05, D01–D08) |
| Contenido | Hombre muy musculoso, pelo rizado y barba, túnica beige sin mangas, cinturón de cuerda, botas; espalda ensangrentada; cinco poses tirando de una cadena |
| Veredicto | **ADOPTAR CON CAMBIOS** · solo expresiones, rodillas y lectura de la espalda |
| Qué sirve | **L02-E04** (cabeza baja, mirada al suelo): «La montaña lo matará» [✓ Vol 01 pág. 12]. **L02-E05** (dientes visibles): gruñe sin querer contestar [✓ Vol 01 pág. 13]. **L02-P05** (de rodillas, manos en el suelo): al acampar caen al suelo [✓ Vol 01 pág. 16]. **L02-V03 y L02-D08**: dónde cae la sangre en una espalda ya abierta al empezar la marcha [✓ Vol 01 pág. 11]; el trazo diagonal lo manda REF-36 v5 |
| Choques con la novela | **L02-P01 a P04** (tira de la cadena con el cuerpo inclinado): camina «con paso medido» [✓ Vol 01 pág. 11]; nadie tira de la cadena, que va sujeta al carro [✓ Vol 01 pág. 16] |
| Choques con las fichas | Pelo rizado y barba (ficha y REF-36: **calvo**). Túnica beige (ficha: gris oscuro `#3F3F45`). Cinturón de cuerda y **botas** (No hacer: «cinturón ancho, muñequeras de cuero, botas»). Postura encorvada (No hacer: «paso nervioso o encorvado») |
| Cambios propuestos | Ninguno en la ficha |

## L03 · Montaña y camino nevado

| Campo | Detalle |
|---|---|
| Código | L03 · 12 elementos (V01–V06, D01–D06) |
| Contenido | Macizo nevado, sendero de tierra junto a una pared, cornisa sobre el abismo, texturas de nieve y roca, luz gris de día |
| Veredicto | **ADOPTAR CON CAMBIOS** · solo geometría del borde y luz de la marcha |
| Qué sirve | **L03-V03, L03-V04 y L03-D06**: cornisa sin pretil, pared a la derecha y caída a la izquierda mirando cuesta arriba [✓ Vol 01 pág. 11]. **La luz de toda la lámina**: gris, difusa, sin sombras duras ni sol a la vista, que es la del momento B de la marcha (tarde encapotada) en [camino-empedrado](../../../../biblioteca/escenarios/shadow-slave/camino-empedrado.md), §5; vale como guía de luz para REF-77. **L03-D02** (nieve pisada) y **L03-D05** (nieve que el viento arrastra a ras de suelo): «vientos fuertes» [✓ Vol 01 pág. 11] |
| Choques con la novela | Camino de **tierra**: son «piedras desgastadas por el clima» que asoman entre la nieve [✓ Vol 01 pág. 11]. **Roca parda y gris**: las piedras son negras [✓ Vol 01 pág. 18]. **L03-V06**, descenso con valle y río a la vista: a la izquierda hay «un silencioso mar negro de la nada» y «una caída sin fin» [✓ Vol 01 pág. 11]. **L03-V03**, abismo lleno de nubes claras: mismo choque |
| Choques con las fichas | Montaña gris y marrón (No hacer de [montana-negra](../../../../biblioteca/escenarios/shadow-slave/montana-negra.md): «Montaña gris, marrón o redondeada: es negra y dentada»). **L03-V01** no tiene la silueta fija de REF-46 (pico en cuerno y tres dientes). Sin losas (ficha y REF-45 v5: losas grandes irregulares). Carámbanos (L03-D01): no están en la ficha; no chocan |
| Cambios propuestos | Ninguno. La ficha ya pide viento fuerte y nieve horizontal en el momento B |

## L04 · Agente con uniforme táctico

| Campo | Detalle |
|---|---|
| Código | L04 · 21 elementos (V01–V03, E01–E06, P01–P05, D01–D07) |
| Contenido | Agente con chaleco de placas, rodilleras, pistolera, radio y rifle; todo embarrado; caras de pánico y gritos; poses de alarma |
| Veredicto | **DESCARTAR** · salvo L04-P01 |
| Qué sirve | **L04-P01** (paso con el rifle bajo y el cañón al suelo): cómo llevan el rifle los [policías de la sala](../../../../biblioteca/personajes/shadow-slave/policias-sala-blindada.md) («en posición baja, cañón hacia el suelo»). Solo la pose |
| Choques con la novela | Los policías tienen «expresiones severas» [✓ Vol 01 pág. 7]: nada de pánico, gritos ni gestos de alarma (L04-E03, P02–P04). Están en una comisaría de la zona rica [✓ Vol 01 pág. 6]: nada de barro |
| Choques con las fichas | Escudo en el hombro (L04-D05) e insignias (No hacer: «Logos, escudos, nombres o texto legible»). Uniforme pardo negruzco embarrado (ficha: azul noche `#1E2A3A`, chaleco gris oscuro). **L04-P05** apunta con el rifle (No hacer: «Apuntar a Sunny o disparar»). Pistolera: la ficha no la pide |
| Cambios propuestos | Ninguno |

## L05 · Héroe

| Campo | Detalle |
|---|---|
| Código | L05 · 21 elementos (V01–V03, E01–E06, P01–P05, D01–D07) |
| Contenido | Joven rubio de pelo rizado, coraza con laurel, capa granate, guantes, espada larga y lanza |
| Veredicto | **ADOPTAR CON CAMBIOS** · solo poses y una expresión |
| Qué sirve | **L05-P05** (de pie con la lanza vertical): la lanza de los caps. 2–3 [✓ Vol 01 pág. 13]. **L05-E05** (cabeza baja, mano en el mentón): el joven soldado «observando la montaña con una expresión complicada» al acampar [✓ Vol 01 pág. 16]; la ficha no tiene expresión para ese momento. **L05-P01** (postura baja con el arma): guardia para bloques posteriores, ya con la espada corta. La cara es guapa y limpia, como dice el texto [✓ Vol 01 pág. 13] |
| Choques con la novela | «Una simple coraza de cuero» [✓ Vol 01 pág. 13]: la de la lámina tiene hombreras de placas y laurel en relieve. Espada larga (L05-D04): lleva «una espada corta» [✓ Vol 01 pág. 13]. **L05-P02** (zancada con la lanza): en la novela no pelea con la lanza; desde el ataque solo usa la espada [datos finales §3] |
| Choques con las fichas | **Capa granate** (ficha: «Capa: ninguna»; soldados, No hacer: «capas rojas»). **Sin verde oliva**: túnica crema (ficha y REF-07: oliva `#423F35`, decisión de Luis del 29 nov). Pelo rubio rizado y ojos gris azulado (ficha y REF-07: castaño claro y castaño ámbar). **Guantes** (ficha: «Ninguno»). Arañazo en la mejilla (L05-E06): está ileso [✓ cap. 7]. Botas altas con estribo (L05-D05): no chocan |
| Cambios propuestos | Añadir a §9 de [heroe](../../../../biblioteca/personajes/shadow-slave/heroe.md) la expresión «**Pensativo**: cabeza algo baja, mano en el mentón, mirada perdida en la montaña; al acampar» [✓ Vol 01 pág. 16; gesto ◇ recomendado, de L05-E05]. Pendiente de Luis |

## L06 · Policía viejo

| Campo | Detalle |
|---|---|
| Código | L06 · 21 elementos (V01–V03, E01–E06, P01–P05, D01–D07) |
| Contenido | Policía de pelo gris con abrigo largo rasgado, chaleco con «POLICE», pistola, rifle y reloj; poses junto a la silla y en la puerta acorazada |
| Veredicto | **ADOPTAR CON CAMBIOS** · tres poses de la pág. 8 y la cara |
| Qué sirve | Las tres poses siguen el texto paso a paso: **L06-P03** (entra por la puerta acorazada abierta: «la puerta blindada se abrió y entró», [✓ Vol 01 pág. 8]); **L06-P01** (de rodillas junto a la silla: «después de revisar las ataduras», [✓ Vol 01 pág. 8]); **L06-P02** (mira el reloj: «miró rápidamente su reloj de pulsera», [✓ Vol 01 pág. 8]). **L06-E01, E03 y E06**: «rostro curtido y ojos severos» [✓ Vol 01 pág. 8] |
| Choques con la novela | Abrigo, chaleco y botas embarrados y rotos: está en una comisaría de la zona rica [✓ Vol 01 pág. 6]. El rifle es de los otros policías [✓ Vol 01 pág. 7] |
| Choques con las fichas | Rótulo **«POLICE» legible** (No hacer: «texto legible en el uniforme»). **Chaleco y rifle** (No hacer: «Casco, chaleco antibalas o rifle»). **Pistola** (ficha: «ninguna a la vista»). Abrigo largo (REF-39: chaqueta corta). Uniforme pardo negruzco (ficha: azul noche). Escudo en la manga (L06-D03). Cicatriz en la mejilla (L06-D02): la ficha no la pide |
| Cambios propuestos | Ninguno: §10 ya dice que mira el reloj y entra por la puerta que se abre. La pose de rodillas junto a la silla es nueva; la decide storyboard (ver «Pendiente») |

## L07 · Shifty

| Campo | Detalle |
|---|---|
| Código | L07 · 21 elementos (V01–V03, E01–E06, P01–P05, D01–D07) |
| Contenido | Hombre flaco con capucha, pelo largo, ropa remendada de mangas largas, cinturón de cuerda, botas y grilletes sin cadena |
| Veredicto | **ADOPTAR CON CAMBIOS** · solo expresiones y poses |
| Qué sirve | **L07-E01 y L07-E04** (mirada de lado, ojos muy abiertos): «ojos rápidos y desesperados» [✓ Vol 01 pág. 11]. **L07-E02** (sonrisa torcida): su malicia de calabozo. **L07-P04** (agachado, una mano en el suelo): se arrastra «a cuatro patas» hacia las bayas [✓ Vol 01 pág. 17]. **L07-P01** (avance agachado): el cobarde que se aparta. La complexión flaca y nervuda coincide con §3 |
| Choques con la novela | Ninguno directo: la novela no describe su ropa [datos finales §6]. Grilletes sin cadena: van unidos a la cadena larga [✓ Vol 01 pág. 11] |
| Choques con las fichas | **Capucha y pelo largo** (ficha y REF-25: rapado a trasquilones, a la vista). Mangas largas (ficha: «sin mangas»). **Botas** (ficha: trapos; No hacer de la v1: «botas»). Ropa gris parda (ficha: pardo barro `#6B5A45`). Grilletes con la cadena colgando suelta (No hacer de [grilletes-cadena](../../../../biblioteca/objetos/shadow-slave/grilletes-cadena.md): «cadena colgando suelta») |
| Cambios propuestos | Ninguno |

## L08 · El veterano

| Campo | Detalle |
|---|---|
| Código | L08 · 22 elementos (V01–V03, E01–E06, P01–P05, D01–D08) |
| Contenido | Soldado mayor, pelo gris largo, armadura de cuero remachada, capa de tela rota con cuello de piel, látigo trenzado y botas con espuelas; a pie |
| Veredicto | **ADOPTAR CON CAMBIOS** · solo poses del látigo y del regaño |
| Qué sirve | **L08-P01** (látigo alzado sobre la cabeza): el latigazo [✓ Vol 01 pág. 13]; en el plano va **a caballo** (REF-35). **L08-P04** (látigo recogido): cuando «hizo restallar su látigo en el aire» y pasa de largo [✓ Vol 01 pág. 14]. **L08-P03** (brazo que señala) y **L08-E02** (boca muy abierta, ceño marcado): «¡Cierra la boca!» [✓ Vol 01 pág. 14]. **L08-E01 y E06**: «más viejo y más enojado» [✓ Vol 01 pág. 13]. **L08-D05**: trenzado y empuñadura del látigo, coherente con REF-58 |
| Choques con la novela | Va **a caballo** y para el caballo unos pasos detrás [✓ Vol 01 pág. 13]: todas las poses son a pie |
| Choques con las fichas | **Capa de tela rota con cuello de piel** (ficha y REF-06: capa de piel entera, la misma que luego lleva Sunny; No hacer: «Que la capa o las botas sean distintas»). **Sin verde oliva** (ficha: túnica `#423F35`). Pelo gris largo y rizado (ficha: pelo gris corto de soldado). Sin la placa de bronce verdigrís de oficial. Cicatriz junto al ojo (ficha: cruza el labio superior). **Espuelas** (L08-D07): las botas pasan a Sunny en el cap. 8 y REF-05 no las lleva |
| Cambios propuestos | Ninguno en la ficha. Las espuelas quedan descartadas: obligarían a cambiar REF-05 y REF-06 |

## L09 · Comisaría y sala blindada

| Campo | Detalle |
|---|---|
| Código | L09 · 14 elementos (V01–V05, D01–D09) |
| Contenido | Parque con banco de madera y comisaría neoclásica con estandartes; vestíbulo monumental; sala blindada con silla de cuero vertical, puerta rectangular con volante, troneras; torretas en el techo; texturas |
| Veredicto | **ADOPTAR CON CAMBIOS** · solo torretas del techo, blindaje y puerta abierta |
| Qué sirve | **L09-D01** (trampilla de torreta retraída en el techo) y **L09-D02** (desplegada): «nidos de torretas mal escondidos en el techo» [✓ Vol 01 pág. 6]; D01 se lee mejor como «mal escondido». **L09-D04** (panel de blindaje remachado): «placas de blindaje reforzado en las paredes» [✓ Vol 01 pág. 6]. Los tres, como guía para REF-75 (vestíbulo). **L09-V04** (puerta acorazada abierta, con pasillo detrás): la puerta se abre [✓ Vol 01 pág. 8]; solo el encuadre |
| Choques con la novela | Silla de cuero vertical (L09-V03, V05, D06): «una extraña mezcla entre una cama de hospital y un dispositivo de tortura» [✓ Vol 01 pág. 7], «cama médica reforzada» [✓ Vol 01 pág. 64]. Troneras en la pared de la sala: los policías esperan «cerca de las paredes» con rifles [✓ Vol 01 pág. 7], no detrás |
| Choques con las fichas | **Tono cálido y sepia en todo** (No hacer de [mundo-real-sunny](../../../../biblioteca/escenarios/shadow-slave/mundo-real-sunny.md): «Color cálido en este escenario»; ficha: acero `#4A5560`, fluorescente `#E8F0F2`). **Rótulo «POLICE» y estandartes con escudo** (No hacer: «texto legible», «insignias»). Fachada neoclásica con farolas (REF-43: bloque de hormigón fortificado, torres de cristal). Banco de madera con hierro forjado (REF-43: metal verde desconchado `#4F6B57`). Puerta rectangular (REF-44: redonda). Correas de cuero marrón (ficha: negras `#1F1F22`). Vestíbulo monumental de luz cálida (ficha: mostrador de acero, fluorescente plana) |
| Cambios propuestos | Ninguno en la ficha: ya pide «trampillas en el techo con cañones asomando» y paneles atornillados |

## L10 · Vestuario y objetos

| Campo | Detalle |
|---|---|
| Código | L10 · 101 elementos (O01–O101) |
| Contenido | Túnica, botas, grilletes, cadenas y enganches, látigo, silla de montar y cabezada, carromato jaula, poses con cadena, silla reforzada, rifle, reloj, torre y puerta circular |
| Veredicto | **ADOPTAR CON CAMBIOS** · látigo, poses con cadena y reloj; el resto, no |
| Qué sirve | **L10-O30 a O38** (látigo): cuero oscuro trenzado, mango forrado y punta deshilachada, igual que la ficha y REF-58. **L10-O31 a O34** (látigo en la mano): las fases del golpe para el smear FX-02 de `VETERANO-G01`. **L10-O57 a O64** (poses con cadena): marcha encorvada, paso con la cadena tirando de las muñecas y caída de rodillas [✓ Vol 01 págs. 12 y 15]; con la ropa de cada REF. **L10-O86, O91**: reloj analógico de esfera clara [✓ Vol 01 pág. 8; ficha]. **L10-O99**: confirma la puerta redonda de REF-44. **L10-O25 a O29**: eslabones ovalados de hierro viejo, como la ficha |
| Choques con la novela | **Carromato jaula con ventanas de barrotes** (O49–O56): es un «pesado carromato que transportaba comida, agua y otras cargas» [✓ Vol 01 pág. 16]. **Torre exenta** (O92–O98): las torretas están «en el techo» [✓ Vol 01 pág. 6]. **Botas** (O06–O11): pies que sangran [✓ Vol 01 pág. 11] |
| Choques con las fichas | **Túnica beige con cuerda** (O01–O05; Sunny: gris ceniza, sin cinturón). **Grilletes de bisagra con argolla y sin caja de cerradura** (O12–O24; ficha y REF-17: cerradura de caja remachada para la barra de punta doblada [✓ Vol 01 págs. 22–23]). **Cabezada blanca con flor de lis y borla** (O42–O48; ficha del caballo: cuero `#6E4A2E` con chapa de bronce imperial). **Rifle gris claro con visor rojo** (O78–O85; ficha: negro, compacto, sin marca). **Silla con aros metálicos** (O69–O77; ficha: correas negras con hebilla). Correa de reloj de cuero (O86; REF-39: eslabones de acero). Puerta con tiras de luz azul (O99–O101): la ficha no las pide |
| Cambios propuestos | Ninguno en las fichas |

## L11 · Caravana

| Campo | Detalle |
|---|---|
| Código | L11 · 37 elementos (V01–V11, E01–E05, P01–P10, D01–D04, O01–O07) |
| Contenido | Vista lateral de la caravana (veterano a caballo delante, fila de prisioneros, carromato jaula, Héroe con armadura de placas detrás), integrantes, poses de marcha y caída, caras, grilletes, carromato, látigo, botas en la nieve |
| Veredicto | **ADOPTAR CON CAMBIOS** · poses de grupo y caras; la formación, no |
| Qué sirve | **L11-P01 a P10**: marcha encorvada, tropiezos y caídas de rodillas; «más y más esclavos tropezando y cayendo» [✓ Vol 01 pág. 15]. **L11-E01 a E05**: variedad de caras para el fondo (joven, barbudo, encapuchado, canoso, mujer), dentro de la gama de REF-38. **L11-D01 y D02**: cómo cuelgan las manos con los grilletes. **L11-V01**: que haya jinetes por los dos extremos de la fila |
| Choques con la novela | **El carromato va detrás y lo arrastra la fila**: lo tiraban «cuatro poderosos bueyes» [✓ Vol 01 pág. 29] y la cadena principal va «firmemente sujeta» a él [✓ Vol 01 pág. 16]. **Carromato jaula**: lleva carga [✓ Vol 01 pág. 16]. **Héroe con armadura de placas** y capa azul: «simple coraza de cuero» [✓ Vol 01 pág. 13]. **Soldado con casco** detrás del carro: las armaduras son de cuero «de estilo antiguo» [✓ Vol 01 págs. 11 y 33] |
| Choques con las fichas | **Todos con botas** (fichas: trapos). Túnicas beige iguales (REF-38: grises, pardos y gris verdosos). Carromato detrás de los prisioneros (No hacer de [carro-cunas](../../../../biblioteca/objetos/shadow-slave/carro-cunas.md)). Sin verde oliva en los soldados. Ruedas de radios (ficha y REF-13: ruedas macizas). La fila avanza hacia la izquierda (ficha de camino: en planos laterales, de izquierda a derecha) |
| Cambios propuestos | Ninguno en las fichas |

## L12 · Entornos, equipo y estudios de movimiento

| Campo | Detalle |
|---|---|
| Código | L12 · 91 elementos (O01–O91) |
| Contenido | Montañas con cielo azul, camino empedrado, pared, abismo, carromato jaula, cadena y grilletes, látigo con curvas, armadura de placas con faldar azul, túnica y capa con capucha, caballo blanco con siluetas de paso, lanza con banderín azul y águila, espada corta y daga, «El Sistema» en azul, criatura de sombra |
| Veredicto | **ADOPTAR CON CAMBIOS** · empedrado, abismo, látigo y paso del caballo |
| Qué sirve | **L12-O05 y O06**: losas grandes e irregulares con nieve entre las juntas, como §4 de [camino-empedrado](../../../../biblioteca/escenarios/shadow-slave/camino-empedrado.md) [✓ Vol 01 pág. 11]. **L12-O10**: abismo oscuro, sin fondo a la vista [✓ Vol 01 pág. 11]. **L12-O13**: perfil del desnivel, útil para el storyboard. **L12-O28 a O32**: curvas del látigo para el restallido [✓ Vol 01 pág. 14] y para FX-02. **L12-O58 a O61**: ciclo de paso del caballo, que pasa «al paso» junto a la fila [◇ recomendado de la ficha]. **L12-O67 a O69**: jinete erguido, inclinado y bajo; solo la postura |
| Choques con la novela | **Armadura de metal con faldar azul y águila dorada** (O33–O40): las armaduras son de cuero [✓ Vol 01 págs. 13 y 33]. **«El Sistema» como interfaz azul holográfica** (O77–O82): son «runas brillantes» de un «alfabeto antiguo» que flotan en el aire [✓ Vol 01 pág. 12] y su dueño es el Hechizo, no un «Sistema» [✓ Vol 01 pág. 11]. **Criatura de sombra con ojos y garras** (O83–O91): no hay sombras vivas en la llegada; las del templo son del dios [✓ cap. 14]. **Carromato jaula** (O14–O21): lleva carga [✓ Vol 01 pág. 16]. **Montañas con sol y cielo azul** (O01–O04): la marcha es de tarde encapotada y el sol se esconde tras la montaña [✓ Vol 01 pág. 16]; las piedras son negras [✓ Vol 01 pág. 18] |
| Choques con las fichas | Lanza con **banderín azul y águila** (O62–O66; ficha: tira verde oliva bajo la punta, sin adornos). **Manta azul** en el caballo blanco (O52; ficha: oliva `#3D3628`). Espada con guarda de oro y daga grabada (O70–O73; ficha: guarda recta de bronce, hoja en laurel, sencilla). **Grillete abierto con pasador** (O25–O27; ficha: caja de cerradura y barra de punta doblada). Color del Sistema azul (ficha: el Hechizo es plata fría `#CFDAE8`). Criatura gris con cara (No hacer de [sombras-del-dios](../../../../biblioteca/personajes/shadow-slave/sombras-del-dios.md): «Cara, ojos o figura»; y nada de sombras ni violeta en la llegada) |
| Cambios propuestos | Ninguno en las fichas. L12-O05 y O06 pueden ir como guía de composición del suelo en REF-77 (aviso para artista-prompts, al final) |

## L13 · Fichas generales

| Campo | Detalle |
|---|---|
| Código | L13 · 162 elementos (V01–V18, E01–E26, P01–P47, D01–D12, G01–G59) |
| Contenido | Lámina resumen titulada «Drax Studio · Peleas Legendarias — Vol. 01 (Págs. 6–17)»: personajes con perfil y movimientos, población, caravana, «El monstruo (Larva / Rey)», «El Sistema», entornos, ángulos y objetos |
| Veredicto | **DESCARTAR** · salvo los ángulos (L13-G42 a G47) |
| Qué sirve | **L13-G42 a G47** (plano general, medio, contrapicado, picado, detalle y subjetivo «visión de Sunny»): lista útil para storyboard, que la decide. **L13-G37 a G41**: los rótulos ponen bien los lados, «Acantilado vertical (lado derecho)» y «Abismo (lado izquierdo)» [✓ Vol 01 pág. 11]. Los perfiles escritos de Sunny, Shifty, el Erudito y el veterano coinciden con la novela (págs. 11, 13 y 17) |
| Choques con la novela | **«El monstruo · Larva / Rey» como cochinilla gigante acorazada**: el Rey mide «al menos cuatro metros», tiene cuatro brazos (dos acaban en «dedos casi humanos»), **pelaje** que parece nieve sucia y cinco ojos blancos lechosos [✓ Vol 01 pág. 18]; las larvas nacen de cadáveres [✓ Vol 01 pág. 19]. **«[SISTEMA] Has entrado en la Pesadilla»**: el mensaje es «[Aspirante. Bienvenido al Hechizo de la Pesadilla. Prepárate para tu Primera Prueba…]» [✓ Vol 01 pág. 11]. **Sunny descalzo y sin grilletes**, con la espalda ya manchada (L13-V01 a V03, D02): grilletes desde el primer paso y espalda abierta solo con el latigazo [✓ Vol 01 págs. 11 y 13]. **Erudito con gafas y libro** (L13-V10, E13, E16, D07, D08): solo se dice «aspecto digno de un erudito» [✓ Vol 01 pág. 17]; un prisionero encadenado no lleva libro. **Corpulento «tirar del carromato»** y **«Carromato (prisioneros)»**: lo tiran bueyes y lleva carga [✓ Vol 01 págs. 16 y 29]. **Grilletes de tobillos** (G49): solo hay grilletes en las muñecas [✓ Vol 01 pág. 11]. **Credencial policial** (G56): no sale en la novela. **Banderas en la caravana** (G17): no salen |
| Choques con las fichas | Héroe con armadura de placas y capa azul (ficha: coraza de cuero, sin capa, oliva). Shifty con capucha (REF-25). Corpulento con pelo (REF-36). Taza de cerámica (ficha `SUNNY-F0`: vaso de papel con tapa, sin logo [◇ recomendado]). Torreta exenta (ficha: trampillas en el techo). Silla de madera y cuero (REF-44). Rifle claro (ficha: negro). Sistema azul (ficha: plata fría). Entornos con cielo azul y sol (No hacer del camino: «Sol a la vista, cielo azul») |
| Cambios propuestos | Ninguno. Si alguien la usa como ficha general, contradice a la vez al Rey, al Hechizo, a Sunny y al carro |

---

## Choques que se repiten

| Choque | Láminas | Qué manda |
|---|---|---|
| Botas o pies descalzos en los prisioneros | L01, L02, L07, L10, L11 (botas); L13 (descalzo) | Trapos atados, nunca descalzos ni con botas [✓ Vol 01 págs. 11 y 34; fichas] |
| Túnica rasgada o manchada en la espalda de Sunny antes del latigazo | L01-V03, L13 | `SUNNY-F1a`: túnica entera hasta el latigazo [✓ Vol 01 pág. 13] |
| Pantalón a media pierna en Sunny | L01, L13 | Hasta el tobillo (REF-03) |
| Sin verde oliva en el Imperio; granate, azul y oro | L05, L08, L11, L12, L13 | Oliva `#423F35` (decisión de Luis del 29 nov) |
| Armadura de placas o metal | L05, L11, L12, L13 | Coraza de cuero [✓ Vol 01 págs. 13 y 33] |
| Carromato jaula, detrás o arrastrado por los prisioneros | L10, L11, L12, L13 | Carro de carga a la cabeza, con bueyes [✓ Vol 01 págs. 16 y 29] |
| Interfaz «Sistema» azul | L12, L13 | Runas del Hechizo en plata fría, SS-FX-03 [✓ Vol 01 págs. 11–12] |
| Sol y cielo azul en la montaña | L12, L13 | Tarde encapotada en la marcha [✓ Vol 01 pág. 16] |
| Roca gris o parda | L03, L12 | Piedras negras [✓ Vol 01 pág. 18] |
| Calidez sepia y texto legible en la comisaría | L06, L09 | Frío metálico y sin texto (ficha del mundo real) |
| Rey como larva gigante | L13 | Pelaje, cuatro brazos y cinco ojos [✓ Vol 01 pág. 18] |

**Sin choque en el atlas** (no lo muestra): luz de noche en la marcha, luna en la noche del ataque, baliza roja en el sótano, bayas del camino. Ninguna lámina las pinta.

## Qué se aplicó en las fichas (30 nov 2026)

Solo referencias de pose, gesto o lectura de un material que coinciden con la novela y no cambian nada aprobado. Van al final de la sección de referencias de cada ficha, con la regla de uso:

| Ficha | Qué se añadió |
|---|---|
| [sunny](../../../../biblioteca/personajes/shadow-slave/sunny.md) §18 | L01-P01, P03, P05, E02, E05, E06; L10-O57 a O64; L11-P01 a P10 |
| [esclavo-corpulento](../../../../biblioteca/personajes/shadow-slave/esclavo-corpulento.md) §18 | L02-E04, E05, P05; L02-V03 y D08 (dónde cae la sangre) |
| [shifty](../../../../biblioteca/personajes/shadow-slave/shifty.md) §18 | L07-E01, E02, E04, P01, P04 |
| [heroe](../../../../biblioteca/personajes/shadow-slave/heroe.md) §18 | L05-P05, E05, P01 |
| [veterano-latigo](../../../../biblioteca/personajes/shadow-slave/veterano-latigo.md) §18 | L08-P01 (a caballo), P03, P04, E01, E02, E06 |
| [policia-viejo](../../../../biblioteca/personajes/shadow-slave/policia-viejo.md) §18 | L06-P01, P02, P03, E01, E03, E06 |
| [policias-sala-blindada](../../../../biblioteca/personajes/shadow-slave/policias-sala-blindada.md) §18 | L04-P01 |
| [esclavos-caravana](../../../../biblioteca/personajes/shadow-slave/esclavos-caravana.md) §18 | L11-P01 a P10, E01 a E05; L10-O57 a O64 |
| [caballo-blanco-heroe](../../../../biblioteca/personajes/shadow-slave/caballo-blanco-heroe.md) §18 | L12-O58 a O61 |
| [soldados-imperiales](../../../../biblioteca/personajes/shadow-slave/soldados-imperiales.md) §18 | L12-O67 a O69 |
| [camino-empedrado](../../../../biblioteca/escenarios/shadow-slave/camino-empedrado.md) §10 | L12-O05, O06, O10, O13; L03-V03, V04, D06; luz de L03 para el momento B |
| [mundo-real-sunny](../../../../biblioteca/escenarios/shadow-slave/mundo-real-sunny.md) §10 | L09-D01, D02, D04 para REF-75; L09-V04; L10-O99 |
| [latigo-veterano](../../../../biblioteca/objetos/shadow-slave/latigo-veterano.md) §9 | L10-O30 a O38; L12-O28 a O32 |

## Decisiones (30 nov 2026)

1. **Héroe, expresión «Pensativo»** (L05-E05) para «observando la montaña con una expresión complicada» [✓ Vol 01 pág. 16]: **aplicada** en §9 de su ficha, como [◇ recomendado].
2. **Sunny, gesto de frío con los brazos cruzados** (L01-E08) en `SUNNY-F1a`: **aplicado** en §9 (expresiones) de su ficha, como [◇ recomendado], solo en planos sin acción.
3. **Qué hacer con el atlas como material del estudio** (lo decide Luis; mientras tanto se aplica así): guardarlo como referencia de poses y no como biblia de diseño. L13 y el diseño de vestuario de todas las láminas contradicen fichas ya aprobadas (oliva, trapos, carro, Rey, Hechizo).

Los puntos 1 y 2 entran en la revisión 2 con el resto de las fichas.

## Pendiente de otros puestos

1. **artista-prompts (aviso):** no hay que tocar ningún bloque de prompt por esta revisión. No subir láminas del atlas como imagen de referencia al motor: el estilo es otro y la ropa contradice las REF. Con los puntos 1 y 2 aplicados, hace falta el fragmento de la expresión «Pensativo» en §17 de `heroe.md` y la pose de frío en los bloques de `sunny.md`. Para REF-77, L12-O05 y O06 sirven de guía de composición del suelo y L03 de guía de luz, solo como descripción en texto.
2. **storyboard:** tiene a mano L06-P01 a P03 (la entrada del policía viejo, pág. 8), L08-P01 (el latigazo, desde el caballo), L01-P05 y L11-P01 a P10 (tropiezos y caídas), L07-P04 (Shifty hacia las bayas, pág. 17) y los ángulos de L13-G42 a G47. Elige él cuáles entran en los planos.
3. **supervisor-calidad:** revisar esta ficha en la revisión 2, junto con `fichas-llegada`, que sigue **pendiente**.

Crédito: *Shadow Slave*, de Guiltythree. Citas de la traducción al español de LatamNovels, Vol 01. Láminas del atlas: material aportado por Luis.
