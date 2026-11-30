import sys, re, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blocks import blocks, moves, fx, R

P = R + '/biblioteca/personajes/shadow-slave/'
E = R + '/biblioteca/escenarios/shadow-slave/'
O = R + '/biblioteca/objetos/shadow-slave/'
STYLE = 'dark cinematic anime, action manhwa style, clean linework, hard shadows'

# Bloques renombrados en las fichas con el MISMO texto (solo cambió el título, 30 nov 2026): el nombre viejo apunta al nuevo
ALIAS = {
 ('camino-empedrado.md', 'Fondo limpio'): 'Fondo limpio · A · sueño de entrada (noche con luna)',
 ('montana-negra.md', 'Establishing'): 'Establishing · sueño de entrada y caps. 13–14 (luna llena)',
 ('montana-negra.md', 'Fondo limpio'): 'Fondo limpio · sueño de entrada y caps. 13–14 (luna llena)',
}

def B(path, label):
    b = blocks(path)
    label = ALIAS.get((os.path.basename(path), label), label)
    if label not in b:
        raise KeyError(path + ' :: ' + label)
    return b[label]

def B2(path, label):
    # Bloque cuya etiqueta lleva una línea de indicaciones antes del ``` (fondos C1 y C2 del campamento): se copia el primer bloque de código tras la etiqueta, tal cual
    m = re.search(r'^\*\*' + re.escape(label) + r'\*\*[^\n]*\n(?:(?!```|\*\*)[^\n]*\n)*```\n(.*?)\n```', open(path).read(), re.M | re.S)
    if not m:
        raise KeyError(path + ' :: ' + label)
    return m.group(1)

def part(path, label, i):
    return B(path, label).split(';')[i].strip()

def nopeople(s):
    return re.sub(r', no people(, no creatures)?$', '', s)

MV = {}
for f in ['sunny', 'heroe', 'rey-de-la-montana', 'larva-rey-montana', 'sombras-del-dios', 'erudito',
          'shifty', 'soldados-imperiales', 'veterano-latigo']:
    MV.update(moves(P + f + '.md'))
FX = fx()
for bad in ['HEROE-G01', 'HEROE-G02', 'SUNNY-G02']:
    assert bad not in MV

# ---------- character blocks (copied verbatim) ----------
def SRC(f): return 'biblioteca/personajes/shadow-slave/' + f + '.md'
CH = {
 'SUNNY-F0': (SRC('sunny'), B(P+'sunny.md', 'Descripción completa · fase 0')),
 'SUNNY-F1': (SRC('sunny'), B(P+'sunny.md', 'Descripción completa · fase 1')),
 'SUNNY-F2': (SRC('sunny'), B(P+'sunny.md', 'Descripción completa · fase 2')),
 'SUNNY-F3': (SRC('sunny'), B(P+'sunny.md', 'Descripción completa · fase 3')),
 'SUNNY-F3S': (SRC('sunny'), B(P+'sunny.md', 'Descripción completa · fase 3') + ', a short sword in a plain leather scabbard at his hip'),
 'SUNNY-F4': (SRC('sunny'), B(P+'sunny.md', 'Descripción completa · fase 4')),
 'HEROE-F1': (SRC('heroe'), B(P+'heroe.md', 'Descripción completa · fase 1')),
 'HEROE-F1L': (SRC('heroe'), B(P+'heroe.md', 'Descripción completa · fase 1') + ', ' + part(P+'heroe.md', 'Objetos', 1).split(', only in')[0]),
 'HEROE-F2': (SRC('heroe'), B(P+'heroe.md', 'Descripción completa · fase 2')),
 'HEROE-F3': (SRC('heroe'), B(P+'heroe.md', 'Descripción completa · fase 3')),
 'REY-F1': (SRC('rey-de-la-montana'), B(P+'rey-de-la-montana.md', 'Fase 1 · bulto de nieve')),
 'REY-F2': (SRC('rey-de-la-montana'), B(P+'rey-de-la-montana.md', 'Descripción completa · fase 2')),
 'REY-F2L': (SRC('rey-de-la-montana'), B(P+'rey-de-la-montana.md', 'Descripción completa · fase 2') + B(P+'rey-de-la-montana.md', 'Fase 2 · desplegado')),
 'REY-F3': (SRC('rey-de-la-montana'), B(P+'rey-de-la-montana.md', 'Descripción completa · fase 3')),
 'REY-F3S': (SRC('rey-de-la-montana'), B(P+'rey-de-la-montana.md', 'Descripción completa · fase 3') + ', a short sword buried to the crossguard in the wrist of its upper right arm'),
 'REY-F4': (SRC('rey-de-la-montana'), B(P+'rey-de-la-montana.md', 'Fase 4 · muerte')),
 'LARVA-F1': (SRC('larva-rey-montana'), B(P+'larva-rey-montana.md', 'Descripción completa · fase 1')),
 'LARVA-F2': (SRC('larva-rey-montana'), B(P+'larva-rey-montana.md', 'Descripción completa · fase 2')),
 'SOMBRAS-F1': (SRC('sombras-del-dios'), B(P+'sombras-del-dios.md', 'Fase 1 · quietas')),
 'SOMBRAS-F2': (SRC('sombras-del-dios'), B(P+'sombras-del-dios.md', 'Forma base') + '; ' + B(P+'sombras-del-dios.md', 'Fase 2 · despiertan')),
 'SOMBRAS-F3': (SRC('sombras-del-dios'), B(P+'sombras-del-dios.md', 'Forma base') + '; ' + B(P+'sombras-del-dios.md', 'Fase 3 · tentáculos')),
 'SOMBRAS-F4': (SRC('sombras-del-dios'), B(P+'sombras-del-dios.md', 'Fase 4 · vuelven a ser sombra')),
 'ERUDITO-F1': (SRC('erudito'), B(P+'erudito.md', 'Descripción completa · fase 1')),
 'ERUDITO-F2': (SRC('erudito'), B(P+'erudito.md', 'Descripción completa · fase 2')),
 'ERUDITO-F3': (SRC('erudito'), B(P+'erudito.md', 'Descripción completa · fase 3')),
 'SHIFTY-F1': (SRC('shifty'), B(P+'shifty.md', 'Descripción completa · fase 1')),
 'SHIFTY-F2': (SRC('shifty'), B(P+'shifty.md', 'Descripción completa · fase 2')),
 'SHIFTY-F3': (SRC('shifty'), B(P+'shifty.md', 'Descripción completa · fase 3')),
 'CORPULENTO-F1': (SRC('esclavo-corpulento'), B(P+'esclavo-corpulento.md', 'Descripción completa · fase 1')),
 'VETERANO-F1': (SRC('veterano-latigo'), B(P+'veterano-latigo.md', 'Descripción completa · fase 1 · a caballo')),
 'VETERANO-F1P': (SRC('veterano-latigo'), B(P+'veterano-latigo.md', 'Descripción completa · fase 1 · a pie, en el campamento')),
 'VETERANO-F2': (SRC('veterano-latigo'), B(P+'veterano-latigo.md', 'Fase 2 · tendido, en silueta')),
 'SOLDADOS-F1': (SRC('soldados-imperiales'), B(P+'soldados-imperiales.md', 'Variante · a pie, en el campamento')),
 'SOLDADOS-F1C': (SRC('soldados-imperiales'), B(P+'soldados-imperiales.md', 'Variante · a caballo')),
 'LANCERO': (SRC('soldados-imperiales'), B(P+'soldados-imperiales.md', 'El lancero')),
 'PRISIONEROS-F1': (SRC('esclavos-caravana'), B(P+'esclavos-caravana.md', 'Cuerpo y cara / vestuario / descripción completa')),
 'POLICIA-F1': (SRC('policia-viejo'), B(P+'policia-viejo.md', 'Descripción completa')),
 'CABALLO-F1': (SRC('caballo-blanco-heroe'), B(P+'caballo-blanco-heroe.md', 'Cuerpo, vestuario y descripción completa')),
}
CHNAME = {'SUNNY-F3S': 'SUNNY-F3 + espada corta (caps. 8–9)', 'HEROE-F1L': 'HEROE-F1 + lanza (solo caps. 2–3)',
          'REY-F2L': 'REY-F2 + lazo y quemadura (desde el lazo, cap. 6)', 'REY-F3S': 'REY-F3 + espada en la muñeca (cap. 14)',
          'LANCERO': 'SOLDADOS-F1 · el lancero', 'SOLDADOS-F1': 'SOLDADOS-F1 · a pie, en el campamento', 'SOLDADOS-F1C': 'SOLDADOS-F1 · a caballo', 'VETERANO-F1': 'VETERANO-F1 · a caballo', 'VETERANO-F1P': 'VETERANO-F1 · a pie, en el campamento'}

# ---------- sets ----------
def ES(f): return 'biblioteca/escenarios/shadow-slave/' + f + '.md'
ST = {
 'MR_A_E': (ES('mundo-real-sunny'), 'Establishing · A · parque'),
 'MR_C_E': (ES('mundo-real-sunny'), 'Establishing · C · sala blindada'),
 'MR_C_F': (ES('mundo-real-sunny'), 'Fondo limpio · C · sala blindada'),
 # v18: la marcha (cap. 2) es de tarde encapotada; los bloques de noche con luna quedan solo para el sueño de entrada (ficha, §9)
 'CAMINO_E': (ES('camino-empedrado'), 'Establishing · B · marcha (tarde encapotada)'),
 'CAMINO_F': (ES('camino-empedrado'), 'Fondo limpio · B · marcha (tarde encapotada)'),
 'MONT_E': (ES('montana-negra'), 'Establishing'),
 'MONT_F': (ES('montana-negra'), 'Fondo limpio'),
 'MONT_DIA_E': (ES('montana-negra'), 'Variante de día · caps. 8–9 (días de subida)'),
 'MONT_DIA_F': (ES('montana-negra'), 'Fondo limpio · de día · caps. 8–9'),
 'CAMP_E': (ES('campamento-hoguera'), 'Establishing'),
 'CAMP_F': (ES('campamento-hoguera'), 'Fondo limpio'),
 'CAMP_G': (ES('campamento-hoguera'), 'Con gente'),
 'HUESOS': (ES('campamento-hoguera'), 'Visión de huesos'),
 'MAS': (ES('campamento-hoguera'), 'Variante · tras la masacre (caps. 7–8)'),
 'MAS_F': (ES('campamento-hoguera'), 'Fondo limpio · tras la masacre'),
 'TIZON': (ES('campamento-hoguera'), 'Tizón'),
 'REF_E': (ES('refugio-roca'), 'Establishing'),
 'REF_F': (ES('refugio-roca'), 'Fondo limpio · refugio'),
 'REF_AB': (ES('refugio-roca'), 'Fondo limpio · vista abajo (visión de Sunny)'),
 'LAD_E': (ES('ladera-derrumbe'), 'Establishing'),
 'LAD_F': (ES('ladera-derrumbe'), 'Fondo limpio'),
 'LAD_AR': (ES('ladera-derrumbe'), 'Fondo limpio · vista desde arriba (cap. 11)'),
 'SEN_A_E': (ES('sendero-peregrinos'), 'Establishing · A · llegada de tarde'),
 'SEN_A_F': (ES('sendero-peregrinos'), 'Fondo limpio · A'),
 'SEN_B_E': (ES('sendero-peregrinos'), 'Establishing · B · atardecer (cap. 12)'),
 'SEN_B_F': (ES('sendero-peregrinos'), 'Fondo limpio · B'),
 'SEN_C_E': (ES('sendero-peregrinos'), 'Establishing · C · sendero bajo la luna'),
 'SEN_C_F': (ES('sendero-peregrinos'), 'Fondo limpio · C'),
 'CUEVA_E': (ES('cueva-sin-fuego'), 'Establishing (visión de Sunny)'),
 'CUEVA_V': (ES('cueva-sin-fuego'), 'Fondo limpio · visión de Sunny'),
 'CUEVA_N': (ES('cueva-sin-fuego'), 'Fondo limpio · sin visión'),
 'TEM_EXT_E': (ES('templo-cima'), 'Establishing · exterior'),
 'TEM_EXT_F': (ES('templo-cima'), 'Fondo limpio · exterior'),
 'TEM_INT_E': (ES('templo-cima'), 'Establishing · interior'),
 'TEM_INT_F': (ES('templo-cima'), 'Fondo limpio · interior'),
 'ALTAR': (ES('templo-cima'), 'Detalle · altar'),
 'VAC_E': (ES('vacio-evaluacion'), 'Establishing'),
 'VAC_F': (ES('vacio-evaluacion'), 'Fondo limpio'),
}
def setblock(k, keep_empty=False):
    src, lab = ST[k]
    txt = B(R + '/' + src, lab)
    if not keep_empty:
        txt = nopeople(txt)
    return src, lab, txt

# ---------- object fragments ----------
def capa(quien):
    t = open(O + 'capa-piel-botas.md').read()
    m = re.search(r'^- ' + quien + r' \([^)]*\): `([^`]+)`', t, re.M)
    return m.group(1)
def junto_fuego():
    t = open(O + 'cuchillo-heroe.md').read()
    return re.search(r'^Junto al fuego \(cap\. 8\): `([^`]+)`', t, re.M).group(1)
def OS(f): return 'biblioteca/objetos/shadow-slave/' + f + '.md'
OB = {
 'GRIL': (OS('grilletes-cadena'), 'Fragmento para planos', B(O+'grilletes-cadena.md', 'Fragmento para planos')),
 'LAZO': (OS('lazo-cadena'), 'Fragmento para planos', B(O+'lazo-cadena.md', 'Fragmento para planos')),
 'BELL': (OS('campana-plata'), 'Fragmento para planos', B(O+'campana-plata.md', 'Fragmento para planos')),
 'CARRO_BAL': (OS('carro-cunas'), 'Fragmento · balanceado', B(O+'carro-cunas.md', 'Fragmento · balanceado')),
 'ESPADA_H': (OS('espada-corta-heroe'), 'Fragmento para planos', B(O+'espada-corta-heroe.md', 'Fragmento para planos')),
 'ESPADA_IMP': (OS('espada-corta-imperial'), 'Fragmento para planos', B(O+'espada-corta-imperial.md', 'Fragmento para planos')),
 'ESPROTA_MANO': (OS('espada-rota'), 'Variante · en la mano de Sunny', B(O+'espada-rota.md', 'Variante · en la mano de Sunny')),
 'CAPA_SUNNY': (OS('capa-piel-botas'), 'Fragmento para planos (Sunny, caps. 8–13)', capa('Sunny')),
 'LANZA': (OS('lanza-imperial'), 'Fragmento para planos', B(O+'lanza-imperial.md', 'Fragmento para planos')),
 'LLAVE': (OS('llave-grilletes'), 'Fragmento para planos', B(O+'llave-grilletes.md', 'Fragmento para planos')),
 'ESPROTA': (OS('espada-rota'), 'Fragmento para planos', B(O+'espada-rota.md', 'Fragmento para planos')),
 'CANT': (OS('cantimploras'), 'Fragmento para planos', B(O+'cantimploras.md', 'Fragmento para planos')),
 'BAYAS': (OS('bloodbane'), 'Fragmento para planos', B(O+'bloodbane.md', 'Fragmento para planos')),
 'ANILLOS': (OS('anillos-muertos'), 'Fragmento para planos', B(O+'anillos-muertos.md', 'Fragmento para planos')),
 'CUCHILLO': (OS('cuchillo-heroe'), 'Fragmento para planos + «Junto al fuego (cap. 8)»', B(O+'cuchillo-heroe.md', 'Fragmento para planos') + junto_fuego()),
 'LATIGO': (OS('latigo-veterano'), 'Fragmento para planos', B(O+'latigo-veterano.md', 'Fragmento para planos')),
}

