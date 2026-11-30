# Clips de video: el orden, las duraciones y los golpes clave salen de ../presupuesto-video.md (editor).
# Los planos de un solo clip reutilizan el prompt de imagen a video de shots.py.
# Los clips compartidos llevan un prompt propio que pide toda la acción en orden (lo pide el editor en su §3).
import os, re
from gen import S, REFD, estado, archivo, SAFE, version, COMP, comp_refs, archivo_fin, adjuntos, A6, render_a6, PREFIJO_C03

HERE = os.path.dirname(os.path.abspath(__file__))
PRES = os.path.join(HERE, '..', '..', '00-produccion', 'presupuesto-video.md')
END = 'Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech'
KEEP = 'Keep character designs identical to the reference image.'

# Prompts de los clips compartidos (en inglés, sin depender del modelo, en el orden de los planos)
SHARED = {
 'C02': 'Five milky white pupil-less eyes open one after another in the snow-covered mound of fur, snow crumbling off the fur around them. Then, in one continuous move, the camera pulls back and tilts up as the mound unfolds and rises to full height, short thick legs, four arms spreading, joints cracking, snow sliding off the fur, until the monster blots out the rock and the night sky.',
 'C03': 'The long many-jointed arm rises slowly above the camp, joints unfolding one by one, the bone claw catching the firelight; Sunny looks up; hold half a second at the top. Then Sunny dives sideways yanking the chain, the claw falls in a single frame with a smear, full color throughout, the burly man\'s figure in dark silhouette at the moment of the hit, the blow itself hidden. Static camera until a camera shake in the direction of the hit.',
 'C07': 'Sunny loops the short chain between his shackles over the larva\'s head and spins to put his back against its back; a held beat. Then Sunny bends sharply forward, the larva arches over his back in silhouette, the chain snaps taut and vibrates, full color throughout. Static low camera until a sharp jolt on the pull.',
 'C11': 'A larva springs forward claws first toward the chained prisoners, smear and speed lines. Before it lands, Hero blurs into frame and cuts once, a smear along the blade, full color throughout, the creature drops out of frame. Then Hero flows on through the other larvae like a dance, three fast strokes in silhouette against the bonfire, shapes dropping out of frame. The camera jolts on the cut, then tracks with him.',
 'C18': 'Hero runs in and slashes at the monster with his short sword, a smear along the blade; the blade skids along the matted dirty yellowish-grey fur and slides off without a scratch, no sparks. The camera tracks with him and settles on the blade against the fur.',
 'C23': 'Hero ducks between the four swinging arms and rolls across the snow, claws slicing the air above him, smear and speed lines. Then a sweeping arm knocks him through the air, he twists and lands back on his feet in a spray of snow. The camera follows him, camera shake on the hit.',
 'C27': 'The chain noose sails through the air in a long arc toward the monster\'s ankle, like a fisherman\'s net, and the monster jerks back at the last instant; the camera follows the noose. Then the loop drops over the monster\'s neck and cinches tight, the chain snaps taut and vibrates, full color throughout, sharp camera jolt.',
 'C28': 'Static detail of the heavy iron-rimmed cart wheels in the snow at the edge. The wheels creak and turn a few centimeters at a time, snow packing under the rims; then the rear wheels slip over the edge and the cart tips back and rocks, balanced over the void; at the very end the rear wheel rolls fully over the edge and the whole cart tips past the point of balance, full color throughout, sharp camera jolt.',
 'C39': 'Shifty\'s footing slips on an icy rock and he falls backward with his arms flung out, then tumbles down the slope in a spray of snow and loose stones. Handheld camera tracking him with speed lines; the clip ends before he reaches the large boulder at the bottom.',
 'C40': 'Hero vanishes from one spot and is beside Scholar in a blur, a glint running along the drawn blade, speed lines. In the same gesture the flat of the blade swings down and out of the bottom of the frame; framed from the waist up, the leg never visible, Scholar in silhouette. Static camera, camera shake on the hit.',
 'C42': 'Sunny twists and lunges toward the faint crack of the entrance; the camera follows him. Then something unseen hits his back and hurls him forward toward the camera and the rock wall, face twisted in silent pain, full color throughout, violent camera shake. Whoever hits him is never visible.',
 'C44': 'Static detail of Sunny\'s open palm. Silver motes gather in the palm and form the small silver bell; the bell rests still in the palm for most of the clip; at the end it dissolves into faint silver motes that drift away from the open palm.',
 'C50': 'Black ink tentacles with violet edges lash up from the floor and coil around the monster\'s four arms and legs. Then the tentacles pull hard in opposite directions and its silhouette bursts into scattering black ink that drifts and fades, full color throughout, camera shake on the pull. Static low camera otherwise.',
}
NOTAS = {}
# v13: fotograma final de los clips del bloque A, según poses.md («Inicio / final del clip»)
FINAL = {
 'C01': f'`{archivo_fin("BA-P2")}`, pose REF-70 · L3-3 (prompt «fotograma final» de `BA-P2`). L3-4 queda como colchón del clip.',
 'C02': f'`{archivo_fin("BA-P5")}`, pose REF-68 · L1-4 (prompt «fotograma final» de `BA-P5`). El inicio es la imagen de `BA-P4` v1 (L1-2).',
 'C03': f'`{archivo("BA-P7")}`, la imagen de `BA-P7` (REF-68 · L1-6 + REF-69 · L2-3): el cuadro de contacto. No cabe junto a las 4 imágenes del supervisor: si el modelo lo admite, que el supervisor diga cuál de ellas sale.',
 'C04': f'`{archivo_fin("BA-P9")}`, pose REF-71 · L4-5 (prompt «fotograma final» de `BA-P9`).',
}
# Variantes seguras de video (2026-11-29), para los clips cuyo prompt tiene el mismo riesgo que las imágenes bloqueadas
SAFE_CLIPS = {
 'C03': 'The long many-jointed arm rises slowly above the camp, joints unfolding one by one, the bone claw in silhouette catching the firelight; Sunny looks up; hold half a second at the top. Then Sunny dives sideways yanking the chain, the claw sweeps down in a single frame with a smear and a burst of snow powder fills the space beside him, the claw never touching anyone in frame, the chain jerks taut, full color throughout. Static camera until a camera shake in the direction of the blow.',
}

