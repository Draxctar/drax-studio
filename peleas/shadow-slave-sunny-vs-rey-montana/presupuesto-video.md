# Generación de video · Sunny vs. el Rey de la Montaña

Hoja del editor para Luis. Sigue el plan v1, que no cambia: 68 planos en video y 86 en imagen fija. Obra: *Shadow Slave*, de Guiltythree. Las decisiones de este documento son diseño del estudio [◇]; ninguna cambia lo que pasa en la novela.

**El modelo todavía no está decidido.** La idea provisional es usar un modelo barato para la mayoría de los planos y uno mejor para los golpes clave, marcados en la columna "Golpe clave". Las duraciones no están atadas a ningún modelo: en cada clip va la duración ideal y una alternativa (4, 5, 6, 8 o 10 s), según lo que permita el modelo elegido.

**Reglas comunes a todos los clips**
- **Fotograma inicial:** cada clip parte de la imagen de su plano en `prompts.md`. Si un clip da varios planos, parte de la imagen del primero.
- **Medio segundo de margen:** del clip se descarta siempre el primer medio segundo, porque muchos modelos arrancan casi parados o con un tirón. También se deja medio segundo al final.
- **Planos de golpe:** el tramo se cuenta desde el cuadro de contacto, porque el corte al plano del golpe cae justo ahí y el impact frame FX-01 se pone encima en edición.
- **Recortes:** como mucho un 120 % sobre el clip ya escalado a 1080p. Si el modelo entrega a 720p, conviene evitar los recortes en los detalles.
- **Duración alternativa:** si el modelo solo da la alternativa más corta, se pierde el margen; si da la más larga, se usa el mismo tramo y se descarta el resto.

---

## 0. Primera prueba de modelo: el plano 15 (bloque A)
Luis va a generar el plano **N.º 15, `BA-P1`**, en Seedance 2.0 Mini, Kling 3.0 Omni y PixVerse V6. Conviene generar los tres a partir de la misma imagen, con el mismo prompt y a 5 s, o a 4 s si el modelo no da 5 s.

**Aviso:** en el plan v1, `BA-P1` es una de las 86 imágenes fijas: la calma junto a la hoguera, con los prisioneros, Sunny y el corpulento. Por eso sirve para medir cómo se ve cada modelo, pero no cómo mueve la acción. **Propongo una segunda prueba** con el clip C03 (N.º 20–21, `BA-P6` y `BA-P7`, el zarpazo), que es un golpe clave, solo en los dos modelos que mejor salgan de la primera. Así se elige también el modelo mejor.

**Qué mirar en los tres clips de `BA-P1`, por orden de importancia**
1. **Fidelidad al fotograma inicial:**
   - las caras, la ropa y las cadenas de Sunny (`SUNNY-F1`) y del corpulento no cambian a lo largo del clip;
   - los grilletes no se funden con las muñecas;
   - nadie gana ni pierde dedos.
2. **Estilo:** la imagen sigue siendo anime oscuro de manhwa (línea limpia, sombras duras). Se descarta el modelo que la vuelva 3D, realista o "acuarelada".
3. **Qué se mueve y qué no:**
   - solo debe moverse lo que pide el prompt: fuego, chispas, humo, nieve, una respiración;
   - la cámara no debe moverse sola;
   - las figuras no deben patinar ni flotar;
   - no debe aparecer gente nueva.
4. **La oscuridad:** en una escena de noche con la hoguera como única luz no debe haber ruido, parpadeo de la luz entre cuadros ni negros que se vuelvan grises.
5. **El filtro:** que no aparezcan pies descalzos, sangre ni piel de más (las reglas de `prompts.md`).
6. **Cuánto se puede usar:** cuántos segundos limpios da el clip después de quitar el arranque, y si el primer cuadro coincide con la imagen o salta.
7. **Nitidez:** cómo se ve escalado a 1080p y con un recorte del 115 % (la prueba de los planos que comparten clip).
8. **Datos prácticos:**
   - duraciones disponibles (4, 5, 6, 8 o 10 s) y precio por segundo;
   - si se puede generar sin audio;
   - cuánto tarda en generar.

**Cómo se anota:** una línea por modelo en `registro.md`, con la nota de cada punto del 1 al 8 y la decisión: modelo barato, modelo de golpes clave o descartado. La anota el productor.

---