# ---------- reference sheets ----------
def sheet(path, label, sub=None):
    t = B(path, label)
    if sub:
        for ph, (p2, l2) in sub.items():
            t = t.replace(ph, B(p2, l2))
    assert '[' not in t, t
    return t

REFS = [
 # (id, grupo, titulo, fuente, prompt)
 ('REF-01', 1, 'Rey de la Montaña · hoja de vistas, fase 2 (REY-F2)', SRC('rey-de-la-montana') + ' §17 «Hoja de vistas · fase 2»',
  sheet(P+'rey-de-la-montana.md', 'Hoja de vistas · fase 2', {'[descripción completa fase 2]': (P+'rey-de-la-montana.md', 'Descripción completa · fase 2')})),
 ('REF-02', 1, 'Rey de la Montaña · hoja de detalle de cabeza', SRC('rey-de-la-montana') + ' §17 «Hoja de detalle de cabeza»',
  sheet(P+'rey-de-la-montana.md', 'Hoja de detalle de cabeza')),
 ('REF-03', 2, 'Sunny · hoja de vistas, fase 1 encadenado (SUNNY-F1)', SRC('sunny') + ' §17 «Hoja de vistas · fase 1»',
  sheet(P+'sunny.md', 'Hoja de vistas · fase 1', {'[descripción completa fase 1]': (P+'sunny.md', 'Descripción completa · fase 1')})),
 ('REF-04', 3, 'Sunny · hoja de vistas, fase 3 capa y botas (SUNNY-F3)', SRC('sunny') + ' §17 «Hoja de vistas · fase 3»',
  sheet(P+'sunny.md', 'Hoja de vistas · fase 3', {'[descripción completa fase 3]': (P+'sunny.md', 'Descripción completa · fase 3')})),
 ('REF-05', 3, 'Objeto · capa de piel y botas del veterano', OS('capa-piel-botas') + ' §8 «Hoja de objeto»',
  sheet(O+'capa-piel-botas.md', 'Hoja de objeto')),
 ('REF-06', 4, 'Héroe · hoja de vistas, fase 1 (HEROE-F1)', SRC('heroe') + ' §17 «Hoja de vistas · fase 1»',
  sheet(P+'heroe.md', 'Hoja de vistas · fase 1', {'[descripción completa fase 1]': (P+'heroe.md', 'Descripción completa · fase 1')})),
 ('REF-07', 5, 'Templo de la cima · exterior', ES('templo-cima') + ' §9 «Fondo limpio · exterior»', sheet(E+'templo-cima.md', 'Fondo limpio · exterior')),
 ('REF-08', 5, 'Templo de la cima · interior', ES('templo-cima') + ' §9 «Fondo limpio · interior»', sheet(E+'templo-cima.md', 'Fondo limpio · interior')),
 ('REF-09', 6, 'Campamento de la hoguera', ES('campamento-hoguera') + ' §9 «Fondo limpio»', sheet(E+'campamento-hoguera.md', 'Fondo limpio')),
 ('REF-10', 6, 'Objeto · el carro y sus cuñas', OS('carro-cunas') + ' §8 «Hoja de objeto»', sheet(O+'carro-cunas.md', 'Hoja de objeto')),
 ('REF-11', 7, 'Sunny · hoja de vistas, fase 4 herido (SUNNY-F4)', SRC('sunny') + ' §17 «Hoja de vistas · fase 4»',
  sheet(P+'sunny.md', 'Hoja de vistas · fase 4', {'[descripción completa fase 4]': (P+'sunny.md', 'Descripción completa · fase 4')})),
 ('REF-12', 8, 'Larva · hoja de vistas (LARVA-F1; sirve para LARVA-F2)', SRC('larva-rey-montana') + ' §17 «Hoja de vistas»',
  sheet(P+'larva-rey-montana.md', 'Hoja de vistas', {'[descripción completa fase 1]': (P+'larva-rey-montana.md', 'Descripción completa · fase 1')})),
 ('REF-13', 9, 'Sombras del dios · hoja de forma (SOMBRAS-F1 a F4)', SRC('sombras-del-dios') + ' §17 «Hoja de forma»', sheet(P+'sombras-del-dios.md', 'Hoja de forma')),
 ('REF-14', 10, 'Objeto · grilletes y cadena', OS('grilletes-cadena') + ' §8 «Hoja de objeto»', sheet(O+'grilletes-cadena.md', 'Hoja de objeto')),
 ('REF-15', 10, 'Objeto · lazo de cadena', OS('lazo-cadena') + ' §8 «Hoja de objeto»', sheet(O+'lazo-cadena.md', 'Hoja de objeto')),
 ('REF-16', 10, 'Objeto · Campana de Plata', OS('campana-plata') + ' §8 «Hoja de objeto»', sheet(O+'campana-plata.md', 'Hoja de objeto')),
 ('REF-17', 11, 'Sunny · hoja de expresiones', SRC('sunny') + ' §17 «Hoja de expresiones»',
  sheet(P+'sunny.md', 'Hoja de expresiones', {'[cuerpo y cara]': (P+'sunny.md', 'Cuerpo y cara')})),
 ('REF-18', 11, 'Héroe · hoja de expresiones', SRC('heroe') + ' §17 «Hoja de expresiones»',
  sheet(P+'heroe.md', 'Hoja de expresiones', {'[cuerpo y cara]': (P+'heroe.md', 'Cuerpo y cara')})),
 ('REF-19', 12, 'Erudito (Scholar) · hoja de vistas, fase 1 (sirve para F2)', SRC('erudito') + ' §17 «Hoja de vistas · fase 1»',
  sheet(P+'erudito.md', 'Hoja de vistas · fase 1', {'[descripción completa fase 1]': (P+'erudito.md', 'Descripción completa · fase 1')})),
 ('REF-20', 12, 'Erudito (Scholar) · hoja de vistas, fase 3', SRC('erudito') + ' §17 «Hoja de vistas · fase 3»',
  sheet(P+'erudito.md', 'Hoja de vistas · fase 3', {'[descripción completa fase 3]': (P+'erudito.md', 'Descripción completa · fase 3')})),
 ('REF-21', 12, 'Shifty · hoja de vistas, fase 1 (sirve para F2)', SRC('shifty') + ' §17 «Hoja de vistas · fase 1»',
  sheet(P+'shifty.md', 'Hoja de vistas · fase 1', {'[descripción completa fase 1]': (P+'shifty.md', 'Descripción completa · fase 1')})),
 ('REF-22', 12, 'Shifty · hoja de vistas, fase 3', SRC('shifty') + ' §17 «Hoja de vistas · fase 3»',
  sheet(P+'shifty.md', 'Hoja de vistas · fase 3', {'[descripción completa fase 3]': (P+'shifty.md', 'Descripción completa · fase 3')})),
 ('REF-23', 13, 'Sendero de los peregrinos · momento A (tarde)', ES('sendero-peregrinos') + ' §9 «Fondo limpio · A»', sheet(E+'sendero-peregrinos.md', 'Fondo limpio · A')),
 ('REF-24', 13, 'Sendero de los peregrinos · momento C (luna)', ES('sendero-peregrinos') + ' §9 «Fondo limpio · C»', sheet(E+'sendero-peregrinos.md', 'Fondo limpio · C')),
 ('REF-25', 13, 'Cueva sin fuego · visión de Sunny', ES('cueva-sin-fuego') + ' §9 «Fondo limpio · visión de Sunny»', sheet(E+'cueva-sin-fuego.md', 'Fondo limpio · visión de Sunny')),
 ('REF-26', 13, 'Refugio de roca', ES('refugio-roca') + ' §9 «Fondo limpio · refugio»', sheet(E+'refugio-roca.md', 'Fondo limpio · refugio')),
 ('REF-27', 13, 'Refugio de roca · vista abajo (la plataforma)', ES('refugio-roca') + ' §9 «Fondo limpio · vista abajo (visión de Sunny)»', sheet(E+'refugio-roca.md', 'Fondo limpio · vista abajo (visión de Sunny)')),
 ('REF-28', 13, 'Ladera del derrumbe', ES('ladera-derrumbe') + ' §9 «Fondo limpio»', sheet(E+'ladera-derrumbe.md', 'Fondo limpio')),
 ('REF-29', 14, 'Veterano del látigo · hoja de vistas', SRC('veterano-latigo') + ' §17 «Hoja de vistas»',
  sheet(P+'veterano-latigo.md', 'Hoja de vistas', {'[descripción completa fase 1]': (P+'veterano-latigo.md', 'Descripción completa · fase 1 · a caballo')})),
 ('REF-30', 14, 'Prisionero corpulento · hoja de vistas', SRC('esclavo-corpulento') + ' §17 «Hoja de vistas»',
  sheet(P+'esclavo-corpulento.md', 'Hoja de vistas', {'[descripción completa fase 1]': (P+'esclavo-corpulento.md', 'Descripción completa · fase 1')})),
 ('REF-31', 14, 'Soldados imperiales · hoja de grupo', SRC('soldados-imperiales') + ' §17 «Hoja de grupo»',
  sheet(P+'soldados-imperiales.md', 'Hoja de grupo', {'[variante a caballo]': (P+'soldados-imperiales.md', 'Variante · a caballo')})),
 ('REF-32', 14, 'Prisioneros de la caravana · hoja de grupo', SRC('esclavos-caravana') + ' §17 «Hoja de grupo»',
  sheet(P+'esclavos-caravana.md', 'Hoja de grupo', {'[descripción completa]': (P+'esclavos-caravana.md', 'Cuerpo y cara / vestuario / descripción completa')})),
 ('REF-33', 15, 'Policía viejo · hoja de vistas', SRC('policia-viejo') + ' §17 «Hoja de vistas»',
  sheet(P+'policia-viejo.md', 'Hoja de vistas', {'[descripción completa]': (P+'policia-viejo.md', 'Descripción completa')})),
 ('REF-34', 15, 'Caballo blanco de Héroe · hoja de vistas', SRC('caballo-blanco-heroe') + ' §17 «Hoja de vistas»',
  sheet(P+'caballo-blanco-heroe.md', 'Hoja de vistas', {'[descripción completa]': (P+'caballo-blanco-heroe.md', 'Cuerpo, vestuario y descripción completa')})),
 ('REF-35', 15, 'Bueyes del carro · hoja de vistas', SRC('bueyes-carro') + ' §17 «Hoja de vistas»', sheet(P+'bueyes-carro.md', 'Hoja de vistas')),
 ('REF-36', 15, 'Mundo real · A, parque', ES('mundo-real-sunny') + ' §9 «Fondo limpio · A · parque»', sheet(E+'mundo-real-sunny.md', 'Fondo limpio · A · parque')),
 ('REF-37', 15, 'Mundo real · C, sala blindada', ES('mundo-real-sunny') + ' §9 «Fondo limpio · C · sala blindada»', sheet(E+'mundo-real-sunny.md', 'Fondo limpio · C · sala blindada')),
 ('REF-38', 15, 'Camino empedrado', ES('camino-empedrado') + ' §9 «Fondo limpio»', sheet(E+'camino-empedrado.md', 'Fondo limpio')),
 ('REF-39', 15, 'Montaña negra', ES('montana-negra') + ' §9 «Fondo limpio»', sheet(E+'montana-negra.md', 'Fondo limpio')),
 ('REF-40', 15, 'Vacío de la evaluación', ES('vacio-evaluacion') + ' §9 «Fondo limpio»', sheet(E+'vacio-evaluacion.md', 'Fondo limpio')),
 ('REF-41', 15, 'Campamento · tras la masacre', ES('campamento-hoguera') + ' §9 «Fondo limpio · tras la masacre»', sheet(E+'campamento-hoguera.md', 'Fondo limpio · tras la masacre')),
 ('REF-42', 15, 'Cueva sin fuego · sin visión (negro de Héroe)', ES('cueva-sin-fuego') + ' §9 «Fondo limpio · sin visión»', sheet(E+'cueva-sin-fuego.md', 'Fondo limpio · sin visión')),
 ('REF-43', 15, 'Templo · detalle del altar', ES('templo-cima') + ' §9 «Detalle · altar»', sheet(E+'templo-cima.md', 'Detalle · altar')),
 ('REF-44', 15, 'Ladera del derrumbe · vista desde arriba (cap. 11)', ES('ladera-derrumbe') + ' §9 «Fondo limpio · vista desde arriba (cap. 11)»', sheet(E+'ladera-derrumbe.md', 'Fondo limpio · vista desde arriba (cap. 11)')),
 ('REF-45', 15, 'Objeto · llave de los grilletes', OS('llave-grilletes') + ' §8', sheet(O+'llave-grilletes.md', 'Hoja de objeto')),
 ('REF-46', 15, 'Objeto · espada corta de Héroe', OS('espada-corta-heroe') + ' §8', sheet(O+'espada-corta-heroe.md', 'Hoja de objeto')),
 ('REF-47', 15, 'Objeto · espada corta imperial (la de Sunny, caps. 8–9)', OS('espada-corta-imperial') + ' §8', sheet(O+'espada-corta-imperial.md', 'Hoja de objeto')),
 ('REF-48', 15, 'Objeto · espada rota del veterano', OS('espada-rota') + ' §8', sheet(O+'espada-rota.md', 'Hoja de objeto')),
 ('REF-49', 15, 'Objeto · lanza imperial', OS('lanza-imperial') + ' §8', sheet(O+'lanza-imperial.md', 'Hoja de objeto')),
 ('REF-50', 15, 'Objeto · látigo del veterano', OS('latigo-veterano') + ' §8', sheet(O+'latigo-veterano.md', 'Hoja de objeto')),
 ('REF-51', 15, 'Objeto · cantimploras', OS('cantimploras') + ' §8', sheet(O+'cantimploras.md', 'Hoja de objeto')),
 ('REF-52', 15, 'Objeto · las bayas rojas (veneno)', OS('blood' + 'bane') + ' §8', sheet(O+'bloodbane.md', 'Hoja de objeto')),
 ('REF-53', 15, 'Objeto · anillos de los muertos', OS('anillos-muertos') + ' §8', sheet(O+'anillos-muertos.md', 'Hoja de objeto')),
 ('REF-54', 15, 'Objeto · cuchillo y piedra de afilar de Héroe', OS('cuchillo-heroe') + ' §8', sheet(O+'cuchillo-heroe.md', 'Hoja de objeto')),
 ('REF-55', 15, 'Erudito (Scholar) · hoja de expresiones', SRC('erudito') + ' §17 «Hoja de expresiones»',
  sheet(P+'erudito.md', 'Hoja de expresiones', {'[cuerpo y cara]': (P+'erudito.md', 'Cuerpo y cara')})),
 ('REF-56', 15, 'Shifty · hoja de expresiones', SRC('shifty') + ' §17 «Hoja de expresiones»',
  sheet(P+'shifty.md', 'Hoja de expresiones', {'[cuerpo y cara]': (P+'shifty.md', 'Cuerpo y cara')})),
]

