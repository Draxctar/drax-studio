import sys, re, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blocks import blocks, moves, fx, R

P = R + '/personajes/shadow-slave/'
E = R + '/escenarios/shadow-slave/'
O = R + '/objetos/shadow-slave/'
STYLE = 'dark cinematic anime, action manhwa style, clean linework, hard shadows'

def B(path, label):
    b = blocks(path)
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
def SRC(f): return 'personajes/shadow-slave/' + f + '.md'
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
def ES(f): return 'escenarios/shadow-slave/' + f + '.md'
ST = {
 'MR_A_E': (ES('mundo-real-sunny'), 'Establishing · A · parque'),
 'MR_C_E': (ES('mundo-real-sunny'), 'Establishing · C · sala blindada'),
 'MR_C_F': (ES('mundo-real-sunny'), 'Fondo limpio · C · sala blindada'),
 'CAMINO_E': (ES('camino-empedrado'), 'Establishing'),
 'CAMINO_F': (ES('camino-empedrado'), 'Fondo limpio'),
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
def OS(f): return 'objetos/shadow-slave/' + f + '.md'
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
 ('N-ESC', 1, 'Rey de la Montaña · hoja de escala del bulto (REY-F1, opcional)', SRC('rey-de-la-montana') + ' §17 «Hoja de escala del bulto (REF-67, opcional)»',
  B(P+'rey-de-la-montana.md', 'Hoja de escala del bulto (REF-67, opcional)'),
  'Opcional: solo se genera si `sunny-rey-BA-P3` v3 vuelve a sacar el bulto más pequeño que «tan alto como un jinete montado» [✓ cap. 4, pág. 18]. Sin referencia de imagen.'),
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
ORDER += ['N-C1', 'N-C2', 'N-ESC']  # v12: REF-65, REF-66 y REF-67 (se numeran al final para no mover las demás)
ALL = {r[0]: (r + (None,)) for r in REFS}
ALL.update({r[0]: r for r in NEW})
assert sorted(ORDER) == sorted(ALL), set(ALL) ^ set(ORDER)
NUM = {k: 'REF-%02d' % (i + 1) for i, k in enumerate(ORDER)}
assert (NUM['N-C1'], NUM['N-C2'], NUM['N-ESC'], NUM['REF-09']) == ('REF-65', 'REF-66', 'REF-67', 'REF-12')
# Orden de la Parte 1: cada hoja nueva va en su grupo (C1 y C2 con el campamento, la escala con el Rey)
SHOW = [k for k in ORDER if k not in ('N-C1', 'N-C2', 'N-ESC')]
SHOW.insert(SHOW.index('REF-02') + 1, 'N-ESC')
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
for png in sorted(glob.glob(os.path.join(R, '*', 'shadow-slave', 'referencias', 'ref-*.png'))):
    rid = 'REF-' + os.path.basename(png).split('-')[1]
    rel = os.path.relpath(png, R)
    ficha = REFD[rid][3].split(' ')[0]
    row = [l for l in open(os.path.join(R, ficha)).read().split('\n') if os.path.basename(png) in l and l.startswith('|')]
    assert row and 'Aprobada' in row[-1], (rid, ficha)
    APROB[rid] = (rel, 'con nota' in row[-1])
REHACER = {}  # REF-12 v2 aprobada con nota en la revisión 2 · piloto (2026-11-29)
# Aprobadas en revisiones.md cuyo PNG todavía no está en referencias/: se adjunta el archivo de Luis
APROB_EXT = {'REF-12': ('ref-12-campamento-hoguera-v2.png (archivo de Luis; falta subirlo a escenarios/shadow-slave/referencias/ y anotarlo en la ficha)', True)}
APROB.update(APROB_EXT)
NO_GEN = []
# v12: fondos nuevos del bloque A, por generar antes de sus planos (ficha del campamento, §9 y tabla de referencias)
POR_GEN = {'REF-65': 'REF-12 v2', 'REF-66': 'REF-12 v2'}
OPCIONAL = {'REF-67': 'solo si `sunny-rey-BA-P3` v3 vuelve a sacar el bulto más pequeño que un jinete montado'}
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
        return '**por rehacer, v2** (prompt nuevo en «Estado de las hojas»; la v1 no vale como hoja buena)'
    if rid in POR_GEN:
        return f'**por generar** (prompt en la Parte 1; adjuntar {POR_GEN[rid]}, `ref-12-campamento-hoguera-v2.png`, como referencia de imagen)'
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
LARVA_SAFE = 'a humanoid larval creature, unsettling but not graphic: a hulking human-shaped silhouette, bald head, a crest of bone spikes along the spine, long arms ending in long curved jet-black claws seen as clear dark shapes, ash-grey skin with a faint yellowish tint and no purple or mauve tones, its face a dark shape in shadow with a hint of needle-like teeth in silhouette, '
LARVA_B = {
 'LARVA-F1': LARVA_SAFE + 'wearing a ragged grey tunic, iron shackles on its wrists trailing a long chain, sluggish, head hanging',
 'LARVA-F2': LARVA_SAFE + 'wearing ragged clothing, crouched low on all fours, fast and tense',
}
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
    SAFE[_sid] = {'char_block': LARVA_B}
SAFE['BC-P5']['mv_sub'] = [('the hit hidden in black ink', 'the stroke hidden in black ink')]
SAFE['BC-P4']['mv_sub'] = [('the hit hidden in black ink', 'the stroke hidden in black ink')]
for _v in SAFE.values():
    _v['char_textsub'] = NO_STAINS

def version(sid): return V2[sid].get('ver', 'v2') if sid in V2 else 'v1'
def archivo(sid): return f'sunny-rey-{sid}-{version(sid)}.png'
FX_EDICION = 'FX-01'  # el impact frame en blanco y negro lo pone el editor: la imagen y el video van en color

def render_shot(sh):
    n, sid, dur, tag, v916, refs, action, chars, mvs, setk, objs, fxs, light, motion, narr = sh
    full = f'sunny-rey-{sid}'
    tagtxt = '[VIDEO]' if tag == 'V' else '[IMAGEN FIJA + movimiento en edición]'
    L = [f'### N.º {n} · `{full}` · {dur} s · {tagtxt}', '']
    v2 = V2.get(sid)
    L.append(f'- **Ficha:** plano v1 (storyboard) · prompts v12 (artista-prompts) · imagen **{version(sid)}**' + (' (corregida en la revisión 2' + (', opcional: solo si se regenera' if v2.get('opcional') else '') + ')' if v2 is not None else '') + ' · revisor supervisor-calidad · estado pendiente.')
    if action is not None:
        L.append(f'- **Archivo que entrega Luis:** `{archivo(sid)}`' + (f' (o `sunny-rey-{sid}-{version(sid)}b.png` si usa la variante)' if sid in SAFE else '') + ' (PNG suelto, a resolución completa, sin rótulos ni recortes).' + (' La v1 en blanco y negro también se entrega suelta (`sunny-rey-BA-P7-v1.png`): el editor la usa como los 2 fotogramas del FX-01.' if sid == 'BA-P7' else ''))
    if refs:
        ok = sum(1 for r in refs if r in APROB)
        L.append(f'- **Referencias que adjuntar** ({ok} de {len(refs)} aprobadas):')
        for r in refs:
            L.append(f'  - {r} ({REFD[r][2]}): {estado(r)}.')
    else:
        L.append('- **Referencias que adjuntar:** ninguna.')
    if action is None:
        L.append('- **Movimiento en edición:** ' + motion)
        L.append('- **Formato:** vale igual en 16:9 y en 9:16 (es texto).')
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
        L.append('- **9:16:** el storyboard lo marca vertical. Genera en 16:9 con la acción en el tercio central para poder recortar; para un vertical nativo, usa el mismo prompt cambiando `16:9` por `9:16` al final.')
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
        ver = version(sid)
        L += ['', sv.get('head_main', f'**Imagen** · {ver} · **Posible rechazo del filtro (2026-11-29).** Se deja como está; si Higgsfield lo bloquea, usa la variante segura {ver}b de debajo.'), '```', img, '```']
        merged = dict(base); merged.update(sv)
        for k in ('char_textsub',):
            merged[k] = base.get(k, []) + sv.get(k, [])
        L += ['', sv.get('head_alt', f'**Imagen · variante segura {ver}b** (archivo `sunny-rey-{sid}-{ver}b.png`): la misma escena, con el lenguaje suavizado. Violencia sugerida, nunca explícita.'), '```', compose(merged, st_raw), '```']
    else:
        L += ['', '**Imagen**', '```', img, '```']
    if tag == 'V':
        L += ['', '**Imagen a video** (solo movimiento y cámara)', '```', motion, '```']
        if sv and sv.get('motion'):
            L += ['', f'**Imagen a video · variante segura {version(sid)}b** (con la imagen {version(sid)}b)', '```', sv['motion'], '```']
    else:
        L += ['', '**Movimiento en edición:** ' + motion]
    return '\n'.join(L)

def render_refs():
    L = []
    cur = None
    for rid, g, title, src, prompt, note in REFS:
        if g != cur:
            L += ['', f'### {GRUPOS[g]}', '']
            cur = g
        used = USE[rid]
        L.append(f'#### {rid}' + (' v2 (por rehacer)' if rid in REHACER else '') + f' · {title}')
        L.append(f'- **Fuente:** `{src}`')
        L.append('- **Estado:** ' + estado(rid) + '.')
        if rid in OPCIONAL:
            L.append('- **La usan:** ningún plano por ahora; sirve de apoyo a `BA-P3` si su v3 no da la escala.')
        else:
          L.append('- **La usan:** ' + (', '.join(f'`{u}`' for u in used) + f' ({len(used)} planos)' if used else 'ningún plano de esta pelea (se genera para que la ficha quede completa; prioridad mínima).'))
        if note:
            L.append('- **' + note.split(':')[0] + ':**' + note.split(':', 1)[1])
        if title in RECHAZADOS:
            fecha, original = RECHAZADOS[title]
            L += ['', f'**Prompt original · Rechazado por Higgsfield ({fecha}).**', '```', original, '```',
                  '', '**Variante vigente para generar**']
        L += ['', '```', prompt, '```', '']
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
         f'**{len(APROB)} de {len(REFS)} aprobadas**, **{len(POR_GEN)} por generar** (' + ', '.join(sorted(POR_GEN)) + ', con REF-12 v2 como referencia de imagen), **' + str(len(OPCIONAL)) + ' opcional** (' + ', '.join(sorted(OPCIONAL)) + f') y **{len(REHACER)} por rehacer**. Las notas de las que van «con nota» están en cada ficha.', '']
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
         '1. **Primero, los dos fondos nuevos del bloque A**, sin gente, cada uno con **REF-12 v2** (`ref-12-campamento-hoguera-v2.png`) adjunta como referencia de imagen. Sus prompts están en la Parte 1, grupo «6 · Campamento y carro», copiados tal cual de `escenarios/shadow-slave/campamento-hoguera.md` §9:',
         '   - **REF-65** · fondo C1, desde la hoguera hacia la pared: lo adjuntan `BA-P1` y `BA-P3` a `BA-P8`.',
         '   - **REF-66** · fondo C2, contraplano hacia el abismo: lo adjuntan `BA-P9` y `BA-P10`.',
         '2. **Después, los planos**, en el orden de «Bloque A: rehacer» (abajo), cada uno con el fondo que le toca según la columna Escenario del storyboard: C1 = REF-65, C2 = REF-66 y C3 = REF-12 v2 (`BA-P2`). No generes un plano C1 o C2 hasta que su fondo esté aprobado.',
         '3. **Opcional:** REF-67 (hoja de escala del bulto, Parte 1, grupo «1 · Rey de la Montaña»), solo si `BA-P3` v3 vuelve a sacar el bulto más pequeño que un jinete montado.', '',
         '## Bloque A: rehacer', '',
         'Revisión 2 · piloto del supervisor de calidad (`revisiones.md`), sobre los PNG sueltos de Luis. **Rehacer con los prompts nuevos:** `BA-P1` v3, `BA-P2` v2, `BA-P3` v3, `BA-P5` v2, `BA-P6` v3 y `BA-P9` v2. **Aprobadas:** `BA-P4` v1 y la hoja REF-12 v2 (con nota). **Sin entregar todavía:** `BA-P7`, `BA-P8` y `BA-P10` (v2 o su variante segura v2b), abajo. Todos siguen el eje nuevo del storyboard: la cámara mira desde la hoguera hacia la pared de roca y Sunny va siempre a la derecha del corpulento; el Rey cae y se despliega al pie de la pared. **Luz del storyboard (v12):** en C1, la hoguera de frente contra la roca negra y la luna detrás de la cámara, fuera de cuadro, con solo un filo frío; en C2, contraluz de luna desde el abismo.', '',
         '**Entrega:** cada plano suelto, en PNG, a resolución completa, sin rótulos ni recortes, con el nombre de la versión nueva que dice cada plano (`sunny-rey-BA-P1-v3.png`, `sunny-rey-BA-P2-v2.png`…); si sale la variante segura, con la `b` (`sunny-rey-BA-P6-v3b.png`). Las revisiones se hacen sobre estos PNG, nunca sobre una hoja de contacto.', '']
    for sid in V2_ORDEN:
        L += [render_shot(D[sid]).replace('### N.º', '### Rehacer · N.º', 1), '']
    L += ['### Pendientes de entrega (no cambian de versión)', '',
          '`BA-P7` y `BA-P8` llevan ahora la frase del eje en su v2 y su v2b. `BA-P10` es el contraplano de Sunny y no cambia.', '']
    for sid in V2_PEND:
        L += [render_shot(D[sid]).replace('### N.º', '### Entregar · N.º', 1), '']
    return '\n'.join(L)