## 1 y 2. Orden de generación, duración del clip y tramo que se usa
El orden es el del montaje, empezando por el bloque A, y `BL-P5` (el látigo de la llegada) va al final. **Clip** es una generación; las filas con el mismo número salen del mismo clip, y "↑" quiere decir que la duración es la de la fila del primer plano. **Tramo** es la parte del clip que se monta, contada desde el principio del clip.

**Golpes clave:** 10 planos en 10 clips, para el modelo mejor: C02, C03, C07, C11, C27, C28, C33, C42, C46 y C50. Son los ocho golpes con FX-01, el despliegue del Rey y el arrastre del carro. Todos los planos que comparten clip con un golpe clave van con el modelo mejor.

En total son **53 clips para los 68 planos**: 13 clips dan 28 planos y 40 planos van cada uno en su propio clip. Los clips por duración ideal son:
- 4 s: 34 clips;
- 5 s: 14 clips;
- 6 s: 3 clips;
- 8 s: 2 clips.

C27 y C50 se partieron en dos (C27b y C50b); el motivo está en el punto 3.

| Clip | N.º | ID | Plan | Clip ideal | Alternativa | Tramo que se monta | Comparte clip | Golpe clave |
|---|---|---|---|---|---|---|---|---|
| C01 | 16 | `BA-P2` | 2 s | 4 s | 5 s | 0,5–2,5 s (se descarta el arranque) | No |  |
| C02 | 18 | `BA-P4` | 2 s | 8 s | 6 s | 0,5–2,5 s, recortado al 120 % sobre los ojos | C02, con `BA-P5` |  |
| C02 | 19 | `BA-P5` | 4 s | ↑ | ↑ | 2,5–6,5 s, el despliegue entero | C02, con `BA-P4` | sí |
| C03 | 20 | `BA-P6` | 2 s | 4 s | 5 s | 0,5–2,5 s (la garra sube) | C03, con `BA-P7` |  |
| C03 | 21 | `BA-P7` | 1 s | ↑ | ↑ | 1 s desde el cuadro de contacto (el corte cae ahí, FX-01 encima) | C03, con `BA-P6` | sí |
| C04 | 23 | `BA-P9` | 4 s | 5 s | 6 s | 0,5–4,5 s (se descarta el arranque) | No |  |
| C05 | 25 | `BB-P1` | 4 s | 5 s | 6 s | 0,5–4,5 s (se descarta el arranque) | No |  |
| C06 | 26 | `BB-P2` | 3 s | 4 s | 5 s | 0,5–3,5 s (se descarta el arranque) | No |  |
| C07 | 27 | `BB-P3` | 3 s | 5 s | 6 s | 0,5–3,5 s | C07, con `BB-P4` |  |
| C07 | 28 | `BB-P4` | 1 s | ↑ | ↑ | 1 s desde el tirón (cuadro de contacto) | C07, con `BB-P3` | sí |
| C08 | 29 | `BB-P5` | 3 s | 4 s | 5 s | 0,5–3,5 s (se descarta el arranque) | No |  |
| C09 | 32 | `BC-P1` | 3 s | 4 s | 5 s | 0,5–3,5 s (se descarta el arranque) | No |  |
| C10 | 33 | `BC-P2` | 3 s | 4 s | 5 s | 0,5–3,5 s (se descarta el arranque) | No |  |
| C11 | 34 | `BC-P3` | 1 s | 6 s | 8 s | 0,5–1,5 s, termina antes del contacto | C11, con `BC-P4`, `BC-P5` |  |
| C11 | 35 | `BC-P4` | 1 s | ↑ | ↑ | 1 s desde el tajo (contacto) | C11, con `BC-P3`, `BC-P5` | sí |
| C11 | 36 | `BC-P5` | 3 s | ↑ | ↑ | 2,5–5,5 s, la ráfaga | C11, con `BC-P3`, `BC-P4` |  |
| C12 | 38 | `BC-P7` | 2 s | 4 s | 5 s | 0,5–2,5 s (se descarta el arranque) | No |  |
| C13 | 39 | `BC-P8` | 4 s | 5 s | 6 s | 0,5–4,5 s (se descarta el arranque) | No |  |
| C14 | 40 | `BC-P9` | 3 s | 4 s | 5 s | 0,5–3,5 s (se descarta el arranque) | No |  |
| C15 | 41 | `BD-P1` | 4 s | 5 s | 6 s | 0,5–4,5 s (se descarta el arranque) | No |  |
| C16 | 42 | `BD-P2` | 2 s | 4 s | 5 s | 0,5–2,5 s (se descarta el arranque) | No |  |
| C17 | 43 | `BD-P3` | 2 s | 4 s | 5 s | 0,5–2,5 s (se descarta el arranque) | No |  |
| C18 | 45 | `BD-P5` | 2 s | 5 s | 6 s | 0,5–2,5 s | C18, con `BD-P6` |  |
| C18 | 46 | `BD-P6` | 2 s | ↑ | ↑ | 2,5–4,5 s, recortado al 120 % sobre la hoja | C18, con `BD-P5` |  |
| C19 | 50 | `BE-P1` | 3 s | 4 s | 5 s | 0,5–3,5 s (se descarta el arranque) | No |  |
| C20 | 51 | `BE-P2` | 3 s | 4 s | 5 s | 0,5–3,5 s (se descarta el arranque) | No |  |
| C21 | 52 | `BE-P3` | 3 s | 4 s | 5 s | 0,5–3,5 s (se descarta el arranque) | No |  |
| C22 | 53 | `BE-P4` | 3 s | 4 s | 5 s | 0,5–3,5 s (se descarta el arranque) | No |  |
| C23 | 54 | `BE-P5` | 2 s | 5 s | 6 s | 0,5–2,5 s | C23, con `BE-P6` |  |
| C23 | 55 | `BE-P6` | 2 s | ↑ | ↑ | 2,5–4,5 s | C23, con `BE-P5` |  |
| C24 | 56 | `BE-P7` | 2 s | 4 s | 5 s | 0,5–2,5 s (se descarta el arranque) | No |  |
| C25 | 57 | `BE-P8` | 2 s | 4 s | 5 s | 0,5–2,5 s (se descarta el arranque) | No |  |
| C26 | 58 | `BE-P9` | 3 s | 4 s | 5 s | 0,5–3,5 s (se descarta el arranque) | No |  |
| C27 | 59 | `BE-P10` | 2 s | 4 s | 5 s | 0,5–2,5 s | C27, con `BE-P11` |  |
| C27 | 60 | `BE-P11` | 1 s | ↑ | ↑ | 2,5–3,5 s: 1 s desde que el lazo toca el cuello, recortado al 115 % | C27, con `BE-P10` | sí |
| C27b | 61 | `BE-P12` | 4 s | 5 s | 6 s | 0,5–4,5 s; parte de su propia imagen (el Rey con el lazo, Shifty, Scholar y el carro) | No |  |
| C28 | 62 | `BF-P1` | 3 s | 8 s | 10 s | 0,5–3,5 s | C28, con `BF-P3`, `BF-P6` |  |
| C28 | 64 | `BF-P3` | 3 s | ↑ | ↑ | 4–7 s (mismo detalle, otro tramo) | C28, con `BF-P1`, `BF-P6` |  |
| C28 | 67 | `BF-P6` | 1 s | ↑ | ↑ | 7–8 s: desde que la rueda vence (cuadro de contacto) | C28, con `BF-P1`, `BF-P3` | sí |
| C29 | 63 | `BF-P2` | 2 s | 4 s | 5 s | 0,5–2,5 s (se descarta el arranque) | No |  |
| C30 | 65 | `BF-P4` | 2 s | 4 s | 5 s | 0,5–2,5 s (se descarta el arranque) | No |  |
| C31 | 68 | `BF-P7` | 3 s | 4 s | 5 s | 0,5–3,5 s (se descarta el arranque) | No |  |
| C32 | 69 | `BF-P8` | 2 s | 4 s | 5 s | 0,5–2,5 s (se descarta el arranque) | No |  |
| C33 | 70 | `BF-P9` | 2 s | 4 s | 5 s | 2 s desde que la cadena se tensa | No | sí |
| C34 | 77 | `BR-P5` | 3 s | 4 s | 5 s | 0,5–3,5 s (se descarta el arranque) | No |  |
| C35 | 78 | `BR-P6` | 4 s | 5 s | 6 s | 0,5–4,5 s (se descarta el arranque) | No |  |
| C36 | 85 | `BG-P3` | 5 s | 6 s | 8 s | 0,5–5,5 s (se descarta el arranque) | No |  |
| C37 | 87 | `BG-P5` | 2 s | 4 s | 5 s | 0,5–2,5 s (se descarta el arranque) | No |  |
| C38 | 88 | `BG-P6` | 3 s | 4 s | 5 s | 0,5–3,5 s (se descarta el arranque) | No |  |
| C39 | 92 | `BG-P10` | 2 s | 5 s | 6 s | 0,5–2,5 s | C39, con `BG-P11` |  |
| C39 | 93 | `BG-P11` | 2 s | ↑ | ↑ | 2,5–4,5 s, termina antes del choque | C39, con `BG-P10` |  |
| C40 | 100 | `BH-P3` | 1 s | 4 s | 5 s | 0,5–1,5 s | C40, con `BH-P4` |  |
| C40 | 101 | `BH-P4` | 1 s | ↑ | ↑ | 1 s desde que baja la hoja; el crujido cae en el corte | C40, con `BH-P3` |  |
| C41 | 113 | `BI-P9` | 3 s | 4 s | 5 s | 0,5–3,5 s (se descarta el arranque) | No |  |
| C42 | 115 | `BI-P11` | 2 s | 4 s | 5 s | 0,5–2,5 s | C42, con `BI-P12` |  |
| C42 | 116 | `BI-P12` | 1 s | ↑ | ↑ | 1 s desde el golpe (contacto) | C42, con `BI-P11` | sí |
| C43 | 120 | `BJ-P2` | 4 s | 5 s | 6 s | 0,5–4,5 s (se descarta el arranque) | No |  |
| C44 | 123 | `BJ-P5` | 2 s | 6 s | 8 s | 0,5–2,5 s (la campana aparece) | C44, con `BJ-P9` |  |
| C44 | 127 | `BJ-P9` | 2 s | ↑ | ↑ | el final del clip, 2 s (se deshace) | C44, con `BJ-P5` |  |
| C45 | 124 | `BJ-P6` | 2 s | 4 s | 5 s | 0,5–2,5 s (se descarta el arranque) | No |  |
| C46 | 132 | `BJ-P14` | 1 s | 4 s | 5 s | 1 s desde que la espada entra en la muñeca (contacto) | No | sí |
| C47 | 136 | `BK-P3` | 4 s | 5 s | 6 s | 0,5–4,5 s (se descarta el arranque) | No |  |
| C48 | 141 | `BK-P8` | 4 s | 5 s | 6 s | 0,5–4,5 s (se descarta el arranque) | No |  |
| C49 | 142 | `BK-P9` | 3 s | 4 s | 5 s | 0,5–3,5 s (se descarta el arranque) | No |  |
| C50b | 145 | `BK-P12` | 3 s | 4 s | 5 s | 0,5–3,5 s; parte de su propia imagen (las sombras despiertan, sin el Rey) | No |  |
| C50 | 146 | `BK-P13` | 2 s | 5 s | 6 s | 0,5–2,5 s; el clip arranca desde la imagen de BK-P13 | C50, con `BK-P14` |  |
| C50 | 147 | `BK-P14` | 2 s | ↑ | ↑ | 2,5–4 s: 1,5 s desde el tirón, después de los 12 fot. de negro que pone edición; la tinta que se disipa da la entrada de BK-P15 | C50, con `BK-P13` | sí |
| C51 | 10 | `BL-P5` | 3 s | 4 s | 5 s | 0,5–3,5 s (se descarta el arranque) | No |  |
---

