# Bloque A en clips de 6 s · piloto

*Shadow Slave*, de **Guiltythree**. Bloque A · El Rey cae (cap. 4), de `BA-P1` a `BA-P10`, N.º 15 a 24, **32 s**.

| Campo | Valor |
|---|---|
| ID | `sunny-rey-BA-CLIPS6` |
| Versión | v1 |
| Responsable | editor |
| Revisor | supervisor-calidad (revisión 2 del piloto) |
| Fuentes | [`pelea.md`](../../01-guion/pelea.md): storyboard N.º 15–24 y "Montaje (Editor)". [`poses.md`](poses.md), [`presupuesto-video.md`](../../00-produccion/presupuesto-video.md) y [`clips-video.md`](../../03-prompts/clips-video.md) |

**Método de Luis.** Las pruebas van de una en una: un clip de 6 s cada vez, y el editor los junta en el montaje. Cada toma de Higgsfield admite **4 imágenes como máximo**.

**Lo que no cambia:**
- Los planos, el orden, la duración de cada plano (32 s en total) y los cortes del storyboard y de la coreografía. El montaje solo elige el tramo de cada clip.
- El eje de cámara: C1 desde la hoguera hacia la pared, con Sunny a la derecha del corpulento; C2 en contraplano; C3 a lo largo de la plataforma. Cada clip se rueda en una sola de esas cámaras, como pide `poses.md`.

**Imágenes disponibles hoy**
- **Aprobadas:** REF-12 v2 (con nota), `BA-P4` v1 y las hojas de las fichas: REF-01 v5, REF-02 v1, REF-03 v1, REF-15 v5, REF-17 v1, REF-20 v1, REF-36 v5, REF-37 v1 y REF-38 v1.
- **Por generar:** REF-65 (fondo C1), REF-66 (fondo C2) y las hojas de poses REF-68 (L1, el Rey), REF-69 (L2, Sunny y el corpulento), REF-70 (L3, las rocas) y REF-71 (L4, la larva).

Marcas: `[✓ pág. N]` lo dice el Vol 01; `[◇]` es diseño del estudio. Todos los tramos y el reparto en clips son diseño del estudio [◇].

---

## Resumen

| Orden | Clip | Planos (N.º · ID) | Cámara | Segundos del clip que se montan | Imágenes nuevas antes de generar |
|---|---|---|---|---|---|
| **1** | **A6-1** | 18 `BA-P4` + 19 `BA-P5` | C1 | P4 0,0–2,0 · P5 2,0–6,0 | **Ninguna** si se genera solo con el fotograma inicial. Para el fotograma final: REF-68, REF-65 y la imagen final |
| 2 | A6-2 | 16 `BA-P2` | C3 | P2 1,0–3,0 | REF-70 y la imagen inicial; la final es opcional |
| 3 | A6-3 | 23 `BA-P9` | C2 | P9 1,0–5,0 | REF-71, REF-66 y la imagen inicial; la final es opcional |
| 4 | A6-4 | 20 `BA-P6` + 21 `BA-P7` | C1 | P6 1,5–3,5 · P7 3,5–4,5 | REF-68, REF-69, REF-65 y la imagen inicial; la final es opcional |
| — | fijas | 15 `BA-P1`, 17 `BA-P3`, 22 `BA-P8`, 24 `BA-P10` | C1 y C2 | Siguen como **imágenes fijas** con el movimiento en edición (lista de montaje, punto 2). No gastan créditos de video | REF-65 (P1, P3, P8) y REF-66 (P10), más sus imágenes |

**Total: 4 clips de 6 s (24 s generados) para 6 planos y 13 s de montaje.** Los otros 19 s del bloque son las 4 fijas.

**El N.º 15 (`BA-P1`) como clip:** es el plano de la prueba de modelo de Luis. Si la prueba sale bien, se puede montar el clip en lugar de la fija: tramo 0,5–5,5 s, con un movimiento suave (fuego, humo, respiración, cámara quieta). No cambia la duración ni el ritmo, y no cuesta nada extra porque esa prueba ya se va a hacer. Si sale mal, `BA-P1` sigue como fija (E2 100→102 % con humo).