def table():
    rows = []
    for l in open(PRES).read().split('\n'):
        m = re.match(r'^\| (C\d\d[a-z]?) \| (\d+) \| `([^`]+)` \| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]*) \|$', l)
        if m:
            rows.append([g.strip() for g in m.groups()])
    return rows

ROWS = table()
D = {x[1]: x for x in S}
CLIPS = []
for r in ROWS:
    if not CLIPS or CLIPS[-1]['id'] != r[0]:
        CLIPS.append({'id': r[0], 'ideal': r[4], 'alt': r[5], 'rows': []})
    CLIPS[-1]['rows'].append(r)
assert len(CLIPS) == 53 and len(ROWS) == 68, (len(CLIPS), len(ROWS))
assert sorted(r[2] for r in ROWS) == sorted(x[1] for x in S if x[3] == 'V'), 'los planos del editor no son los 68 [VIDEO]'
assert set(SHARED) == {c['id'] for c in CLIPS if len(c['rows']) > 1}
KEY = [c['id'] for c in CLIPS if any(r[8] == 'sí' for r in c['rows'])]
assert len(KEY) == 10

def prompt(c):
    if c['id'] in SHARED:
        txt = (PREFIJO_C03 + ' ' if c['id'] == 'C03' else '') + SHARED[c['id']] + ' ' + KEEP
    else:
        sid0 = c['rows'][0][2]
        txt = COMP[sid0]['motion'] if sid0 in COMP and COMP[sid0].get('motion') else D[sid0][13]
        assert txt.endswith(KEEP)
    return txt + ' ' + END

def render_clip(c):
    first = D[c['rows'][0][2]]
    key = [r[2] for r in c['rows'] if r[8] == 'sí']
    planos = ', '.join(f'N.º {r[1]} `{r[2]}` ({r[3]})' for r in c['rows'])
    L = [f'### {c["id"]} · ' + ' + '.join(f'`{r[2]}`' for r in c['rows']) + (' · **GOLPE CLAVE**' if key else ''), '']
    L.append(f'- **Planos que salen de él:** {planos}.')
    if first[1] in COMP:
        L.append(f'- **Fotograma inicial:** `{archivo(first[1])}`, la imagen de N.º {first[0]} (prompt **Imagen** de ese plano en `prompts.md`, en composición). Genérala primero, con estas imágenes adjuntas, en este orden:')
        for k, i in enumerate(COMP[first[1]]['imgs'], 1):
            L.append(f'  - image {k}: {i[0]}' + (f' · {i[1]}' if len(i) == 2 else '') + f' ({REFD[i[0]][2]}): {estado(i[0])}.')
    else:
        L.append(f'- **Fotograma inicial:** `{archivo(first[1])}`, la imagen de N.º {first[0]} (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:')
        keep, fuera, nocabe = adjuntos(first[5], first[7])
        for rid in keep:
            L.append(f'  - {rid} ({REFD[rid][2]}): {estado(rid)}.')
        if fuera:
            L.append('  - No se adjuntan (máximo 4 imágenes por toma; van en el texto): ' + ', '.join(fuera) + '.')
    if c['id'] == 'C03':
        L.append(f'- **Imágenes que adjuntar en la toma de video** (máximo 4; supervisor, revisiones.md «Revisión · prueba de video 1»): 1. `{archivo("BA-P6")}` (fotograma inicial, obligatorio; no usar `BA-P6` v2); 2. REF-01 v5; 3. REF-02; 4. REF-36. Sunny ya va en el fotograma inicial; si sobra un hueco, REF-03. Delante del prompt va el prefijo del supervisor (ya incluido abajo).')
    if c['id'] in FINAL:
        L.append('- **Fotograma final** (si el modelo lo admite): ' + FINAL[c['id']])
    L.append(f'- **Duración:** ideal {c["ideal"]}; alternativa {c["alt"]}.')
    L.append('- **Tramo que monta el editor:** ' + '; '.join(f'`{r[2]}` {r[6]}' for r in c['rows']) + '.')
    if key:
        L.append(f'- **Golpe clave** (modelo mejor): `{key[0]}`.')
    if c['id'] in NOTAS:
        L.append('- **Nota:** ' + NOTAS[c['id']])
    fs = first[1]
    safe_txt = SAFE_CLIPS.get(c['id'])
    if safe_txt is None and len(c['rows']) == 1 and SAFE.get(fs, {}).get('motion'):
        safe_txt = SAFE[fs]['motion'].replace(' ' + KEEP, '')
    if fs in COMP and COMP[fs].get('motion') and len(c['rows']) == 1:
        safe_txt = None  # v13: el prompt vigente ya es el de la composición, sin riesgo
    if fs in SAFE and fs not in COMP and not SAFE[fs].get('sobra'):
        L.append(f'- **Si la imagen salió con la variante segura** (`sunny-rey-{fs}-{version(fs)}b.png`), úsala como fotograma inicial' + (' con el prompt seguro de debajo.' if safe_txt else ' con el mismo prompt.'))
    if safe_txt:
        L += ['', f'**Prompt** · Posible rechazo del filtro (2026-11-29). Se deja como está.', '```', prompt(c), '```', '',
              ('**Prompt · variante segura**' if fs in COMP else f'**Prompt · variante segura {version(fs)}b**'), '```', (PREFIJO_C03 + ' ' if c['id'] == 'C03' else '') + safe_txt + ' ' + KEEP + ' ' + END, '```', '']
    else:
        L += ['', '```', prompt(c), '```', '']
    return '\n'.join(L)