## 3. Planos que salen del mismo clip
Hay 13 clips que dan más de un plano. En todos, la acción es seguida y la cámara no cambia, o el plano más cerrado sale de un recorte. El prompt de cada uno de esos clips tiene que pedir toda la acción y en el mismo orden; escribirlo le toca al artista de prompts.

| Clip | Planos | Cómo se sacan | Riesgo |
|---|---|---|---|
| C02 | `BA-P4` + `BA-P5` | Un solo movimiento: los ojos se abren y la cámara se aleja y sube mientras el bulto se despliega. `BA-P4` sale del principio, recortado sobre los ojos | **Alto:** el movimiento de cámara puede fallar. Si falla, se generan dos clips de 4 y 5 s |
| C03 | `BA-P6` + `BA-P7` | La garra sube y baja; Sunny salta | Bajo |
| C07 | `BB-P3` + `BB-P4` | Espalda contra espalda y luego el tirón | Bajo |
| C11 | `BC-P3` + `BC-P4` + `BC-P5` | La larva salta, Héroe la decapita y sigue con las demás | Medio: la silueta de Héroe tiene que mantenerse estable |
| C18 | `BD-P5` + `BD-P6` | El tajo y luego la hoja que resbala, recortada al 120 % | Medio: el detalle puede verse blando; si es así, se genera aparte un clip de 4 s |
| C23 | `BE-P5` + `BE-P6` | Héroe esquiva, sale volando y cae de pie | Bajo |
| C27 | `BE-P10` + `BE-P11` | El lazo vuela y cae en el cuello (recortado al 115 %). **Decisión del editor:** el clip se parte en dos. La imagen de BE-P10 no lleva a Shifty, a Scholar ni el carro, que salen en BE-P12; si el modelo tuviera que inventarlos, se perdería la continuidad. BE-P12 va en su propio clip, C27b | Bajo |
| C28 | `BF-P1` + `BF-P3` + `BF-P6` | El mismo detalle de las ruedas en tres tramos; en el montaje se intercalan con BF-P2, BF-P4 y BF-P5 | Bajo |
| C39 | `BG-P10` + `BG-P11` | El resbalón y la caída; el clip se corta antes del choque | Bajo |
| C40 | `BH-P3` + `BH-P4` | Un solo gesto: saca la espada y baja la hoja, que queda fuera de cuadro | Medio: la pierna no debe verse |
| C42 | `BI-P11` + `BI-P12` | Sunny se gira y el golpe lo estrella contra la pared, sin que se vea a Héroe | Bajo |
| C44 | `BJ-P5` + `BJ-P9` | Principio y final del mismo detalle de la palma: la campana aparece, se sostiene y se deshace. En el montaje los separan BJ-P6 a BJ-P8 | Bajo |
| C50 | `BK-P13` + `BK-P14` | **Decisión del editor:** el clip arranca desde la imagen de BK-P13, en la que ya están el Rey y los tentáculos, en lugar de retroceder la cámara desde BK-P12 para descubrir al Rey (riesgo alto: el modelo tendría que inventarlo). BK-P12, las sombras que despiertan sin el Rey, va en su propio clip, C50b. Los tentáculos atrapan y tiran; el último segundo, la tinta que se disipa, sirve de entrada a BK-P15 (que es fija) | Medio |