---

## A6-1 · `BA-P4` + `BA-P5` · los ojos y el despliegue · **va primero**
- **Por qué va primero:** es el único clip que se puede hacer **sin generar ninguna imagen antes**: parte de `BA-P4` v1, que ya está aprobada, y el Rey se sostiene con sus fichas aprobadas.
- **Cámara:** C1, contrapicado. Un solo movimiento: empieza en el primer plano de los ojos y la cámara se aleja y sube mientras el bulto se despliega.
- **Planos que cubre y segundos que se montan:**
  - **N.º 18 `BA-P4` (2 s): de 0,0 a 2,0 s del clip.** Aquí no se descarta el arranque, porque el primer cuadro es la imagen aprobada y los ojos se abren despacio.
  - **N.º 19 `BA-P5` (4 s): de 2,0 a 6,0 s.**
  - Si el modelo abre los ojos demasiado deprisa, `BA-P4` se monta con la imagen v1 fija y un empuje rápido (E3, 2 s), y `BA-P5` sale de los segundos 2,0 a 6,0 del clip.
- **Fotograma inicial:** `BA-P4` v1. Es la pose L1-2 en primer plano (el montículo con los cinco ojos) sobre la roca de C1.
- **Fotograma final (si el modelo lo admite):** la pose **L1-4** de REF-68 (el Rey en pie, al menos 4 m de alto y unas 2,5 alturas humanas en cuadro, encorvado, con los brazos colgando) sobre **REF-65**. Delante, los prisioneros caen en pánico (REF-38), sin ningún jinete. Es la imagen `BA-P5` v2, que todavía hay que rehacer (BA-QA-01).
- **Imágenes por toma (4 como máximo):**

| Toma | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Solo con inicio (**la primera prueba**) | `BA-P4` v1 · **aprobada** | REF-01 v5 · **aprobada** | REF-02 v1 · **aprobada** | REF-38 v1 · **aprobada** |
| Con inicio y final | `BA-P4` v1 · **aprobada** | `BA-P5` v2, la final · **por generar** (con REF-68 L1-4, REF-65 y REF-38) | REF-01 v5 · **aprobada** | REF-38 v1 · **aprobada** |

- **Lo que debe pedir el prompt** (lo escribe el artista de prompts): ningún jinete; los soldados van a pie [✓ pág. 16]; el Rey mide unas 2,5 alturas humanas, no 4 o 5 (BA-QA-01); al pie de la pared de roca; los prisioneros caen unos sobre otros, arrastrados por la cadena [✓ pág. 18]; "no dialogue, no music, no speech".










<!-- prompt A6-1 (artista-prompts) -->
### A6-1 · `BA-P4` + `BA-P5` · prompt de video, 6 s (artista-prompts, prompts v17)

**Imágenes que se adjuntan** (máximo 4; la 1 es el fotograma inicial):

1. `sunny-rey-BA-P4-v1.png` · `BA-P4` v1, aprobada
2. REF-01 v5 · `ref-01-rey-de-la-montana-f2-v5.png`
3. REF-02 v1 · `ref-02-rey-de-la-montana-cabeza-v1.png`
4. REF-38 v1 · `ref-38-esclavos-caravana-v1.png`

> **Aviso para artista-prompts (director de arte, 30 nov 2026):** la noche del ataque es **sin luna** [✓ Vol 01 pág. 25, decisión de Luis]. Quitar la luna y el filo de luz de luna de este bloque; la luz es la hoguera, el resplandor de la nieve y un cielo negro cubierto, sin estrellas (`campamento-hoguera.md` §3, §5 y §8). El bloque no lo toca el director de arte.

