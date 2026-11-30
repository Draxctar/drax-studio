# Each shot: (n, id, dur, tag, v916, refs, image_action, chars, moves, set, objs, fx, light, motion)
# tag: 'V' = [VIDEO]; 'F' = [IMAGEN FIJA + movimiento en edición]
# motion: for V an English image-to-video prompt; for F a Spanish note for the editor.
K = 'Keep character designs identical to the reference image.'
S = []
def s(*a): S.append(a)

# ---------------- B0 · Gancho ----------------
s(1,'B0-P1',3,'F',True,['REF-36','REF-17'],
  'medium shot, eye level, static: Sunny sitting hunched on a rusty peeling bench facing an armored police station, holding a real paper cup of expensive coffee in both hands, well-dressed commuters walking past and towering over him',
  ['SUNNY-F0'],[],'MR_A_E',[],[],'cold low sunlight between glass towers, long shadows',
  'Fija. Deriva lateral muy lenta (2–3 % en 3 s) para que respire.')
s(2,'B0-P2',4,'F',False,['REF-37','REF-33','REF-17'],
  'wide high-angle shot from above: Sunny strapped by padded straps on his wrists and chest into the reclined restraint chair in the middle of the room, the round vault door closing, armed police officers with rifles along the walls in shadow',
  ['SUNNY-F0','POLICIA-F1'],[],'MR_C_E',[],[],'one harsh overhead light, a red alarm light sweeping the room',
  'Grúa simulada: escala de 112 % a 100 % con inclinación hacia abajo en 4 s. Destello rojo de la alarma en capa aparte.')
s(3,'B0-P3',5,'F',True,['REF-33','REF-37'],
  'close-up, eye level: the old police officer glancing at the steel wristwatch on his left wrist and leaning toward the restrained figure just out of frame',
  ['POLICIA-F1'],[],'MR_C_F',[],[],'harsh overhead light, red alarm glow at the edge of the frame',
  'Empuje lento de 100 % a 110 % en 8 s.')
s(4,'B0-P4',3,'F',True,['REF-17','REF-37'],
  'close-up, eye level: Sunny strapped into the chair, eyes closed, falling asleep, face slack',
  ['SUNNY-F0'],[],'MR_C_F',[],['FX-09'],'the light dimming from the edges of the frame toward black',
  'Fija. Viñeta que se cierra hacia negro desde los bordes en 3 s (FX-09 a la inversa). Corte a negro. Si quieres el parpadeo, genera también una imagen con los ojos abiertos y funde una en otra.')
s(5,'B0-P5',3,'F',True,[],
  'pure black frame, faint ancient runes barely visible in the center of the darkness',
  [],[],None,[],['SS-FX-03'],'black, the runes at very low brightness',
  'Negro. Opcional: las runas entran con fundido hasta un 20 % de opacidad mientras habla el Hechizo (H0). Fundido a la pesadilla.')

# ---------------- BL · Llegada ----------------
s(6,'BL-P1',4,'F',True,['REF-14','REF-38'],
  'detail shot, high angle, static: dark ink-like droplets falling onto the snow of an ancient cobblestone road, a long iron chain dragging across them, no feet or legs in frame',
  [],[],'CAMINO_F',['GRIL'],[],'cold moonlight from the abyss side, muted grey',
  'Fija. Empuje muy leve (100 % a 104 %). Nieve y gotas en capa de partículas.')
s(7,'BL-P2',5,'F',True,['REF-03','REF-30','REF-21','REF-14','REF-38'],
  'medium shot framed from the knees up, side view: Sunny walking in a chained line between the burly man in front of him and Shifty behind him, the diagonal tear across the back of his tunic visible, breath steaming in the cold',
  ['SUNNY-F1','CORPULENTO-F1','SHIFTY-F1'],[],'CAMINO_F',['GRIL'],[],'moonlight from the abyss side, the rock wall in half shadow',
  'Travelling lateral simulado: paneo lento de derecha a izquierda, siguiendo la fila (cámara del lado del abismo), sobre una imagen ancha en 7 s. Vaho y nieve en partículas.')
s(8,'BL-P3',6,'F',False,['REF-32','REF-31','REF-06','REF-34','REF-29','REF-19','REF-39','REF-38','REF-49','REF-50'],
  'wide high-angle shot: the caravan climbing the black mountain at night, dozens of prisoners on one long chain, riders in ancient-style armor, Hero on his white horse holding a spear, the veteran officer on horseback, Scholar among the chained',
  ['PRISIONEROS-F1','SOLDADOS-F1C','HEROE-F1','CABALLO-F1','VETERANO-F1','ERUDITO-F1'],[],'CAMINO_E+MONT_E',['LANZA','LATIGO'],[],'bright high moon, cold silver, snow flying from the crests',
  'Grúa simulada: escala de 106 % a 100 % con inclinación hacia arriba en 6 s. Nieve de las crestas en partículas.')
s(9,'BL-P4',4,'F',True,['REF-03','REF-17'],
  'close-up, eye level: Sunny staring at glowing runes hanging in the air in front of his face that only he can see',
  ['SUNNY-F1'],[],'CAMINO_F',[],['SS-FX-03'],'faint silver light of the runes on his face, night',
  'Empuje lento de 100 % a 110 % en 4 s. Brillo de las runas pulsando suave en edición.')
s(10,'BL-P5',3,'V',True,['REF-29','REF-50','REF-38'],
  'medium shot, low angle: the veteran officer on horseback raising his braided leather whip toward the caravan, the lash itself out of frame',
  ['VETERANO-F1'],[],'CAMINO_F',['LATIGO'],['FX-02'],'moon behind the rider, cold grey',
  'The veteran raises the whip high and snaps it down out of frame in one fast motion, a smear along the whip, the horse shifts its weight, snow blowing sideways; static low-angle camera. ' + K)
s(11,'BL-P6',3,'F',True,['REF-06','REF-34','REF-51','REF-32','REF-29'],
  'medium shot, eye level: Hero on his white horse leaning down to offer his leather water flask to a chained prisoner, the veteran officer scolding him from a distance in the background',
  ['HEROE-F1','CABALLO-F1','PRISIONEROS-F1','VETERANO-F1'],[],'CAMINO_F',['CANT'],[],'moonlight, the dark olive green of the Empire',
  'Fija. Empuje muy leve (100 % a 104 % en 3 s).')
s(12,'BL-P7',5,'F',False,['REF-09','REF-03','REF-32','REF-31','REF-10','REF-14'],
  'wide shot, eye level: the camp at night under the overhanging rock, a great bonfire, prisoners huddled in a circle around it, Sunny among the weakest at the cold outer edge of the circle on the side facing the rock wall, the heavy cart in the background',
  ['SUNNY-F1','PRISIONEROS-F1','SOLDADOS-F1'],[],'CAMP_E',['GRIL'],[],'the bonfire is the only warm light, faces orange and backs blue, cold moonlight from the abyss side',
  'Fija. Deriva muy lenta hacia la hoguera (100 % a 103 %). Chispas de la hoguera en partículas.')
s(13,'BL-P8',2,'F',True,['REF-03','REF-17'],
  'extreme close-up of Sunny\'s eyes, eye level: a wary, calculating stare, something is about to happen',
  ['SUNNY-F1'],[],'CAMP_F',[],['FX-09'],'orange bonfire light reflected in his eyes',
  'Empuje rápido de 100 % a 120 % en 2 s (FX-09 hecho en edición).')
s(14,'BL-P9',4,'F',False,['REF-09'],
  'wide high-angle shot, static: the vision, the same camp clearing seen empty',
  [],[],'HUESOS',[],[],'cold and desaturated, no fire light, still air',
  'Fija. Fundido cruzado desde BL-P8 con desaturación de 1 s. Sin movimiento.')

# ---------------- BA · El Rey cae ----------------
s(15,'BA-P1',5,'F',False,['N-C1','REF-03','REF-32','REF-30','REF-31','REF-14'],
  'wide shot, eye level, static: calm before the attack, the bonfire, chained prisoners pressed together in a tight circle around the fire sharing warmth, the stronger ones closest to the flames, Sunny and the burly man chained side by side at the cold outer edge of the circle on the side facing the rock wall of the mountain, Sunny on the right of the burly man, both seen from behind, their backs to the freezing dark, far from the warmth, their legs hidden in deep shadow and drifted snow, two imperial soldiers on foot walking among the prisoners handing out water',
  ['SUNNY-F1','PRISIONEROS-F1','CORPULENTO-F1','SOLDADOS-F1'],[],'CAMP_E',['GRIL'],[],'calm bonfire light from the front against the black rock wall, the moon behind the camera and out of frame, only a thin cold blue rim of moonlight on the edges of the rocks and the snow',
  'Fija. Deriva muy lenta (100 % a 102 % en 5 s). Humo y nieve en partículas.')