# ---- v13 · Hojas de poses del bloque A (REF-68 a REF-71): poses de piloto-bloque-a/poses.md (director-accion),
# bloque de formato de produccion/inventario-visual.md y bloque de ficha de cada personaje, copiados tal cual.
FORMATO_POSES = B2(R + '/produccion/inventario-visual.md', 'Bloque de formato')
# v14: el director de arte dejó LARVA-F1 y LARVA-F2 como bloques seguros en §17 de la ficha; se copian tal cual también en las variantes
LARVA_B = {k: CH[k][1] for k in ('LARVA-F1', 'LARVA-F2')}
SUNNY_TRAPOS = "Sunny's feet wrapped in dirty brown cloth rags tied with cord in every pose, exactly as in the reference character sheet."
_C1L = 'warm bonfire light from the front and from below, only a thin cold blue rim of moonlight on the edges, the moon behind the camera'
def _ch(cid): return CH[cid][1]
POSE_L1 = ('pose sheet of one action of a single creature, the Mountain King unfolding and attacking, six poses. '
  'Poses 1 and 2: ' + _ch('REY-F1').replace(', falling among a shower of rocks and ice', '') + '. '
  'Poses 3 to 6: ' + _ch('REY-F2') + '. '
  'Camera in every pose: low angle, wide full-body view from far away at the height of a campfire, the creature facing the camera. '
  'Poses from left to right: '
  '1) a motionless mound of dirty snow-covered fur, as tall as a rider on horseback, about 1.4 times the height of the grey human silhouette, not readable as a body; '
  '2) the same motionless mound with five milky white eyes showing near the top; '
  '3) half unfolded, the long limbs opening, snow sliding off the fur, the torso still folded; '
  '4) standing upright, about 2.5 times the height of the grey human silhouette, hunched on short thick legs, the long arms hanging; '
  '5) one long arm raised above the head, the bone claw as long as a sword held high at the upper left, the wind-up; '
  '6) the claw already swept down to the right of the body, the torso turned with the swing, the rest after the follow-through. '
  'Light in every pose: ' + _C1L + '. ' + FORMATO_POSES + ', ' + STYLE + ', 16:9')
POSE_L2 = ('pose sheet of one action, Sunny chained to the burly man, five poses, each pose a single unit of the two figures. '
  'Main character: ' + _ch('SUNNY-F1') + '. '
  'With him in every pose, as a dark figure in shadow: ' + _ch('CORPULENTO-F1') + '. '
  'In every pose Sunny is on the right of the burly man and the long chain runs from Sunny\'s shackles to the left toward the burly man. ' + SUNNY_TRAPOS + ' '
  'Camera in every pose: low camera at hip height, full body. '
  'Poses from left to right: '
  '1) Sunny sitting hunched, the chain taut toward the burly man sitting on his left; '
  '2) Sunny crouched, head raised toward something huge above him, his weight on his right leg, about to jump; '
  '3) Sunny in mid-air, sideways to the right, pulling the chain with both hands, the burly man in dark silhouette crossing to the left in front of something unseen; '
  '4) Sunny on the ground, pinned under the burly man lying over him in shadow, only Sunny\'s arm and head visible; '
  '5) Sunny dragging himself out to the right, about one and a half meters, the burly man lying still face down on his left, nothing graphic. '
  'Light in every pose: ' + _C1L + '. ' + FORMATO_POSES + ', ' + STYLE + ', 16:9')
POSE_L3 = ('pose sheet of one action of a single character, Sunny under a shower of rocks and ice, four poses; the rocks and the ice are not in the sheet. '
  'Character: ' + _ch('SUNNY-F1') + '. ' + SUNNY_TRAPOS + ' '
  'In every pose the long chain from his shackles runs out to the left edge of his pose. '
  'Camera in every pose: low angle, medium distance, full body. '
  'Poses from left to right: '
  '1) standing rigid, looking up at the sky; '
  '2) one step back, his weight on the back foot, shoulders hunched; '
  '3) covering his face with his forearm as if from something shattering in front of him; '
  '4) lowering the arm, crouched, looking off to the side. '
  'Light in every pose: cold blue moonlight and churning orange firelight. ' + FORMATO_POSES + ', ' + STYLE + ', 16:9')
_L4_HEAD = ('pose sheet of one action of a single figure, a fallen figure changing shape in silhouette, becoming a humanoid larval creature, unsettling but not graphic, nothing graphic. ')
_L4_CH = ('Poses 1 and 2: ' + _ch('CORPULENTO-F1').replace(' with dark stains along the tear', '') + '. '
  'From pose 3 on: ' + _ch('LARVA-F1') + '. '
  'Camera in every pose: high angle looking down, medium distance, full body. '
  'Every pose is a black silhouette backlit by cold moonlight: only the outline and the size change, never the inside. '
  'The bald head, the ragged grey tunic, worn in every pose, and the iron shackles with the chain always trailing to the same side never change. ')
_L4_TAIL = ('The figure grows slightly larger in each pose against the grey human silhouette. Nothing breaks, no liquids, no marks. '
  'Light in every pose: cold moon backlight. ' + FORMATO_POSES + ', ' + STYLE + ', 16:9')
POSE_L4 = (_L4_HEAD.replace('of a single figure,', 'of a single figure, five poses,') + _L4_CH + 'Poses from left to right: '
  '1) a fallen figure lying still face down; '
  '2) the back arched in a slow spasm, tense; '
  '3) bone spikes rising along the line of the back as clear dark shapes, the hands lengthening into claws; '
  '4) the head in profile and in silhouette opening into a jagged shape, needle-like teeth only hinted at the edge, no open mouth toward the camera; '
  '5) half risen, slow and dazed, head tilted. ' + _L4_TAIL)
POSE_L4_B = (_L4_HEAD.replace('of a single figure,', 'of a single figure, four poses,') + _L4_CH + 'Poses from left to right: '
  '1) a fallen figure lying still face down; '
  '2) the back arched in a slow spasm, tense; '
  '3) bone spikes rising along the line of the back as clear dark shapes, the hands lengthening into claws; '
  '4) half risen, slow and dazed, head tilted. ' + _L4_TAIL)
L4_PROHIBIDAS = ['corpse', 'flesh', 'tearing', 'ripping', 'bursting', 'splitting skin', 'blood', 'gore', 'wound', 'rotting']
for _w in L4_PROHIBIDAS:
    assert _w not in POSE_L4.lower() and _w not in POSE_L4_B.lower(), _w

def VS(f, n):
    return sheet(P+f+'.md', f'Hoja de vistas · fase {n}', {f'[descripción completa fase {n}]': (P+f+'.md', f'Descripción completa · fase {n}')})
NEW = [
 ('N-SUNNY-F2', 2, 'Sunny · hoja de vistas, fase 2 sin grilletes (SUNNY-F2)', SRC('sunny') + ' §17 «Hoja de vistas · fase 2»', VS('sunny', 2),
  'Nota de la ficha: es la fase 1 sin grilletes, con las muñecas vendadas y hollín; si la hoja de la fase 1 (SUNNY-F1) está aprobada, basta con sacarla de ella cambiando solo eso. La vista de espaldas enseña la túnica rota.'),
 ('N-HEROE-F2', 4, 'Héroe · hoja de vistas, fase 2 sucio y rayado (HEROE-F2)', SRC('heroe') + ' §17 «Hoja de vistas · fase 2»', VS('heroe', 2),
  'Nota de la ficha: necesita hoja propia (las tres marcas de garra en la coraza y la manga rota tienen que quedar fijas).'),
 ('N-HEROE-F3', 4, 'Héroe · hoja de vistas, fase 3 envenenado (HEROE-F3)', SRC('heroe') + ' §17 «Hoja de vistas · fase 3»', VS('heroe', 3),
  'Nota de la ficha: el vestuario es el de la fase 2; si la hoja de la fase 2 está aprobada, basta con ella y con la hoja de expresiones ("sickly sweating but defiant"). Esta hoja solo hace falta para los planos de cuerpo entero.'),
 ('N-ERUDITO-F2', 12, 'Erudito (Scholar) · hoja de vistas, fase 2 liberado (ERUDITO-F2)', SRC('erudito') + ' §17 «Hoja de vistas · fase 2»', VS('erudito', 2),
  'Nota de la ficha: es la fase 1 sin grilletes, con las muñecas vendadas y hollín en el bajo; si la hoja de la fase 1 está aprobada, basta con sacarla de ella cambiando solo eso.'),
 ('N-SHIFTY-F2', 12, 'Shifty · hoja de vistas, fase 2 liberado (SHIFTY-F2)', SRC('shifty') + ' §17 «Hoja de vistas · fase 2»', VS('shifty', 2),
  'Nota de la ficha: es la fase 1 sin grilletes y con las muñecas vendadas; si Luis aprueba la hoja de la fase 1, puede sacar esta de ella cambiando solo las muñecas.'),
 ('N-SEN-B', 13, 'Sendero de los peregrinos · momento B (atardecer, cap. 12)', ES('sendero-peregrinos') + ' §9 «Fondo limpio · B»', sheet(E+'sendero-peregrinos.md', 'Fondo limpio · B'), None),
 ('N-SUNNY-F0', 15, 'Sunny · hoja de vistas, fase 0 mundo real (SUNNY-F0)', SRC('sunny') + ' §17 «Hoja de vistas · fase 0»', VS('sunny', 0),
  'Nota de la ficha: vestuario distinto, necesita hoja propia.'),
 ('N-C1', 6, 'Campamento de la hoguera · fondo C1, desde la hoguera hacia la pared (bloque A)', ES('campamento-hoguera') + ' §9 «Fondo C1 · hacia la pared (REF-65)»',
  B2(E+'campamento-hoguera.md', 'Fondo C1 · hacia la pared (REF-65)'),
  'Adjuntar REF-12 v2 como referencia de imagen: `ref-12-campamento-hoguera-v2.png`, para mantener la roca saliente, el carro y la hoguera. El encuadre y la luz los marca el prompt, no la referencia (ficha del campamento, §9). Lámina de fondo sin gente, cámara C1 de §3; la usan `BA-P1` y `BA-P3` a `BA-P8`.'),
 ('N-C2', 6, 'Campamento de la hoguera · fondo C2, contraplano hacia el abismo (bloque A)', ES('campamento-hoguera') + ' §9 «Fondo C2 · contraplano hacia el abismo (REF-66)»',
  B2(E+'campamento-hoguera.md', 'Fondo C2 · contraplano hacia el abismo (REF-66)'),
  'Adjuntar REF-12 v2 como referencia de imagen: `ref-12-campamento-hoguera-v2.png`, para mantener la roca saliente, el carro y la hoguera. El encuadre y la luz los marca el prompt, no la referencia (ficha del campamento, §9). Lámina de fondo sin gente, cámara C2 de §3; la usan `BA-P9` y `BA-P10`.'),
 ('N-L1', 1, 'Rey de la Montaña · hoja de poses L1, se despliega y ataca (bloque A)', 'peleas/shadow-slave-sunny-vs-rey-montana/02-secuencias/piloto-bloque-a/poses.md «L1» + produccion/inventario-visual.md «Bloque de formato» + ' + SRC('rey-de-la-montana') + ' (REY-F1, REY-F2)', POSE_L1,
  'Adjuntar como referencia de imagen: REF-01 v5 y REF-02. Seis poses, L1-1 a L1-6, cámara C1 en contrapicado. Escala: el bulto mide unas 1,4 siluetas; de pie, 2,5. Archivo: `ref-68-rey-de-la-montana-poses-ba-v1.png`. La pose L1-1 sustituye a la REF-67, descartada.'),
 ('N-L2', 2, 'Sunny · hoja de poses L2, encadenado al corpulento (bloque A)', 'peleas/shadow-slave-sunny-vs-rey-montana/02-secuencias/piloto-bloque-a/poses.md «L2» + produccion/inventario-visual.md «Bloque de formato» + ' + SRC('sunny') + ' (SUNNY-F1) + ' + SRC('esclavo-corpulento') + ' (CORPULENTO-F1)', POSE_L2,
  'Adjuntar como referencia de imagen: REF-03, REF-36 y REF-17. Cinco poses, L2-1 a L2-5, cámara C1 baja; Sunny siempre a la derecha del corpulento. Los pies de Sunny van envueltos en trapos, como en REF-03; el fotograma los saca de cuadro. Archivo: `ref-69-sunny-poses-ba-cadena-v1.png`.'),
 ('N-L3', 2, 'Sunny · hoja de poses L3, bajo la lluvia de rocas (bloque A)', 'peleas/shadow-slave-sunny-vs-rey-montana/02-secuencias/piloto-bloque-a/poses.md «L3» + produccion/inventario-visual.md «Bloque de formato» + ' + SRC('sunny') + ' (SUNNY-F1)', POSE_L3,
  'Adjuntar como referencia de imagen: REF-03 y REF-17. Cuatro poses, L3-1 a L3-4, cámara C3 en contrapicado; las rocas no van en la hoja (son el fondo y FX-06). Archivo: `ref-70-sunny-poses-ba-rocas-v1.png`.'),
 ('N-L4', 8, 'Larva · hoja de poses L4, el cadáver se vuelve larva (bloque A)', 'peleas/shadow-slave-sunny-vs-rey-montana/02-secuencias/piloto-bloque-a/poses.md «L4» + produccion/inventario-visual.md «Bloque de formato» + ' + SRC('larva-rey-montana') + ' §17 «Hoja de poses L4» + ' + SRC('esclavo-corpulento') + ' (CORPULENTO-F1)', POSE_L4,
  'Adjuntar como referencia de imagen: REF-36 y REF-15 v5. Cinco poses, L4-1 a L4-5, cámara C2 en picado y a contraluz de luna. Es la última de la cola por el riesgo con el filtro. Sigue las reglas de §17 de la ficha de la larva: `LARVA-F1` va tal cual (bloque seguro de la ficha, v14) y al bloque del corpulento se le quitan las manchas («sin manchas», §17). Archivo: `ref-71-larva-rey-montana-poses-ba-v1.png`.'),
 ('N-MONT-DIA', 15, 'Montaña negra · de día (caps. 8–9)', ES('montana-negra') + ' §9 «Fondo limpio · de día · caps. 8–9»', sheet(E+'montana-negra.md', 'Fondo limpio · de día · caps. 8–9'), None),
]
# Prompts rechazados por Higgsfield: se guarda el original y se da una variante segura.
RECHAZADOS = {
 'Objeto · cuchillo y piedra de afilar de Héroe': ('2026-11-29', B(O+'cuchillo-heroe.md', 'Prompt original · Rechazado por Higgsfield (2026-11-29).')),
}
GRUPOS = {1: '1 · Rey de la Montaña', 2: '2 · Sunny encadenado', 3: '3 · Sunny con capa y botas', 4: '4 · Héroe',
          5: '5 · Templo de la cima', 6: '6 · Campamento y carro', 7: '7 · Sunny herido', 8: '8 · Larva',
          9: '9 · Sombras del dios', 10: '10 · Cadenas, lazo y campana', 11: '11 · Expresiones de Sunny y Héroe',
          12: '12 · Scholar y Shifty', 13: '13 · Sendero, cueva, refugio y ladera',
          14: '14 · Veterano, corpulento, soldados y prisioneros', 15: '15 · Todo lo demás'}