```
One single continuous shot, no cuts, the camera moves only as described below. The monster is the Mountain King exactly as in the references: five milky white blind eyes in an arc with no pupils that never move, no ears, four arms: two long many-jointed upper arms ending in bone claws as long as swords, two shorter lower arms with grey almost human hands, about two and a half times the height of the men, the rock wall behind it. Prisoners fall and scatter in panic, soldiers on foot only, no riders, no horses. No impact flash; full color throughout. Image 1 is the start frame: the low-angle close-up of the snow-covered mound of dirty fur with five milky white eyes, against the black rock wall. Image 2 is the character sheet of the Mountain King: keep its design exactly. Image 3 is the head detail sheet of the Mountain King: keep its five eyes and its mouth exactly. Image 4 is the group sheet of the chained prisoners: keep their clothing and chains exactly. 6-second shot, one continuous camera move, no cuts. 0 to 2 seconds: start exactly on image 1. Five milky white pupil-less eyes open slowly, one after another, in the mound, snow crumbling off the fur around them; the eyes are blind and stay fixed, they never move; a slow push toward the eyes. 2 to 6 seconds: the camera pulls back and tilts up in one smooth move while the mound unfolds at the foot of the rock wall: short thick legs, a thin hunched torso, four arms spreading, two long many-jointed upper arms ending in long bone claws and two shorter lower arms with grey almost human hands, the joints cracking and unfolding one by one, snow and ice sliding off the matted fur, until it stands at full height, about four meters tall, about two and a half times the height of the prisoners, hunched, the long arms hanging, blotting out the rock and the night sky. In the foreground the chained prisoners of image 4 fall in panic over one another, dragged by the long iron chain, not in an orderly line; imperial soldiers on foot among them; no riders and no mounted horses. The monster does not roar or howl. Camera: camera C1, from beside the bonfire toward the black rock wall, low angle; it starts as a close-up on the eyes and ends as a wide shot of the monster at full height in front of the rock wall; one continuous pull back and tilt up, no handheld shake. Character: the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin. Light and color: bonfire light from the front and from below on the monster, against the black rock wall, a thin cold blue rim of moonlight on its fur, the moon behind the camera and out of frame; the eyes bone white on black. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```
<!-- fin prompt A6-1 -->

## A6-2 · `BA-P2` · la lluvia de rocas
- **Cámara:** C3, contrapicado, a lo largo de la plataforma.
- **Planos que cubre y segundos que se montan:** **N.º 16 `BA-P2` (2 s): de 1,0 a 3,0 s del clip**, con el hielo reventando hacia los 2 s. De 0 a 1 s el modelo arranca; de 3 a 6 s queda margen (L3-4, Sunny baja el brazo).
- **Fotograma inicial:** la pose **L3-1** de REF-70 (Sunny de pie, rígido, mirando al cielo) sobre **REF-12 v2** desde C3. Es la imagen `BA-P2` v2, sin jinetes.
- **Fotograma final (si el modelo lo admite):** la pose **L3-3** (el hielo revienta delante de él y se cubre la cara con el antebrazo) sobre REF-12 v2.
- **Imágenes por toma:** 1. `BA-P2` v2, inicio · **por generar** (con REF-70 L3-1 y REF-12 v2); 2. `BA-P2` v2, final · **por generar** (opcional); 3. REF-03 v1 · **aprobada**; 4. REF-12 v2 · **aprobada**.
- **Antes de generar:** REF-70 y la imagen inicial (la final, si se usa).










<!-- prompt A6-2 (artista-prompts) -->
### A6-2 · `BA-P2` · prompt de video, 6 s (artista-prompts, prompts v17) · **pendiente de sus imágenes**

**Imágenes que se adjuntan** (máximo 4; la 1 es el fotograma inicial):

1. `sunny-rey-BA-P2-v3.png` · `BA-P2` v3, inicio, por generar
2. `sunny-rey-BA-P2-v3-final.png` · `BA-P2` v3, final, por generar (opcional; si no se usa, la toma va con 3 imágenes)
3. REF-03 v1 · `ref-03-sunny-f1-v1.png`
4. REF-12 v2 · `ref-12-campamento-hoguera-v2.png`