s(16,'BA-P2',2,'V',True,['REF-09','REF-03','REF-32'],
  'medium shot, low angle: a shower of rocks and ice crashing down on the camp, chained prisoners falling and dragging each other down by the heavy chain, imperial soldiers on foot shouting, no riders, no horses in frame, Sunny still standing among them, taking one measured step back as a chunk of ice bursts in front of him',
  ['SUNNY-F1','PRISIONEROS-F1'],[],'CAMP_F',[],['FX-06','FX-10'],'moon blue and churning orange firelight',
  'Rocks and blocks of ice rain down from the dark sky and shatter into angular cube-shaped chunks on impact, figures flinch and scatter, the bonfire flares; violent camera shake. ' + K)
s(17,'BA-P3',3,'F',False,['REF-01','N-C1','REF-32'],
  'wide shot, low angle, static, looking toward the rock wall of the mountain: a hunched mound of dirty snow-covered fur, as tall as a rider on horseback, sitting perfectly still at the foot of the rock wall under the overhanging ledge, in the strip of ground between the wall and the outer edge of the circle of chained prisoners, the bonfire and the cart to one side, prisoners frozen in fear at the edge of the firelight, the closest of them only a few steps from the mound',
  ['REY-F1','PRISIONEROS-F1'],['REY-G04'],'CAMP_F',[],[],'churned bonfire light from the front and from below against the black rock wall, the moon behind the camera and out of frame, only a thin cold blue rim of moonlight on the edges of the rocks and the snow, smoke',
  'Fija, en silencio. Empuje imperceptible (100 % a 103 % en 3 s).')
s(18,'BA-P4',2,'V',True,['REF-02','REF-01','N-C1'],
  'close-up, low angle: five milky white pupil-less eyes opening in the snow-covered mound of fur',
  ['REY-F1','REY-F2'],['REY-G04'],'CAMP_F',[],['SS-FX-02'],'bone white on black, bonfire light from the front, the moon behind the camera and out of frame, only a thin cold blue rim of moonlight on the edges of the rocks and the snow',
  'Five milky eyes open one after another in the mound, snow crumbling off the fur around them; fast push-in. ' + K)
s(19,'BA-P5',4,'V',False,['REF-01','N-C1','REF-32'],
  'wide shot, low angle: at the foot of the rock wall, the mound unfolds into the full monster, about two and a half times the height of the soldiers and prisoners near it, short thick legs, hunched torso, four arms, blotting out the rock and the night sky, chained prisoners fallen and scattered in panic in the foreground, imperial soldiers on foot, no riders, no horses in frame',
  ['REY-F2','PRISIONEROS-F1'],['REY-G04'],'CAMP_F',[],[],'bonfire light from the front and from below on the monster, against the black rock wall, a thin cold blue rim of moonlight on its fur, the moon behind the camera and out of frame',
  'The mound unfolds and rises to full height, four arms spreading, joints cracking, snow sliding off the fur; slow tilt up from the legs to the head as it blots out the night sky. ' + K)
s(20,'BA-P6',2,'V',True,['REF-01','REF-03','REF-30','REF-14','N-C1'],
  'medium shot framed from the knees up, low angle: the Mountain King towering over Sunny and the burly man, two and a half times their height, one long many-jointed arm rising high with a bone claw as long as a sword, Sunny on the right of the burly man as in the previous shot, both facing the monster and looking up at the claw, the rock wall of the mountain behind the monster, their feet out of frame',
  ['REY-F2','SUNNY-F1','CORPULENTO-F1'],['REY-G01'],'CAMP_F',['GRIL'],[],'bonfire light from the front and from below, the black rock wall behind, the moon behind the camera and out of frame, only a thin cold blue rim of moonlight on the edges of the rocks and the snow',
  'The long arm rises slowly above the camp, joints unfolding one by one, the claw catching the firelight; Sunny looks up; static camera, hold half a second at the top. ' + K)
s(21,'BA-P7',1,'V',True,['REF-03','REF-30','REF-14','REF-01','N-C1'],
  'medium shot, eye level, framed from the waist up: Sunny throws himself sideways yanking the chain, the burly man left between him and the falling claw, the blow hidden in silhouette, full color',
  ['SUNNY-F1','CORPULENTO-F1'],['SUNNY-G06','REY-G01'],'CAMP_F',['GRIL'],['FX-01','FX-02','FX-10'],'full color, churned orange bonfire light from the front against the black rock wall, the moon behind the camera and out of frame, only a thin cold blue rim of moonlight on the edges of the rocks and the snow',
  'Sunny dives sideways, the claw falls in a single frame with a smear, full color throughout, the burly man\'s figure in dark silhouette at the moment of the hit; camera shake in the direction of the hit. ' + K)
s(22,'BA-P8',4,'F',False,['N-C1','REF-03','REF-30','REF-01','REF-32'],
  'wide shot, eye level, static: the camp in chaos after the strike, in the foreground Sunny on the ground on his elbows, chained, dragging himself back from the heavy body of the huge bald burly man lying face down in deep shadow about one and a half meters from him, the bald head and broad shoulders clearly recognizable, the chain between them slack and tangled in the snow, Sunny\'s legs hidden in churned snow, the monster at the foot of the rock wall in the background among fleeing prisoners, lit from the front by the bonfire against the black rock',
  ['SUNNY-F1','CORPULENTO-F1','REY-F2','PRISIONEROS-F1'],[],'CAMP_F',['GRIL'],[],'churned bonfire light lighting the monster from the front against the black rock wall, the moon behind the camera and out of frame, only a thin cold blue rim of moonlight on the edges of the rocks and the snow',
  'Fija. Entra con una sacudida residual de 4 fotogramas y queda quieta. Humo y nieve en partículas.')
s(23,'BA-P9',4,'V',True,['REF-12','N-C2'],
  'medium shot, high angle looking down: the fallen body twisting in silhouette, bone spikes, claws, its face splitting open into a mouth of needle fangs, always backlit',
  ['LARVA-F1'],['REY-P01'],'CAMP_F',[],[],'cold moon backlight from the abyss and campfire light, a sickly bile-yellow rim light on the silhouette',
  'The dark figure convulses and swells in silhouette, bone spikes push up along the spine, claws extend; static camera, firelight flickering behind it. ' + K)
s(24,'BA-P10',5,'F',True,['REF-03','REF-17','REF-01','N-C2'],
  'close-up, eye level: Sunny not frozen, coldly reading the stunned larva just out of frame in front of him, the monster wrecking the camp out of focus in the background',
  ['SUNNY-F1','REY-F2'],['SUNNY-G03'],'CAMP_F',[],['FX-09'],'orange bonfire light on his face, cold moon backlight from the abyss behind him',
  'Empuje lento de 100 % a 112 % en 5 s.')

# ---------------- BB · La larva ----------------
s(25,'BB-P1',4,'V',True,['REF-12','REF-03','REF-14'],
  'medium shot framed from the knees up, eye level: the larva rising slowly, clicking, the caravan chain still linking it to Sunny',
  ['LARVA-F1','SUNNY-F1'],['LARVA-G02'],'CAMP_F',['GRIL'],[],'firelight backlight',
  'The larva rises slowly from the snow, head hanging, joints clicking, the chain between them pulling taut; handheld camera. ' + K)
s(26,'BB-P2',3,'V',True,['REF-03','REF-12','REF-14'],
  'medium shot, high angle: Sunny circling crouched around the larva, wrapping the long chain around it and pinning its arms to its body',
  ['SUNNY-F1','LARVA-F1'],['SUNNY-G01'],'CAMP_F',['GRIL'],['FX-03'],'orange and black',
  'Sunny circles the larva fast and low, the chain whipping around its body in loops; fast tracking camera following him, speed lines. ' + K)
s(27,'BB-P3',3,'V',True,['REF-03','REF-12','REF-14'],
  'medium shot, low angle: Sunny passing the short chain between his shackles over the larva\'s neck and turning back to back with it',
  ['SUNNY-F1','LARVA-F1'],['SUNNY-G01'],'CAMP_F',['GRIL'],[],'firelight backlight',
  'Sunny loops the short chain over the larva\'s head and spins to put his back against its back; static low camera, ends on a held beat. ' + K)
s(28,'BB-P4',1,'V',True,['REF-03','REF-12','REF-14'],
  'medium shot, low angle: Sunny bending sharply forward, the larva arched over his back in silhouette, the chain pulled tight',
  ['SUNNY-F1','LARVA-F1'],['SUNNY-G01'],'CAMP_F',['GRIL'],['FX-01','FX-12'],'full color, orange firelight backlight against cold blue moonlit snow',
  'Sunny bends sharply forward, the larva arches over his back, the chain snaps taut and vibrates, full color throughout; sharp jolt of the camera. ' + K)
s(29,'BB-P5',3,'V',True,['REF-03','REF-17','REF-12'],
  'close-up, eye level: Sunny\'s face straining, teeth clenched, neck tense; behind him and out of focus, spikes and claws scraping the air',
  ['SUNNY-F1','LARVA-F1'],[],'CAMP_F',['GRIL'],[],'orange light on his face',
  'Sunny holds still with clenched teeth, trembling with effort; out of focus behind him the claws scrape the air, slow down and stop; static camera. ' + K)