# ======================= render =======================
from shots import S as S0
from sb import SB
ORDER = ['REF-01','REF-02','REF-03','N-SUNNY-F2','REF-04','REF-05','REF-06','N-HEROE-F2','N-HEROE-F3','REF-07','REF-08','REF-09','REF-10',
         'REF-11','REF-12','REF-13','REF-14','REF-15','REF-16','REF-17','REF-18','REF-19','N-ERUDITO-F2','REF-20','REF-21','N-SHIFTY-F2','REF-22',
         'REF-23','N-SEN-B','REF-24','REF-25','REF-26','REF-27','REF-28','REF-29','REF-30','REF-31','REF-32',
         'REF-33','REF-34','REF-35','N-SUNNY-F0','REF-36','REF-37','REF-38','REF-39','N-MONT-DIA'] + ['REF-%02d' % i for i in range(40, 57)]
ORDER += ['N-C1', 'N-C2', 'X-REF-67', 'N-L1', 'N-L2', 'N-L3', 'N-L4']  # v12: REF-65 y REF-66 (se numeran al final para no mover las demás); v13: REF-67 descartada, su ID no se reutiliza
ALL = {r[0]: (r + (None,)) for r in REFS}
ALL.update({r[0]: r for r in NEW})
NUM = {k: 'REF-%02d' % (i + 1) for i, k in enumerate(ORDER)}
ORDER.remove('X-REF-67')
assert sorted(ORDER) == sorted(ALL), set(ALL) ^ set(ORDER)
assert (NUM['N-C1'], NUM['N-C2'], NUM['REF-09'], NUM['N-L1'], NUM['N-L4']) == ('REF-65', 'REF-66', 'REF-12', 'REF-68', 'REF-71')
# Orden de la Parte 1: cada hoja nueva va en su grupo (C1 y C2 con el campamento, la escala con el Rey)
SHOW = [k for k in ORDER if k not in ('N-C1', 'N-C2', 'N-L1', 'N-L2', 'N-L3', 'N-L4')]
SHOW.insert(SHOW.index('REF-02') + 1, 'N-L1')
SHOW.insert(SHOW.index('REF-03') + 1, 'N-L2')
SHOW.insert(SHOW.index('N-L2') + 1, 'N-L3')
SHOW.insert(SHOW.index('REF-12') + 1, 'N-L4')
SHOW.insert(SHOW.index('REF-10') + 1, 'N-C1')
SHOW.insert(SHOW.index('N-C1') + 1, 'N-C2')
REFS = [(NUM[k],) + ALL[k][1:] for k in SHOW]

def fix_refs(sh):
    n, sid, dur, tag, v916, refs, action, chars, mvs, setk, objs, fxs, light, motion = sh
    refs = list(refs)
    cs = set(chars)
    def swap(old, new, keep_if):
        if old in refs and not (cs & keep_if):
            refs[refs.index(old)] = new
        elif new not in refs:
            refs.insert(refs.index(old) + 1 if old in refs else len(refs), new)
    if 'SUNNY-F2' in cs: swap('REF-03', 'N-SUNNY-F2', {'SUNNY-F1'})
    if 'HEROE-F2' in cs: swap('REF-06', 'N-HEROE-F2', {'HEROE-F1'})
    if 'HEROE-F3' in cs: swap('REF-06', 'N-HEROE-F3', {'HEROE-F1'})
    if 'ERUDITO-F2' in cs: swap('REF-19', 'N-ERUDITO-F2', {'ERUDITO-F1'})
    if 'SHIFTY-F2' in cs: swap('REF-21', 'N-SHIFTY-F2', {'SHIFTY-F1'})
    if 'SUNNY-F0' in cs and 'N-SUNNY-F0' not in refs: refs.insert(0, 'N-SUNNY-F0')
    if setk and setk.startswith('SEN_B'): swap('REF-23', 'N-SEN-B', set())
    if setk and setk.startswith('MONT_DIA'): swap('REF-39', 'N-MONT-DIA', set())
    # dedupe keeping order
    seen = []
    for r in refs:
        if r not in seen: seen.append(r)
    refs = [NUM[r] for r in seen]
    sb = SB[sid]
    assert sb['n'] == n
    d = sb['dur']; d = int(d) if d == int(d) else d
    return (n, sid, d, tag, v916, refs, action, chars, mvs, setk, objs, fxs, light, motion, sb['cols'][11])
S = [fix_refs(x) for x in S0]
REFD = {r[0]: r for r in REFS}
USE = {r[0]: [] for r in REFS}
for sh in S:
    for rid in sh[5]:
        USE[rid].append(sh[1])

# ---- Estado de las hojas (v4): se lee de las carpetas referencias/ y de las fichas ----
import glob
APROB = {}   # REF-NN -> (ruta relativa al repo, con_nota)
REHACER = {}  # REF-NN -> qué adjuntar al regenerarla (la última versión de la ficha está marcada «Regenerar» o «Rehacer»)
# v18: solo cuenta la versión más alta de cada REF en referencias/ (las anteriores quedan como historial en la ficha)
def _ver(png):
    m = re.search(r'-v(\d+)\.png$', png)
    return int(m.group(1)) if m else 0
_all = {}
for png in sorted(glob.glob(os.path.join(R, 'biblioteca', '*', 'shadow-slave', 'referencias', 'ref-*.png'))):
    rid = 'REF-' + os.path.basename(png).split('-')[1]
    _all.setdefault(rid, []).append(png)
_last = {}
SIN_FILA = []  # v19: PNG copiados a referencias/ que aún no tienen fila en la tabla de su ficha (los anota director-arte)
for rid, pngs in sorted(_all.items()):
    if rid not in REFD:  # v19: REF nuevas de la llegada que el bloque A no usa
        continue
    ficha = REFD[rid][3].split(' ')[0]
    _txt = open(os.path.join(R, ficha)).read().split('\n')
    for png in sorted(pngs, key=_ver, reverse=True):
        row = [l for l in _txt if os.path.basename(png) in l and l.startswith('|')]
        if row:
            _last[rid] = (png, row)
            break
        SIN_FILA.append(os.path.basename(png))
    assert rid in _last, (rid, ficha)
if SIN_FILA:
    print('aviso: sin fila en su ficha (se usa la versión anterior con fila):', ', '.join(SIN_FILA))
for rid, (png, row) in sorted(_last.items()):
    rel = os.path.relpath(png, R)
    ficha = REFD[rid][3].split(' ')[0]
    st = row[-1]
    if '**Regenerar**' in st or '**Rehacer**' in st:
        REHACER[rid] = os.path.basename(png) + ' solo como planta (no como luz); ver la ficha'
        continue
    assert 'Aprobad' in st, (rid, ficha, st[:80])
    APROB[rid] = (rel, 'con nota' in st)
NO_GEN = []
# v12: fondos nuevos del bloque A, por generar antes de sus planos (ficha del campamento, §9 y tabla de referencias)
POR_GEN = {'REF-65': 'REF-12 v2 (`ref-12-campamento-hoguera-v2.png`)', 'REF-66': 'REF-12 v2 (`ref-12-campamento-hoguera-v2.png`)',
           'REF-68': 'REF-01 v5 y REF-02', 'REF-69': 'REF-03, REF-36 y REF-17', 'REF-70': 'REF-03 y REF-17', 'REF-71': 'REF-36 y REF-15 v5'}
OPCIONAL = {}  # v13: REF-67 descartada (la cubre la pose L1-1 de REF-68)
for _r in REHACER: APROB.pop(_r, None)
assert not (set(APROB) & (set(REHACER) | set(POR_GEN) | set(OPCIONAL)))
assert len(APROB) + len(REHACER) + len(NO_GEN) + len(POR_GEN) + len(OPCIONAL) == len(REFS), (len(APROB), len(REFS))
NOTA_CUCHILLO = None  # REF-62 (cuchillo enfundado) aprobada también por Luis según registro.md (2026-11-29)

def estado(rid):
    if rid in APROB:
        rel, nota = APROB[rid]
        extra = ' con nota' if nota else ''
        return f'**aprobada**{extra} → `{rel}`'
    if rid in REHACER:
        return f'**por regenerar** (prompt nuevo en «Estado de las hojas»; adjuntar {REHACER[rid]})'
    if rid in POR_GEN:
        return f'**por generar** (prompt en la Parte 1; adjuntar {POR_GEN[rid]} como referencia de imagen)'
    if rid in OPCIONAL:
        return f'**opcional, sin generar** ({OPCIONAL[rid]})'
    return '**sin generar**'

def phase_groups(chars):
    groups = []
    for c in chars:
        who = c.split('-')[0]
        if groups and groups[-1][0] == who:
            groups[-1][1].append(c)
        else:
            groups.append((who, [c]))
    return groups

def set_text(k):
    if k is None:
        return None, []
    parts = k.split('+')
    txts, cites = [], []
    for p in parts:
        src, lab, t = setblock(p)
        txts.append(t)
        cites.append(f'`{src}` «{lab}»')
    return '; '.join(txts), cites

EJE = 'Camera from the bonfire toward the rock wall of the mountain; Sunny on the right of the burly man.'
# ---- v2 de la revisión 2 parcial (supervisor-calidad, revisiones.md «Prompts corregidos»). La acción, la luz y el video van en shots.py ----
V2 = {
 'BA-P1': {'ver': 'v3', 'extra': "No riders and no horses in the camp. Sunny's feet out of frame. Every prisoner is linked by the long iron chain. Only one young man with messy black hair in the scene: Sunny; the other prisoners are older, grey-haired, bearded or hooded."},
 'BA-P2': {'ver': 'v2', 'extra': "Sunny's feet out of frame."},
 'BA-P3': {'ver': 'v3'},
 'BA-P5': {'ver': 'v2'},
 'BA-P6': {'ver': 'v3', 'action_txt': 'the Mountain King slowly raises one long many-jointed arm high, the bone claw poised above them, lit from the front by the campfire, the blow not yet falling',
           'extra': "The stains along the tear of the burly man's tunic almost black, no red."},
 'BA-P7': {'extra': EJE},
 'BA-P8': {'char_suffix': {'CORPULENTO-F1': 'lying still, face down, seen as a dark shape in shadow'},
           'extra': "Camera from the bonfire toward the rock wall of the mountain; Sunny on the right of the burly man's body. " + 'The only bald man in the scene is the one lying still; every other prisoner has hair. The snow clean and trampled, with no stains and no red anywhere.'},
 'BA-P10': {'extra': 'The snow behind him clean, white and trampled, with no stains and no red anywhere on the ground. No cuts on his face, only soot on his cheek. The monster in the background out of focus but solid, not transparent, clearly the Mountain King: four arms, two long arms with bone claws, five milky eyes, at the far end of the stone platform. No tents in the camp.'},
 'BA-P9': {'char_suffix': {'LARVA-F1': 'no hair'}, 'extra': 'No riders, no horses, no calm soldiers watching.', 'set_sub': [('a night camp in a clearing', 'a night camp in chaos, trampled snow, the bonfire flaring and scattered, dark blurred figures fleeing in the background, in a clearing')], 'opcional': True},
}
V2_ORDEN = ['BA-P1', 'BA-P2', 'BA-P3', 'BA-P5', 'BA-P6', 'BA-P9']
V2_PEND = ['BA-P7', 'BA-P8', 'BA-P10']
# ---- Variantes seguras (2026-11-29): el generador bloqueó por violencia algunos rehaceres del bloque A.
# Regla del estudio: el prompt vigente se deja como está, marcado «Posible rechazo del filtro», y debajo va la variante segura (v2b o v1b).
# Misma escena y misma fidelidad a la novela; violencia fantástica sugerida: el impacto se intuye por el polvo de nieve, el movimiento y la reacción.
NO_STAINS = [(' with dark stains along the tear', ''), (' with dark stains', ''), (', with dried dark rust-brown stains on the collar', '')]
SAFE = {
 'BA-P7': {'action': 'medium shot, eye level, framed from the waist up: Sunny throws himself sideways yanking the chain, a huge bone claw in silhouette sweeping down past the burly man beside him, a burst of snow powder hiding the moment, full color',
           'action_txt': 'Sunny dives sideways out of the path of a huge descending bone claw in silhouette, the claw never touching anyone in frame, a burst of snow powder and the jerk of the chain showing the force of the blow, lit from the front by the campfire',
           'char_textsub': NO_STAINS,
           'motion': 'Sunny dives sideways, a long bone claw in silhouette sweeps down in a single frame with a smear and a burst of snow powder fills the space beside him, the chain jerks taut; full color throughout; camera shake in the direction of the blow. Keep character designs identical to the reference image.'},
 'BA-P8': {'action': "wide shot, eye level, static: the camp in chaos after the attack, in the foreground Sunny on the ground on his elbows, chained, dragging himself back from the burly man lying motionless, face down, half in shadow, about one and a half meters from him, recognizable by his bald head and broad back, the chain between them slack and tangled in the snow, Sunny's legs hidden in churned snow, the monster at the foot of the rock wall in the background among fleeing prisoners, lit from the front by the bonfire against the black rock",
           'char_suffix': {'CORPULENTO-F1': 'lying motionless, face down, half in shadow'},
           'char_textsub': NO_STAINS,
           'extra': "Camera from the bonfire toward the rock wall of the mountain; Sunny on the right of the burly man's body. " + 'The only bald man in the scene is the one lying motionless; every other prisoner has hair. The snow clean, white and trampled.'},
 'BA-P10': {'action': 'close-up, eye level: Sunny not frozen, coldly studying something just out of frame in front of him, the monster looming out of focus in the far background',
            'extra': 'The snow behind him clean, white and trampled. No marks on his face, only soot on his cheek. The monster in the background out of focus but solid, not transparent, clearly the Mountain King: four arms, two long arms with long bone claws in silhouette, five milky eyes, at the far end of the stone platform. No tents in the camp.'},
 'BA-P9': {'action': 'medium shot, high angle looking down: a fallen figure in a ragged tunic rising in silhouette against the firelight, becoming a humanoid larval creature, unsettling but not graphic, a crest of bone spikes and long claws as clear dark shapes, always backlit',
           'action_txt': 'a dark figure in a ragged tunic slowly changing shape in silhouette against a campfire, a crest of bone spikes rising along the spine, becoming a humanoid larval creature, nothing graphic',
           'char_block': LARVA_B,
           'motion': 'The dark figure stirs and slowly grows larger in silhouette, a crest of bone spikes rises along the spine, the long claws take shape; static camera, firelight flickering behind it. Keep character designs identical to the reference image.'},
 'BC-P1': {'action': 'medium shot, high angle: four more dark figures rising in silhouette against the bonfire, becoming humanoid larval creatures',
           'action_txt': 'dark figures in ragged clothing slowly changing shape in silhouette against a campfire, crests of bone spikes rising along their spines, becoming humanoid larval creatures, nothing graphic',
           'char_block': LARVA_B,
           'motion': 'Four dark shapes stir and rise in silhouette against the fire, bone spikes and claws taking shape; static camera, flickering firelight. Keep character designs identical to the reference image.'},
 'BC-P4': {'action': 'medium shot, low angle: Hero bursting into frame and cutting down the leaping larva with one stroke, both in silhouette against the bonfire, the stroke hidden in a flash of black ink, the creature dropping out of frame',
           'char_block': LARVA_B},
 'BR-P1': {'action': 'wide shot, eye level, static: the platform after the attack, still shapes out of focus in deep shadow or under snow, the veteran officer lying motionless in silhouette beside his broken sword'},
 'BR-P8': {'action': 'wide shot, eye level: nobody sleeps, Hero sharpening his short sword with a whetstone, Shifty crouched among still shapes in the shadows gathering rings, Scholar staring into the dark, Sunny apart'},
 'BG-P15': {'action': 'wide shot, high angle: the three seen from behind peering over the edge, the rocks far below dark and empty',
            'set_sub': [(' with dark stains on the nearby rocks', '')], 'light': 'grey afternoon'},
}
SAFE['BA-P3'] = {
 'head_main': '**Imagen** · v3 (al pie de la pared, entre la pared y el borde del círculo; prompt del supervisor, revisión 2 · piloto). Es la vigente.',
 'head_alt': '**Imagen · variante v3b, un solo estado** (archivo `sunny-rey-BA-P3-v3b.png`). Base: la variante de Luis en `produccion/contextos/piloto-bloque-a.md` (rama `mejora/agentes-contexto-calidad-v2`, «BA-P3 · Un solo estado de imagen» [◇]), con el sitio de la v3 y el bloque actual del campamento. Quita la caída y el despliegue de `REY-G04` y `REY-F1`: el bulto plegado, quieto. Pendiente de storyboard y director de arte; úsala si la v3 sale con el monstruo desplegado o en varias poses.',
 'action': 'wide shot, low angle, single still frame: a huge folded mound of dirty snow-covered fur, the size of a rider on horseback, resting motionless at the foot of the rock wall under the overhanging ledge, in the strip of ground between the wall and the outer edge of the circle of chained prisoners, looking toward the rock wall of the mountain, the bonfire and the cart to one side, prisoners frozen in fear at the edge of the firelight, the closest of them only a few steps from the mound',
 'char_block': {'REY-F1': 'the mound: the body remains fully folded, crusted with ice, with the tip of one long bone claw showing; the fall has finished; no unfolding or standing pose'},
 'no_action': True,
}
SAFE['BA-P6'] = {
 'action': 'medium shot framed from the knees up, low angle: the Mountain King towering over Sunny and the burly man, two and a half times their height, one long many-jointed arm raised high, a long bone claw in silhouette held up against the night sky, Sunny on the right of the burly man as in the previous shot, both facing the monster and looking up, the rock wall of the mountain behind the monster, their feet out of frame',
 'action_txt': 'the Mountain King slowly raises one long many-jointed arm high, a long bone claw in silhouette held up in the air, lit from the front by the campfire, nothing falling yet',
}
for _sid in ['BB-P1', 'BB-P2', 'BB-P3', 'BB-P4', 'BB-P5', 'BB-P6', 'BC-P2', 'BC-P3', 'BC-P5']:
    SAFE[_sid] = {'char_block': LARVA_B, 'sobra': True}