> **Aviso para artista-prompts (director de arte, 30 nov 2026):** noche **sin luna** [✓ Vol 01 pág. 25]. Cambiar «moon blue and churning orange firelight» por la luz de `campamento-hoguera.md` §5 (hoguera revuelta, resplandor de la nieve, cielo negro cubierto). Además, REF-12 v2 pasa a «regenerar» porque tiene luna: adjuntar REF-12 v3 cuando se apruebe.

```
One single continuous shot, static camera from the end of the paved road looking along the stone platform, no cuts, no zoom, no pan, no close-ups; only the camera shake on the impact. Soldiers on foot only, no riders, no horses. Sunny's feet stay out of frame. No impact flash; full color throughout. Image 1 is the start frame: Sunny standing rigid, looking up at the sky, on the stone platform of the camp. Image 2 is the end frame: Sunny covering his face with his forearm as a chunk of ice shatters in front of him. Image 3 is the character sheet of Sunny: keep his face, clothing and chains exactly. Image 4 is the empty camp: keep the rock ledge, the bonfire and the cart exactly. 6-second shot, no cuts. 0 to 1 second: start exactly on image 1; Sunny stands rigid, looking up; the first rocks and blocks of ice fall from the dark sky. 1 to 3 seconds: rocks and blocks of ice crash down on the camp and shatter into angular cube-shaped chunks; at about 2 seconds a chunk of ice the size of a torso shatters right in front of Sunny, he takes one step back and covers his face with his forearm; behind him the chained prisoners fall and drag each other down by the heavy chain; the long chain from his shackles runs out of the side of the frame toward the burly man. 3 to 6 seconds: he lowers his arm, crouched, looking toward the mountain wall, as the last debris settles. Imperial soldiers on foot shouting; no riders and no mounted horses. Camera: camera C3, along the stone platform, low angle, medium shot, static, with a violent camera shake on the impact at 2 seconds. Character: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey tunic with sleeves torn above the elbows, the back torn diagonally with dark stains, loose ragged dark grey trousers, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles. Sunny's feet out of frame. Light and color: moon blue and churning orange firelight. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```
<!-- fin prompt A6-2 -->

## A6-3 · `BA-P9` · el cadáver se vuelve larva
- **Cámara:** C2, picado, plano medio, siempre a contraluz de luna.
- **Planos que cubre y segundos que se montan:** **N.º 23 `BA-P9` (4 s): de 1,0 a 5,0 s del clip.** Se descarta el arranque y se deja 1 s de margen al final.
- **Fotograma inicial:** la pose **L4-1** de REF-71 (el cadáver tendido boca abajo, en silueta) sobre **REF-66**. Es la imagen `BA-P9` v2: sin jinetes y con la larva saliendo del corpulento calvo, no con pelo largo.
- **Fotograma final (si el modelo lo admite):** la pose **L4-5** (medio incorporado, aturdido, la cabeza ladeada) sobre REF-66. Si el filtro rechaza L4-4, se usa la variante de 4 poses de REF-71.
- **Imágenes por toma:** 1. `BA-P9` v2, inicio · **por generar**; 2. `BA-P9` v2, final · **por generar** (opcional); 3. REF-15 v5 · **aprobada**; 4. REF-36 v5 · **aprobada**.
- **Antes de generar:** REF-71, REF-66 y la imagen inicial.










<!-- prompt A6-3 (artista-prompts) -->
### A6-3 · `BA-P9` · prompt de video, 6 s (artista-prompts, prompts v17) · **pendiente de sus imágenes**

**Imágenes que se adjuntan** (máximo 4; la 1 es el fotograma inicial):

1. `sunny-rey-BA-P9-v3.png` · `BA-P9` v3, inicio, por generar
2. `sunny-rey-BA-P9-v3-final.png` · `BA-P9` v3, final, por generar (opcional; si no se usa, la toma va con 3 imágenes)
3. REF-15 v5 · `ref-15-larva-rey-montana-v5.png`
4. REF-36 v5 · `ref-36-esclavo-corpulento-v5.png`