s(30,'BB-P6',5,'F',False,['REF-03','REF-12'],
  'wide shot, eye level, static: Sunny on his knees, the larva motionless in shadow beside him, glowing runes hanging in the air',
  ['SUNNY-F1','LARVA-F1'],[],'CAMP_F',['GRIL'],['SS-FX-03'],'bonfire light and the silver of the runes',
  'Fija. Las runas entran con fundido de 1 s; empuje leve (100 % a 104 %). El texto en pantalla, en edición.')
s(31,'BB-P7',4,'F',True,['REF-03','REF-14'],
  'detail shot, high angle: only Sunny\'s hands trembling in the iron shackles, knuckles white',
  ['SUNNY-F1'],[],'CAMP_F',['GRIL'],[],'dim orange',
  'Fija. Temblor sutil de 1–2 px en edición; la respiración la pone sonido.')

# ---------------- BC · Las cuatro larvas y la llave ----------------
s(32,'BC-P1',3,'V',True,['REF-12','REF-09'],
  'medium shot, high angle: four more fallen bodies twisting in silhouette against the bonfire',
  ['LARVA-F2'],['REY-P01'],'CAMP_F',[],[],'campfire backlight, bile yellow',
  'Four dark shapes twist and rise in silhouette against the fire, spikes and claws growing; static camera, flickering firelight. ' + K)
s(33,'BC-P2',3,'V',True,['REF-21','REF-12','REF-14'],
  'medium shot, eye level: Shifty praying in panic and falling on his backside in front of a crouching larva',
  ['SHIFTY-F1','LARVA-F2'],[],'CAMP_F',['GRIL'],[],'churning orange firelight',
  'Shifty mutters a frantic prayer and stumbles back onto his backside, the larva crouched in front of him; handheld camera. ' + K)
s(34,'BC-P3',1,'V',True,['REF-12'],
  'medium shot, low angle: a larva leaping at the chained prisoners, claws first',
  ['LARVA-F2'],['LARVA-G01'],'CAMP_F',[],['FX-02','FX-03'],'backlit',
  'The larva springs forward claws first toward the camera, smear and speed lines; the camera jolts. ' + K)
s(35,'BC-P4',1,'V',True,['REF-06','REF-12','REF-46'],
  'medium shot, low angle: Hero bursting into frame and cutting down the leaping larva with one stroke, both in silhouette against the bonfire, the head out of frame',
  ['HEROE-F1','LARVA-F2'],['HEROE-G04','HEROE-P03'],'CAMP_F',['ESPADA_H'],['FX-01','FX-02'],'full color, bonfire backlight, warm orange against the cold blue night',
  'Hero blurs into frame and cuts once, a smear along the blade, full color throughout, the creature drops out of frame; sharp camera jolt. ' + K)
s(36,'BC-P5',3,'V',True,['REF-06','REF-12','REF-46'],
  'medium shot, low angle: Hero moving fluidly like a dance through the other larvae, silhouettes only, no cut visible',
  ['HEROE-F1','LARVA-F2'],['HEROE-G04'],'CAMP_F',['ESPADA_H'],['FX-02'],'firelight backlight',
  'Hero flows through the larvae like a dance, three fast strokes in silhouette against the fire, shapes dropping out of frame; the camera tracks with him. ' + K)
s(37,'BC-P6',4,'F',False,['REF-06','REF-03','REF-21','REF-19','REF-46','REF-14'],
  'wide shot, slight low angle, static: Hero standing among fallen larvae lying in shadow, his armor without a single stain, the chained prisoners staring at him',
  ['HEROE-F1','SUNNY-F1','SHIFTY-F1','ERUDITO-F1'],[],'CAMP_F',['ESPADA_H','GRIL'],[],'bonfire behind Hero',
  'Fija. Empuje lento de 100 % a 105 % en 4 s.')
s(38,'BC-P7',2,'V',True,['REF-45','REF-03'],
  'detail shot, eye level: a short iron rod key with a bent tip flying through the air and Sunny\'s hand catching it',
  ['SUNNY-F1'],[],'CAMP_F',['LLAVE'],[],'a flash of firelight on the iron',
  'The small iron key spins through the air and Sunny\'s hand snaps shut around it; the camera follows the key. ' + K)
s(39,'BC-P8',4,'V',True,['REF-45','REF-14','REF-03'],
  'detail shot, high angle: Sunny\'s fingers fumbling the key at the shackle lock, the shackle springing open, his wrists wrapped in cloth strips underneath',
  ['SUNNY-F1','SUNNY-F2'],[],'CAMP_F',['LLAVE','GRIL'],[],'orange firelight',
  'His shaking fingers miss the keyhole twice, then the key turns and the shackle springs open; static camera. ' + K)
s(40,'BC-P9',3,'V',True,['REF-03','REF-21','REF-19','REF-45'],
  'medium shot, eye level: Sunny unlocking the shackles of Shifty and Scholar, Shifty dancing with joy',
  ['SUNNY-F2','SHIFTY-F2','ERUDITO-F2'],[],'CAMP_F',['LLAVE'],[],'bonfire',
  'Sunny turns the key in the other two pairs of shackles, the iron falls away, Shifty hops and dances with nervous joy; static camera. ' + K)

# ---------------- BD · El acero no sirve ----------------
s(41,'BD-P1',4,'V',False,['REF-01','REF-31','REF-49','REF-09'],
  'wide shot, low angle: the monster tearing through the soldiers, arrows and spears glancing off its fur',
  ['REY-F2','SOLDADOS-F1'],['SOLDADOS-G01','REY-P02'],'CAMP_F',['LANZA'],[],'firelight on the front of the monster, black abyss behind it',
  'Arrows and spear points glance off the monster\'s fur as it sweeps through the soldiers; static wide camera, firelight flickering. ' + K)
s(42,'BD-P2',2,'V',True,['REF-02','REF-01'],
  'close-up, low angle: the huge head lowering, the very wide mouth dripping drool, the moment before the bite',
  ['REY-F2'],['REY-G05'],'CAMP_F',[],[],'firelight from the front',
  'The huge head lowers toward the camera, drool stretching in strings, the mouth opening; slow push-in; cut before contact. ' + K)
s(43,'BD-P3',2,'V',True,['REF-01','REF-31','REF-49'],
  'medium shot, low angle: a short grey hand closing on a spearman in silhouette and flinging him over the edge',
  ['REY-F2','LANCERO'],['REY-G06'],'CAMP_F',['LANZA'],['FX-10'],'silhouette against the abyss',
  'The short grey hand closes on the spearman and flings him over the cliff edge into darkness, silhouette only; camera shake. ' + K)
s(44,'BD-P4',3,'F',False,['REF-09','REF-01','REF-06','REF-10'],
  'wide shot, eye level, static: the platform with fallen figures in shadow, the monster standing at the edge against the abyss, Hero facing it, the cart in the background',
  ['REY-F2','HEROE-F2'],[],'CAMP_F',[],[],'firelight from the front, black behind',
  'Fija. Deriva lenta hacia el Rey (100 % a 103 %).')
s(45,'BD-P5',2,'V',True,['REF-06','REF-18','REF-01','REF-46'],
  'medium shot, eye level: Hero slashing at the monster with his short sword',
  ['HEROE-F2','REY-F2'],['HEROE-G11'],'CAMP_F',['ESPADA_H'],['FX-02'],'firelight',
  'Hero runs in and slashes at the monster, a smear along the blade; the camera tracks with him. ' + K)
s(46,'BD-P6',2,'V',True,['REF-01','REF-46'],
  'detail shot, eye level: the blade skidding across the dirty yellowish-grey fur without a scratch',
  ['REY-F2','HEROE-F2'],['REY-P02','HEROE-G11'],'CAMP_F',['ESPADA_H'],[],'dirty ochre',
  'The blade skids along the matted fur and slides off without a scratch, no sparks; static close camera. ' + K)
s(47,'BD-P7',2,'F',True,['REF-03','REF-17'],
  'extreme close-up of Sunny\'s eyes, eye level: searching for another way out',
  ['SUNNY-F2'],['SUNNY-G03'],'CAMP_F',[],['FX-09'],'firelight in his eyes',
  'Empuje rápido de 100 % a 120 % en 2 s.')
s(48,'BD-P8',4,'F',False,['REF-10','REF-09'],
  'wide point-of-view shot, eye level: the heavy cart parked sideways at the high end of the platform, the main chain tied to it, its rear toward the abyss, two wedges under the rear wheels',
  [],[],'CAMP_F',[],[],'firelight behind the cart',
  'Paneo lento de izquierda a derecha sobre una imagen ancha en 4 s (punto de vista de Sunny).')