SAFE['BC-P5']['mv_sub'] = [('the hit hidden in black ink', 'the stroke hidden in black ink')]
SAFE['BC-P5'].pop('sobra')  # cambia también el golpe: se mantiene
SAFE['BC-P4']['mv_sub'] = [('the hit hidden in black ink', 'the stroke hidden in black ink')]
for _v in SAFE.values():
    _v['char_textsub'] = NO_STAINS

# ---- v13 · Método de Luis (inventario-visual.md «Hoja de poses»; piloto-bloque-a/poses.md e inventario.md v3) ----
# Cada fotograma del bloque A junta: ficha del personaje + pose recortada de su hoja de poses + fondo vacío de su cámara.
# Las versiones anteriores (escena completa) se conservan debajo de cada plano, sin borrar.
C1_LIGHT = 'the moon behind the camera and out of frame, only a thin cold blue rim of moonlight on the edges of the rocks and the snow'
REY_QUIETO = lambda t: t.replace(', falling among a shower of rocks and ice', '')  # la pose L1-1 es un bulto quieto
BG = {'REF-65': 'the empty background plate REF-65 (camera C1: from beside the bonfire toward the black rock wall)',
      'REF-66': 'the empty background plate REF-66 (camera C2: the reverse view, from the foot of the rock wall toward the bonfire and the abyss)',
      'REF-12': 'the empty camp REF-12 v2 (camera C3: from the end of the paved road, along the stone platform)'}
SHEETNAME = {'REF-01': 'the character sheet of the Mountain King', 'REF-03': 'the character sheet of Sunny',
             'REF-36': 'the character sheet of the burly man', 'REF-38': 'the group sheet of the chained prisoners',
             'REF-37': 'the group sheet of the imperial soldiers', 'REF-15': 'the character sheet of the larva',
             'REF-20': 'the expression sheet of Sunny (use the cold calculating expression)'}
POSENAME = {'REF-68': 'the Mountain King', 'REF-69': 'Sunny chained to the burly man', 'REF-70': 'Sunny', 'REF-71': 'the fallen figure'}
COMP = {
 'BA-P1': {'ver': 'v4', 'cam': 'REF-65',
   'imgs': [('REF-69', 'L2-1'), ('REF-65',)],
   'chars': ['SUNNY-F1', 'CORPULENTO-F1', 'PRISIONEROS-F1', 'SOLDADOS-F1'],
   'act': 'wide shot, eye level, static, the calm before the attack: Sunny and the burly man in the pose of image 1, sitting hunched side by side at the cold outer edge of a tight circle of chained prisoners around the bonfire, on the side facing the rock wall, both facing the camera or in three-quarter view toward it, not seen from behind, their backs to the freezing dark, far from the warmth, their legs hidden in deep shadow and drifted snow; the chained prisoners pressed together around the fire sharing warmth, the stronger ones closest to the flames; two imperial soldiers on foot walking among the prisoners handing out water',
   'scale': 'Sunny short and slight next to the huge burly man, the prisoners and soldiers at the same human scale',
   'axis': 'camera from the bonfire toward the rock wall; Sunny on the right of the burly man, the chain running from Sunny to the left toward him',
   'extra': "No riders and no horses in the camp. Sunny's feet out of frame. Every prisoner is linked by the long iron chain. Only one young man with messy black hair in the scene: Sunny; the other prisoners are older, grey-haired, bearded or hooded."},
 'BA-P2': {'ver': 'v3', 'cam': 'REF-12',
   'imgs': [('REF-70', 'L3-1'), ('REF-12',)],
   'fin': ('REF-70', 'L3-3'),
   'chars': ['SUNNY-F1', 'PRISIONEROS-F1'],
   'act': 'medium shot, low angle: Sunny in the pose of image 1, standing rigid and looking up at the sky, as a shower of rocks and ice crashes down on the camp; behind him the chained prisoners falling and dragging each other down by the heavy chain; no riders, no horses in frame',
   'act_fin': 'medium shot, low angle: Sunny in the pose of image 1, one step back, covering his face with his forearm as a chunk of ice the size of a torso shatters in front of him; behind him the chained prisoners falling and dragging each other down by the heavy chain; no riders, no horses in frame',
   'fx': ['FX-06'],
   'scale': 'Sunny at human scale among the prisoners, the chunks of ice and rock up to the size of a torso',
   'axis': 'camera along the stone platform; Sunny steps back toward the far end of the frame, the long chain from his shackles running out of the side of the frame toward the burly man',
   'light': 'moon blue and churning orange firelight',
   'extra': "Sunny's feet out of frame."},
 'BA-P3': {'ver': 'v4', 'cam': 'REF-65',
   'imgs': [('REF-68', 'L1-1'), ('REF-65',)],
   'chars': ['REY-F1', 'PRISIONEROS-F1'],
   'act': 'wide shot, low angle, single still frame: the folded mound of image 1, resting motionless at the foot of the rock wall under the overhanging ledge, in the strip of open snow between the wall and the outer edge of the circle of chained prisoners, the bonfire and the cart to one side; the chained prisoners frozen in fear at the edge of the firelight, the closest of them only a few steps from the mound; the body fully folded, no unfolding or standing pose',
   'scale': 'the mound as tall as a rider on horseback, about one and a half times the height of the prisoners',
   'axis': 'camera from the bonfire toward the rock wall; the mound fills the foot of the wall, the rock wall fills the background',
   'light': f'churned bonfire light from the front and from below against the black rock wall, {C1_LIGHT}, smoke'},
 'BA-P5': {'ver': 'v3', 'cam': 'REF-65',
   'imgs': [('REF-68', 'L1-3'), ('REF-65',)],
   'fin': ('REF-68', 'L1-4'),
   'chars': ['REY-F2', 'PRISIONEROS-F1'],
   'act': 'wide shot, low angle: at the foot of the rock wall, the Mountain King in the pose of image 1, half unfolded, the long limbs opening, snow sliding off the fur, the torso still folded; in the foreground the chained prisoners fallen and scattered in panic, falling over one another, dragged by the chain, not in an orderly line; imperial soldiers on foot, no riders, no horses in frame',
   'act_fin': 'wide shot, low angle: at the foot of the rock wall, the Mountain King in the pose of image 1, standing at full height, hunched on short thick legs, the long arms hanging, blotting out the rock and the night sky; in the foreground the chained prisoners fallen and scattered in panic, falling over one another, dragged by the chain, not in an orderly line; imperial soldiers on foot, no riders, no horses in frame',
   'scale': 'standing, the monster is about two and a half times the height of the prisoners near it',
   'axis': 'camera from the bonfire toward the rock wall; the monster rises vertically from the foot of the wall',
   'light': 'bonfire light from the front and from below on the monster, against the black rock wall, a thin cold blue rim of moonlight on its fur, the moon behind the camera and out of frame',
   'clip': 'En el clip C02 (con `BA-P4`) el fotograma inicial es la imagen de `BA-P4` v1 (L1-2) y el final, este fotograma final (L1-4).'},
 'BA-P6': {'ver': 'v4', 'cam': 'REF-65',
   'imgs': [('REF-68', 'L1-5'), ('REF-69', 'L2-2'), ('REF-65',)],
   'chars': ['REY-F2', 'SUNNY-F1', 'CORPULENTO-F1'],
   'act': 'medium shot framed from the knees up, low angle: in the background the Mountain King in the pose of image 1, at the foot of the rock wall, one long many-jointed arm raised high above its head, the long bone claw held up at the upper left in silhouette against the night sky, the blow not yet falling; in the foreground Sunny and the burly man in the pose of image 2, Sunny crouched with his head raised toward the monster, his weight on his right leg, about to jump, the burly man beside him; their feet out of frame',
   'scale': 'the monster two and a half times the height of Sunny and the burly man',
   'axis': 'camera from the bonfire toward the rock wall; Sunny on the right of the burly man; the claw will come down diagonally from the upper left toward the burly man, and Sunny will jump to the right and toward the camera',
   'light': f'bonfire light from the front and from below, the black rock wall behind, {C1_LIGHT}',
   'extra': "The stains along the tear of the burly man's tunic almost black, no red.",
   'clip': 'Fotograma inicial del clip C03 (con `BA-P7`); el final del clip es la imagen de `BA-P7` (L1-6 + L2-3).'},
 'BA-P7': {'ver': 'v3', 'cam': 'REF-65',
   'imgs': [('REF-68', 'L1-6'), ('REF-69', 'L2-3'), ('REF-65',)],
   'chars': ['SUNNY-F1', 'CORPULENTO-F1', 'REY-F2'],
   'act': 'medium shot, eye level, framed from the waist up, full color: Sunny and the burly man in the pose of image 2, Sunny in mid-air thrown sideways to the right, pulling the chain with both hands, the burly man as a dark silhouette crossing between him and the monster; behind them the Mountain King in the pose of image 1, its long bone claw in silhouette already swept down past the burly man, the torso turned with the swing; a burst of snow powder hides the moment, the claw never touching anyone in frame',
   'fx': ['FX-02', 'FX-10'],
   'scale': 'the monster two and a half times the height of Sunny and the burly man',
   'axis': 'camera from the bonfire toward the rock wall; the claw sweeps diagonally from the upper left down to the right; Sunny on the right of the burly man, jumping to the right and toward the camera',
   'light': f'full color, churned orange bonfire light from the front against the black rock wall, {C1_LIGHT}',
   'clip': 'Fotograma final del clip C03: el cuadro de contacto. El inicio del clip es la imagen de `BA-P6` (L1-5 + L2-2).'},
 'BA-P8': {'ver': 'v3', 'cam': 'REF-65',
   'imgs': [('REF-69', 'L2-5'), ('REF-68', 'L1-6'), ('REF-65',)],
   'chars': ['SUNNY-F1', 'CORPULENTO-F1', 'REY-F2', 'PRISIONEROS-F1'],
   'suffix': {'CORPULENTO-F1': 'lying motionless, face down, seen as a dark shape in shadow'},
   'act': "wide shot, eye level, static: the camp in chaos after the attack; in the foreground Sunny and the burly man in the pose of image 1, Sunny on the ground on his elbows, chained, dragging himself to the right, about one and a half meters away from the burly man lying motionless, face down, in deep shadow on his left, recognizable by his bald head and broad back, the chain between them slack and tangled in the snow, Sunny's legs hidden in churned snow; in the background the Mountain King in the pose of image 2, small against the black rock at the foot of the wall, among the fleeing chained prisoners",
   'scale': 'the monster in the background still two and a half times the height of the prisoners around it',
   'axis': "camera from the bonfire toward the rock wall; Sunny on the right of the burly man's body, the monster at the foot of the wall",
   'light': f'churned bonfire light lighting the monster from the front against the black rock wall, {C1_LIGHT}',
   'extra': 'The only bald man in the scene is the one lying motionless; every other prisoner has hair. The snow clean, white and trampled, with no red anywhere.'},
 'BA-P9': {'ver': 'v3', 'cam': 'REF-66',
   'imgs': [('REF-71', 'L4-1'), ('REF-66',)],
   'fin': ('REF-71', 'L4-5'),
   'chars': ['CORPULENTO-F1'], 'chars_fin': ['LARVA-F1'],
   'block': {'CORPULENTO-F1': lambda t: t.replace(' with dark stains along the tear', '') + ', lying still, face down'},
   'act': 'medium shot, high angle looking down: a fallen figure in the pose of image 1, lying still face down as a dark silhouette on the trampled snow on the right of the frame, always backlit by the moon; dark blurred figures fleeing in the background; nothing graphic',
   'act_fin': 'medium shot, high angle looking down: the same figure in the pose of image 1, half risen, slow and dazed, head tilted, as a dark silhouette on the right of the frame, becoming a humanoid larval creature, unsettling but not graphic, bone spikes rising along the spine as clear dark shapes, long claws as clear dark shapes, always backlit by the moon; dark blurred figures fleeing in the background; nothing graphic',
   'scale': 'the figure at the size of the burly man, slightly larger once half risen',
   'axis': 'reverse view from the foot of the rock wall toward the bonfire and the abyss; the figure on the right of the frame, Sunny out of frame on the left; it rises slowly and vertically',
   'light': 'cold moon backlight from the abyss and campfire light, a sickly bile-yellow rim light on the silhouette',
   'extra': 'The bald head, the ragged grey tunic and the iron shackles with the chain stay the same from the first frame to the last. No liquids, no marks. No riders, no horses, no calm soldiers watching.',
   'motion': 'The fallen figure stirs in silhouette, its back arches, a crest of bone spikes rises along the spine as clear dark shapes, the hands lengthen into claws, and it slowly half rises, head tilted, nothing graphic; static camera, firelight flickering behind it. Keep character designs identical to the reference image.'},
 'BA-P10': {'ver': 'v3', 'cam': 'REF-66',
   'imgs': [('REF-03',), ('REF-20',), ('REF-68', 'L1-4'), ('REF-66',)],
   'chars': ['SUNNY-F1', 'REY-F2'],
   'act': 'close-up, eye level: Sunny from image 1 with the cold calculating expression of image 2, on the left of the frame, not frozen, coldly studying the larva just out of frame to the right, the larva never in frame; far in the background, out of focus, the Mountain King in the pose of image 3 as a dark silhouette wrecking the far end of the stone platform',
   'scale': 'the monster small in the far background but clearly huge against the bonfire',
   'axis': 'reverse view from the foot of the rock wall toward the bonfire and the abyss; Sunny on the left of the frame, on the left of the burly man\'s body out of frame',
   'light': 'orange bonfire light on his face, cold moon backlight from the abyss behind him',
   'extra': 'The snow behind him clean, white and trampled, with no red anywhere on the ground. No cuts on his face, only soot on his cheek. The monster in the background out of focus but solid, not transparent, clearly the Mountain King: four arms, two long arms with long bone claws. No tents in the camp.'},
}
MAX_IMG = 4  # v15: Higgsfield solo deja adjuntar 4 imágenes por generación
COMP_ORDEN = ['BA-P1', 'BA-P2', 'BA-P3', 'BA-P5', 'BA-P6', 'BA-P7', 'BA-P8', 'BA-P9', 'BA-P10']
assert sorted(COMP_ORDEN) == sorted(COMP)
def comp_refs(sid):
    c = COMP[sid]
    return [i[0] for i in c['imgs']]