**No se reutilizan entre bloques:**
- **Los giros de cabeza del Rey** (`BE-P8`, `BF-P8`, `BG-P6`): `BF-P8` lleva el lazo en el cuello y `BG-P6` cambia de fase y de luz.
- **Las dos campanas** (`BR-P5` en el cap. 8 y `BJ-P5` en el cap. 13): la mano y la luz de Sunny son de otra fase (F2 contra F4).

Si hace falta ahorrar, `BR-P5` podría salir de C44 corrigiendo el color, pero solo si el supervisor de calidad lo aprueba.

---

## 4. Audio de los modelos de video
- **Qué pasa:** varios de estos modelos generan sonido junto con la imagen (efectos, ambiente y a veces voces o música). En este video eso choca con varias reglas de "Sonido y voz":
  - los cortes de SND-01 tienen que caer en un cuadro exacto;
  - el Rey casi no hace ruido y ruge una sola vez;
  - Sunny no habla;
  - la campana suena una sola vez;
  - en el silencio de la campana no puede sonar nada;
  - y voces, música y efectos van en pistas separadas para poder doblar.
- **Recomendación: silenciar todo el audio generado** y hacer el sonido entero con la biblioteca de sonido-voz (`biblioteca/sonidos.md`).
  - El audio de los clips no se importa a la línea de tiempo, ni siquiera como referencia.
  - Así suenan igual los 68 planos en video y los 86 en fija, que no tienen audio.
  - Si un clip trae una voz, un grito o música, no hay que repetirlo por eso.
- **Para el artista de prompts:** añadir a cada prompt de video "no dialogue, no music, no speech". Sirve para que el modelo no deforme bocas ni gestos intentando sincronizar una voz.
- **Para el productor y Luis:** si el modelo permite generar sin audio y así cuesta menos, generar sin audio.

---

## Para otros puestos
- **Luis y el productor:**
  - hacer la prueba del punto 0 y anotarla en `registro.md`;
  - decidir si se hace también la segunda prueba con C03;
  - elegir el modelo barato y el modelo de golpes clave;
  - decidir si se genera sin audio.
- **Artista de prompts:**
  - un prompt de imagen a video para cada uno de los 13 clips compartidos, que cubra todos sus planos en orden;
  - añadir "no dialogue, no music, no speech" a los prompts de video;
  - ajustar la duración de cada prompt a la del modelo elegido.
- **Supervisor de calidad:** aprobar qué planos van con el modelo mejor y, si llega a hacer falta, la reutilización de C44 para `BR-P5`.
- **Editor (yo):** cuando haya modelo, anotar en la lista de montaje de `pelea.md` el modelo y el clip de cada plano.