s(49,'BD-P9',3,'F',True,['REF-06','REF-18','REF-03','REF-17'],
  'medium shot and reverse shot, eye level: Hero meeting Sunny\'s eyes across the fire and understanding the plan (generate two images: Hero; Sunny)',
  ['HEROE-F2','SUNNY-F2'],[],'CAMP_F',[],[],'firelight from the side',
  'Dos imágenes fijas (plano y contraplano), 1,5 s cada una, corte seco entre ellas.')

# ---------------- BE · El lazo ----------------
s(50,'BE-P1',3,'V',True,['REF-10','REF-21','REF-19'],
  'detail shot, high angle: only the hands of Shifty and Scholar wrenching the two wooden wedges out from under the rear wheels, no feet in frame',
  ['SHIFTY-F2','ERUDITO-F2'],['SHIFTY-G01','ERUDITO-G01'],'CAMP_F',[],[],'orange firelight',
  'Two pairs of hands grip the rope handles and wrench the wooden wedges out from under the rear wheels; static camera. ' + K)
s(51,'BE-P2',3,'V',False,['REF-21','REF-19','REF-10'],
  'medium shot framed from the waist up, eye level: Shifty and Scholar pushing the heavy cart with their shoulders, it barely moves',
  ['SHIFTY-F2','ERUDITO-F2'],['SHIFTY-G01','ERUDITO-G01'],'CAMP_F',[],[],'firelight from the side',
  'Both men strain against the cart, it creaks and barely moves; static camera. ' + K)
s(52,'BE-P3',3,'V',True,['REF-45','REF-14','REF-03'],
  'detail shot, high angle: Sunny\'s hands unlocking the shackles on a single motionless wrist lying in shadow',
  ['SUNNY-F2'],[],'CAMP_F',['LLAVE','GRIL'],[],'shadow and firelight',
  'Sunny\'s hands turn the key in a shackle on a motionless wrist in shadow and the shackle opens; static camera. ' + K)
s(53,'BE-P4',3,'V',True,['REF-15','REF-14','REF-03'],
  'detail shot, eye level: Sunny\'s hands locking the two shackles around the broken end of the long chain, making a noose',
  ['SUNNY-F2'],[],'CAMP_F',['LAZO'],[],'cold iron and firelight',
  'He snaps the two shackles shut around the links of the broken chain end, forming a sliding loop; static camera. ' + K)
s(54,'BE-P5',2,'V',True,['REF-06','REF-18','REF-01'],
  'medium shot, eye level: Hero slipping between the four arms of the monster and rolling across the snow',
  ['HEROE-F2','REY-F2'],['HEROE-G05'],'CAMP_F',['ESPADA_H'],['FX-02','FX-03'],'firelight',
  'Hero ducks between the swinging arms and rolls across the snow, claws slicing the air above him, smear and speed lines; the camera follows him. ' + K)
s(55,'BE-P6',2,'V',False,['REF-06','REF-01'],
  'wide shot, eye level: Hero knocked flying by a blow and landing back on his feet',
  ['HEROE-F2','REY-F2'],['HEROE-G05'],'CAMP_F',[],['FX-10'],'firelight',
  'A sweeping arm knocks Hero through the air, he twists and lands on his feet in a spray of snow; camera shake on the hit. ' + K)
s(56,'BE-P7',2,'V',True,['REF-06','REF-18','REF-09'],
  'medium shot, eye level: Hero pulling a burning brand from the bonfire and hurling it at the monster, shouting at it to face him',
  ['HEROE-F2'],['HEROE-G06'],'CAMP_F+TIZON',['ESPADA_H'],['FX-11'],'orange embers',
  'Hero yanks the burning brand from the fire and hurls it, shouting, the brand spinning away with a trail of embers; the camera tracks the throw. ' + K)
s(57,'BE-P8',2,'V',True,['REF-02','REF-01'],
  'close-up, low angle: the monster snapping its head toward the shout, the five eyes not moving',
  ['REY-F2'],['REY-G02'],'CAMP_F',[],['SS-FX-02'],'embers in the fur',
  'The head snaps toward the sound before the body moves, the five milky eyes stay fixed and unfocused; quick reframe with the turn. ' + K)
s(58,'BE-P9',3,'V',True,['REF-03','REF-17','REF-15'],
  'medium shot framed from the knees up, low angle: from a distance, Sunny swinging the chain noose over his head',
  ['SUNNY-F2'],['SUNNY-G07'],'CAMP_F',['LAZO'],['FX-03'],'fire behind him',
  'Sunny whirls the chain noose over his head faster and faster, the links whistling, speed lines; the camera follows him slightly. ' + K)
s(59,'BE-P10',2,'V',False,['REF-15','REF-01','REF-03'],
  'wide shot, eye level: the chain noose flying in an arc like a fisherman\'s net toward the monster\'s ankle, the monster jerking back at the last moment, Sunny small in the distance',
  ['REY-F2','SUNNY-F2'],['SUNNY-G07','REY-G09'],'CAMP_F',['LAZO'],['FX-03'],'firelight',
  'The noose sails through the air in a long arc, the monster steps back at the last instant; the camera follows the noose. ' + K)
s(60,'BE-P11',1,'V',True,['REF-01','REF-15'],
  'medium shot, low angle: the chain noose dropping over the monster\'s neck and pulling tight',
  ['REY-F2L'],['SUNNY-G07'],'CAMP_F',['LAZO'],['FX-01','FX-12'],'full color, firelight from below against the black abyss',
  'The loop drops over the neck and cinches tight, the chain snaps taut and vibrates, full color throughout; sharp camera jolt. ' + K)
s(61,'BE-P12',4,'V',False,['REF-01','REF-15','REF-10','REF-21','REF-19'],
  'wide shot, eye level: the monster clawing clumsily at the chain around its neck, Shifty and Scholar straining at the cart, which barely moves',
  ['REY-F2L','SHIFTY-F2','ERUDITO-F2'],['REY-G10'],'CAMP_F',['LAZO'],[],'firelight from the front, abyss behind',
  'The monster scrapes at the chain with its long claws and cannot grip it, the cart behind creaks an inch forward; static wide camera. ' + K)

# ---------------- BF · El carro ----------------
s(62,'BF-P1',3,'V',True,['REF-10'],
  'detail shot, eye level: the iron-rimmed cart wheels creaking and turning very slowly in the snow',
  [],[],'CAMP_F',[],[],'firelight',
  'The heavy wheels creak and turn a few centimeters at a time, snow packing under the rims; static camera. ' + K)
s(63,'BF-P2',2,'V',True,['REF-06','REF-01'],
  'medium shot, low angle: Hero slamming his shoulder into one short leg of the monster, it staggers but does not fall',
  ['HEROE-F2','REY-F2L'],['HEROE-G07'],'CAMP_F',[],['FX-03','FX-10'],'firelight',
  'Hero charges and slams into the leg, snow bursts, the monster staggers; speed lines and camera shake on impact. ' + K)
s(64,'BF-P3',3,'V',True,['REF-10'],
  'detail shot, eye level: the rear wheels rolling off the edge, the cart left teetering over the abyss',
  [],[],'CAMP_F',['CARRO_BAL'],[],'black of the abyss',
  'The rear wheels slip over the edge and the cart tips back and rocks, balanced over the void; static camera. ' + K)
s(65,'BF-P4',2,'V',False,['REF-21','REF-19','REF-10'],
  'medium shot, eye level: Shifty and Scholar falling to the ground beside the cart',
  ['SHIFTY-F2','ERUDITO-F2'],[],'CAMP_F',[],[],'firelight',
  'The cart lurches and both men lose their footing and fall into the snow beside it; handheld camera. ' + K)
s(66,'BF-P5',3,'F',True,['REF-03','REF-17','REF-10'],
  'close-up, low angle: Sunny alone pressing his shoulder against the wood of the cart, face clenched',
  ['SUNNY-F2'],['SUNNY-G08'],'CAMP_F',[],[],'firelight from the side',
  'Fija, medio segundo de silencio. Empuje imperceptible (100 % a 103 %).')
s(67,'BF-P6',1,'V',True,['REF-10'],
  'detail shot, eye level: the rear wheel turning over the edge, the cart giving way',
  [],['SUNNY-G08'],'CAMP_F',['CARRO_BAL'],['FX-01'],'full color, firelight on the wheel against the black of the abyss',
  'The rear wheel rolls over the edge and the whole cart tips past the point of balance, full color throughout; sharp camera jolt. ' + K)
s(68,'BF-P7',3,'V',False,['REF-10','REF-39'],
  'wide shot, high angle: the cart falling into the void dragging the chain behind it',
  [],[],'MONT_F',['CARRO_BAL'],['FX-03','FX-06'],'black and moonlight',
  'The cart tumbles into the dark void, the chain whipping after it, splinters breaking into cube-shaped chunks; the camera drops with it. ' + K)
s(69,'BF-P8',2,'V',True,['REF-02','REF-01'],
  'close-up, eye level: the monster turning its head toward the noise of the falling cart',
  ['REY-F2L'],['REY-G02'],'MAS_F',[],['SS-FX-02'],'firelight from the front',
  'The head snaps toward the sound, the five milky eyes stay fixed; quick reframe with the turn. ' + K)