for _sid in COMP:
    for _r in comp_refs(_sid):
        assert _r in REFD, _r
        if _sid not in USE[_r]:
            USE[_r].append(_sid)

def comp_prompt(sid, final=False):
    c = COMP[sid]
    imgs = list(c['imgs'])
    if final:
        imgs = [c['fin'] if len(i) == 2 else i for i in imgs]
    names = []
    for k, i in enumerate(imgs, 1):
        if len(i) == 2:
            names.append(f'image {k} is the cropped pose {i[0]} · {i[1]} of {POSENAME[i[0]]}')
        elif i[0] in BG:
            names.append(f'image {k} is {BG[i[0]]}')
        else:
            names.append(f'image {k} is {SHEETNAME[i[0]]} ({i[0]})')
    parts = ['Generate a single image, not a grid or sheet.', 'Use the attached images: ' + '; '.join(names) + '.']
    act = c['act_fin'] if final else c['act']
    bgk = len(imgs)
    parts.append(act[0].upper() + act[1:] + f'. Place everything into the empty background of image {bgk}, keeping its camera, its rock ledge, its cart and its bonfire exactly as they are.')
    chars = c.get('chars_fin', c['chars']) if final else c['chars']
    ch = []
    for cid in chars:
        t = CH[cid][1]
        if cid == 'REY-F1': t = REY_QUIETO(t)
        f = c.get('block', {}).get(cid)
        if f: t = f(t)
        sf = c.get('suffix', {}).get(cid)
        ch.append(t + (', ' + sf if sf else ''))
    parts.append('Characters: ' + '; '.join(ch) + '.')
    fx_txt = [FX[f][1] for f in c.get('fx', [])]
    if fx_txt: parts.append('Effects: ' + '; '.join(fx_txt) + '.')
    parts.append(f"Keep each character's outfit and face exactly as in the attached " + ('pose and character images' if any(len(i) == 1 and i[0] not in BG for i in imgs) else 'pose images') + f"; keep the scale: {c['scale']}; keep the direction of movement along the axis: {c['axis']}.")
    assert len(imgs) <= MAX_IMG, sid
    parts.append('Light and color: ' + c.get('light', next(x for x in S if x[1] == sid)[12]) + '.')
    if c.get('extra'): parts.append(c['extra'])
    parts.append(STYLE + ', 16:9')
    return ' '.join(parts)

# Hojas de poses REF-68 a REF-71: bloque de formato de produccion/inventario-visual.md, copiado tal cual
FORMATO_POSES = B2(R + '/produccion/inventario-visual.md', 'Bloque de formato')

def vold(sid): return V2[sid].get('ver', 'v2') if sid in V2 else 'v1'
def version(sid): return COMP[sid]['ver'] if sid in COMP else vold(sid)
def archivo(sid): return f'sunny-rey-{sid}-{version(sid)}.png'
def archivo_fin(sid): return f'sunny-rey-{sid}-{version(sid)}-final.png'
FX_EDICION = 'FX-01'  # el impact frame en blanco y negro lo pone el editor: la imagen y el video van en color

def _kind(r):
    src, title = REFD[r][3], REFD[r][2]
    if src.startswith('biblioteca/escenarios/'): return 'env'
    if src.startswith('biblioteca/objetos/'): return 'obj'
    if 'hoja de grupo' in title: return 'grupo'
    if title.startswith('Caballo'): return 'obj'  # el caballo de Héroe va detrás de las personas
    return 'char'
def adjuntos(refs, chars):
    """v15: máximo 4 imágenes por toma. Prioridad: el fondo (uno), las fichas de los personajes (Sunny primero), los objetos.
    Las hojas de grupo (soldados, prisioneros) y lo que no cabe se describen en el texto."""
    if len(refs) <= MAX_IMG:
        return list(refs), [], []
    env = [r for r in refs if _kind(r) == 'env']
    ch = [r for r in refs if _kind(r) == 'char']
    ch = [r for r in ch if REFD[r][2].startswith('Sunny')] + [r for r in ch if not REFD[r][2].startswith('Sunny')]
    ob = [r for r in refs if _kind(r) == 'obj']
    order = env[:1] + ch + ob + env[1:]
    keep = order[:MAX_IMG]
    fuera = [r for r in refs if r not in keep]
    nocabe = [r for r in ch if r not in keep]
    return keep, fuera, nocabe
NOCABE = {}

def render_old(sh, vigente=False):
    n, sid, dur, tag, v916, refs, action, chars, mvs, setk, objs, fxs, light, motion, narr = sh
    full = f'sunny-rey-{sid}'
    tagtxt = '[VIDEO]' if tag == 'V' else '[IMAGEN FIJA + movimiento en edición]'
    L = [f'### N.º {n} · `{full}` · {dur} s · {tagtxt}', '']
    v2 = V2.get(sid)
    L.append(f'- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **{vold(sid)}**' + (' (corregida en la revisión 2' + (', opcional: solo si se regenera' if v2.get('opcional') else '') + ')' if v2 is not None else '') + ' · revisor supervisor-calidad · estado pendiente.')
    if action is not None:
        L.append(f'- **Archivo que entrega Luis:** `sunny-rey-{sid}-{vold(sid)}.png`' + (f' (o `sunny-rey-{sid}-{vold(sid)}b.png` si usa la variante)' if sid in SAFE and not SAFE[sid].get('sobra') else '') + ' (PNG suelto, a resolución completa, sin rótulos ni recortes).' + (' La v1 en blanco y negro también se entrega suelta (`sunny-rey-BA-P7-v1.png`): el editor la usa como los 2 fotogramas del FX-01.' if sid == 'BA-P7' else ''))
    if refs and vigente:
        keep, fuera, nocabe = adjuntos(refs, chars)
        ok = sum(1 for r in keep if r in APROB)
        L.append(f'- **Referencias que adjuntar** ({ok} de {len(keep)} aprobadas; máximo 4 imágenes por toma):')
        for r in keep:
            L.append(f'  - {r} ({REFD[r][2]}): {estado(r)}.')
        if fuera:
            L.append('- **No se adjuntan** (máximo 4; van descritas en el texto del prompt): ' + ', '.join(f'{r} ({REFD[r][2]})' for r in fuera) + '.')
        if nocabe:
            NOCABE[sid] = nocabe
            L.append('- **No cabe:** ' + ', '.join(nocabe) + ' es un personaje con nombre que se queda sin ficha adjunta. Propuesta pendiente de consulta: una lámina combinada (ver «Pendientes que no son de este puesto»). No se ha añadido.')
    elif refs:
        ok = sum(1 for r in refs if r in APROB)
        L.append(f'- **Referencias que adjuntar** ({ok} de {len(refs)} aprobadas):')
        for r in refs:
            L.append(f'  - {r} ({REFD[r][2]}): {estado(r)}.')
    else:
        L.append('- **Referencias que adjuntar:** ninguna.')
    if action is None:
        L.append('- **Movimiento en edición:** ' + motion)
        L.append('- **Formato:** horizontal 16:9 (es texto). Los cortes verticales para TikTok y Shorts se hacen en edición.')
        return '\n'.join(L)
    groups = phase_groups(chars)
    img_chars, phase_note, idlist = [], [], []
    for who, cs in groups:
        idlist.append(' → '.join(f'`{CHNAME.get(c, c)}`' for c in cs))
        if len(cs) > 1:
            phase_note.append(f'{cs[0]} → {cs[-1]}')
    if chars and setk:
        setk = '+'.join('CAMP_G' if p == 'CAMP_F' else p for p in setk.split('+'))
    st, stc = set_text(setk)
    v2 = V2.get(sid) or {}
    cite = []
    if idlist: cite.append('fases ' + ', '.join(idlist))
    if mvs: cite.append('golpes/poderes ' + ', '.join(f'`{m}`' for m in mvs))
    if fxs: cite.append('efectos ' + ', '.join(f'`{f}` ({FX[f][0]})' + (' **en edición, no va en el prompt**' if f == FX_EDICION else '') for f in fxs))
    if stc: cite.append('escenario ' + ' + '.join(stc))
    if objs: cite.append('objetos ' + ', '.join(f'`{OB[o][0]}` «{OB[o][1]}»' for o in objs))
    L.append('- **Bloques copiados:** ' + '; '.join(cite) + '.')
    if FX_EDICION in fxs:
        L.append('- **FX-01:** la imagen y el video van **en color**. El impact frame en blanco y negro lo pone el editor sobre el cuadro de contacto.')
    if phase_note:
        L.append('- **Cambio de fase dentro del plano** (' + '; '.join(phase_note) + '): la imagen usa la primera fase. ' +
                 ('Si el modelo de video admite fotograma final, genera otra imagen con el mismo prompt cambiando el bloque por el de la última fase y úsala como final.' if tag == 'V' else 'Si hace falta la segunda fase, genera otra imagen con el mismo prompt y el bloque de la última fase, y funde una en otra.'))
    if narr and narr != '—':
        L.append(f'- **Narración / diálogo (storyboard):** {narr}.')
    if v916:
        L.append('- **Formato:** horizontal 16:9. El storyboard marca este plano para recorte: deja la acción en el tercio central. Los cortes verticales para TikTok y Shorts se hacen en edición.')
    if tag == 'V' and dur < 5:
        L.append(f'- **Duración:** {dur} s en montaje. Genera el clip más corto que dé el modelo y recorta a {dur} s.')
    else:
        L.append(f'- **Duración:** {dur} s.')
    def compose(ov, st0):
        act = ov.get('action', action)
        parts = [act[0].upper() + act[1:] + '.']
        ch = []
        for who, cs in groups:
            t = ov.get('char_block', {}).get(cs[0], CH[cs[0]][1])
            for a, b in ov.get('char_textsub', []):
                t = t.replace(a, b)
            sf = ov.get('char_suffix', {})
            ch.append(t + (', ' + sf[cs[0]] if cs[0] in sf else ''))
        if ch: parts.append('Characters: ' + '; '.join(ch) + '.')
        if ov.get('no_action'):
            pass
        elif ov.get('action_txt'):
            parts.append('Action: ' + ov['action_txt'] + '.')
        elif mvs:
            at = '; '.join(MV[m] for m in mvs)
            for a, b in ov.get('mv_sub', []):
                assert a in at, (sid, a); at = at.replace(a, b)
            parts.append('Action: ' + at + '.')
        stx = st0
        if stx:
            for a, b in ov.get('set_sub', []):
                assert a in stx, (sid, a); stx = stx.replace(a, b)
            parts.append('Set: ' + stx + '.')
        if objs: parts.append('Objects: ' + '; '.join(OB[o][2] for o in objs) + '.')
        fx_txt = [FX[f][1] for f in fxs if f != FX_EDICION]
        if fx_txt: parts.append('Effects: ' + '; '.join(fx_txt) + '.')
        parts.append('Light and color: ' + ov.get('light', light) + '.')
        if ov.get('extra'): parts.append(ov['extra'])
        parts.append(STYLE + ', 16:9')
        return ' '.join(parts)
    base = dict(V2.get(sid) or {})
    st_raw = set_text(setk)[0]
    img = compose(base, st_raw)
    sv = SAFE.get(sid)
    if sv:
        ver = vold(sid)
        L += ['', (f'**Imagen** · {ver}. Desde la v14 el bloque de la larva de la ficha ya es seguro: es el prompt que se usa.' if sv.get('sobra') else sv.get('head_main', f'**Imagen** · {ver} · **Posible rechazo del filtro (2026-11-29).** Se deja como está; si Higgsfield lo bloquea, usa la variante segura {ver}b de debajo.')), '```', img, '```']
        merged = dict(base); merged.update(sv)
        for k in ('char_textsub',):
            merged[k] = base.get(k, []) + sv.get(k, [])
        L += ['', (f'**Imagen · variante segura {ver}b · Sobra desde la v14 (2026-11-29):** el prompt de arriba ya lleva el bloque seguro de la larva, así que esta variante no hace falta generarla. Se deja solo como historial.' if sv.get('sobra') else sv.get('head_alt', f'**Imagen · variante segura {ver}b** (archivo `sunny-rey-{sid}-{ver}b.png`): la misma escena, con el lenguaje suavizado. Violencia sugerida, nunca explícita.')), '```', compose(merged, st_raw), '```']
    else:
        L += ['', '**Imagen**', '```', img, '```']
    if tag == 'V':
        L += ['', '**Imagen a video** (solo movimiento y cámara)', '```', motion, '```']
        if sv and sv.get('motion'):
            L += ['', f'**Imagen a video · variante segura {vold(sid)}b** (con la imagen {vold(sid)}b)', '```', sv['motion'], '```']
    else:
        L += ['', '**Movimiento en edición:** ' + motion]
    return '\n'.join(L)