> **Aviso para artista-prompts y editor (director de arte, 30 nov 2026):** noche **sin luna** [✓ Vol 01 pág. 25]. En este bloque, «in silhouette against the moon» y «cold moon backlight from the abyss» pasan a **contraluz de la hoguera**, con el abismo y el cielo negros detrás (`campamento-hoguera.md` §3 C2). La línea «Cámara» de A6-3 (del editor) dice «contraluz de luna»: es contraluz de la hoguera. REF-66 queda pendiente de reescritura.

```
One single continuous shot, locked-off static camera from the foot of the rock wall looking toward the bonfire and the abyss, no cuts, no zoom, no pan, no close-ups. Soldiers on foot only, no riders, no horses. No impact flash; full color throughout. Image 1 is the start frame: a fallen figure lying still face down, in silhouette against the moon. Image 2 is the end frame: the figure half risen, dazed, head tilted, as a humanoid larval creature in silhouette. Image 3 is the character sheet of the larval creature: keep its design exactly. Image 4 is the character sheet of the burly man: keep the bald head, the grey tunic and the shackles exactly. 6-second shot, no cuts, nothing graphic. 0 to 1 second: start exactly on image 1; the fallen figure lies still, face down, a dark silhouette on the right of the frame. 1 to 5 seconds: a fallen figure changing shape in silhouette, becoming a humanoid larval creature, unsettling but not graphic: the back arches slowly, bone spikes rising along the spine as clear dark shapes, the hands lengthen into claws, the head turns in profile and opens into a jagged shape with needle-like teeth only hinted at the edge, and it slowly half rises, dazed, head tilted. Only the outline and the size change, never the inside; the bald head, the ragged grey tunic and the iron shackles with the chain stay the same. 5 to 6 seconds: it holds, swaying slightly, sluggish. Dark blurred figures flee in the background; no riders and no mounted horses. Camera: camera C2, the reverse view from the foot of the rock wall toward the bonfire and the abyss, high angle, medium shot, static. Characters: the burly man: huge broad muscular bald man, bull neck, heavy brows, deep frown, scars on his arms and forehead, fully clothed in a sleeveless dark grey tunic stretched tight across the shoulders, the back of the tunic torn open diagonally, ragged dark grey trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain, a long iron chain running from the shackles; a humanoid larval creature, unsettling but not graphic: hulking human-shaped figure, bald head, unevenly swollen muscles, crest of bone spikes along the spine, long curved jet-black claws, ash-grey skin with a faint yellowish tint and no purple or mauve tones, worm-like shapes beneath, its face formed by a tall vertical jagged mouth lined with needle-like fangs, wearing a ragged grey tunic stretched tight and hanging in tatters, iron shackles on its wrists trailing a long chain, sluggish, head hanging. No liquids, no marks. Light and color: cold moon backlight from the abyss and campfire light, a sickly bile-yellow rim light on the silhouette, always backlit. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```
<!-- fin prompt A6-3 -->

## A6-4 · `BA-P6` + `BA-P7` · el zarpazo · golpe clave
- **Cámara:** C1, cámara baja. Sunny a la derecha del corpulento (BA-QA-02). El zarpazo baja en diagonal, de arriba a la izquierda hacia abajo a la derecha.
- **Planos que cubre y segundos que se montan:**
  - **N.º 20 `BA-P6` (2 s): de 1,5 a 3,5 s.** La garra llega arriba hacia los 2,5 s; los últimos 0,5 s van bajo SND-01.
  - **N.º 21 `BA-P7` (1 s): de 3,5 a 4,5 s**, desde el cuadro de contacto. Encima van el FX-01 y el FX-10 de edición.
  - De 4,5 a 6,0 s queda margen: L2-4, Sunny bajo el cuerpo. No se monta salvo que el storyboard decida mostrar el aplastamiento.
  - El prompt tiene que situar el contacto hacia los 3,5 s del clip.