s(70,'BF-P9',2,'V',False,['REF-01','REF-15'],
  'wide shot, eye level: the chain snapping tight and dragging the monster over the edge like a rag doll, silhouette against the abyss',
  ['REY-F2L'],['REY-G10'],'MAS_F',['LAZO'],['FX-12','FX-03','FX-06','FX-10'],'silhouette against the abyss',
  'The chain snaps taut and yanks the monster off its feet and over the edge, rock and ice breaking into cubes; speed lines and camera shake. ' + K)
s(71,'BF-P10',4,'F',False,['REF-03','REF-06','REF-21','REF-19','REF-41'],
  'wide shot, eye level, static: the four survivors at the edge, framed from the knees up, silhouetted against the abyss, Hero\'s armor dirty and scratched',
  ['SUNNY-F2','HEROE-F2','SHIFTY-F2','ERUDITO-F2'],[],'MAS_F',[],[],'bonfire behind them, black abyss in front',
  'Fija. Deriva lenta hacia el borde (100 % a 103 %).')
s(72,'BF-P11',3,'F',True,['REF-03','REF-17'],
  'close-up, eye level: Sunny waiting for a message that does not come, empty air in front of him, no runes',
  ['SUNNY-F2'],[],'MAS_F',[],[],'low firelight',
  'Empuje lento de 100 % a 108 % en 3 s. Fundido de salida.')

# ---------------- BR · Respiro ----------------
s(73,'BR-P1',4,'F',False,['REF-41','REF-29','REF-48'],
  'wide shot, eye level, static: the platform after the attack, still shapes out of focus in deep shadow or under snow, the dying veteran officer lying in silhouette beside his broken sword',
  ['VETERANO-F2'],[],'MAS_F',['ESPROTA'],[],'bonfire light, dancing shadows',
  'Fija. Parpadeo de la hoguera y sombras que bailan en edición.')
s(74,'BR-P2',3,'F',True,['REF-03','REF-17','REF-48'],
  'close-up, eye level: Sunny holding the broken sword fragment, deciding',
  ['SUNNY-F2'],['SUNNY-G09'],'MAS_F',['ESPROTA_MANO'],[],'firelight from the side',
  'Empuje lento de 100 % a 106 % en 3 s.')
s(75,'BR-P3',2,'F',True,['REF-03','REF-17','REF-48'],
  'close-up, eye level: only Sunny\'s cold empty face, the act out of frame, the blade fragment dropping into the snow (generate two images: the face; the fragment in the snow)',
  ['SUNNY-F2'],['SUNNY-G09'],'MAS_F',['ESPROTA'],[],'firelight',
  'Dos imágenes fijas: la cara (1,2 s) y el trozo en la nieve (0,8 s), corte seco con el sonido.')
s(76,'BR-P4',3,'F',True,['REF-03'],
  'medium shot, eye level: glowing runes hanging in the air in front of Sunny',
  ['SUNNY-F2'],[],'MAS_F',[],['SS-FX-03'],'silver light of the runes',
  'Fija. Runas con fundido de entrada y brillo pulsante.')
s(77,'BR-P5',3,'V',True,['REF-16','REF-03'],
  'detail shot, eye level: the small silver bell appearing in Sunny\'s open palm and fading, it does not ring',
  ['SUNNY-F2'],['SUNNY-P06'],'MAS_F',['BELL'],['SS-FX-08'],'cold silver',
  'Silver motes gather in the open palm and form the small bell, it rests a moment and dissolves back into motes; static camera. ' + K)
s(78,'BR-P6',4,'V',True,['REF-04','REF-05','REF-03'],
  'medium shot framed from the waist up, eye level: Sunny throwing the veteran\'s heavy fur cloak over his shoulders, much too big for him',
  ['SUNNY-F2','SUNNY-F3'],[],'MAS_F',['CAPA_SUNNY'],[],'firelight',
  'Sunny swings the heavy fur cloak over his shoulders, it settles too big around him, he ties the cord at his throat; static camera, framed from the waist up. ' + K)
s(79,'BR-P7',4,'F',True,['REF-04','REF-51'],
  'medium shot, eye level: Sunny from behind, crouched beside the soldiers\' leather water flasks, his body hiding what he is doing',
  ['SUNNY-F3S'],[],'MAS_F',['CANT'],[],'deep shadow',
  'Fija. Sin movimiento (no se debe ver qué hace).')
s(80,'BR-P8',3,'F',False,['REF-41','REF-06','REF-22','REF-19','REF-04','REF-54','REF-46','REF-53'],
  'wide shot, eye level: nobody sleeps, Hero sharpening his short sword with a whetstone, Shifty pulling rings off the fallen in the shadows, Scholar staring into the dark, Sunny apart',
  ['HEROE-F2','SHIFTY-F3','ERUDITO-F2','SUNNY-F3S'],[],'MAS_F',['ESPADA_H','CUCHILLO','ANILLOS'],[],'their backs to the bonfire',
  'Fija. Deriva muy lenta (100 % a 102 %). Fundido de salida.')
s(81,'BR-P9',4,'F',False,['REF-04','REF-06','REF-22','REF-20','REF-39','REF-47'],
  'wide shot, high angle: at dawn the four climbing on foot up an icy unstable slope of the black mountain, Sunny with a short sword at his hip',
  ['SUNNY-F3S','HEROE-F2','SHIFTY-F3','ERUDITO-F3'],[],'MONT_DIA_E',['ESPADA_IMP'],[],'grey dawn, no sun visible',
  'Grúa simulada: escala de 106 % a 100 % con inclinación hacia arriba en 4 s.')
s(82,'BR-P10',2,'F',True,['REF-47','REF-04'],
  'detail shot, eye level: Sunny\'s hand laying the short sword down on a rock, too heavy to carry',
  ['SUNNY-F3S'],[],'MONT_DIA_F',['ESPADA_IMP'],[],'grey dawn',
  'Fija. Fundido de salida.')

# ---------------- BG · La montaña cobra ----------------
s(83,'BG-P1',4,'F',False,['REF-26','REF-04','REF-22','REF-06','REF-20'],
  'wide shot, eye level, static: night in the rock shelter, a small fire, Shifty asleep and alive beside it, Hero and Scholar asleep, Sunny keeping watch at the edge',
  ['SUNNY-F3','SHIFTY-F3','HEROE-F2','ERUDITO-F3'],[],'REF_E',['CAPA_SUNNY'],[],'thin crescent moon, a small orange glow',
  'Fija. Brillo del fuego pequeño en edición.')
s(84,'BG-P2',2,'F',True,['REF-04','REF-17'],
  'extreme close-up of Sunny\'s eyes, eye level: seeing in the dark as if it were day, his eyes unchanged, no glow',
  ['SUNNY-F3'],['SUNNY-P01'],'REF_F',[],['FX-09'],'sharp cold blue-grey',
  'Empuje rápido de 100 % a 120 % en 2 s.')
s(85,'BG-P3',5,'V',False,['REF-27','REF-01'],
  'wide point-of-view shot, high angle: far below, the monster climbing up over the cliff edge onto the platform of the first attack',
  ['REY-F3'],['REY-G07','SUNNY-P01'],'REF_AB',[],[],'Sunny\'s vision: cold blue-grey with no light source',
  'Far below, the monster hauls itself up over the cliff edge onto the platform and crawls forward; static high camera. ' + K)
s(86,'BG-P4',4,'F',False,['REF-27','REF-01'],
  'wide shot, high angle, static: the monster hunched among the dark shapes on the platform, seen from behind, head low, its shoulders moving as it eats, nothing shown',
  ['REY-F3'],['REY-G07'],'REF_AB',[],[],'cold blue-grey',
  'Fija. Sin movimiento de cámara; leve respiración (escala 100 % a 101 %).')
s(87,'BG-P5',2,'V',True,['REF-26','REF-04'],
  'detail shot, eye level: Sunny\'s hand brushing a loose stone at the edge of the shelter, the stone tipping over and falling down the slope',
  ['SUNNY-F3'],[],'REF_F',[],[],'cold blue-grey',
  'His fingers brush the stone, it tips and drops away down the slope; static camera; hold half a second of stillness after. ' + K)
s(88,'BG-P6',3,'V',True,['REF-02','REF-01','REF-27'],
  'telephoto close-up, low angle: the monster turning its head toward the sound for a few seconds, the five eyes perfectly still',
  ['REY-F3'],['REY-G02'],'REF_AB',[],['SS-FX-02'],'cold blue-grey, milky eyes',
  'The head turns slowly toward the sound and holds, the five milky eyes never move; static telephoto camera. ' + K)
s(89,'BG-P7',3,'F',False,['REF-27','REF-01'],
  'wide shot, high angle, static: the monster returning to its meal as if it had seen nothing, seen from behind',
  ['REY-F3'],['REY-P03'],'REF_AB',[],[],'cold blue-grey',
  'Fija. Puede reutilizar la imagen de BG-P4.')