def render_comp(sh):
    n, sid, dur, tag, v916, refs, action, chars, mvs, setk, objs, fxs, light, motion, narr = sh
    c = COMP[sid]
    ver = version(sid)
    tagtxt = '[VIDEO]' if tag == 'V' else '[IMAGEN FIJA + movimiento en edición]'
    L = [f'### N.º {n} · `sunny-rey-{sid}` · {dur} s · {tagtxt}', '']
    L.append(f'- **Ficha:** plano v1 (storyboard) · prompts v17 (artista-prompts) · imagen **{ver}**, en composición (ficha + pose + fondo, método de Luis) · revisor supervisor-calidad · estado pendiente.')
    L.append(f'- **Archivo que entrega Luis:** `{archivo(sid)}`' + (f' y el fotograma final `{archivo_fin(sid)}`' if c.get('fin') else '') + ' (PNG suelto, a resolución completa, sin rótulos ni recortes).' + (' La v1 en blanco y negro también se entrega suelta (`sunny-rey-BA-P7-v1.png`): el editor la usa como los 2 fotogramas del FX-01.' if sid == 'BA-P7' else ''))
    imgs = c['imgs']
    ok = sum(1 for i in imgs if i[0] in APROB)
    L.append(f'- **Imágenes que adjuntar, en este orden** ({len(imgs)} de 4 como máximo; {ok} aprobadas; las poses y los fondos se generan antes, ver «Orden de generación»):')
    for k, i in enumerate(imgs, 1):
        what = f'pose recortada **{i[0]} · {i[1]}**' if len(i) == 2 else ('fondo' if i[0] in BG else 'ficha')
        L.append(f'  - **image {k}** · {what}: {i[0]} ({REFD[i[0]][2]}): {estado(i[0])}.')
    if c.get('fin'):
        L.append(f'- **Poses (`poses.md`):** fotograma inicial **{c["imgs"][[len(i) for i in imgs].index(2)][0]} · {c["imgs"][[len(i) for i in imgs].index(2)][1]}**; fotograma final **{c["fin"][0]} · {c["fin"][1]}** (mismas imágenes, cambiando solo la pose).')
    if c.get('clip'):
        L.append('- **Clip:** ' + c['clip'])
    cite = ['fases ' + ', '.join(f'`{CHNAME.get(x, x)}`' for x in c['chars'] + c.get('chars_fin', []))]
    fx_all = c.get('fx', []) + ([FX_EDICION] if FX_EDICION in fxs else [])
    if fx_all: cite.append('efectos ' + ', '.join(f'`{f}` ({FX[f][0]})' + (' **en edición, no va en el prompt**' if f == FX_EDICION else '') for f in fx_all))
    L.append('- **Bloques copiados:** ' + '; '.join(cite) + '.' + (' En `REY-F1` se quita «falling among a shower of rocks and ice»: la pose es un bulto quieto.' if 'REY-F1' in c['chars'] else '') + (' El corpulento va sin manchas, según §17 de la ficha de la larva; `LARVA-F1`, tal cual.' if sid == 'BA-P9' else ''))
    if FX_EDICION in fxs:
        L.append('- **FX-01:** la imagen y el video van **en color**. El impact frame en blanco y negro lo pone el editor sobre el cuadro de contacto.')
    if narr and narr != '—':
        L.append(f'- **Narración / diálogo (storyboard):** {narr}.')
    if v916:
        L.append('- **Formato:** horizontal 16:9. El storyboard marca este plano para recorte: deja la acción en el tercio central. Los cortes verticales para TikTok y Shorts se hacen en edición.')
    if tag == 'V' and dur < 5:
        L.append(f'- **Duración:** {dur} s en montaje. Genera el clip más corto que dé el modelo y recorta a {dur} s.')
    else:
        L.append(f'- **Duración:** {dur} s.')
    L += ['', f'**Imagen · {ver}' + (' · fotograma inicial' if c.get('fin') else '') + '**', '```', comp_prompt(sid), '```']
    if c.get('fin'):
        L += ['', f'**Imagen · {ver} · fotograma final** (archivo `{archivo_fin(sid)}`; para el modelo de video que admita fotograma final)', '```', comp_prompt(sid, True), '```']
    if tag == 'V':
        L += ['', '**Imagen a video** (solo movimiento y cámara)', '```', c.get('motion', motion), '```']
    else:
        L += ['', '**Movimiento en edición:** ' + motion]
    oldtxt = render_old(sh).split('\n')
    oldtxt = [x for x in oldtxt[1:] if not x.startswith('- **Ficha:**')]
    L += ['', f'<details><summary>Versión anterior · {vold(sid)}, escena completa (antes del método de Luis). Se conserva; no se usa con el método nuevo.</summary>', '']
    L += oldtxt
    L += ['', '</details>']
    return '\n'.join(L)

def render_shot(sh):
    return render_comp(sh) if sh[1] in COMP else render_old(sh, vigente=True)

def render_refs():
    L = []
    cur = None
    for rid, g, title, src, prompt, note in REFS:
        if g != cur:
            L += ['', f'### {GRUPOS[g]}', '']
            cur = g
        used = USE[rid]
        L.append(f'#### {rid}' + (' (por regenerar)' if rid in REHACER else '') + f' · {title}')
        L.append(f'- **Fuente:** `{src}`')
        L.append('- **Estado:** ' + estado(rid) + '.')
        if rid in OPCIONAL:
            L.append('- **La usan:** ningún plano por ahora; sirve de apoyo a `BA-P3` si su v3 no da la escala.')
        else:
          L.append('- **La usan:** ' + (', '.join(f'`{u}`' for u in used) + f' ({len(used)} planos)' if used else 'ningún plano de esta pelea (se genera para que la ficha quede completa; prioridad mínima).'))
        if note:
            L.append('- **' + note.split(':')[0] + ':**' + note.split(':', 1)[1])
        if rid == 'REF-71':
            L += ['', '**Prompt vigente · 5 poses.** Si el filtro bloquea la pose L4-4 (la cabeza que se abre), usa la variante de 4 poses de debajo (§17 de la ficha de la larva); el storyboard y el editor deciden entonces si el clip de `BA-P9` va de L4-3 a L4-5.']
        if title in RECHAZADOS:
            fecha, original = RECHAZADOS[title]
            L += ['', f'**Prompt original · Rechazado por Higgsfield ({fecha}).**', '```', original, '```',
                  '', '**Variante vigente para generar**']
        L += ['', '```', prompt, '```', '']
        if rid == 'REF-71':
            L += ['**Variante · 4 poses, sin L4-4** (mismo archivo con `b`: `ref-71-larva-rey-montana-poses-ba-v1b.png`)', '```', POSE_L4_B, '```', '']
    return '\n'.join(L)

def counts():
    v = sum(1 for x in S if x[3] == 'V')
    f = len(S) - v
    vs = sum(x[2] for x in S if x[3] == 'V')
    fs = sum(x[2] for x in S if x[3] == 'F')
    return v, f, vs, fs

BLOQUES = [('B0', 'Gancho · La comisaría (cap. 1)'), ('BL', 'Llegada · La caravana (caps. 2–3)'),
           ('BA', 'Bloque A · El Rey cae (cap. 4)'), ('BB', 'Bloque B · La larva (cap. 4)'),
           ('BC', 'Bloque C · Las cuatro larvas y la llave (cap. 5)'), ('BD', 'Bloque D · El acero no sirve (cap. 6)'),
           ('BE', 'Bloque E · El lazo (cap. 6)'), ('BF', 'Bloque F · El carro (cap. 7)'),
           ('BR', 'Respiro · Después de la caída (caps. 8–9)'), ('BG', 'Bloque G · La montaña cobra (caps. 10–11)'),
           ('BH', 'Bloque H · El cebo (caps. 11–12)'), ('BI', 'Bloque I · La cueva (caps. 12–13)'),
           ('BJ', 'Bloque J · La campana (caps. 13–14)'), ('BK', 'Bloque K · El altar (cap. 14)'),
           ('BZ', 'Consecuencia · La evaluación (cap. 15)')]

def render_shots():
    L = []
    for code, name in BLOQUES:
        sh = [x for x in S if x[1].startswith(code + '-')]
        v = sum(1 for x in sh if x[3] == 'V')
        L += ['', f'### {name} · {len(sh)} planos · {v} [VIDEO] · {len(sh) - v} [IMAGEN FIJA]', '']
        for x in sh:
            L += [render_shot(x), '']
    return '\n'.join(L)

assert len(S) == 154 and [x[0] for x in S] == list(range(1, 155))

def render_falta():
    L = []
    sh = [x for x in S if x[1].startswith('BA-')]
    refs = sorted({r for x in sh for r in x[5]})
    assert all(r in APROB for r in refs)
    v = sum(1 for x in sh if x[3] == 'V')
    L += ['## Siguiente: generar las imágenes de los planos, empezando por un bloque completo para la animática', '',
          f'**Recomendado: Bloque A · El Rey cae (cap. 4), planos N.º {sh[0][0]} a {sh[-1][0]}** ({len(sh)} planos, {sum(x[2] for x in sh)} s: {v} [VIDEO] y {len(sh) - v} [IMAGEN FIJA]). Por qué este:', '',
          '- Usa estas hojas, todas aprobadas: ' + ', '.join(refs) + '.',
          '- Es la primera aparición del Rey con la hoja nueva (REF-01 v5): si la escala, los codos y la joroba aguantan en un plano real, el resto de la pelea va sobre seguro.',
          '- Mezcla de todo lo que tiene la pelea: plano general del campamento, primeros planos del Rey y de Sunny, multitud de prisioneros y soldados, y una muerte en silueta (`BA-P9`) para comprobar que el filtro la deja pasar.',
          '- Es un tramo corto, que basta para que el editor monte una animática de prueba con voz provisional antes de la revisión 2.', '',
          'Solo la imagen fija de cada plano (bloque **Imagen**). Los clips de video de los planos [VIDEO] no se generan hasta que se apruebe la revisión 2.', '']
    return '\n'.join(L)

def render_estado():
    L = ['## Estado de las hojas', '',
         f'**{len(APROB)} de {len(REFS)} aprobadas**, **{len(POR_GEN)} por generar** (' + ', '.join(sorted(POR_GEN)) + '; cada una dice qué referencia de imagen lleva) y la REF-67 descartada' + (f'; **{len(REHACER)} por rehacer**' if REHACER else '') + '. Las notas de las que van «con nota» están en cada ficha.', '']
    if REHACER:
        L += [f'### Por rehacer ({len(REHACER)})', '']
        for rid in sorted(REHACER):
            r = REFD[rid]
            L.append(f'#### {rid} v2 · {r[2]}')
            L.append(f'- **Fuente:** `{r[3]}` (el motivo está en la tabla de referencias de la ficha).')
            L.append('- **Adjuntar como referencia de imagen:** ' + (REHACER[rid] or 'ninguna.'))
            L.append(f'- **La usan:** {len(USE[rid])} planos. Es la planta del campamento que adjuntan todos ellos: genérala antes que sus planos.')
            L += ['', '```', r[4], '```', '']
    L += [f'### Aprobadas ({len(APROB)}) · adjuntar este archivo, no volver a generar', '',
         '| Hoja | Qué es | Archivo |', '|---|---|---|']
    for rid in sorted(APROB):
        rel, nota = APROB[rid]
        extra = ' · con nota' if nota else ''
        L.append(f'| {rid}{extra} | {REFD[rid][2]} | `{rel}` |')
    full = [x for x in S if x[5] and all(r in APROB for r in x[5])]
    L += ['', f'Planos con todas sus hojas ya aprobadas: **{len(full)}** de {sum(1 for x in S if x[5])} que llevan hojas.', '']
    return '\n'.join(L)

