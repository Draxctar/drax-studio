# Clips de video: el orden, las duraciones y los golpes clave salen de ../presupuesto-video.md (editor).
# Los planos de un solo clip reutilizan el prompt de imagen a video de shots.py.
# Los 13 clips compartidos llevan un prompt propio que pide toda la acción en orden (lo pide el editor en su §3).
import os, re
from gen import S, REFD, estado

HERE = os.path.dirname(os.path.abspath(__file__))
PRES = os.path.join(HERE, '..', 'presupuesto-video.md')
END = 'Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech'
KEEP = 'Keep character designs identical to the reference image.'

# Prompts de los clips compartidos (en inglés, sin depender del modelo, en el orden de los planos)
SHARED = {
 'C02': 'Five milky white pupil-less eyes open one after another in the snow-covered mound of fur, snow crumbling off the fur around them. Then, in one continuous move, the camera pulls back and tilts up as the mound unfolds and rises to full height, short thick legs, four arms spreading, joints cracking, snow sliding off the fur, until the monster blots out the moon.',
 'C03': 'The long many-jointed arm rises slowly above the camp, joints unfolding one by one, the bone claw catching the firelight; Sunny looks up; hold half a second at the top. Then Sunny dives sideways yanking the chain, the claw falls in a single frame with a smear, one black and white impact frame on the hit, silhouettes only, the blow itself hidden. Static camera until a camera shake in the direction of the hit.',
 'C07': 'Sunny loops the short chain between his shackles over the larva\'s head and spins to put his back against its back; a held beat. Then Sunny bends sharply forward, the larva arches over his back in silhouette, the chain snaps taut and vibrates, one black and white impact frame. Static low camera until a sharp jolt on the pull.',
 'C11': 'A larva springs forward claws first toward the chained prisoners, smear and speed lines. Before it lands, Hero blurs into frame and cuts once, a smear along the blade, one black and white impact frame, the creature drops out of frame. Then Hero flows on through the other larvae like a dance, three fast strokes in silhouette against the bonfire, shapes dropping out of frame. The camera jolts on the cut, then tracks with him.',
 'C18': 'Hero runs in and slashes at the monster with his short sword, a smear along the blade; the blade skids along the matted dirty yellowish-grey fur and slides off without a scratch, no sparks. The camera tracks with him and settles on the blade against the fur.',
 'C23': 'Hero ducks between the four swinging arms and rolls across the snow, claws slicing the air above him, smear and speed lines. Then a sweeping arm knocks him through the air, he twists and lands back on his feet in a spray of snow. The camera follows him, camera shake on the hit.',
 'C27': 'The chain noose sails through the air in a long arc toward the monster\'s ankle, like a fisherman\'s net, and the monster jerks back at the last instant; the camera follows the noose. The loop drops over the monster\'s neck and cinches tight, the chain snaps taut and vibrates, one black and white impact frame, sharp camera jolt. Then the camera holds wide: the monster scrapes clumsily at the chain around its neck with its long claws and cannot grip it, and the cart at the other end of the chain creaks an inch forward, Shifty and Scholar straining at it.',
 'C28': 'Static detail of the heavy iron-rimmed cart wheels in the snow at the edge. The wheels creak and turn a few centimeters at a time, snow packing under the rims; then the rear wheels slip over the edge and the cart tips back and rocks, balanced over the void; at the very end the rear wheel rolls fully over the edge and the whole cart tips past the point of balance, one black and white impact frame, sharp camera jolt.',
 'C39': 'Shifty\'s footing slips on an icy rock and he falls backward with his arms flung out, then tumbles down the slope in a spray of snow and loose stones. Handheld camera tracking him with speed lines; the clip ends before he reaches the large boulder at the bottom.',
 'C40': 'Hero vanishes from one spot and is beside Scholar in a blur, a glint running along the drawn blade, speed lines. In the same gesture the flat of the blade swings down and out of the bottom of the frame; framed from the waist up, the leg never visible, Scholar in silhouette. Static camera, camera shake on the hit.',
 'C42': 'Sunny twists and lunges toward the faint crack of the entrance; the camera follows him. Then something unseen hits his back and hurls him forward toward the camera and the rock wall, face twisted in silent pain, one black and white impact frame, violent camera shake. Whoever hits him is never visible.',
 'C44': 'Static detail of Sunny\'s open palm. Silver motes gather in the palm and form the small silver bell; the bell rests still in the palm for most of the clip; at the end it dissolves into faint silver motes that drift away from the open palm.',
 'C50': 'The black shadows around the circles of moonlight thicken and rise from the floor, their edges rippling with a faint violet glow, while the camera pulls back slowly to show the monster standing in the hall. Black ink tentacles with violet edges lash up from the floor and coil around its four arms and legs. Then the tentacles pull hard in opposite directions and its silhouette bursts into scattering black ink that drifts and fades, one black and white impact frame, camera shake on the pull. Static low camera otherwise.',
}
NOTAS = {
 'C50': 'La imagen de `BK-P12` no lleva al Rey (solo las sombras y los círculos), y el editor recorta `BK-P12` al 115 % de este clip. Por eso el prompt pide un retroceso lento de cámara que lo descubra. **Editor:** si prefieres el plano fijo, que el fotograma inicial sea la imagen de `BK-P13` (N.º 146) y quito el retroceso.',
 'C27': 'Shifty, Scholar y el carro no salen en la imagen de `BE-P10`; el prompt los descubre al abrir el plano. Es el riesgo medio que anota el editor.',
}