s(90,'BG-P8',5,'F',True,['REF-04','REF-17'],
  'close-up, eye level: Sunny understanding, a calculating unblinking stare',
  ['SUNNY-F3'],['SUNNY-G03'],'REF_F',[],['FX-09'],'cold blue-grey, a little orange from the fire behind him',
  'Empuje lento de 100 % a 112 % en 7 s. Fundido de salida.')
s(91,'BG-P9',5,'F',False,['REF-28','REF-04','REF-22','REF-06','REF-20','REF-53'],
  'wide shot, high angle: around midday the four climbing the steep icy slope, Shifty pale and weak falling behind',
  ['SHIFTY-F3','SUNNY-F3','HEROE-F2','ERUDITO-F3'],[],'LAD_E',['ANILLOS'],[],'whitish grey, sun hidden',
  'Grúa simulada: escala de 106 % a 100 % con inclinación hacia arriba en 5 s. Ráfagas de nieve en partículas.')
s(92,'BG-P10',2,'V',True,['REF-22','REF-28'],
  'medium shot, eye level: Shifty stepping on an icy rock and falling backward',
  ['SHIFTY-F3'],['SHIFTY-G02'],'LAD_F',[],[],'grey',
  'Shifty\'s footing slips on the ice and he falls backward with his arms flung out; handheld camera. ' + K)
s(93,'BG-P11',2,'V',False,['REF-22','REF-28'],
  'wide shot, high angle: Shifty tumbling down the slope, cut before he reaches the large boulder',
  ['SHIFTY-F3'],['SHIFTY-G02'],'LAD_F',[],['FX-03','FX-10'],'grey',
  'He tumbles down the slope in a spray of snow and loose stones; the camera tracks him with speed lines and cuts before the bottom. ' + K)
s(94,'BG-P12',5,'F',False,['REF-28','REF-04','REF-06','REF-20'],
  'wide shot, high angle, static: the empty slope and the wind, three small figures looking down from above',
  ['SUNNY-F3','HEROE-F2','ERUDITO-F3'],[],'LAD_F',[],[],'grey',
  'Fija. Nieve arrastrada por el viento en partículas. Fundido de salida.')
s(95,'BG-P13',4,'F',False,['REF-23','REF-04','REF-06','REF-20'],
  'wide shot, low angle: in the afternoon the three finding the pilgrims\' path, Scholar sitting down exhausted',
  ['SUNNY-F3','HEROE-F2','ERUDITO-F3'],[],'SEN_A_E',[],[],'grey afternoon, lower light',
  'Grúa simulada: escala de 104 % a 100 % con inclinación hacia arriba en 4 s.')
s(96,'BG-P14',3,'F',True,['REF-23','REF-04','REF-17'],
  'close-up, eye level: Sunny looking back down the way they came, warning the others',
  ['SUNNY-F3'],[],'SEN_A_F',[],[],'grey afternoon',
  'Fija. Empuje muy leve (100 % a 104 %).')
s(97,'BG-P15',5,'F',False,['REF-44','REF-04','REF-06','REF-20'],
  'wide shot, high angle: the three seen from behind peering over the edge, dark stains like ink on the rocks far below, the body gone',
  ['SUNNY-F3','HEROE-F2','ERUDITO-F3'],[],'LAD_AR',[],[],'grey afternoon, the stains like dark ink',
  'Empuje lento de 100 % a 110 % en 5 s hacia la roca grande.')

# ---------------- BH · El cebo ----------------
s(98,'BH-P1',6,'F',False,['REF-20','REF-55','REF-04','REF-23'],
  'medium shot, eye level: Scholar speaking softly with a courteous half smile, gesturing toward Sunny, who stands perfectly still behind him',
  ['ERUDITO-F3','SUNNY-F3'],[],'SEN_A_F',[],[],'grey afternoon, slate grey',
  'Fija. Empuje muy lento hacia Scholar (100 % a 105 % en 6 s).')
s(99,'BH-P2',3,'F',True,['REF-06','REF-18','REF-23','REF-46'],
  'close-up, low angle: Hero listening perfectly still, then telling Scholar he knows who he is',
  ['HEROE-F2'],[],'SEN_B_F',['ESPADA_H'],[],'the last cold light of dusk, dark olive green',
  'Fija. Empuje imperceptible (100 % a 103 %).')
s(100,'BH-P3',1,'V',True,['REF-06','REF-20','REF-46'],
  'medium shot, low angle: Hero drawing his sword and already standing beside Scholar',
  ['HEROE-F2','ERUDITO-F3'],['HEROE-P03'],'SEN_B_F',['ESPADA_H'],['FX-03','FX-05'],'a glint on the blade, last cold light',
  'Hero vanishes from one spot and is beside Scholar in a blur, a glint running along the drawn blade; speed lines; static camera, half a second of silence after. ' + K)
s(101,'BH-P4',1,'V',True,['REF-06','REF-20','REF-46'],
  'medium shot framed from the waist up, low angle: the flat of the blade coming down out of frame, the leg never visible, Scholar in silhouette',
  ['HEROE-F2','ERUDITO-F3'],['HEROE-G08'],'SEN_B_F',['ESPADA_H'],['FX-10'],'last cold light, silhouette',
  'The flat of the blade swings down and out of the bottom of the frame; camera shake on the hit; cut immediately. ' + K)
s(102,'BH-P5',2,'F',True,['REF-04','REF-17'],
  'close-up, eye level: Sunny\'s face, the second crack off-frame, suppressed fear, wide eyes and tight lips',
  ['SUNNY-F3'],[],'SEN_B_F',[],['FX-10'],'last cold light',
  'Fija con sacudida corta en edición (FX-10) justo con el crujido.')
s(103,'BH-P6',5,'F',False,['REF-23','REF-06','REF-20'],
  'wide shot, high angle, static: small figures in the snow, Hero dragging Scholar down the path',
  ['HEROE-F2','ERUDITO-F3'],[],'SEN_B_E',[],[],'dusk',
  'Fija. Paneo muy lento siguiendo el arrastre (3–4 % del ancho en 5 s).')
s(104,'BH-P7',5,'F',True,['REF-23','REF-04'],
  'wide shot, eye level: Sunny alone on the path, terrible screams far away off-frame',
  ['SUNNY-F3'],[],'SEN_B_F',[],[],'the last grey before sunset',
  'Fija. Fundido de salida.')

# ---------------- BI · La cueva ----------------
s(105,'BI-P1',4,'F',False,['REF-23','REF-04','REF-06'],
  'wide shot, eye level, static: tall rocks beside the path, Sunny and Hero squeezing into a narrow crack in the rock',
  ['SUNNY-F3','HEROE-F2'],[],'SEN_B_E',[],[],'dusk fading out',
  'Fija. Oscurecimiento progresivo de la imagen en 4 s.')
s(106,'BI-P2',5,'F',False,['REF-25','REF-04','REF-06','REF-46'],
  'wide shot, eye level, static: inside in total darkness, the two sitting facing each other against opposite walls, Hero not guarding his sword and unable to sense Sunny',
  ['SUNNY-F3','HEROE-F2'],['SUNNY-P03'],'CUEVA_E',['ESPADA_H'],[],'Sunny\'s vision: desaturated blue-grey',
  'Fija. Sin movimiento.')
s(107,'BI-P3',4,'F',True,['REF-42','REF-06','REF-18'],
  'close-up, low angle: Hero confessing he means to kill him while he sleeps, a sacred duty, stoic calm',
  ['HEROE-F2'],[],'CUEVA_N',[],[],'black, a minimal edge of light only on Hero',
  'Fija. Empuje imperceptible (100 % a 104 % en 7 s) mientras habla (D12).')
s(108,'BI-P4',4,'F',True,['REF-25','REF-04','REF-17'],
  'close-up, eye level: Sunny watching him in the dark, no edge of light on him, like one more shadow',
  ['SUNNY-F3'],['SUNNY-P03'],'CUEVA_V',[],[],'blue-grey',
  'Empuje lento de 100 % a 108 % en 4 s.')
s(109,'BI-P5',2,'F',True,['REF-04','REF-17'],
  'extreme close-up of Sunny\'s eyes, eye level: the card he has kept hidden',
  ['SUNNY-F3'],[],'CUEVA_V',[],['FX-09'],'blue-grey',
  'Empuje rápido de 100 % a 120 % en 2 s. Corte a blanco.')
s(110,'BI-P6',4,'F',True,['REF-52','REF-51','REF-04'],
  'detail shot, eye level, flashback: bright red berries crushed between Sunny\'s fingers, the juice dripping into a leather water flask',
  ['SUNNY-F3'],[],None,['BAYAS','CANT'],['SS-FX-04','FX-07'],'kagenashi flat colors, the bright red of the berries is the only red of the video',
  'Fija. Entra desde blanco; goteo opcional como capa animada en edición.')
