# Clips de video · Sunny vs. el Rey de la Montaña

Obra: *Shadow Slave*, de Guiltythree. Puesto: artista-prompts, sobre el orden de generación del editor (`presupuesto-video.md`) y los prompts v17 (`prompts.md`; máximo 4 imágenes por toma). Los planos con FX-01 van en color: el blanco y negro lo pone el editor. Las etiquetas [VIDEO] e [IMAGEN FIJA] de `prompts.md` no cambian.

## Prueba de modelo · clip C03 (`BA-P6` + `BA-P7`, el zarpazo)

Luis va a probar **Seedance 2.0 Mini, Kling 3.0 Omni y PixVerse V6**, todos con fotograma inicial y prompt. El editor propone hacer primero `BA-P1` (una imagen fija, sirve para ver el aspecto) y repetir este clip, que es un golpe clave, en los dos modelos que mejor salgan. Genera los modelos con **la misma imagen, el mismo prompt y la misma duración**.

### C03 · `BA-P6` + `BA-P7` · **GOLPE CLAVE**

- **Planos que salen de él:** N.º 20 `BA-P6` (2 s), N.º 21 `BA-P7` (1 s).
- **Fotograma inicial:** `sunny-rey-BA-P6-v4.png`, la imagen de N.º 20 (prompt **Imagen** de ese plano en `prompts.md`, en composición). Genérala primero, con estas imágenes adjuntas, en este orden:
  - image 1: REF-68 · L1-5 (Rey de la Montaña · hoja de poses L1, se despliega y ataca (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-01 v5 y REF-02 como referencia de imagen).
  - image 2: REF-69 · L2-2 (Sunny · hoja de poses L2, encadenado al corpulento (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-03, REF-36 y REF-17 como referencia de imagen).
  - image 3: REF-65 (Campamento de la hoguera · fondo C1, desde la hoguera hacia la pared (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-12 v2 (`ref-12-campamento-hoguera-v2.png`) como referencia de imagen).
- **Imágenes que adjuntar en la toma de video** (máximo 4; supervisor, revisiones.md «Revisión · prueba de video 1»): 1. `sunny-rey-BA-P6-v4.png` (fotograma inicial, obligatorio; no usar `BA-P6` v2); 2. REF-01 v5; 3. REF-02; 4. REF-36. Sunny ya va en el fotograma inicial; si sobra un hueco, REF-03. Delante del prompt va el prefijo del supervisor (ya incluido abajo).
- **Fotograma final** (si el modelo lo admite): `sunny-rey-BA-P7-v3.png`, la imagen de `BA-P7` (REF-68 · L1-6 + REF-69 · L2-3): el cuadro de contacto. No cabe junto a las 4 imágenes del supervisor: si el modelo lo admite, que el supervisor diga cuál de ellas sale.
- **Duración:** ideal 4 s; alternativa 5 s.
- **Tramo que monta el editor:** `BA-P6` 0,5–2,5 s (la garra sube); `BA-P7` 1 s desde el cuadro de contacto (el corte cae ahí, FX-01 encima).
- **Golpe clave** (modelo mejor): `BA-P7`.

**Prompt** · Posible rechazo del filtro (2026-11-29). Se deja como está.
```
One single continuous shot, locked-off static camera from beside the bonfire looking toward the rock wall, no cuts, no zoom, no pan, no close-ups. The monster is the Mountain King exactly as in the start frame and references: five milky white blind eyes in an arc with no pupils that never move, no ears, two long many-jointed upper arms ending in bone claws as long as swords, two shorter lower arms with grey almost human hands, about two and a half times the height of the men, the rock wall behind it. The burly man is completely bald, in a sleeveless dark grey tunic. Sunny stays on the right of the burly man and dives to the right and toward camera, the claw sweeping down diagonally from upper left to lower right onto the burly man. Prisoners fall and scatter in panic, soldiers on foot only, no riders, no horses. Sunny's feet stay out of frame. No impact flash; full color throughout. The long many-jointed arm rises slowly above the camp, joints unfolding one by one, the bone claw catching the firelight; Sunny looks up; hold half a second at the top. Then Sunny dives sideways yanking the chain, the claw falls in a single frame with a smear, full color throughout, the burly man's figure in dark silhouette at the moment of the hit, the blow itself hidden. Static camera until a camera shake in the direction of the hit. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

**Prompt · variante segura**
```
One single continuous shot, locked-off static camera from beside the bonfire looking toward the rock wall, no cuts, no zoom, no pan, no close-ups. The monster is the Mountain King exactly as in the start frame and references: five milky white blind eyes in an arc with no pupils that never move, no ears, two long many-jointed upper arms ending in bone claws as long as swords, two shorter lower arms with grey almost human hands, about two and a half times the height of the men, the rock wall behind it. The burly man is completely bald, in a sleeveless dark grey tunic. Sunny stays on the right of the burly man and dives to the right and toward camera, the claw sweeping down diagonally from upper left to lower right onto the burly man. Prisoners fall and scatter in panic, soldiers on foot only, no riders, no horses. Sunny's feet stay out of frame. No impact flash; full color throughout. The long many-jointed arm rises slowly above the camp, joints unfolding one by one, the bone claw in silhouette catching the firelight; Sunny looks up; hold half a second at the top. Then Sunny dives sideways yanking the chain, the claw sweeps down in a single frame with a smear and a burst of snow powder fills the space beside him, the claw never touching anyone in frame, the chain jerks taut, full color throughout. Static camera until a camera shake in the direction of the blow. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

**Qué mirar**, por orden de importancia (la lista del editor para la primera prueba, en `presupuesto-video.md` §0, aplicada a este clip):

1. **Fidelidad al fotograma inicial:**
   - las caras, la ropa y las cadenas de Sunny (`SUNNY-F1`) y del corpulento no cambian a lo largo del clip, y el Rey (`REY-F2`) mantiene sus codos, su pelaje y sus garras;
   - los grilletes no se funden con las muñecas;
   - nadie gana ni pierde dedos.
2. **Estilo:** la imagen sigue siendo anime oscuro de manhwa (línea limpia, sombras duras). Se descarta el modelo que la vuelva 3D, realista o "acuarelada".
3. **Qué se mueve y qué no:**
   - solo debe moverse lo que pide el prompt;
   - la cámara no debe moverse sola;
   - las figuras no deben patinar ni flotar;
   - no debe aparecer gente nueva.
4. **La oscuridad:** con la hoguera como única luz no debe haber ruido, parpadeo de la luz entre cuadros ni negros que se vuelvan grises.
5. **El filtro:** que no aparezcan pies descalzos, sangre ni piel de más (las reglas de `prompts.md`).
6. **Cuánto se puede usar:** cuántos segundos limpios da el clip después de quitar el arranque, y si el primer cuadro coincide con la imagen o salta. Aquí, además, que haya un cuadro de contacto claro: el editor monta `BA-P7` 1 s desde ese cuadro, con FX-01 encima.
7. **Nitidez:** cómo se ve escalado a 1080p y con un recorte del 115 %.
8. **Datos prácticos:**
   - duraciones disponibles (4, 5, 6, 8 o 10 s) y precio por segundo;
   - si se puede generar sin audio;
   - cuánto tarda en generar.

**Cómo se anota:** una línea por modelo en `registro.md`, con la nota de cada punto del 1 al 8 y la decisión: modelo barato, modelo de golpes clave o descartado. La anota el productor.

---

## Bloque A en clips de 6 s (`piloto-bloque-a/clips-6s.md`, editor)

Se generan de uno en uno, en este orden, con 4 imágenes como máximo por toma. Sustituyen a C01–C04 para el piloto del bloque A. **A6-1 va primero:** no necesita ninguna imagen nueva.

### A6-1 · `BA-P4` + `BA-P5` · prompt de video, 6 s

**Imágenes que se adjuntan** (máximo 4; la 1 es el fotograma inicial):

1. `sunny-rey-BA-P4-v1.png` · `BA-P4` v1, aprobada
2. REF-01 v5 · `ref-01-rey-de-la-montana-f2-v5.png`
3. REF-02 v1 · `ref-02-rey-de-la-montana-cabeza-v1.png`
4. REF-38 v1 · `ref-38-esclavos-caravana-v1.png`

> **Aviso para artista-prompts (director de arte, 30 nov 2026):** la noche del ataque es **sin luna** [✓ Vol 01 pág. 25, decisión de Luis]. Quitar «a thin cold blue rim of moonlight on its fur, the moon behind the camera»: el frío del pelaje es solo el resplandor de la nieve (`campamento-hoguera.md` §3 C1, §5, §8).

```
One single continuous shot, no cuts, the camera moves only as described below. The monster is the Mountain King exactly as in the references: five milky white blind eyes in an arc with no pupils that never move, no ears, four arms: two long many-jointed upper arms ending in bone claws as long as swords, two shorter lower arms with grey almost human hands, about two and a half times the height of the men, the rock wall behind it. Prisoners fall and scatter in panic, soldiers on foot only, no riders, no horses. No impact flash; full color throughout. Image 1 is the start frame: the low-angle close-up of the snow-covered mound of dirty fur with five milky white eyes, against the black rock wall. Image 2 is the character sheet of the Mountain King: keep its design exactly. Image 3 is the head detail sheet of the Mountain King: keep its five eyes and its mouth exactly. Image 4 is the group sheet of the chained prisoners: keep their clothing and chains exactly. 6-second shot, one continuous camera move, no cuts. 0 to 2 seconds: start exactly on image 1. Five milky white pupil-less eyes open slowly, one after another, in the mound, snow crumbling off the fur around them; the eyes are blind and stay fixed, they never move; a slow push toward the eyes. 2 to 6 seconds: the camera pulls back and tilts up in one smooth move while the mound unfolds at the foot of the rock wall: short thick legs, a thin hunched torso, four arms spreading, two long many-jointed upper arms ending in long bone claws and two shorter lower arms with grey almost human hands, the joints cracking and unfolding one by one, snow and ice sliding off the matted fur, until it stands at full height, about four meters tall, about two and a half times the height of the prisoners, hunched, the long arms hanging, blotting out the rock and the night sky. In the foreground the chained prisoners of image 4 fall in panic over one another, dragged by the long iron chain, not in an orderly line; imperial soldiers on foot among them; no riders and no mounted horses. The monster does not roar or howl. Camera: camera C1, from beside the bonfire toward the black rock wall, low angle; it starts as a close-up on the eyes and ends as a wide shot of the monster at full height in front of the rock wall; one continuous pull back and tilt up, no handheld shake. Character: the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin. Light and color: bonfire light from the front and from below on the monster, against the black rock wall, a thin cold blue rim of moonlight on its fur, the moon behind the camera and out of frame; the eyes bone white on black. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### A6-2 · `BA-P2` · prompt de video, 6 s · **pendiente de sus imágenes**

**Imágenes que se adjuntan** (máximo 4; la 1 es el fotograma inicial):

1. `sunny-rey-BA-P2-v3.png` · `BA-P2` v3, inicio, por generar
2. `sunny-rey-BA-P2-v3-final.png` · `BA-P2` v3, final, por generar (opcional; si no se usa, la toma va con 3 imágenes)
3. REF-03 v1 · `ref-03-sunny-f1-v1.png`
4. REF-12 v2 · `ref-12-campamento-hoguera-v2.png`

> **Aviso para artista-prompts (director de arte, 30 nov 2026):** noche **sin luna** [✓ Vol 01 pág. 25]. Cambiar «moon blue and churning orange firelight» por la luz de `campamento-hoguera.md` §5. REF-12 v2 pasa a «regenerar» (tiene luna): adjuntar REF-12 v3 cuando se apruebe.

```
One single continuous shot, static camera from the end of the paved road looking along the stone platform, no cuts, no zoom, no pan, no close-ups; only the camera shake on the impact. Soldiers on foot only, no riders, no horses. Sunny's feet stay out of frame. No impact flash; full color throughout. Image 1 is the start frame: Sunny standing rigid, looking up at the sky, on the stone platform of the camp. Image 2 is the end frame: Sunny covering his face with his forearm as a chunk of ice shatters in front of him. Image 3 is the character sheet of Sunny: keep his face, clothing and chains exactly. Image 4 is the empty camp: keep the rock ledge, the bonfire and the cart exactly. 6-second shot, no cuts. 0 to 1 second: start exactly on image 1; Sunny stands rigid, looking up; the first rocks and blocks of ice fall from the dark sky. 1 to 3 seconds: rocks and blocks of ice crash down on the camp and shatter into angular cube-shaped chunks; at about 2 seconds a chunk of ice the size of a torso shatters right in front of Sunny, he takes one step back and covers his face with his forearm; behind him the chained prisoners fall and drag each other down by the heavy chain; the long chain from his shackles runs out of the side of the frame toward the burly man. 3 to 6 seconds: he lowers his arm, crouched, looking toward the mountain wall, as the last debris settles. Imperial soldiers on foot shouting; no riders and no mounted horses. Camera: camera C3, along the stone platform, low angle, medium shot, static, with a violent camera shake on the impact at 2 seconds. Character: Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey tunic with sleeves torn above the elbows, the back torn diagonally with dark stains, loose ragged dark grey trousers, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles. Sunny's feet out of frame. Light and color: moon blue and churning orange firelight. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### A6-3 · `BA-P9` · prompt de video, 6 s · **pendiente de sus imágenes**

**Imágenes que se adjuntan** (máximo 4; la 1 es el fotograma inicial):

1. `sunny-rey-BA-P9-v3.png` · `BA-P9` v3, inicio, por generar
2. `sunny-rey-BA-P9-v3-final.png` · `BA-P9` v3, final, por generar (opcional; si no se usa, la toma va con 3 imágenes)
3. REF-15 v5 · `ref-15-larva-rey-montana-v5.png`
4. REF-36 v5 · `ref-36-esclavo-corpulento-v5.png`

> **Aviso para artista-prompts (director de arte, 30 nov 2026):** noche **sin luna** [✓ Vol 01 pág. 25]. «in silhouette against the moon» y «cold moon backlight from the abyss» pasan a **contraluz de la hoguera**, con el abismo y el cielo negros detrás (`campamento-hoguera.md` §3 C2). REF-66 queda pendiente de reescritura.

```
One single continuous shot, locked-off static camera from the foot of the rock wall looking toward the bonfire and the abyss, no cuts, no zoom, no pan, no close-ups. Soldiers on foot only, no riders, no horses. No impact flash; full color throughout. Image 1 is the start frame: a fallen figure lying still face down, in silhouette against the moon. Image 2 is the end frame: the figure half risen, dazed, head tilted, as a humanoid larval creature in silhouette. Image 3 is the character sheet of the larval creature: keep its design exactly. Image 4 is the character sheet of the burly man: keep the bald head, the grey tunic and the shackles exactly. 6-second shot, no cuts, nothing graphic. 0 to 1 second: start exactly on image 1; the fallen figure lies still, face down, a dark silhouette on the right of the frame. 1 to 5 seconds: a fallen figure changing shape in silhouette, becoming a humanoid larval creature, unsettling but not graphic: the back arches slowly, bone spikes rising along the spine as clear dark shapes, the hands lengthen into claws, the head turns in profile and opens into a jagged shape with needle-like teeth only hinted at the edge, and it slowly half rises, dazed, head tilted. Only the outline and the size change, never the inside; the bald head, the ragged grey tunic and the iron shackles with the chain stay the same. 5 to 6 seconds: it holds, swaying slightly, sluggish. Dark blurred figures flee in the background; no riders and no mounted horses. Camera: camera C2, the reverse view from the foot of the rock wall toward the bonfire and the abyss, high angle, medium shot, static. Characters: the burly man: huge broad muscular bald man, bull neck, heavy brows, deep frown, scars on his arms and forehead, fully clothed in a sleeveless dark grey tunic stretched tight across the shoulders, the back of the tunic torn open diagonally, ragged dark grey trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain, a long iron chain running from the shackles; a humanoid larval creature, unsettling but not graphic: hulking human-shaped figure, bald head, unevenly swollen muscles, crest of bone spikes along the spine, long curved jet-black claws, ash-grey skin with a faint yellowish tint and no purple or mauve tones, worm-like shapes beneath, its face formed by a tall vertical jagged mouth lined with needle-like fangs, wearing a ragged grey tunic stretched tight and hanging in tatters, iron shackles on its wrists trailing a long chain, sluggish, head hanging. No liquids, no marks. Light and color: cold moon backlight from the abyss and campfire light, a sickly bile-yellow rim light on the silhouette, always backlit. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### A6-4 · `BA-P6` + `BA-P7` · prompt de video, 6 s · **pendiente de sus imágenes**

**Imágenes que se adjuntan** (máximo 4; la 1 es el fotograma inicial):

1. `sunny-rey-BA-P6-v4.png` · `BA-P6` v4, inicio, por generar
2. REF-01 v5 · `ref-01-rey-de-la-montana-f2-v5.png`
3. REF-02 v1 · `ref-02-rey-de-la-montana-cabeza-v1.png`
4. REF-36 v5 · `ref-36-esclavo-corpulento-v5.png`

Imágenes del supervisor (revisiones.md, «Revisión · prueba de video 1»). Sunny ya va en el fotograma inicial. El fotograma final (`sunny-rey-BA-P7-v3.png`, L1-6 + L2-3) no cabe con estas 4: si el modelo lo admite, que el supervisor diga cuál de las 4 sale.

> **Aviso para artista-prompts (director de arte, 30 nov 2026):** noche **sin luna** [✓ Vol 01 pág. 25]. Quitar «the moon behind the camera and out of frame, only a thin cold blue rim of moonlight»: el frío es solo el resplandor de la nieve (`campamento-hoguera.md` §3 C1). REF-65 queda pendiente de reescritura.

```
One single continuous shot, locked-off static camera from beside the bonfire looking toward the rock wall, no cuts, no zoom, no pan, no close-ups. The monster is the Mountain King exactly as in the start frame and references: five milky white blind eyes in an arc with no pupils that never move, no ears, two long many-jointed upper arms ending in bone claws as long as swords, two shorter lower arms with grey almost human hands, about two and a half times the height of the men, the rock wall behind it. The burly man is completely bald, in a sleeveless dark grey tunic. Sunny stays on the right of the burly man and dives to the right and toward camera, the claw sweeping down diagonally from upper left to lower right onto the burly man. Prisoners fall and scatter in panic, soldiers on foot only, no riders, no horses. Sunny's feet stay out of frame. No impact flash; full color throughout. Image 1 is the start frame: the Mountain King raising one long arm in the background, Sunny crouched beside the burly man in the foreground. Image 2 is the character sheet of the Mountain King, with its scale: keep its design exactly. Image 3 is the head detail sheet of the Mountain King: keep its five eyes and its mouth exactly. Image 4 is the character sheet of the burly man: completely bald, keep his clothing and chains exactly. 6-second shot, no cuts, full color throughout. 0 to 1.5 seconds: start exactly on image 1; the long many-jointed arm rises slowly above the camp, the joints unfolding one by one. 1.5 to 2.5 seconds: the bone claw reaches the top at the upper left of the frame and holds; Sunny looks up, crouched, his weight on his right leg. 2.5 to 3.5 seconds: the claw sweeps down diagonally from the upper left to the lower right toward the burly man, a single-frame smear; Sunny throws himself to the right and toward the camera, pulling the chain with both hands. At about 3.5 seconds, the moment of the stroke: the burly man in dark silhouette crosses between Sunny and the claw, a burst of snow powder hides the moment, the claw never touching anyone in frame. 3.5 to 4.5 seconds: snow powder fills the air, the chain snaps taut. 4.5 to 6 seconds: Sunny lands on the ground under the burly man lying over him in shadow, only his arm and head visible, nothing graphic. Camera: camera C1, from the bonfire toward the black rock wall, low camera at hip height, locked-off static; no camera shake and no impact flash: FX-10 and FX-01 are added in editing. Characters: the Mountain King: hunched four-meter-tall monster with thick matted dirty yellowish-grey fur, short thick legs, thin hunched torso, two long many-jointed upper arms ending in long bone claws like sabres, two shorter lower arms with grey almost human hands, five milky white blind eyes in an arc that never move, very wide mouth of long jagged teeth dripping drool, worm-like shapes moving under the skin; Sunny: slight, lean young man, short and narrow-shouldered, pale skin, dark circles under his eyes, gaunt narrow face, very dark grey wary eyes, messy black hair to his eyebrows, fully clothed in a ragged ash-grey tunic with sleeves torn above the elbows, the back torn diagonally with dark stains, loose ragged dark grey trousers, feet wrapped in dirty brown cloth rags, heavy iron shackles on both wrists joined by a short iron chain, a long iron chain running from the shackles; the burly man: huge broad muscular bald man, bull neck, heavy brows, deep frown, scars on his arms and forehead, fully clothed in a sleeveless dark grey tunic stretched tight across the shoulders, the back of the tunic torn open diagonally with dark stains along the tear, ragged dark grey trousers, feet wrapped in cloth rags, iron shackles on both wrists joined by a short chain, a long iron chain running from the shackles. Sunny on the right of the burly man. Sunny's feet out of frame. Imperial soldiers on foot in the background; no riders and no mounted horses. Light and color: full color, churned orange bonfire light from the front against the black rock wall, the moon behind the camera and out of frame, only a thin cold blue rim of moonlight on the edges of the rocks and the snow. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

---

## Los 53 clips, en el orden del editor

**68 planos [VIDEO] en 53 clips:** 13 clips dan 28 planos y 40 planos van en su propio clip. **Golpes clave** (modelo mejor): C02, C03, C07, C11, C27, C28, C33, C42, C46, C50. Duración ideal: 4 s: 34 clips, 5 s: 14 clips, 6 s: 3 clips, 8 s: 2 clips.

**Cómo están hechos:**
- Un único prompt por clip, en inglés y sin nada propio de un modelo, para pegarlo igual en los tres. Las duraciones van fuera del prompt: elige la ideal o la alternativa según el modelo.
- Los clips de un solo plano usan el prompt de imagen a video de ese plano en `prompts.md`, sin cambios. Los compartidos llevan un prompt que pide toda la acción de sus planos en el orden en que se montan, sin cambiar de cámara.
- Todos terminan con: `Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech`. El audio que genere el modelo no se usa (ver `presupuesto-video.md` §4).
- El fotograma inicial es siempre la imagen del primer plano del clip; se genera antes, con las hojas que se indican.

### C01 · `BA-P2`

- **Planos que salen de él:** N.º 16 `BA-P2` (2 s).
- **Fotograma inicial:** `sunny-rey-BA-P2-v3.png`, la imagen de N.º 16 (prompt **Imagen** de ese plano en `prompts.md`, en composición). Genérala primero, con estas imágenes adjuntas, en este orden:
  - image 1: REF-70 · L3-1 (Sunny · hoja de poses L3, bajo la lluvia de rocas (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-03 y REF-17 como referencia de imagen).
  - image 2: REF-12 (Campamento de la hoguera): **aprobada** con nota → `ref-12-campamento-hoguera-v2.png (archivo de Luis; falta subirlo a biblioteca/escenarios/shadow-slave/referencias/ y anotarlo en la ficha)`.
- **Fotograma final** (si el modelo lo admite): `sunny-rey-BA-P2-v3-final.png`, pose REF-70 · L3-3 (prompt «fotograma final» de `BA-P2`). L3-4 queda como colchón del clip.
- **Duración:** ideal 4 s; alternativa 5 s.
- **Tramo que monta el editor:** `BA-P2` 0,5–2,5 s (se descarta el arranque).

```
Rocks and blocks of ice rain down from the dark sky and shatter into angular cube-shaped chunks on impact, figures flinch and scatter, the bonfire flares; violent camera shake. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C02 · `BA-P4` + `BA-P5` · **GOLPE CLAVE**

- **Planos que salen de él:** N.º 18 `BA-P4` (2 s), N.º 19 `BA-P5` (4 s).
- **Fotograma inicial:** `sunny-rey-BA-P4-v1.png`, la imagen de N.º 18 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-02 (Rey de la Montaña · hoja de detalle de cabeza): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-02-rey-de-la-montana-cabeza-v1.png`.
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
  - REF-65 (Campamento de la hoguera · fondo C1, desde la hoguera hacia la pared (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-12 v2 (`ref-12-campamento-hoguera-v2.png`) como referencia de imagen).
- **Fotograma final** (si el modelo lo admite): `sunny-rey-BA-P5-v3-final.png`, pose REF-68 · L1-4 (prompt «fotograma final» de `BA-P5`). El inicio es la imagen de `BA-P4` v1 (L1-2).
- **Duración:** ideal 8 s; alternativa 6 s.
- **Tramo que monta el editor:** `BA-P4` 0,5–2,5 s, recortado al 120 % sobre los ojos; `BA-P5` 2,5–6,5 s, el despliegue entero.
- **Golpe clave** (modelo mejor): `BA-P5`.

```
Five milky white pupil-less eyes open one after another in the snow-covered mound of fur, snow crumbling off the fur around them. Then, in one continuous move, the camera pulls back and tilts up as the mound unfolds and rises to full height, short thick legs, four arms spreading, joints cracking, snow sliding off the fur, until the monster blots out the rock and the night sky. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C03 · `BA-P6` + `BA-P7` · **GOLPE CLAVE**

- **Planos que salen de él:** N.º 20 `BA-P6` (2 s), N.º 21 `BA-P7` (1 s).
- **Fotograma inicial:** `sunny-rey-BA-P6-v4.png`, la imagen de N.º 20 (prompt **Imagen** de ese plano en `prompts.md`, en composición). Genérala primero, con estas imágenes adjuntas, en este orden:
  - image 1: REF-68 · L1-5 (Rey de la Montaña · hoja de poses L1, se despliega y ataca (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-01 v5 y REF-02 como referencia de imagen).
  - image 2: REF-69 · L2-2 (Sunny · hoja de poses L2, encadenado al corpulento (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-03, REF-36 y REF-17 como referencia de imagen).
  - image 3: REF-65 (Campamento de la hoguera · fondo C1, desde la hoguera hacia la pared (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-12 v2 (`ref-12-campamento-hoguera-v2.png`) como referencia de imagen).
- **Imágenes que adjuntar en la toma de video** (máximo 4; supervisor, revisiones.md «Revisión · prueba de video 1»): 1. `sunny-rey-BA-P6-v4.png` (fotograma inicial, obligatorio; no usar `BA-P6` v2); 2. REF-01 v5; 3. REF-02; 4. REF-36. Sunny ya va en el fotograma inicial; si sobra un hueco, REF-03. Delante del prompt va el prefijo del supervisor (ya incluido abajo).
- **Fotograma final** (si el modelo lo admite): `sunny-rey-BA-P7-v3.png`, la imagen de `BA-P7` (REF-68 · L1-6 + REF-69 · L2-3): el cuadro de contacto. No cabe junto a las 4 imágenes del supervisor: si el modelo lo admite, que el supervisor diga cuál de ellas sale.
- **Duración:** ideal 4 s; alternativa 5 s.
- **Tramo que monta el editor:** `BA-P6` 0,5–2,5 s (la garra sube); `BA-P7` 1 s desde el cuadro de contacto (el corte cae ahí, FX-01 encima).
- **Golpe clave** (modelo mejor): `BA-P7`.

**Prompt** · Posible rechazo del filtro (2026-11-29). Se deja como está.
```
One single continuous shot, locked-off static camera from beside the bonfire looking toward the rock wall, no cuts, no zoom, no pan, no close-ups. The monster is the Mountain King exactly as in the start frame and references: five milky white blind eyes in an arc with no pupils that never move, no ears, two long many-jointed upper arms ending in bone claws as long as swords, two shorter lower arms with grey almost human hands, about two and a half times the height of the men, the rock wall behind it. The burly man is completely bald, in a sleeveless dark grey tunic. Sunny stays on the right of the burly man and dives to the right and toward camera, the claw sweeping down diagonally from upper left to lower right onto the burly man. Prisoners fall and scatter in panic, soldiers on foot only, no riders, no horses. Sunny's feet stay out of frame. No impact flash; full color throughout. The long many-jointed arm rises slowly above the camp, joints unfolding one by one, the bone claw catching the firelight; Sunny looks up; hold half a second at the top. Then Sunny dives sideways yanking the chain, the claw falls in a single frame with a smear, full color throughout, the burly man's figure in dark silhouette at the moment of the hit, the blow itself hidden. Static camera until a camera shake in the direction of the hit. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

**Prompt · variante segura**
```
One single continuous shot, locked-off static camera from beside the bonfire looking toward the rock wall, no cuts, no zoom, no pan, no close-ups. The monster is the Mountain King exactly as in the start frame and references: five milky white blind eyes in an arc with no pupils that never move, no ears, two long many-jointed upper arms ending in bone claws as long as swords, two shorter lower arms with grey almost human hands, about two and a half times the height of the men, the rock wall behind it. The burly man is completely bald, in a sleeveless dark grey tunic. Sunny stays on the right of the burly man and dives to the right and toward camera, the claw sweeping down diagonally from upper left to lower right onto the burly man. Prisoners fall and scatter in panic, soldiers on foot only, no riders, no horses. Sunny's feet stay out of frame. No impact flash; full color throughout. The long many-jointed arm rises slowly above the camp, joints unfolding one by one, the bone claw in silhouette catching the firelight; Sunny looks up; hold half a second at the top. Then Sunny dives sideways yanking the chain, the claw sweeps down in a single frame with a smear and a burst of snow powder fills the space beside him, the claw never touching anyone in frame, the chain jerks taut, full color throughout. Static camera until a camera shake in the direction of the blow. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C04 · `BA-P9`

- **Planos que salen de él:** N.º 23 `BA-P9` (4 s).
- **Fotograma inicial:** `sunny-rey-BA-P9-v3.png`, la imagen de N.º 23 (prompt **Imagen** de ese plano en `prompts.md`, en composición). Genérala primero, con estas imágenes adjuntas, en este orden:
  - image 1: REF-71 · L4-1 (Larva · hoja de poses L4, el cadáver se vuelve larva (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-36 y REF-15 v5 como referencia de imagen).
  - image 2: REF-66 (Campamento de la hoguera · fondo C2, contraplano hacia el abismo (bloque A)): **por generar** (prompt en la Parte 1; adjuntar REF-12 v2 (`ref-12-campamento-hoguera-v2.png`) como referencia de imagen).
- **Fotograma final** (si el modelo lo admite): `sunny-rey-BA-P9-v3-final.png`, pose REF-71 · L4-5 (prompt «fotograma final» de `BA-P9`).
- **Duración:** ideal 5 s; alternativa 6 s.
- **Tramo que monta el editor:** `BA-P9` 0,5–4,5 s (se descarta el arranque).

```
The fallen figure stirs in silhouette, its back arches, a crest of bone spikes rises along the spine as clear dark shapes, the hands lengthen into claws, and it slowly half rises, head tilted, nothing graphic; static camera, firelight flickering behind it. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C05 · `BB-P1`

- **Planos que salen de él:** N.º 25 `BB-P1` (4 s).
- **Fotograma inicial:** `sunny-rey-BB-P1-v1.png`, la imagen de N.º 25 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-15 (Larva · hoja de vistas (LARVA-F1; sirve para LARVA-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-15-larva-rey-montana-v5.png`.
  - REF-03 (Sunny · hoja de vistas, fase 1 encadenado (SUNNY-F1)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-03-sunny-f1-v1.png`.
  - REF-17 (Objeto · grilletes y cadena): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-17-grilletes-cadena-v1.png`.
- **Duración:** ideal 5 s; alternativa 6 s.
- **Tramo que monta el editor:** `BB-P1` 0,5–4,5 s (se descarta el arranque).

```
The larva rises slowly from the snow, head hanging, joints clicking, the chain between them pulling taut; handheld camera. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C06 · `BB-P2`

- **Planos que salen de él:** N.º 26 `BB-P2` (3 s).
- **Fotograma inicial:** `sunny-rey-BB-P2-v1.png`, la imagen de N.º 26 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-03 (Sunny · hoja de vistas, fase 1 encadenado (SUNNY-F1)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-03-sunny-f1-v1.png`.
  - REF-15 (Larva · hoja de vistas (LARVA-F1; sirve para LARVA-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-15-larva-rey-montana-v5.png`.
  - REF-17 (Objeto · grilletes y cadena): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-17-grilletes-cadena-v1.png`.
- **Duración:** ideal 4 s; alternativa 5 s.
- **Tramo que monta el editor:** `BB-P2` 0,5–3,5 s (se descarta el arranque).

```
Sunny circles the larva fast and low, the chain whipping around its body in loops; fast tracking camera following him, speed lines. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C07 · `BB-P3` + `BB-P4` · **GOLPE CLAVE**

- **Planos que salen de él:** N.º 27 `BB-P3` (3 s), N.º 28 `BB-P4` (1 s).
- **Fotograma inicial:** `sunny-rey-BB-P3-v1.png`, la imagen de N.º 27 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-03 (Sunny · hoja de vistas, fase 1 encadenado (SUNNY-F1)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-03-sunny-f1-v1.png`.
  - REF-15 (Larva · hoja de vistas (LARVA-F1; sirve para LARVA-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-15-larva-rey-montana-v5.png`.
  - REF-17 (Objeto · grilletes y cadena): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-17-grilletes-cadena-v1.png`.
- **Duración:** ideal 5 s; alternativa 6 s.
- **Tramo que monta el editor:** `BB-P3` 0,5–3,5 s; `BB-P4` 1 s desde el tirón (cuadro de contacto).
- **Golpe clave** (modelo mejor): `BB-P4`.

```
Sunny loops the short chain between his shackles over the larva's head and spins to put his back against its back; a held beat. Then Sunny bends sharply forward, the larva arches over his back in silhouette, the chain snaps taut and vibrates, full color throughout. Static low camera until a sharp jolt on the pull. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C08 · `BB-P5`

- **Planos que salen de él:** N.º 29 `BB-P5` (3 s).
- **Fotograma inicial:** `sunny-rey-BB-P5-v1.png`, la imagen de N.º 29 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-03 (Sunny · hoja de vistas, fase 1 encadenado (SUNNY-F1)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-03-sunny-f1-v1.png`.
  - REF-20 (Sunny · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-20-sunny-expresiones-v1.png`.
  - REF-15 (Larva · hoja de vistas (LARVA-F1; sirve para LARVA-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-15-larva-rey-montana-v5.png`.
- **Duración:** ideal 4 s; alternativa 5 s.
- **Tramo que monta el editor:** `BB-P5` 0,5–3,5 s (se descarta el arranque).

```
Sunny holds still with clenched teeth, trembling with effort; out of focus behind him the claws scrape the air, slow down and stop; static camera. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C09 · `BC-P1`

- **Planos que salen de él:** N.º 32 `BC-P1` (3 s).
- **Fotograma inicial:** `sunny-rey-BC-P1-v1.png`, la imagen de N.º 32 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-15 (Larva · hoja de vistas (LARVA-F1; sirve para LARVA-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-15-larva-rey-montana-v5.png`.
  - REF-12 (Campamento de la hoguera): **aprobada** con nota → `ref-12-campamento-hoguera-v2.png (archivo de Luis; falta subirlo a biblioteca/escenarios/shadow-slave/referencias/ y anotarlo en la ficha)`.
- **Duración:** ideal 4 s; alternativa 5 s.
- **Tramo que monta el editor:** `BC-P1` 0,5–3,5 s (se descarta el arranque).
- **Si la imagen salió con la variante segura** (`sunny-rey-BC-P1-v1b.png`), úsala como fotograma inicial con el prompt seguro de debajo.

**Prompt** · Posible rechazo del filtro (2026-11-29). Se deja como está.
```
Four dark shapes twist and rise in silhouette against the fire, spikes and claws growing; static camera, flickering firelight. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

**Prompt · variante segura v1b**
```
Four dark shapes stir and rise in silhouette against the fire, bone spikes and claws taking shape; static camera, flickering firelight. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C10 · `BC-P2`

- **Planos que salen de él:** N.º 33 `BC-P2` (3 s).
- **Fotograma inicial:** `sunny-rey-BC-P2-v1.png`, la imagen de N.º 33 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-25 (Shifty · hoja de vistas, fase 1 (sirve para F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-25-shifty-f1-v1.png`.
  - REF-15 (Larva · hoja de vistas (LARVA-F1; sirve para LARVA-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-15-larva-rey-montana-v5.png`.
  - REF-17 (Objeto · grilletes y cadena): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-17-grilletes-cadena-v1.png`.
- **Duración:** ideal 4 s; alternativa 5 s.
- **Tramo que monta el editor:** `BC-P2` 0,5–3,5 s (se descarta el arranque).

```
Shifty mutters a frantic prayer and stumbles back onto his backside, the larva crouched in front of him; handheld camera. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C11 · `BC-P3` + `BC-P4` + `BC-P5` · **GOLPE CLAVE**

- **Planos que salen de él:** N.º 34 `BC-P3` (1 s), N.º 35 `BC-P4` (1 s), N.º 36 `BC-P5` (3 s).
- **Fotograma inicial:** `sunny-rey-BC-P3-v1.png`, la imagen de N.º 34 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-15 (Larva · hoja de vistas (LARVA-F1; sirve para LARVA-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-15-larva-rey-montana-v5.png`.
- **Duración:** ideal 6 s; alternativa 8 s.
- **Tramo que monta el editor:** `BC-P3` 0,5–1,5 s, termina antes del contacto; `BC-P4` 1 s desde el tajo (contacto); `BC-P5` 2,5–5,5 s, la ráfaga.
- **Golpe clave** (modelo mejor): `BC-P4`.

```
A larva springs forward claws first toward the chained prisoners, smear and speed lines. Before it lands, Hero blurs into frame and cuts once, a smear along the blade, full color throughout, the creature drops out of frame. Then Hero flows on through the other larvae like a dance, three fast strokes in silhouette against the bonfire, shapes dropping out of frame. The camera jolts on the cut, then tracks with him. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C12 · `BC-P7`

- **Planos que salen de él:** N.º 38 `BC-P7` (2 s).
- **Fotograma inicial:** `sunny-rey-BC-P7-v1.png`, la imagen de N.º 38 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-53 (Objeto · llave de los grilletes): **aprobada** con nota → `biblioteca/objetos/shadow-slave/referencias/ref-53-llave-grilletes-v1.png`.
  - REF-03 (Sunny · hoja de vistas, fase 1 encadenado (SUNNY-F1)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-03-sunny-f1-v1.png`.
- **Duración:** ideal 4 s; alternativa 5 s.
- **Tramo que monta el editor:** `BC-P7` 0,5–2,5 s (se descarta el arranque).

```
The small iron key spins through the air and Sunny's hand snaps shut around it; the camera follows the key. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C13 · `BC-P8`

- **Planos que salen de él:** N.º 39 `BC-P8` (4 s).
- **Fotograma inicial:** `sunny-rey-BC-P8-v1.png`, la imagen de N.º 39 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-53 (Objeto · llave de los grilletes): **aprobada** con nota → `biblioteca/objetos/shadow-slave/referencias/ref-53-llave-grilletes-v1.png`.
  - REF-17 (Objeto · grilletes y cadena): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-17-grilletes-cadena-v1.png`.
  - REF-03 (Sunny · hoja de vistas, fase 1 encadenado (SUNNY-F1)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-03-sunny-f1-v1.png`.
  - REF-04 (Sunny · hoja de vistas, fase 2 sin grilletes (SUNNY-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-04-sunny-f2-v3.png`.
- **Duración:** ideal 5 s; alternativa 6 s.
- **Tramo que monta el editor:** `BC-P8` 0,5–4,5 s (se descarta el arranque).

```
His shaking fingers miss the keyhole twice, then the key turns and the shackle springs open; static camera. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C14 · `BC-P9`

- **Planos que salen de él:** N.º 40 `BC-P9` (3 s).
- **Fotograma inicial:** `sunny-rey-BC-P9-v1.png`, la imagen de N.º 40 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-04 (Sunny · hoja de vistas, fase 2 sin grilletes (SUNNY-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-04-sunny-f2-v3.png`.
  - REF-26 (Shifty · hoja de vistas, fase 2 liberado (SHIFTY-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-26-shifty-f2-v3.png`.
  - REF-23 (Erudito (Scholar) · hoja de vistas, fase 2 liberado (ERUDITO-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-23-erudito-f2-v3.png`.
  - REF-53 (Objeto · llave de los grilletes): **aprobada** con nota → `biblioteca/objetos/shadow-slave/referencias/ref-53-llave-grilletes-v1.png`.
- **Duración:** ideal 4 s; alternativa 5 s.
- **Tramo que monta el editor:** `BC-P9` 0,5–3,5 s (se descarta el arranque).

```
Sunny turns the key in the other two pairs of shackles, the iron falls away, Shifty hops and dances with nervous joy; static camera. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C15 · `BD-P1`

- **Planos que salen de él:** N.º 41 `BD-P1` (4 s).
- **Fotograma inicial:** `sunny-rey-BD-P1-v1.png`, la imagen de N.º 41 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
  - REF-37 (Soldados imperiales · hoja de grupo): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-37-soldados-imperiales-v1.png`.
  - REF-57 (Objeto · lanza imperial): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-57-lanza-imperial-v1.png`.
  - REF-12 (Campamento de la hoguera): **aprobada** con nota → `ref-12-campamento-hoguera-v2.png (archivo de Luis; falta subirlo a biblioteca/escenarios/shadow-slave/referencias/ y anotarlo en la ficha)`.
- **Duración:** ideal 5 s; alternativa 6 s.
- **Tramo que monta el editor:** `BD-P1` 0,5–4,5 s (se descarta el arranque).

```
Arrows and spear points glance off the monster's fur as it sweeps through the soldiers; static wide camera, firelight flickering. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C16 · `BD-P2`

- **Planos que salen de él:** N.º 42 `BD-P2` (2 s).
- **Fotograma inicial:** `sunny-rey-BD-P2-v1.png`, la imagen de N.º 42 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-02 (Rey de la Montaña · hoja de detalle de cabeza): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-02-rey-de-la-montana-cabeza-v1.png`.
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
- **Duración:** ideal 4 s; alternativa 5 s.
- **Tramo que monta el editor:** `BD-P2` 0,5–2,5 s (se descarta el arranque).

```
The huge head lowers toward the camera, drool stretching in strings, the mouth opening; slow push-in; cut before contact. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C17 · `BD-P3`

- **Planos que salen de él:** N.º 43 `BD-P3` (2 s).
- **Fotograma inicial:** `sunny-rey-BD-P3-v1.png`, la imagen de N.º 43 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
  - REF-37 (Soldados imperiales · hoja de grupo): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-37-soldados-imperiales-v1.png`.
  - REF-57 (Objeto · lanza imperial): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-57-lanza-imperial-v1.png`.
- **Duración:** ideal 4 s; alternativa 5 s.
- **Tramo que monta el editor:** `BD-P3` 0,5–2,5 s (se descarta el arranque).

```
The short grey hand closes on the spearman and flings him over the cliff edge into darkness, silhouette only; camera shake. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C18 · `BD-P5` + `BD-P6`

- **Planos que salen de él:** N.º 45 `BD-P5` (2 s), N.º 46 `BD-P6` (2 s).
- **Fotograma inicial:** `sunny-rey-BD-P5-v1.png`, la imagen de N.º 45 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-08 (Héroe · hoja de vistas, fase 2 sucio y rayado (HEROE-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-08-heroe-f2-v3.png`.
  - REF-21 (Héroe · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-21-heroe-expresiones-v1.png`.
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
  - REF-54 (Objeto · espada corta de Héroe): **aprobada** con nota → `biblioteca/objetos/shadow-slave/referencias/ref-54-espada-corta-heroe-v3.png`.
- **Duración:** ideal 5 s; alternativa 6 s.
- **Tramo que monta el editor:** `BD-P5` 0,5–2,5 s; `BD-P6` 2,5–4,5 s, recortado al 120 % sobre la hoja.

```
Hero runs in and slashes at the monster with his short sword, a smear along the blade; the blade skids along the matted dirty yellowish-grey fur and slides off without a scratch, no sparks. The camera tracks with him and settles on the blade against the fur. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C19 · `BE-P1`

- **Planos que salen de él:** N.º 50 `BE-P1` (3 s).
- **Fotograma inicial:** `sunny-rey-BE-P1-v1.png`, la imagen de N.º 50 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-13 (Objeto · el carro y sus cuñas): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-13-carro-cunas-v1.png`.
  - REF-26 (Shifty · hoja de vistas, fase 2 liberado (SHIFTY-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-26-shifty-f2-v3.png`.
  - REF-23 (Erudito (Scholar) · hoja de vistas, fase 2 liberado (ERUDITO-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-23-erudito-f2-v3.png`.
- **Duración:** ideal 4 s; alternativa 5 s.
- **Tramo que monta el editor:** `BE-P1` 0,5–3,5 s (se descarta el arranque).

```
Two pairs of hands grip the rope handles and wrench the wooden wedges out from under the rear wheels; static camera. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C20 · `BE-P2`

- **Planos que salen de él:** N.º 51 `BE-P2` (3 s).
- **Fotograma inicial:** `sunny-rey-BE-P2-v1.png`, la imagen de N.º 51 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-26 (Shifty · hoja de vistas, fase 2 liberado (SHIFTY-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-26-shifty-f2-v3.png`.
  - REF-23 (Erudito (Scholar) · hoja de vistas, fase 2 liberado (ERUDITO-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-23-erudito-f2-v3.png`.
  - REF-13 (Objeto · el carro y sus cuñas): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-13-carro-cunas-v1.png`.
- **Duración:** ideal 4 s; alternativa 5 s.
- **Tramo que monta el editor:** `BE-P2` 0,5–3,5 s (se descarta el arranque).

```
Both men strain against the cart, it creaks and barely moves; static camera. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C21 · `BE-P3`

- **Planos que salen de él:** N.º 52 `BE-P3` (3 s).
- **Fotograma inicial:** `sunny-rey-BE-P3-v1.png`, la imagen de N.º 52 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-53 (Objeto · llave de los grilletes): **aprobada** con nota → `biblioteca/objetos/shadow-slave/referencias/ref-53-llave-grilletes-v1.png`.
  - REF-17 (Objeto · grilletes y cadena): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-17-grilletes-cadena-v1.png`.
  - REF-04 (Sunny · hoja de vistas, fase 2 sin grilletes (SUNNY-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-04-sunny-f2-v3.png`.
- **Duración:** ideal 4 s; alternativa 5 s.
- **Tramo que monta el editor:** `BE-P3` 0,5–3,5 s (se descarta el arranque).

```
Sunny's hands turn the key in a shackle on a motionless wrist in shadow and the shackle opens; static camera. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C22 · `BE-P4`

- **Planos que salen de él:** N.º 53 `BE-P4` (3 s).
- **Fotograma inicial:** `sunny-rey-BE-P4-v1.png`, la imagen de N.º 53 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-18 (Objeto · lazo de cadena): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-18-lazo-cadena-v1.png`.
  - REF-17 (Objeto · grilletes y cadena): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-17-grilletes-cadena-v1.png`.
  - REF-04 (Sunny · hoja de vistas, fase 2 sin grilletes (SUNNY-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-04-sunny-f2-v3.png`.
- **Duración:** ideal 4 s; alternativa 5 s.
- **Tramo que monta el editor:** `BE-P4` 0,5–3,5 s (se descarta el arranque).

```
He snaps the two shackles shut around the links of the broken chain end, forming a sliding loop; static camera. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C23 · `BE-P5` + `BE-P6`

- **Planos que salen de él:** N.º 54 `BE-P5` (2 s), N.º 55 `BE-P6` (2 s).
- **Fotograma inicial:** `sunny-rey-BE-P5-v1.png`, la imagen de N.º 54 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-08 (Héroe · hoja de vistas, fase 2 sucio y rayado (HEROE-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-08-heroe-f2-v3.png`.
  - REF-21 (Héroe · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-21-heroe-expresiones-v1.png`.
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
- **Duración:** ideal 5 s; alternativa 6 s.
- **Tramo que monta el editor:** `BE-P5` 0,5–2,5 s; `BE-P6` 2,5–4,5 s.

```
Hero ducks between the four swinging arms and rolls across the snow, claws slicing the air above him, smear and speed lines. Then a sweeping arm knocks him through the air, he twists and lands back on his feet in a spray of snow. The camera follows him, camera shake on the hit. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C24 · `BE-P7`

- **Planos que salen de él:** N.º 56 `BE-P7` (2 s).
- **Fotograma inicial:** `sunny-rey-BE-P7-v1.png`, la imagen de N.º 56 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-08 (Héroe · hoja de vistas, fase 2 sucio y rayado (HEROE-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-08-heroe-f2-v3.png`.
  - REF-21 (Héroe · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-21-heroe-expresiones-v1.png`.
  - REF-12 (Campamento de la hoguera): **aprobada** con nota → `ref-12-campamento-hoguera-v2.png (archivo de Luis; falta subirlo a biblioteca/escenarios/shadow-slave/referencias/ y anotarlo en la ficha)`.
- **Duración:** ideal 4 s; alternativa 5 s.
- **Tramo que monta el editor:** `BE-P7` 0,5–2,5 s (se descarta el arranque).

```
Hero yanks the burning brand from the fire and hurls it, shouting, the brand spinning away with a trail of embers; the camera tracks the throw. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C25 · `BE-P8`

- **Planos que salen de él:** N.º 57 `BE-P8` (2 s).
- **Fotograma inicial:** `sunny-rey-BE-P8-v1.png`, la imagen de N.º 57 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-02 (Rey de la Montaña · hoja de detalle de cabeza): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-02-rey-de-la-montana-cabeza-v1.png`.
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
- **Duración:** ideal 4 s; alternativa 5 s.
- **Tramo que monta el editor:** `BE-P8` 0,5–2,5 s (se descarta el arranque).

```
The head snaps toward the sound before the body moves, the five milky eyes stay fixed and unfocused; quick reframe with the turn. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C26 · `BE-P9`

- **Planos que salen de él:** N.º 58 `BE-P9` (3 s).
- **Fotograma inicial:** `sunny-rey-BE-P9-v1.png`, la imagen de N.º 58 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-04 (Sunny · hoja de vistas, fase 2 sin grilletes (SUNNY-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-04-sunny-f2-v3.png`.
  - REF-20 (Sunny · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-20-sunny-expresiones-v1.png`.
  - REF-18 (Objeto · lazo de cadena): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-18-lazo-cadena-v1.png`.
- **Duración:** ideal 4 s; alternativa 5 s.
- **Tramo que monta el editor:** `BE-P9` 0,5–3,5 s (se descarta el arranque).

```
Sunny whirls the chain noose over his head faster and faster, the links whistling, speed lines; the camera follows him slightly. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C27 · `BE-P10` + `BE-P11` · **GOLPE CLAVE**

- **Planos que salen de él:** N.º 59 `BE-P10` (2 s), N.º 60 `BE-P11` (1 s).
- **Fotograma inicial:** `sunny-rey-BE-P10-v1.png`, la imagen de N.º 59 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-18 (Objeto · lazo de cadena): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-18-lazo-cadena-v1.png`.
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
  - REF-04 (Sunny · hoja de vistas, fase 2 sin grilletes (SUNNY-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-04-sunny-f2-v3.png`.
- **Duración:** ideal 4 s; alternativa 5 s.
- **Tramo que monta el editor:** `BE-P10` 0,5–2,5 s; `BE-P11` 2,5–3,5 s: 1 s desde que el lazo toca el cuello, recortado al 115 %.
- **Golpe clave** (modelo mejor): `BE-P11`.

```
The chain noose sails through the air in a long arc toward the monster's ankle, like a fisherman's net, and the monster jerks back at the last instant; the camera follows the noose. Then the loop drops over the monster's neck and cinches tight, the chain snaps taut and vibrates, full color throughout, sharp camera jolt. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C27b · `BE-P12`

- **Planos que salen de él:** N.º 61 `BE-P12` (4 s).
- **Fotograma inicial:** `sunny-rey-BE-P12-v1.png`, la imagen de N.º 61 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
  - REF-26 (Shifty · hoja de vistas, fase 2 liberado (SHIFTY-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-26-shifty-f2-v3.png`.
  - REF-23 (Erudito (Scholar) · hoja de vistas, fase 2 liberado (ERUDITO-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-23-erudito-f2-v3.png`.
  - REF-18 (Objeto · lazo de cadena): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-18-lazo-cadena-v1.png`.
  - No se adjuntan (máximo 4 imágenes por toma; van en el texto): REF-13.
- **Duración:** ideal 5 s; alternativa 6 s.
- **Tramo que monta el editor:** `BE-P12` 0,5–4,5 s; parte de su propia imagen (el Rey con el lazo, Shifty, Scholar y el carro).

```
The monster scrapes at the chain with its long claws and cannot grip it, the cart behind creaks an inch forward; static wide camera. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C28 · `BF-P1` + `BF-P3` + `BF-P6` · **GOLPE CLAVE**

- **Planos que salen de él:** N.º 62 `BF-P1` (3 s), N.º 64 `BF-P3` (3 s), N.º 67 `BF-P6` (1 s).
- **Fotograma inicial:** `sunny-rey-BF-P1-v1.png`, la imagen de N.º 62 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-13 (Objeto · el carro y sus cuñas): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-13-carro-cunas-v1.png`.
- **Duración:** ideal 8 s; alternativa 10 s.
- **Tramo que monta el editor:** `BF-P1` 0,5–3,5 s; `BF-P3` 4–7 s (mismo detalle, otro tramo); `BF-P6` 7–8 s: desde que la rueda vence (cuadro de contacto).
- **Golpe clave** (modelo mejor): `BF-P6`.

```
Static detail of the heavy iron-rimmed cart wheels in the snow at the edge. The wheels creak and turn a few centimeters at a time, snow packing under the rims; then the rear wheels slip over the edge and the cart tips back and rocks, balanced over the void; at the very end the rear wheel rolls fully over the edge and the whole cart tips past the point of balance, full color throughout, sharp camera jolt. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C29 · `BF-P2`

- **Planos que salen de él:** N.º 63 `BF-P2` (2 s).
- **Fotograma inicial:** `sunny-rey-BF-P2-v1.png`, la imagen de N.º 63 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-08 (Héroe · hoja de vistas, fase 2 sucio y rayado (HEROE-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-08-heroe-f2-v3.png`.
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
- **Duración:** ideal 4 s; alternativa 5 s.
- **Tramo que monta el editor:** `BF-P2` 0,5–2,5 s (se descarta el arranque).

```
Hero charges and slams into the leg, snow bursts, the monster staggers; speed lines and camera shake on impact. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C30 · `BF-P4`

- **Planos que salen de él:** N.º 65 `BF-P4` (2 s).
- **Fotograma inicial:** `sunny-rey-BF-P4-v1.png`, la imagen de N.º 65 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-26 (Shifty · hoja de vistas, fase 2 liberado (SHIFTY-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-26-shifty-f2-v3.png`.
  - REF-23 (Erudito (Scholar) · hoja de vistas, fase 2 liberado (ERUDITO-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-23-erudito-f2-v3.png`.
  - REF-13 (Objeto · el carro y sus cuñas): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-13-carro-cunas-v1.png`.
- **Duración:** ideal 4 s; alternativa 5 s.
- **Tramo que monta el editor:** `BF-P4` 0,5–2,5 s (se descarta el arranque).

```
The cart lurches and both men lose their footing and fall into the snow beside it; handheld camera. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C31 · `BF-P7`

- **Planos que salen de él:** N.º 68 `BF-P7` (3 s).
- **Fotograma inicial:** `sunny-rey-BF-P7-v1.png`, la imagen de N.º 68 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-13 (Objeto · el carro y sus cuñas): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-13-carro-cunas-v1.png`.
  - REF-46 (Montaña negra): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-46-montana-negra-v1.png`.
- **Duración:** ideal 4 s; alternativa 5 s.
- **Tramo que monta el editor:** `BF-P7` 0,5–3,5 s (se descarta el arranque).

```
The cart tumbles into the dark void, the chain whipping after it, splinters breaking into cube-shaped chunks; the camera drops with it. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C32 · `BF-P8`

- **Planos que salen de él:** N.º 69 `BF-P8` (2 s).
- **Fotograma inicial:** `sunny-rey-BF-P8-v1.png`, la imagen de N.º 69 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-02 (Rey de la Montaña · hoja de detalle de cabeza): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-02-rey-de-la-montana-cabeza-v1.png`.
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
- **Duración:** ideal 4 s; alternativa 5 s.
- **Tramo que monta el editor:** `BF-P8` 0,5–2,5 s (se descarta el arranque).

```
The head snaps toward the sound, the five milky eyes stay fixed; quick reframe with the turn. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C33 · `BF-P9` · **GOLPE CLAVE**

- **Planos que salen de él:** N.º 70 `BF-P9` (2 s).
- **Fotograma inicial:** `sunny-rey-BF-P9-v1.png`, la imagen de N.º 70 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
  - REF-18 (Objeto · lazo de cadena): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-18-lazo-cadena-v1.png`.
- **Duración:** ideal 4 s; alternativa 5 s.
- **Tramo que monta el editor:** `BF-P9` 2 s desde que la cadena se tensa.
- **Golpe clave** (modelo mejor): `BF-P9`.

```
The chain snaps taut and yanks the monster off its feet and over the edge, rock and ice breaking into cubes; speed lines and camera shake. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C34 · `BR-P5`

- **Planos que salen de él:** N.º 77 `BR-P5` (3 s).
- **Fotograma inicial:** `sunny-rey-BR-P5-v1.png`, la imagen de N.º 77 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-19 (Objeto · Campana de Plata): **aprobada** con nota → `biblioteca/objetos/shadow-slave/referencias/ref-19-campana-plata-v1.png`.
  - REF-04 (Sunny · hoja de vistas, fase 2 sin grilletes (SUNNY-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-04-sunny-f2-v3.png`.
- **Duración:** ideal 4 s; alternativa 5 s.
- **Tramo que monta el editor:** `BR-P5` 0,5–3,5 s (se descarta el arranque).

```
Silver motes gather in the open palm and form the small bell, it rests a moment and dissolves back into motes; static camera. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C35 · `BR-P6`

- **Planos que salen de él:** N.º 78 `BR-P6` (4 s).
- **Fotograma inicial:** `sunny-rey-BR-P6-v1.png`, la imagen de N.º 78 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-05 (Sunny · hoja de vistas, fase 3 capa y botas (SUNNY-F3)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-05-sunny-f3-v1.png`.
  - REF-06 (Objeto · capa de piel y botas del veterano): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-06-capa-piel-botas-v1.png`.
  - REF-04 (Sunny · hoja de vistas, fase 2 sin grilletes (SUNNY-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-04-sunny-f2-v3.png`.
- **Duración:** ideal 5 s; alternativa 6 s.
- **Tramo que monta el editor:** `BR-P6` 0,5–4,5 s (se descarta el arranque).

```
Sunny swings the heavy fur cloak over his shoulders, it settles too big around him, he ties the cord at his throat; static camera, framed from the waist up. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C36 · `BG-P3`

- **Planos que salen de él:** N.º 85 `BG-P3` (5 s).
- **Fotograma inicial:** `sunny-rey-BG-P3-v1.png`, la imagen de N.º 85 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-33 (Refugio de roca · vista abajo (la plataforma)): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-33-refugio-roca-vista-abajo-v5.png`.
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
- **Duración:** ideal 6 s; alternativa 8 s.
- **Tramo que monta el editor:** `BG-P3` 0,5–5,5 s (se descarta el arranque).

```
Far below, the monster hauls itself up over the cliff edge onto the platform and crawls forward; static high camera. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C37 · `BG-P5`

- **Planos que salen de él:** N.º 87 `BG-P5` (2 s).
- **Fotograma inicial:** `sunny-rey-BG-P5-v1.png`, la imagen de N.º 87 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-32 (Refugio de roca): **aprobada** → `biblioteca/escenarios/shadow-slave/referencias/ref-32-refugio-roca-v1.png`.
  - REF-05 (Sunny · hoja de vistas, fase 3 capa y botas (SUNNY-F3)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-05-sunny-f3-v1.png`.
- **Duración:** ideal 4 s; alternativa 5 s.
- **Tramo que monta el editor:** `BG-P5` 0,5–2,5 s (se descarta el arranque).

```
His fingers brush the stone, it tips and drops away down the slope; static camera; hold half a second of stillness after. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C38 · `BG-P6`

- **Planos que salen de él:** N.º 88 `BG-P6` (3 s).
- **Fotograma inicial:** `sunny-rey-BG-P6-v1.png`, la imagen de N.º 88 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-02 (Rey de la Montaña · hoja de detalle de cabeza): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-02-rey-de-la-montana-cabeza-v1.png`.
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
  - REF-33 (Refugio de roca · vista abajo (la plataforma)): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-33-refugio-roca-vista-abajo-v5.png`.
- **Duración:** ideal 4 s; alternativa 5 s.
- **Tramo que monta el editor:** `BG-P6` 0,5–3,5 s (se descarta el arranque).

```
The head turns slowly toward the sound and holds, the five milky eyes never move; static telephoto camera. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C39 · `BG-P10` + `BG-P11`

- **Planos que salen de él:** N.º 92 `BG-P10` (2 s), N.º 93 `BG-P11` (2 s).
- **Fotograma inicial:** `sunny-rey-BG-P10-v1.png`, la imagen de N.º 92 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-27 (Shifty · hoja de vistas, fase 3): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-27-shifty-f3-v5.png`.
  - REF-34 (Ladera del derrumbe): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-34-ladera-derrumbe-v1.png`.
- **Duración:** ideal 5 s; alternativa 6 s.
- **Tramo que monta el editor:** `BG-P10` 0,5–2,5 s; `BG-P11` 2,5–4,5 s, termina antes del choque.

```
Shifty's footing slips on an icy rock and he falls backward with his arms flung out, then tumbles down the slope in a spray of snow and loose stones. Handheld camera tracking him with speed lines; the clip ends before he reaches the large boulder at the bottom. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C40 · `BH-P3` + `BH-P4`

- **Planos que salen de él:** N.º 100 `BH-P3` (1 s), N.º 101 `BH-P4` (1 s).
- **Fotograma inicial:** `sunny-rey-BH-P3-v1.png`, la imagen de N.º 100 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-08 (Héroe · hoja de vistas, fase 2 sucio y rayado (HEROE-F2)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-08-heroe-f2-v3.png`.
  - REF-24 (Erudito (Scholar) · hoja de vistas, fase 3): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-24-erudito-f3-v5.png`.
  - REF-54 (Objeto · espada corta de Héroe): **aprobada** con nota → `biblioteca/objetos/shadow-slave/referencias/ref-54-espada-corta-heroe-v3.png`.
  - REF-29 (Sendero de los peregrinos · momento B (atardecer, cap. 12)): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-29-sendero-peregrinos-b-v5.png`.
- **Duración:** ideal 4 s; alternativa 5 s.
- **Tramo que monta el editor:** `BH-P3` 0,5–1,5 s; `BH-P4` 1 s desde que baja la hoja; el crujido cae en el corte.

```
Hero vanishes from one spot and is beside Scholar in a blur, a glint running along the drawn blade, speed lines. In the same gesture the flat of the blade swings down and out of the bottom of the frame; framed from the waist up, the leg never visible, Scholar in silhouette. Static camera, camera shake on the hit. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C41 · `BI-P9`

- **Planos que salen de él:** N.º 113 `BI-P9` (3 s).
- **Fotograma inicial:** `sunny-rey-BI-P9-v1.png`, la imagen de N.º 113 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-09 (Héroe · hoja de vistas, fase 3 envenenado (HEROE-F3)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-09-heroe-f3-v3.png`.
  - REF-31 (Cueva sin fuego · visión de Sunny): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-31-cueva-sin-fuego-vision-v1.png`.
- **Duración:** ideal 4 s; alternativa 5 s.
- **Tramo que monta el editor:** `BI-P9` 0,5–3,5 s (se descarta el arranque).

```
Hero suddenly doubles over with his face turned away from camera, his shoulders heaving, dark ink droplets hitting the stone; static camera. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C42 · `BI-P11` + `BI-P12` · **GOLPE CLAVE**

- **Planos que salen de él:** N.º 115 `BI-P11` (2 s), N.º 116 `BI-P12` (1 s).
- **Fotograma inicial:** `sunny-rey-BI-P11-v1.png`, la imagen de N.º 115 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-05 (Sunny · hoja de vistas, fase 3 capa y botas (SUNNY-F3)): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-05-sunny-f3-v1.png`.
  - REF-31 (Cueva sin fuego · visión de Sunny): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-31-cueva-sin-fuego-vision-v1.png`.
- **Duración:** ideal 4 s; alternativa 5 s.
- **Tramo que monta el editor:** `BI-P11` 0,5–2,5 s; `BI-P12` 1 s desde el golpe (contacto).
- **Golpe clave** (modelo mejor): `BI-P12`.

```
Sunny twists and lunges toward the faint crack of the entrance; the camera follows him. Then something unseen hits his back and hurls him forward toward the camera and the rock wall, face twisted in silent pain, full color throughout, violent camera shake. Whoever hits him is never visible. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C43 · `BJ-P2`

- **Planos que salen de él:** N.º 120 `BJ-P2` (4 s).
- **Fotograma inicial:** `sunny-rey-BJ-P2-v1.png`, la imagen de N.º 120 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-09 (Héroe · hoja de vistas, fase 3 envenenado (HEROE-F3)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-09-heroe-f3-v3.png`.
  - REF-21 (Héroe · hoja de expresiones): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-21-heroe-expresiones-v1.png`.
  - REF-30 (Sendero de los peregrinos · momento C (luna)): **aprobada** → `biblioteca/escenarios/shadow-slave/referencias/ref-30-sendero-peregrinos-c-v5.png`.
  - REF-54 (Objeto · espada corta de Héroe): **aprobada** con nota → `biblioteca/objetos/shadow-slave/referencias/ref-54-espada-corta-heroe-v3.png`.
- **Duración:** ideal 5 s; alternativa 6 s.
- **Tramo que monta el editor:** `BJ-P2` 0,5–4,5 s (se descarta el arranque).

```
Hero draws the short sword in one smooth pull, a glint runs along the blade, he lowers it and speaks; static low camera. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C44 · `BJ-P5` + `BJ-P9`

- **Planos que salen de él:** N.º 123 `BJ-P5` (2 s), N.º 127 `BJ-P9` (2 s).
- **Fotograma inicial:** `sunny-rey-BJ-P5-v1.png`, la imagen de N.º 123 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-19 (Objeto · Campana de Plata): **aprobada** con nota → `biblioteca/objetos/shadow-slave/referencias/ref-19-campana-plata-v1.png`.
  - REF-14 (Sunny · hoja de vistas, fase 4 herido (SUNNY-F4)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-14-sunny-f4-v1.png`.
- **Duración:** ideal 6 s; alternativa 8 s.
- **Tramo que monta el editor:** `BJ-P5` 0,5–2,5 s (la campana aparece); `BJ-P9` el final del clip, 2 s (se deshace).

```
Static detail of Sunny's open palm. Silver motes gather in the palm and form the small silver bell; the bell rests still in the palm for most of the clip; at the end it dissolves into faint silver motes that drift away from the open palm. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C45 · `BJ-P6`

- **Planos que salen de él:** N.º 124 `BJ-P6` (2 s).
- **Fotograma inicial:** `sunny-rey-BJ-P6-v1.png`, la imagen de N.º 124 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-19 (Objeto · Campana de Plata): **aprobada** con nota → `biblioteca/objetos/shadow-slave/referencias/ref-19-campana-plata-v1.png`.
  - REF-14 (Sunny · hoja de vistas, fase 4 herido (SUNNY-F4)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-14-sunny-f4-v1.png`.
  - REF-09 (Héroe · hoja de vistas, fase 3 envenenado (HEROE-F3)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-09-heroe-f3-v3.png`.
  - REF-30 (Sendero de los peregrinos · momento C (luna)): **aprobada** → `biblioteca/escenarios/shadow-slave/referencias/ref-30-sendero-peregrinos-c-v5.png`.
- **Duración:** ideal 4 s; alternativa 5 s.
- **Tramo que monta el editor:** `BJ-P6` 0,5–2,5 s (se descarta el arranque).

```
Sunny shakes the bell once and a visible ring of sound ripples outward across the snow; static overhead camera. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C46 · `BJ-P14` · **GOLPE CLAVE**

- **Planos que salen de él:** N.º 132 `BJ-P14` (1 s).
- **Fotograma inicial:** `sunny-rey-BJ-P14-v1.png`, la imagen de N.º 132 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-09 (Héroe · hoja de vistas, fase 3 envenenado (HEROE-F3)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-09-heroe-f3-v3.png`.
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
  - REF-54 (Objeto · espada corta de Héroe): **aprobada** con nota → `biblioteca/objetos/shadow-slave/referencias/ref-54-espada-corta-heroe-v3.png`.
- **Duración:** ideal 4 s; alternativa 5 s.
- **Tramo que monta el editor:** `BJ-P14` 1 s desde que la espada entra en la muñeca (contacto).
- **Golpe clave** (modelo mejor): `BJ-P14`.

```
Hero whirls with a smear of the blade, the sword sinks into the huge wrist as the long arms close around him from behind, full color throughout; silhouette only; sharp camera jolt. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C47 · `BK-P3`

- **Planos que salen de él:** N.º 136 `BK-P3` (4 s).
- **Fotograma inicial:** `sunny-rey-BK-P3-v1.png`, la imagen de N.º 136 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-10 (Templo de la cima · exterior): **aprobada** → `biblioteca/escenarios/shadow-slave/referencias/ref-10-templo-cima-exterior-v1.png`.
  - REF-14 (Sunny · hoja de vistas, fase 4 herido (SUNNY-F4)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-14-sunny-f4-v1.png`.
- **Duración:** ideal 5 s; alternativa 6 s.
- **Tramo que monta el editor:** `BK-P3` 0,5–4,5 s (se descarta el arranque).

```
Beside Sunny the air ripples like heat haze and the snow swirls in a slow circle, then the disturbance drifts away and the wind stops; static camera. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C48 · `BK-P8`

- **Planos que salen de él:** N.º 141 `BK-P8` (4 s).
- **Fotograma inicial:** `sunny-rey-BK-P8-v1.png`, la imagen de N.º 141 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
  - REF-11 (Templo de la cima · interior): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-11-templo-cima-interior-v1.png`.
  - REF-16 (Sombras del dios · hoja de forma (SOMBRAS-F1 a F4)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-16-sombras-del-dios-v1.png`.
  - REF-14 (Sunny · hoja de vistas, fase 4 herido (SUNNY-F4)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-14-sunny-f4-v1.png`.
- **Duración:** ideal 5 s; alternativa 6 s.
- **Tramo que monta el editor:** `BK-P8` 0,5–4,5 s (se descarta el arranque).

```
The monster lumbers forward through the circles of moonlight, leaning on its long arms, head raised and sniffing; slow dolly back in front of it. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C49 · `BK-P9`

- **Planos que salen de él:** N.º 142 `BK-P9` (3 s).
- **Fotograma inicial:** `sunny-rey-BK-P9-v1.png`, la imagen de N.º 142 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-51 (Templo · detalle del altar): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-51-templo-cima-altar-v1.png`.
- **Duración:** ideal 4 s; alternativa 5 s.
- **Tramo que monta el editor:** `BK-P9` 0,5–3,5 s (se descarta el arranque).

```
A few dark droplets land on the marble and sink into the stone until the surface is spotless again; static camera. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C50b · `BK-P12`

- **Planos que salen de él:** N.º 145 `BK-P12` (3 s).
- **Fotograma inicial:** `sunny-rey-BK-P12-v1.png`, la imagen de N.º 145 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-16 (Sombras del dios · hoja de forma (SOMBRAS-F1 a F4)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-16-sombras-del-dios-v1.png`.
  - REF-11 (Templo de la cima · interior): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-11-templo-cima-interior-v1.png`.
- **Duración:** ideal 4 s; alternativa 5 s.
- **Tramo que monta el editor:** `BK-P12` 0,5–3,5 s; parte de su propia imagen (las sombras despiertan, sin el Rey).

```
The black shadows around the circles thicken and rise from the floor, their edges rippling with a faint violet glow; static camera. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C50 · `BK-P13` + `BK-P14` · **GOLPE CLAVE**

- **Planos que salen de él:** N.º 146 `BK-P13` (2 s), N.º 147 `BK-P14` (2 s).
- **Fotograma inicial:** `sunny-rey-BK-P13-v1.png`, la imagen de N.º 146 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-16 (Sombras del dios · hoja de forma (SOMBRAS-F1 a F4)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-16-sombras-del-dios-v1.png`.
  - REF-01 (Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)): **aprobada** con nota → `biblioteca/personajes/shadow-slave/referencias/ref-01-rey-de-la-montana-f2-v5.png`.
  - REF-11 (Templo de la cima · interior): **aprobada** con nota → `biblioteca/escenarios/shadow-slave/referencias/ref-11-templo-cima-interior-v1.png`.
- **Duración:** ideal 5 s; alternativa 6 s.
- **Tramo que monta el editor:** `BK-P13` 0,5–2,5 s; el clip arranca desde la imagen de BK-P13; `BK-P14` 2,5–4 s: 1,5 s desde el tirón, después de los 12 fot. de negro que pone edición; la tinta que se disipa da la entrada de BK-P15.
- **Golpe clave** (modelo mejor): `BK-P14`.

```
Black ink tentacles with violet edges lash up from the floor and coil around the monster's four arms and legs. Then the tentacles pull hard in opposite directions and its silhouette bursts into scattering black ink that drifts and fades, full color throughout, camera shake on the pull. Static low camera otherwise. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

### C51 · `BL-P5`

- **Planos que salen de él:** N.º 10 `BL-P5` (3 s).
- **Fotograma inicial:** `sunny-rey-BL-P5-v1.png`, la imagen de N.º 10 (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:
  - REF-35 (Veterano del látigo · hoja de vistas): **aprobada** → `biblioteca/personajes/shadow-slave/referencias/ref-35-veterano-latigo-v1.png`.
  - REF-58 (Objeto · látigo del veterano): **aprobada** → `biblioteca/objetos/shadow-slave/referencias/ref-58-latigo-veterano-v3.png`.
  - REF-45 (Camino empedrado): **aprobada** → `biblioteca/escenarios/shadow-slave/referencias/ref-45-camino-empedrado-v5.png`.
- **Duración:** ideal 4 s; alternativa 5 s.
- **Tramo que monta el editor:** `BL-P5` 0,5–3,5 s (se descarta el arranque).

```
The veteran raises the whip high and snaps it down out of frame in one fast motion, a smear along the whip, the horse shifts its weight, snow blowing sideways; static low-angle camera. Keep character designs identical to the reference image. Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech
```