def render_rehacer():
    D = {x[1]: x for x in S}
    L = ['## Orden de generación del bloque A', '',
         '**Regla: máximo 4 imágenes por toma.** Higgsfield solo deja adjuntar 4 imágenes por generación, además del prompt. Prioridad: el fondo, que siempre va; después las poses recortadas, que ya traen el vestuario y la cara; la ficha, solo para un personaje sin pose de hoja o para una cara en primer plano (REF-02, REF-20). Los extras del fondo (soldados, prisioneros, la caravana) van descritos en el texto, no adjuntos.', '',
         'Método de Luis (`produccion/inventario-visual.md`, «Hoja de poses»; `piloto-bloque-a/inventario.md` v3): los entornos, los personajes y las poses se generan por separado, y cada fotograma junta tres referencias, **ficha + pose recortada + fondo vacío**. Cada lámina pasa por el supervisor sobre su PNG antes de generar la siguiente.', '',
         '| # | Lámina | Adjuntar como referencia de imagen | Prompt |', '|---|---|---|---|',
         '| 1 | **REF-65** · fondo C1, desde la hoguera hacia la pared (`BA-P1`, `BA-P3` a `BA-P8`) | REF-12 v2 | Parte 1, grupo 6 |',
         '| 2 | **REF-66** · fondo C2, contraplano hacia el abismo (`BA-P9`, `BA-P10`) | REF-12 v2 | Parte 1, grupo 6 |',
         '| 3 | **REF-68** · hoja de poses L1, el Rey se despliega y ataca (6 poses) | REF-01 v5 y REF-02 | Parte 1, grupo 1 |',
         '| 4 | **REF-69** · hoja de poses L2, Sunny encadenado al corpulento (5 poses; los pies de Sunny con trapos, como en REF-03) | REF-03, REF-36 y REF-17 | Parte 1, grupo 2 |',
         '| 5 | **REF-70** · hoja de poses L3, Sunny bajo la lluvia de rocas (4 poses) | REF-03 y REF-17 | Parte 1, grupo 2 |',
         '| 6 | **REF-71** · hoja de poses L4, el cadáver se vuelve larva (5 poses; la última, por el riesgo con el filtro; tiene variante de 4 poses) | REF-36 y REF-15 v5 | Parte 1, grupo 8 |',
         '| 7 | **Los 9 fotogramas**, abajo: `BA-P1`, `BA-P2`, `BA-P3`, `BA-P5`, `BA-P6`, `BA-P7`, `BA-P8`, `BA-P9` y `BA-P10`. **`BA-P4` v1 ya está aprobada** y no se rehace | Las que dice cada plano, numeradas (image 1, image 2…) | Abajo |', '',
         '**REF-67** (hoja de escala del bulto) queda **descartada**: la cubre la pose L1-1 de REF-68, con la silueta humana de escala. Su ID no se reutiliza.', '',
         '**Recorte de las poses:** de la hoja aprobada se recorta solo la pose que dice cada plano (`REF-NN · Lx-y`, la tabla «Qué pose usa cada plano» de `poses.md`) y se adjunta como imagen suelta. En los planos de video, el fotograma inicial y el final llevan las mismas imágenes y cambian solo la pose.', '',
         '## Bloque A en clips de 6 s', '',
         'El editor dividió el bloque A en clips de 6 s (`piloto-bloque-a/clips-6s.md`), que Luis genera de uno en uno. **A6-1 va primero:** no necesita ninguna imagen nueva. Los prompts de A6-2, A6-3 y A6-4 están en `clips-6s.md` y en `clips-video.md`, pendientes de sus imágenes.', '',
         render_a6(A6[0]),
         '## Bloque A: fotogramas en composición (v13)', '',
         'Cada prompt empieza por «Generate a single image, not a grid or sheet.», numera las imágenes que se adjuntan (fichas, poses recortadas y fondo, en ese orden), pide mantener el vestuario, la escala y la dirección del movimiento según el eje, y lleva la luz del storyboard: en C1, la hoguera de frente contra la roca y la luna detrás de la cámara; en C2, contraluz de luna desde el abismo; en C3, azul de luna y naranja revuelto. Debajo de cada uno se conserva, plegada, la versión anterior (escena completa).', '',
         '**Entrega:** cada fotograma suelto, en PNG, a resolución completa, sin rótulos ni recortes, con el nombre que dice cada plano (`sunny-rey-BA-P1-v4.png`…); los fotogramas finales de los clips, con `-final` (`sunny-rey-BA-P9-v3-final.png`).', '']
    for sid in COMP_ORDEN:
        L += [render_shot(D[sid]).replace('### N.º', '### Fotograma · N.º', 1), '']
    return '\n'.join(L)

# ---- v17 · Prefijo del supervisor para C03 (revisiones.md, «Revisión · prueba de video 1», «Para el próximo intento»), copiado tal cual
def _prefijo_c03():
    t = open(os.path.join(R, 'peleas', 'shadow-slave-sunny-vs-rey-montana', '00-produccion', 'revisiones.md')).read()
    i = t.index('## Revisión · prueba de video 1')
    m = re.search(r'Delante, añadir:\n +```\n +(.*?)\n +```', t[i:], re.S)
    return m.group(1).strip()
PREFIJO_C03 = _prefijo_c03()
assert PREFIJO_C03.startswith('One single continuous shot') and PREFIJO_C03.endswith('full color throughout.')
REY_OJOS = 'The monster is the Mountain King exactly as in the references: five milky white blind eyes in an arc with no pupils that never move, no ears, four arms: two long many-jointed upper arms ending in bone claws as long as swords, two shorter lower arms with grey almost human hands, about two and a half times the height of the men, the rock wall behind it.'

# ---- v16 · Bloque A en clips de 6 s (piloto-bloque-a/clips-6s.md, editor). Máximo 4 imágenes por toma ----
A6_END = 'Keep the dark cinematic anime, action manhwa style, clean linework and hard shadows of the start frame. no dialogue, no music, no speech'
def _f(r): return APROB[r][0].split(' ')[0].split('/')[-1]
_CORP_SIN = CH['CORPULENTO-F1'][1].replace(' with dark stains along the tear', '')
A6 = [
 {'id': 'A6-1', 'estado': 'listo', 'planos': '`BA-P4` + `BA-P5`',
  'imgs': [(f'`{archivo("BA-P4")}` · `BA-P4` v1, aprobada', 'the start frame: the low-angle close-up of the snow-covered mound of dirty fur with five milky white eyes, against the black rock wall'),
           (f'REF-01 v5 · `{_f("REF-01")}`', 'the character sheet of the Mountain King: keep its design exactly'),
           (f'REF-02 v1 · `{_f("REF-02")}`', 'the head detail sheet of the Mountain King: keep its five eyes and its mouth exactly'),
           (f'REF-38 v1 · `{_f("REF-38")}`', 'the group sheet of the chained prisoners: keep their clothing and chains exactly')],
  'pre': 'One single continuous shot, no cuts, the camera moves only as described below. ' + REY_OJOS + ' Prisoners fall and scatter in panic, soldiers on foot only, no riders, no horses. No impact flash; full color throughout.',
  'body': ('6-second shot, one continuous camera move, no cuts. '
   '0 to 2 seconds: start exactly on image 1. Five milky white pupil-less eyes open slowly, one after another, in the mound, snow crumbling off the fur around them; the eyes are blind and stay fixed, they never move; a slow push toward the eyes. '
   '2 to 6 seconds: the camera pulls back and tilts up in one smooth move while the mound unfolds at the foot of the rock wall: short thick legs, a thin hunched torso, four arms spreading, two long many-jointed upper arms ending in long bone claws and two shorter lower arms with grey almost human hands, the joints cracking and unfolding one by one, snow and ice sliding off the matted fur, until it stands at full height, about four meters tall, about two and a half times the height of the prisoners, hunched, the long arms hanging, blotting out the rock and the night sky. In the foreground the chained prisoners of image 4 fall in panic over one another, dragged by the long iron chain, not in an orderly line; imperial soldiers on foot among them; no riders and no mounted horses. The monster does not roar or howl. '
   'Camera: camera C1, from beside the bonfire toward the black rock wall, low angle; it starts as a close-up on the eyes and ends as a wide shot of the monster at full height in front of the rock wall; one continuous pull back and tilt up, no handheld shake. '
   'Character: ' + CH['REY-F2'][1] + '. '
   'Light and color: bonfire light from the front and from below on the monster, against the black rock wall, a thin cold blue rim of moonlight on its fur, the moon behind the camera and out of frame; the eyes bone white on black. ')},
 {'id': 'A6-2', 'estado': 'pendiente de sus imágenes', 'planos': '`BA-P2`',
  'imgs': [(f'`{archivo("BA-P2")}` · `BA-P2` {version("BA-P2")}, inicio, por generar', 'the start frame: Sunny standing rigid, looking up at the sky, on the stone platform of the camp'),
           (f'`{archivo_fin("BA-P2")}` · `BA-P2` {version("BA-P2")}, final, por generar (opcional; si no se usa, la toma va con 3 imágenes)', 'the end frame: Sunny covering his face with his forearm as a chunk of ice shatters in front of him'),
           (f'REF-03 v1 · `{_f("REF-03")}`', 'the character sheet of Sunny: keep his face, clothing and chains exactly'),
           ('REF-12 v2 · `ref-12-campamento-hoguera-v2.png`', 'the empty camp: keep the rock ledge, the bonfire and the cart exactly')],
  'pre': "One single continuous shot, static camera from the end of the paved road looking along the stone platform, no cuts, no zoom, no pan, no close-ups; only the camera shake on the impact. Soldiers on foot only, no riders, no horses. Sunny's feet stay out of frame. No impact flash; full color throughout.",
  'body': ('6-second shot, no cuts. '
   '0 to 1 second: start exactly on image 1; Sunny stands rigid, looking up; the first rocks and blocks of ice fall from the dark sky. '
   '1 to 3 seconds: rocks and blocks of ice crash down on the camp and shatter into angular cube-shaped chunks; at about 2 seconds a chunk of ice the size of a torso shatters right in front of Sunny, he takes one step back and covers his face with his forearm; behind him the chained prisoners fall and drag each other down by the heavy chain; the long chain from his shackles runs out of the side of the frame toward the burly man. '
   '3 to 6 seconds: he lowers his arm, crouched, looking toward the mountain wall, as the last debris settles. Imperial soldiers on foot shouting; no riders and no mounted horses. '
   'Camera: camera C3, along the stone platform, low angle, medium shot, static, with a violent camera shake on the impact at 2 seconds. '
   'Character: ' + CH['SUNNY-F1'][1] + ". Sunny's feet out of frame. "
   'Light and color: moon blue and churning orange firelight. ')},
 {'id': 'A6-3', 'estado': 'pendiente de sus imágenes', 'planos': '`BA-P9`',
  'imgs': [(f'`{archivo("BA-P9")}` · `BA-P9` {version("BA-P9")}, inicio, por generar', 'the start frame: a fallen figure lying still face down, in silhouette against the moon'),
           (f'`{archivo_fin("BA-P9")}` · `BA-P9` {version("BA-P9")}, final, por generar (opcional; si no se usa, la toma va con 3 imágenes)', 'the end frame: the figure half risen, dazed, head tilted, as a humanoid larval creature in silhouette'),
           (f'REF-15 v5 · `{_f("REF-15")}`', 'the character sheet of the larval creature: keep its design exactly'),
           (f'REF-36 v5 · `{_f("REF-36")}`', 'the character sheet of the burly man: keep the bald head, the grey tunic and the shackles exactly')],
  'pre': 'One single continuous shot, locked-off static camera from the foot of the rock wall looking toward the bonfire and the abyss, no cuts, no zoom, no pan, no close-ups. Soldiers on foot only, no riders, no horses. No impact flash; full color throughout.',
  'body': ('6-second shot, no cuts, nothing graphic. '
   '0 to 1 second: start exactly on image 1; the fallen figure lies still, face down, a dark silhouette on the right of the frame. '
   '1 to 5 seconds: a fallen figure changing shape in silhouette, becoming a humanoid larval creature, unsettling but not graphic: the back arches slowly, bone spikes rising along the spine as clear dark shapes, the hands lengthen into claws, the head turns in profile and opens into a jagged shape with needle-like teeth only hinted at the edge, and it slowly half rises, dazed, head tilted. Only the outline and the size change, never the inside; the bald head, the ragged grey tunic and the iron shackles with the chain stay the same. '
   '5 to 6 seconds: it holds, swaying slightly, sluggish. Dark blurred figures flee in the background; no riders and no mounted horses. '
   'Camera: camera C2, the reverse view from the foot of the rock wall toward the bonfire and the abyss, high angle, medium shot, static. '
   'Characters: ' + _CORP_SIN + '; ' + CH['LARVA-F1'][1] + '. No liquids, no marks. '
   'Light and color: cold moon backlight from the abyss and campfire light, a sickly bile-yellow rim light on the silhouette, always backlit. ')},
 {'id': 'A6-4', 'estado': 'pendiente de sus imágenes', 'planos': '`BA-P6` + `BA-P7`',
  'imgs': [(f'`{archivo("BA-P6")}` · `BA-P6` {version("BA-P6")}, inicio, por generar', 'the start frame: the Mountain King raising one long arm in the background, Sunny crouched beside the burly man in the foreground'),
           (f'REF-01 v5 · `{_f("REF-01")}`', 'the character sheet of the Mountain King, with its scale: keep its design exactly'),
           (f'REF-02 v1 · `{_f("REF-02")}`', 'the head detail sheet of the Mountain King: keep its five eyes and its mouth exactly'),
           (f'REF-36 v5 · `{_f("REF-36")}`', 'the character sheet of the burly man: completely bald, keep his clothing and chains exactly')],
  'nota': 'Imágenes del supervisor (revisiones.md, «Revisión · prueba de video 1»). Sunny ya va en el fotograma inicial. El fotograma final (`' + archivo('BA-P7') + '`, L1-6 + L2-3) no cabe con estas 4: si el modelo lo admite, que el supervisor diga cuál de las 4 sale.',
  'pre': PREFIJO_C03,
  'body': ('6-second shot, no cuts, full color throughout. '
   '0 to 1.5 seconds: start exactly on image 1; the long many-jointed arm rises slowly above the camp, the joints unfolding one by one. '
   '1.5 to 2.5 seconds: the bone claw reaches the top at the upper left of the frame and holds; Sunny looks up, crouched, his weight on his right leg. '
   '2.5 to 3.5 seconds: the claw sweeps down diagonally from the upper left to the lower right toward the burly man, a single-frame smear; Sunny throws himself to the right and toward the camera, pulling the chain with both hands. '
   'At about 3.5 seconds, the moment of the stroke: the burly man in dark silhouette crosses between Sunny and the claw, a burst of snow powder hides the moment, the claw never touching anyone in frame. '
   '3.5 to 4.5 seconds: snow powder fills the air, the chain snaps taut. '
   '4.5 to 6 seconds: Sunny lands on the ground under the burly man lying over him in shadow, only his arm and head visible, nothing graphic. '
   'Camera: camera C1, from the bonfire toward the black rock wall, low camera at hip height, locked-off static; no camera shake and no impact flash: FX-10 and FX-01 are added in editing. '
   'Characters: ' + CH['REY-F2'][1] + '; ' + CH['SUNNY-F1'][1] + '; ' + CH['CORPULENTO-F1'][1] + ". Sunny on the right of the burly man. Sunny's feet out of frame. Imperial soldiers on foot in the background; no riders and no mounted horses. "
   'Light and color: full color, churned orange bonfire light from the front against the black rock wall, the moon behind the camera and out of frame, only a thin cold blue rim of moonlight on the edges of the rocks and the snow. ')},
]
def a6_prompt(c):
    head = ' '.join(f'Image {k} is ' + d + '.' for k, (_, d) in enumerate(c['imgs'], 1))
    return (c['pre'] + ' ' if c.get('pre') else '') + head + ' ' + c['body'] + A6_END
for _c in A6:
    assert len(_c['imgs']) <= MAX_IMG
def render_a6(c, h='###'):
    L = [f'{h} {c["id"]} · {c["planos"]} · prompt de video, 6 s' + ('' if c['estado'] == 'listo' else f' · **{c["estado"]}**'), '',
         '**Imágenes que se adjuntan** (máximo 4; la 1 es el fotograma inicial):', '']
    for k, (lab, _) in enumerate(c['imgs'], 1):
        L.append(f'{k}. {lab}')
    if c.get('nota'):
        L += ['', c['nota']]
    L += ['', '```', a6_prompt(c), '```', '']
    return '\n'.join(L)