- **Fotograma inicial:** la pose **L1-5** de REF-68 (el brazo alzado, la garra arriba a la izquierda) al fondo y la pose **L2-2** de REF-69 (Sunny agachado, a punto de saltar) en primer término, sobre **REF-65**. Es la imagen `BA-P6` v3.
- **Fotograma final (si el modelo lo admite):** el cuadro de contacto: la pose **L1-6** (el zarpazo ya abajo) y la **L2-3** (Sunny en el aire hacia la derecha, tirando de la cadena, con el corpulento en silueta delante del golpe) sobre REF-65. Es la imagen `BA-P7` v2b o v3, que Luis todavía no ha entregado. Va en color: el blanco y negro lo pone el editor.
- **Imágenes por toma:** 1. `BA-P6` v3, inicio · **por generar**; 2. `BA-P7` v3, final · **por generar** (opcional); 3. REF-01 v5 · **aprobada**; 4. REF-03 v1 · **aprobada**. REF-36 v5 entra en lugar de la final si el modelo no admite fotograma final.
- **Antes de generar:** REF-68, REF-69, REF-65 y la imagen inicial. Es el clip que más depende de imágenes nuevas, por eso va el último aunque sea el golpe clave.










<!-- prompt A6-4 (artista-prompts) -->
### A6-4 · `BA-P6` + `BA-P7` · prompt de video, 6 s (artista-prompts, prompts v17) · **pendiente de sus imágenes**

**Imágenes que se adjuntan** (máximo 4; la 1 es el fotograma inicial):

1. `sunny-rey-BA-P6-v4.png` · `BA-P6` v4, inicio, por generar
2. REF-01 v5 · `ref-01-rey-de-la-montana-f2-v5.png`
3. REF-02 v1 · `ref-02-rey-de-la-montana-cabeza-v1.png`
4. REF-36 v5 · `ref-36-esclavo-corpulento-v5.png`

Imágenes del supervisor (revisiones.md, «Revisión · prueba de video 1»). Sunny ya va en el fotograma inicial. El fotograma final (`sunny-rey-BA-P7-v3.png`, L1-6 + L2-3) no cabe con estas 4: si el modelo lo admite, que el supervisor diga cuál de las 4 sale.

> **Aviso para artista-prompts (director de arte, 30 nov 2026):** noche **sin luna** [✓ Vol 01 pág. 25]. Quitar «the moon behind the camera and out of frame, only a thin cold blue rim of moonlight»: el frío de los bordes es solo el resplandor de la nieve (`campamento-hoguera.md` §3 C1). REF-65 queda pendiente de reescritura.

```
One single continuous shot, locked-off static camera from beside the bonfire looking toward the rock wall, no cuts, no zoom, no pan, no close-ups. The monster is the Mountain King exactly as in the start frame and references: five milky white blind eyes in an arc with no pupils that never move, no ears, two long many-jointed upper arms ending in bone claws as long as swords, two shorter lower arms with grey almost human hands, about two and a half times the height of the men, the rock wall behind it. The burly man is completely bald, in a sleeveless dark grey tunic. Sunny stays on the right of the burly man and dives to the right and toward camera, the claw sweeping down diagonally from upper left to lower right onto the burly man. Prisoners fall and scatter in panic, soldiers on foot only, no riders, no horses. Sunny's feet stay out of frame. No impact flash; full color throughout. Image 1 is the start frame: the Mountain King raising one long arm in the background, Sunny crouched beside the burly man in the foreground. Image 2 is the character sheet of the Mountain King, with its scale: keep its design exactly. Image 3 is the head detail sheet of the Mountain King: keep its five eyes and its mouth exactly. Image 4 is the character sheet of the burly man: completely bald, keep his clothing and chains exactly. 6-second shot, no cuts, full color throughout. 0 to 1.5 seconds: start exactly on image 1; the long many-jointed arm rises slowly above the camp, the joints unfolding one by one. 1.5 to 2.5 seconds: the bone claw reaches the top at the upper left of the frame and holds; Sunny looks up, crouched, his weight on his right leg. 2.5 to 3.5 seconds: the claw sweeps down diagonally from the upper left to the lower right toward the burly man, a single-frame smear; Sunny throws himself to the right and toward the camera, pulling the chain with both hands. At about 3.5 seconds, the moment of the stroke: the burly man in dark silhouette crosses between Sunny and the claw, a burst of snow powder hides the moment, the claw never touching anyone in frame. 3.5 to 4.5 seconds: snow powder fills the air, the chain snaps taut. 4.5 to 6 seconds: Sunny lands on the ground under the burly man lying over him in shadow, only his arm and head visible, nothing graphic. Camera: camera C1, from the bonfire toward the black rock wall, low camera at hip height, locked-off static; no camera shake and no impact flash: FX-10 and FX-01 are added in editing. Characters: the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin; Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey tunic with sleeves torn above the elbows, the back torn diagonally with dark stains, loose ragged dark grey trousers, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; the burly man: huge broad muscular bald man, bull neck, heavy brows, deep frown, scars on his arms and forehead, fully clothed in a sleeveless dark grey tunic stretched tight across the shoulders, the back of the tunic torn open diagonally with dark stains along the tear, ragged dark grey trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain, a long iron chain running from the shackles. Sunny on the right of the burly man. Sunny's feet out of frame. Imperial soldiers on foot in the background; no riders and no mounted horses. Light and color: full color, churned orange bonfire light from the front against the black rock wall, the moon behind the camera and out of frame, only a thin cold blue rim of moonlight on the edges of the rocks and the snow. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```
<!-- fin prompt A6-4 -->