def table():
    rows = []
    for l in open(PRES).read().split('\n'):
        m = re.match(r'^\| (C\d\d) \| (\d+) \| `([^`]+)` \| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]*) \|$', l)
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
assert len(CLIPS) == 51 and len(ROWS) == 68, (len(CLIPS), len(ROWS))
assert sorted(r[2] for r in ROWS) == sorted(x[1] for x in S if x[3] == 'V'), 'los planos del editor no son los 68 [VIDEO]'
assert set(SHARED) == {c['id'] for c in CLIPS if len(c['rows']) > 1}
KEY = [c['id'] for c in CLIPS if any(r[8] == 'sí' for r in c['rows'])]
assert len(KEY) == 10

def prompt(c):
    if c['id'] in SHARED:
        txt = SHARED[c['id']] + ' ' + KEEP
    else:
        txt = D[c['rows'][0][2]][13]
        assert txt.endswith(KEEP)
    return txt + ' ' + END

def render_clip(c):
    first = D[c['rows'][0][2]]
    key = [r[2] for r in c['rows'] if r[8] == 'sí']
    planos = ', '.join(f'N.º {r[1]} `{r[2]}` ({r[3]})' for r in c['rows'])
    L = [f'### {c["id"]} · ' + ' + '.join(f'`{r[2]}`' for r in c['rows']) + (' · **GOLPE CLAVE**' if key else ''), '']
    L.append(f'- **Planos que salen de él:** {planos}.')
    L.append(f'- **Fotograma inicial:** la imagen de N.º {first[0]} `sunny-rey-{first[1]}` (prompt **Imagen** de ese plano en `prompts.md`). Genérala primero, con estas hojas adjuntas:')
    for rid in first[5]:
        L.append(f'  - {rid} ({REFD[rid][2]}): {estado(rid)}.')
    L.append(f'- **Duración:** ideal {c["ideal"]}; alternativa {c["alt"]}.')
    L.append('- **Tramo que monta el editor:** ' + '; '.join(f'`{r[2]}` {r[6]}' for r in c['rows']) + '.')
    if key:
        L.append(f'- **Golpe clave** (modelo mejor): `{key[0]}`.')
    if c['id'] in NOTAS:
        L.append('- **Nota:** ' + NOTAS[c['id']])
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
         'Obra: *Shadow Slave*, de Guiltythree. Puesto: artista-prompts, sobre el orden de generación del editor (`presupuesto-video.md`) y los prompts v7 (`prompts.md`). Las etiquetas [VIDEO] e [IMAGEN FIJA] de `prompts.md` no cambian.', '',
         '## Prueba de modelo · clip C03 (`BA-P6` + `BA-P7`, el zarpazo)', '',
         'Luis va a probar **Seedance 2.0 Mini, Kling 3.0 Omni y PixVerse V6**, todos con fotograma inicial y prompt. El editor propone hacer primero `BA-P1` (una imagen fija, sirve para ver el aspecto) y repetir este clip, que es un golpe clave, en los dos modelos que mejor salgan. Genera los modelos con **la misma imagen, el mismo prompt y la misma duración**.', '',
         render_clip(c03), C03_CHECK, '---', '',
         '## Los 51 clips, en el orden del editor', '',
         f'**68 planos [VIDEO] en 51 clips:** 13 clips dan 30 planos y 38 planos van en su propio clip. **Golpes clave** (modelo mejor): {", ".join(KEY)}. Duración ideal: ' + ', '.join(f'{k}: {v} clips' for k, v in sorted(ideal.items(), key=lambda kv: int(kv[0].split()[0]))) + '.', '',
         '**Cómo están hechos:**',
         '- Un único prompt por clip, en inglés y sin nada propio de un modelo, para pegarlo igual en los tres. Las duraciones van fuera del prompt: elige la ideal o la alternativa según el modelo.',
         '- Los clips de un solo plano usan el prompt de imagen a video de ese plano en `prompts.md`, sin cambios. Los 13 compartidos llevan un prompt que pide toda la acción de sus planos en el orden en que se montan, sin cambiar de cámara.',
         f'- Todos terminan con: `{END}`. El audio que genere el modelo no se usa (ver `presupuesto-video.md` §4).',
         '- El fotograma inicial es siempre la imagen del primer plano del clip; se genera antes, con las hojas que se indican.', '']
    for c in CLIPS:
        L.append(render_clip(c))
    return '\n'.join(L) + '\n'