s(111,'BI-P7',4,'F',True,['REF-51','REF-22'],
  'detail shot, eye level, flashback: the row of leather flasks, one set apart with an extra knot in its strap, and Shifty drinking, pale',
  ['SHIFTY-F3'],[],None,['CANT'],['FX-07'],'kagenashi flat colors',
  'Paneo lento a lo largo de la hilera (6 s). Corte a blanco.')
s(112,'BI-P8',3,'F',True,['REF-06','REF-18','REF-42','REF-46'],
  'medium shot, low angle: Hero rising to his feet, sword still sheathed, saying he will make it quick',
  ['HEROE-F3'],[],'CUEVA_N',['ESPADA_H'],[],'black, a thin edge of light',
  'Fija. Empuje imperceptible (100 % a 103 %).')
s(113,'BI-P9',3,'V',True,['REF-06','REF-25'],
  'medium shot, eye level: Hero doubling over, his back to the camera, dark drops on the stone',
  ['HEROE-F3'],['HEROE-P01'],'CUEVA_V',[],['SS-FX-09'],'blue-grey',
  'Hero suddenly doubles over with his face turned away from camera, his shoulders heaving, dark ink droplets hitting the stone; static camera. ' + K)
s(114,'BI-P10',4,'F',True,['REF-06','REF-18','REF-42'],
  'medium shot, low angle: Hero straightening up again, cold-eyed, surviving',
  ['HEROE-F3'],['HEROE-P01'],'CUEVA_N',[],[],'black, a thin edge of light',
  'Empuje lento de 100 % a 108 % en 4 s.')
s(115,'BI-P11',2,'V',True,['REF-04','REF-25'],
  'medium shot framed from the waist up, eye level: Sunny turning toward the crack to flee',
  ['SUNNY-F3'],[],'CUEVA_V',[],[],'blue-grey, the line of the crack',
  'Sunny twists and lunges toward the faint crack of the entrance; the camera follows him; half a second of silence at the end. ' + K)
s(116,'BI-P12',1,'V',True,['REF-04','REF-11','REF-17'],
  'close-up from in front of Sunny, eye level: something hits his back and throws him toward the rock wall, Hero and whatever he hits with never visible',
  ['SUNNY-F3','SUNNY-F4'],['HEROE-G09'],'CUEVA_V',[],['FX-01','FX-10'],'full color, the cold blue grey of the cave',
  'He is hurled forward toward the camera and the rock wall, face twisted in silent pain, full color throughout; violent camera shake. ' + K)
s(117,'BI-P13',3,'F',False,['REF-25','REF-11','REF-06'],
  'wide shot, eye level, static: Sunny on the ground against the wall, Hero standing as a silhouette in the black',
  ['SUNNY-F4','HEROE-F3'],[],'CUEVA_V',[],[],'blue-grey, Hero in black',
  'Fija. Sin movimiento.')
s(118,'BI-P14',4,'F',False,['REF-24','REF-11'],
  'wide shot, eye level: Sunny coming out of the crack onto the path, hunched, his hand pressed to his left side, stars and a pale moon',
  ['SUNNY-F4'],['SUNNY-G10'],'SEN_C_F',[],[],'pale bright moon, nothing warm',
  'Paneo de seguimiento lento de izquierda a derecha (5 % del ancho en 4 s).')

# ---------------- BJ · La campana ----------------
s(119,'BJ-P1',3,'F',False,['REF-24','REF-11'],
  'wide shot, eye level, static: Sunny stopping on the path, out of breath',
  ['SUNNY-F4'],[],'SEN_C_E',[],[],'pale moon, long shadows',
  'Fija. Vaho en partículas.')
s(120,'BJ-P2',4,'V',True,['REF-06','REF-18','REF-24','REF-46'],
  'medium shot, low angle: Hero catching up, drawing his sword and asking if he has any last words',
  ['HEROE-F3'],['HEROE-G03'],'SEN_C_F',['ESPADA_H'],['FX-05'],'moonlight on the blade',
  'Hero draws the short sword in one smooth pull, a glint runs along the blade, he lowers it and speaks; static low camera. ' + K)
s(121,'BJ-P3',6,'F',True,['REF-11','REF-17'],
  'close-up, eye level: Sunny not answering, just breathing, exhausted',
  ['SUNNY-F4'],[],'SEN_C_F',[],[],'pale moon',
  'Empuje lento de 100 % a 110 % en 6 s. Vaho en partículas.')
s(122,'BJ-P4',2,'F',True,['REF-11','REF-17'],
  'extreme close-up of Sunny\'s eyes, eye level: calculating, just before the Memory',
  ['SUNNY-F4'],[],'SEN_C_F',[],['FX-09'],'moonlight in his eyes',
  'Empuje rápido de 100 % a 120 % en 2 s.')
s(123,'BJ-P5',2,'V',True,['REF-16','REF-11'],
  'detail shot, eye level: the small silver bell appearing in Sunny\'s palm',
  ['SUNNY-F4'],['SUNNY-P06'],'SEN_C_F',['BELL'],['SS-FX-08'],'cold silver',
  'Silver motes gather in the open palm and form the small bell; static camera. ' + K)
s(124,'BJ-P6',2,'V',True,['REF-16','REF-11','REF-06','REF-24'],
  'wide overhead shot looking straight down: Sunny shaking the bell once, a ring of sound spreading across the snow of the path, Hero facing him',
  ['SUNNY-F4','HEROE-F3'],['SUNNY-G05'],'SEN_C_F',['BELL'],['FX-08'],'silver and blue',
  'Sunny shakes the bell once and a visible ring of sound ripples outward across the snow; static overhead camera. ' + K)
s(125,'BJ-P7',3,'F',False,['REF-39'],
  'extreme wide shot, eye level: the sound carrying away across the mountain, kilometers away',
  [],[],'MONT_E',[],['FX-08'],'pale moon over the summit',
  'Fija. Anillo de sonido (FX-08) animado en edición: un círculo plata que se expande y se apaga.')
s(126,'BJ-P8',3,'F',True,['REF-06','REF-18','REF-24'],
  'medium shot, eye level: Hero annoyed, demanding where he hid it and shouting at him to stop',
  ['HEROE-F3'],[],'SEN_C_F',['ESPADA_H'],[],'moonlight',
  'Fija. Empuje muy leve (100 % a 103 %).')
s(127,'BJ-P9',2,'V',True,['REF-16','REF-11'],
  'detail shot, eye level: the bell fading out of Sunny\'s hand',
  ['SUNNY-F4'],[],'SEN_C_F',['BELL'],['SS-FX-08'],'silver fading out',
  'The bell dissolves into faint silver motes that drift away from the open palm; static camera. ' + K)
s(128,'BJ-P10',5,'F',True,['REF-11','REF-17'],
  'close-up, low angle, static: Sunny silent, holding his breath, lips sealed, nothing moving',
  ['SUNNY-F4'],['SUNNY-G04'],'SEN_C_F',[],[],'hard moonlight',
  'Fija y quieta del todo: ningún movimiento de cámara (el silencio es el golpe).')
s(129,'BJ-P11',4,'F',True,['REF-06','REF-18','REF-24'],
  'medium shot, eye level: Hero growing furious, demanding why he will not speak, darkness behind him',
  ['HEROE-F3'],[],'SEN_C_F',['ESPADA_H'],[],'moonlight, black behind',
  'Fija. Empuje imperceptible (100 % a 103 %).')
s(130,'BJ-P12',2,'F',True,['REF-11','REF-17'],
  'extreme close-up of Sunny\'s eyes, eye level: looking past Hero into the darkness',
  ['SUNNY-F4'],['SUNNY-P01'],'SEN_C_F',[],['FX-09'],'blue-grey',
  'Fija (sin empuje, como pide el storyboard).')
s(131,'BJ-P13',2,'F',True,['REF-06','REF-01','REF-02'],
  'medium shot, low angle: Hero starting to say "What..."; behind him in the darkness, five milky eyes and a huge silhouette',
  ['HEROE-F3','REY-F3'],['REY-G02'],'SEN_C_F',[],['SS-FX-02'],'silhouette in black',
  'Fija. Los ojos del fondo entran con un fundido rápido (6 fotogramas); medio segundo de silencio.')
s(132,'BJ-P14',1,'V',True,['REF-06','REF-01','REF-46'],
  'medium shot, low angle: Hero spinning with his sword at full speed and driving it into the monster\'s wrist, but the monster has already seized him from behind, silhouette',
  ['HEROE-F3','REY-F3S'],['REY-G08','HEROE-G10','HEROE-P03'],'SEN_C_F',['ESPADA_H'],['FX-01','FX-02'],'full color, cold moonlight on black rock',
  'Hero whirls with a smear of the blade, the sword sinks into the huge wrist as the long arms close around him from behind, full color throughout; silhouette only; sharp camera jolt. ' + K)