---

## Cómo se monta el bloque (no cambia la lista de montaje)

| N.º | ID | Entra | Dur. | Sale de |
|---|---|---|---|---|
| 15 | `BA-P1` | 1:01,0 | 5 s | Fija, E2 + humo. Si la prueba de modelo sale bien, su clip, de 0,5 a 5,5 s |
| 16 | `BA-P2` | 1:06,0 | 2 s | A6-2, de 1,0 a 3,0 s |
| 17 | `BA-P3` | 1:08,0 | 3 s | Fija, E2 100→103 %, en silencio |
| 18 | `BA-P4` | 1:11,0 | 2 s | A6-1, de 0,0 a 2,0 s |
| 19 | `BA-P5` | 1:13,0 | 4 s | A6-1, de 2,0 a 6,0 s |
| 20 | `BA-P6` | 1:17,0 | 2 s | A6-4, de 1,5 a 3,5 s; los últimos 0,5 s en SND-01 |
| 21 | `BA-P7` | 1:19,0 | 1 s | A6-4, de 3,5 a 4,5 s; FX-01 (2 fot.) y FX-10 al entrar |
| 22 | `BA-P8` | 1:20,0 | 4 s | Fija, con una sacudida residual de 4 fot. |
| 23 | `BA-P9` | 1:24,0 | 4 s | A6-3, de 1,0 a 5,0 s |
| 24 | `BA-P10` | 1:28,0 | 5 s | Fija, E1 100→112 % (N7) |

**El ritmo no cambia:** el bloque sigue en 32 s, con la calma P1–P3, la ráfaga P4–P7 (2-4-2-1 s), el respiro en P8 y la vuelta a un ritmo lento en P9–P10.

**Lo que cambia respecto a `presupuesto-video.md`:**
- Los clips del bloque A pasan a durar 6 s, en lugar de 4 a 8 s.
- C02 se queda en 6 s, en lugar de 8, y por eso `BA-P4` usa desde el segundo 0,0.

## Para otros puestos
- **Artista de prompts:** escribir los prompts de 6 s de A6-1 a A6-4, con los tiempos de arriba: en A6-4, el contacto hacia los 3,5 s; en A6-2, el hielo hacia los 2 s.
- **Luis:** generar en el orden 1 a 4, de una en una. Antes de A6-2, A6-3 y A6-4 hay que generar sus hojas e imágenes iniciales.
- **Supervisor de calidad:** revisar cada clip sobre el MP4 original, igual que las imágenes sobre el PNG original.
- **Storyboard:** decidir si el margen de A6-4 (L2-4, el aplastamiento) se monta.