C03_CHECK = '''**Qué mirar**, por orden de importancia (la lista del editor para la primera prueba, en `presupuesto-video.md` §0, aplicada a este clip):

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
'''

def render():
    c03 = [c for c in CLIPS if c['id'] == 'C03'][0]
    ideal = {}
    for c in CLIPS:
        ideal[c['ideal']] = ideal.get(c['ideal'], 0) + 1
    L = ['# Clips de video · Sunny vs. el Rey de la Montaña', '',
         'Obra: *Shadow Slave*, de Guiltythree. Puesto: artista-prompts, sobre el orden de generación del editor (`presupuesto-video.md`) y los prompts v17 (`prompts.md`; máximo 4 imágenes por toma). Los planos con FX-01 van en color: el blanco y negro lo pone el editor. Las etiquetas [VIDEO] e [IMAGEN FIJA] de `prompts.md` no cambian.', '',
         '## Prueba de modelo · clip C03 (`BA-P6` + `BA-P7`, el zarpazo)', '',
         'Luis va a probar **Seedance 2.0 Mini, Kling 3.0 Omni y PixVerse V6**, todos con fotograma inicial y prompt. El editor propone hacer primero `BA-P1` (una imagen fija, sirve para ver el aspecto) y repetir este clip, que es un golpe clave, en los dos modelos que mejor salgan. Genera los modelos con **la misma imagen, el mismo prompt y la misma duración**.', '',
         render_clip(c03), C03_CHECK, '---', '',
         '## Bloque A en clips de 6 s (`piloto-bloque-a/clips-6s.md`, editor)', '',
         'Se generan de uno en uno, en este orden, con 4 imágenes como máximo por toma. Sustituyen a C01–C04 para el piloto del bloque A. **A6-1 va primero:** no necesita ninguna imagen nueva.', '',
         render_a6(A6[0]), *[render_a6(c) for c in A6[1:]], '---', '',
         f'## Los {len(CLIPS)} clips, en el orden del editor', '',
         f'**68 planos [VIDEO] en {len(CLIPS)} clips:** {sum(1 for c in CLIPS if len(c["rows"]) > 1)} clips dan {sum(len(c["rows"]) for c in CLIPS if len(c["rows"]) > 1)} planos y {sum(1 for c in CLIPS if len(c["rows"]) == 1)} planos van en su propio clip. **Golpes clave** (modelo mejor): {", ".join(KEY)}. Duración ideal: ' + ', '.join(f'{k}: {v} clips' for k, v in sorted(ideal.items(), key=lambda kv: int(kv[0].split()[0]))) + '.', '',
         '**Cómo están hechos:**',
         '- Un único prompt por clip, en inglés y sin nada propio de un modelo, para pegarlo igual en los tres. Las duraciones van fuera del prompt: elige la ideal o la alternativa según el modelo.',
         '- Los clips de un solo plano usan el prompt de imagen a video de ese plano en `prompts.md`, sin cambios. Los compartidos llevan un prompt que pide toda la acción de sus planos en el orden en que se montan, sin cambiar de cámara.',
         f'- Todos terminan con: `{END}`. El audio que genere el modelo no se usa (ver `presupuesto-video.md` §4).',
         '- El fotograma inicial es siempre la imagen del primer plano del clip; se genera antes, con las hojas que se indican.', '']
    for c in CLIPS:
        L.append(render_clip(c))
    return '\n'.join(L) + '\n'