s(133,'BJ-P15',5,'F',False,['REF-24','REF-11'],
  'wide shot, eye level: Sunny fleeing uphill, a small figure under the moon, Hero\'s screams off-frame',
  ['SUNNY-F4'],['SUNNY-G10'],'SEN_C_E',[],[],'pale moon',
  'Fija. Fundido de salida.')

# ---------------- BK · El altar ----------------
s(134,'BK-P1',6,'F',False,['REF-07','REF-11'],
  'extreme wide shot, low angle: the summit, Sunny small and hunched at the foot of the bone-strewn staircase',
  ['SUNNY-F4'],[],'TEM_EXT_E',[],[],'high moon, white bones in the snow',
  'Grúa simulada: escala de 110 % a 100 % con inclinación hacia arriba hasta el frontón en 6 s.')
s(135,'BK-P2',3,'F',True,['REF-07','REF-11','REF-17'],
  'medium shot framed from the waist up, high angle: Sunny climbing the staircase among the bones, barely standing, frost in his hair and eyelashes',
  ['SUNNY-F4'],[],'TEM_EXT_F',[],[],'moonlight',
  'Paneo lento hacia arriba siguiendo la subida (3 s).')
s(136,'BK-P3',4,'V',True,['REF-07','REF-11'],
  'medium shot, eye level: an invisible guardian approaching Sunny on the staircase, the air rippling, snow swirling in a circle, then drifting away',
  ['SUNNY-F4'],['SUNNY-P04'],'TEM_EXT_F',[],['SS-FX-05'],'moonlight, rippling air',
  'Beside Sunny the air ripples like heat haze and the snow swirls in a slow circle, then the disturbance drifts away and the wind stops; static camera. ' + K)
s(137,'BK-P4',5,'F',False,['REF-08','REF-13','REF-11'],
  'wide shot, eye level, static: inside the great hall, Sunny small at the entrance, the shadows surrounding the circles of moonlight without touching them',
  ['SUNNY-F4','SOMBRAS-F1'],[],'TEM_INT_E',[],[],'only circles of moonlight and black',
  'Fija. Nieve fina cayendo por los agujeros, en partículas.')
s(138,'BK-P5',4,'F',True,['REF-43','REF-11'],
  'medium shot, high angle: Sunny lying down on the altar, a single dry block of black marble as wide as a bed',
  ['SUNNY-F4'],['SUNNY-G11'],'ALTAR',[],[],'the last circle of moonlight cutting the altar out of the dark',
  'Fija. Empuje muy lento (100 % a 104 %).')
s(139,'BK-P6',3,'F',True,['REF-11','REF-17','REF-43'],
  'close-up, overhead: Sunny lying on his back, eyes half open, frost on his eyelashes, exhausted',
  ['SUNNY-F4'],[],'ALTAR',[],[],'cold moonlight',
  'Fija. Sin movimiento.')
s(140,'BK-P7',5,'F',True,['REF-01','REF-02','REF-08'],
  'wide shot, low angle: the monster\'s silhouette in the broken doorway, backlit by the moon, raising its head and sniffing, Hero\'s sword in its wrist',
  ['REY-F3S'],['REY-G03'],'TEM_INT_F',[],['SS-FX-02'],'moonlight backlight',
  'Fija. Empuje lento de 100 % a 106 % en 5 s.')
s(141,'BK-P8',4,'V',False,['REF-01','REF-08','REF-13','REF-11'],
  'wide shot, low angle: the monster advancing toward the altar from circle to circle of moonlight, Sunny on the altar in the foreground',
  ['REY-F3S','SOMBRAS-F1','SUNNY-F4'],['REY-G03'],'TEM_INT_E',[],[],'circles of moonlight on the ochre fur',
  'The monster lumbers forward through the circles of moonlight, leaning on its long arms, head raised and sniffing; slow dolly back in front of it. ' + K)
s(142,'BK-P9',3,'V',True,['REF-43'],
  'detail shot, eye level: dark droplets falling on the black marble of the altar and sinking into the stone, the mouth out of frame',
  ['SUNNY-F4'],['SUNNY-G11'],'ALTAR',[],['SS-FX-06'],'black on black, an edge of moonlight',
  'A few dark droplets land on the marble and sink into the stone until the surface is spotless again; static camera. ' + K)
s(143,'BK-P10',4,'F',True,['REF-43','REF-11'],
  'medium shot, high angle: glowing runes hanging above the altar and Sunny',
  ['SUNNY-F4'],[],'ALTAR',[],['SS-FX-03'],'silver light of the runes',
  'Fija. Runas con fundido de entrada y eco visual (leve duplicado que se desvanece).')
s(144,'BK-P11',4,'F',True,['REF-11','REF-17','REF-13'],
  'extreme close-up of Sunny\'s eyes, eye level: the shadows of the hall starting to move reflected in them, he does nothing',
  ['SUNNY-F4'],[],'TEM_INT_F',[],['FX-09'],'moonlight, the first violet only in the reflection',
  'Empuje rápido de 100 % a 115 % en los primeros 2 s; luego se sostiene 4 s mientras se mueve el reflejo.')
s(145,'BK-P12',3,'V',True,['REF-13','REF-08'],
  'medium shot, low angle: the shadows of the hall awakening around the circles of moonlight, a violet edge appearing',
  ['SOMBRAS-F2'],['SOMBRAS-P01'],'TEM_INT_F',[],['SS-FX-01'],'violet on absolute black',
  'The black shadows around the circles thicken and rise from the floor, their edges rippling with a faint violet glow; static camera. ' + K)
s(146,'BK-P13',2,'V',True,['REF-13','REF-01','REF-08'],
  'wide shot, low angle: shadow tentacles seizing the arms and legs of the monster',
  ['SOMBRAS-F3','REY-F3S'],['SOMBRAS-G01'],'TEM_INT_F',[],['SS-FX-07','SS-FX-01'],'violet against ochre',
  'Black ink tentacles with violet edges lash up from the floor and coil around the four arms and legs; static low camera. ' + K)
s(147,'BK-P14',2,'V',True,['REF-13','REF-01'],
  'wide shot, low angle: the tentacles pulling the monster\'s limbs in opposite directions, its silhouette breaking apart into black ink',
  ['SOMBRAS-F3','REY-F4'],['SOMBRAS-G02'],'TEM_INT_F',[],['FX-01','SS-FX-07','FX-10'],'full color, black ink with violet edges in cold moonlight',
  'Half a second of black, then the tentacles pull hard in opposite directions and the silhouette bursts into scattering black ink, full color throughout; camera shake. ' + K)
s(148,'BK-P15',6,'F',False,['REF-08','REF-13','REF-11'],
  'wide shot, eye level, static: the shadows lying still again, the last black ink fading away, the circles of moonlight untouched, Sunny motionless on the altar, glowing runes in the air',
  ['SOMBRAS-F4','SUNNY-F4'],[],'TEM_INT_F',[],['SS-FX-03'],'circles of moonlight and black',
  'Fija. La tinta restante se disipa con fundido de máscara; runas con fundido de entrada; fundido a negro.')

# ---------------- BZ · Consecuencia ----------------
s(149,'BZ-P1',6,'F',False,['REF-40','REF-11'],
  'extreme wide shot, eye level: the endless void, Sunny small in silhouette at the center',
  ['SUNNY-F4'],[],'VAC_E',[],[],'silver of the stars and threads, no hard shadows',
  'Empuje muy lento de 100 % a 106 % en 6 s.')
s(150,'BZ-P2',5,'F',True,['REF-40','REF-11'],
  'medium shot, eye level: Sunny\'s silhouette among the silver threads, no moving shadows around him',
  ['SUNNY-F4'],[],'VAC_F',[],[],'silver',
  'Órbita simulada: paralaje 2.5D (figura y fondo en capas) con giro lento de 5 s.')
s(151,'BZ-P3',6,'F',True,['REF-40'],
  'detail shot, eye level: glowing runes filling the frame in the void',
  [],[],'VAC_F',[],['SS-FX-03'],'silver',
  'Fija. El texto legible (Aspecto, rango, Nombre Verdadero, nombre del Recuerdo) va como rótulo en edición, en español, sin mostrar el Recuerdo.')
s(152,'BZ-P4',4,'F',True,['REF-40','REF-11'],
  'close-up, eye level: Sunny\'s silhouette in profile, lips closed',
  ['SUNNY-F4'],[],'VAC_F',[],[],'silver on the outline',
  'Empuje lento de 100 % a 106 % en 4 s.')
s(153,'BZ-P5',4,'F',False,['REF-40'],
  'wide shot, eye level, static: the silver threads of the void',
  [],[],'VAC_F',[],[],'silver fading out',
  'Fija. Los hilos se apagan uno a uno con máscaras animadas en edición hasta el negro.')
s(154,'BZ-P6',6,'F',True,[],
  None,[],[],None,[],[],None,
  'No se genera en Higgsfield: tarjeta de crédito en negro hecha en edición («Shadow Slave», de Guiltythree).')
