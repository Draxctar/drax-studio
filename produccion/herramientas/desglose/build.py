# Guion v2 de La llegada: genera llegada.html (para el PDF) y VOZ-LA-LLEGADA.tsv, y comprueba cada línea contra la novela.
# Uso: python3 build.py  (desde la carpeta que tiene data.py, extra_*.py, s.css y la novela)
import data,re,html,os,sys,csv
from extra_act import ACT
from extra_snd import SND,MUS
from extra_doc import DECIS,HECH_VE,HECH_OYE,CAST,FRAMES_OK,FRAMES_REGEN,FRAMES_NEW,FICHAS

NOVELA=next(p for p in ('novela-caps-1-3.txt','../novela-caps-1-3.txt','../v1.txt') if os.path.exists(p))
S=re.sub(r'\s+',' ',open(NOVELA).read().replace('LatamNovels',' '))
ABREV=data.ABREV
KIND={'d':'Diálogo','fc':'Fuera de cuadro (F.C.)','p':'Pensamiento (V.O.)','h':'Hechizo (V.O.)','n':'Narrador (V.O.)'}
EXT={'fc':' (F.C.)','p':' (V.O.)','h':' (V.O.)','n':' (V.O.)'}
ENCUADRE={'d':'sí: boca en cuadro','fc':'no: se ve al que escucha','p':'Sunny en cuadro con la boca cerrada','h':'nadie: negro o siluetas quietas','n':'nadie: solo imagen'}
TRAT={'d':'limpia, sin efectos','fc':'limpia; distancia con volumen y viento, sin reverberación','p':'SS-SND-38 (aprobada 30-nov-2026, decisión 7): misma voz, seca y cercana','h':'SS-SND-22 A (receta nueva, aprobada 30-nov-2026, decisión 7): sin sala, ancha, cola de brillo','n':'seca, sin tratamiento'}
CH=lambda n: 1 if n==1 else (2 if n<=5 else 3)
e=html.escape
def frases(t): return [x for x in re.split(r'(?<=[.!?…])\s+',t) if x]
def check(txt):
    if txt.startswith('('): return 'sin texto: sonido de voz grabado, no es una frase'
    if txt in S: return 'literal'
    if txt in ABREV:
        malas=[f for f in frases(txt) if f not in S]
        if malas: return 'ERROR: abreviado con frases que no están en la novela: '+' | '.join(malas)
        return 'abreviado. Original: '+ABREV[txt]
    return 'NO ESTÁ EN LA NOVELA: frase de adaptación'
def fx(t):
    """escapa y da formato: ✅ → ✓ verde, ◇ en ámbar, #hex con muestra, `code`"""
    t=e(t)
    t=re.sub(r'`([^`]+)`',r'<span class="en">\1</span>',t)
    t=t.replace('✅','<span class="ok">✓</span>').replace('◇','<span class="dz">◇</span>')
    t=re.sub(r'#([0-9A-Fa-f]{6})\b',lambda m:f'<span class="hx"><i style="background:#{m.group(1)}"></i>#{m.group(1).upper()}</span>',t)
    t=t.replace('**','')
    return t
def dur(items):
    t=0
    for it in items:
        if it[0] in 'TNR': t+=2
        if it[0]=='A': t+=1.5
        if it[0]=='D': t+=1.0 if it[4].startswith('(') else max(1.2,len(it[4].split())/2.3)+0.9
        if it[0]=='P': t+=max(4,len(it[1])/15)
    return t
fmt=lambda d:f'{int(d//60)}:{int(d%60):02d}'

import json
PAG=json.load(open('paginas.json')) if os.path.exists('paginas.json') else {}
SECC=[('Decisiones','Decisiones pendientes para Luis'),('El Hechizo','El Hechizo: cómo se ve y cómo suena'),('Reparto','Reparto de voces')]+[(f'Escena {i}',f'Escena {i}.') for i in range(1,8)]+[('Guion de voz','Anexo. Guion de voz'),('Fotogramas','Anexo. Fotogramas'),('Fichas de actuación','Anexo. Correcciones')]
IDX=' · '.join(f'{a} p. {PAG.get(b,"?")}' for a,b in SECC)
lines=[]; summary=[]; body=[]; problemas=[]
for s in data.SC:
    sid=s['n']; cur=None
    body.append(f'<section class="scene"><h1>Escena {sid}. {e(s["title"])}</h1>')
    body.append('<h2>Guion</h2><div class="script">')
    for it in s['items']:
        k=it[0]
        if k=='H': body.append(f'<p class="sh">{e(it[1])}</p>')
        elif k=='T': cur=it[1]; body.append(f'<p class="tag">[{e(it[1])}]</p>')
        elif k=='R': cur=it[1]; body.append(f'<p class="tag regen">[{e(it[1])} · REGENERAR: {e(it[2])}]</p>')
        elif k=='N': cur=it[1]; body.append(f'<p class="tag new">[{e(it[1])} · FALTA]</p><p class="act">{fx(it[2])}</p>')
        elif k=='A': body.append(f'<p class="act">{fx(it[1])}</p>')
        elif k=='P':
            for l in it[1].split('\n'):
                if l not in S: problemas.append(f'Esc {sid} EN PANTALLA no literal: {l}')
            body.append('<div class="scr"><b>EN PANTALLA (runas del Hechizo · texto literal de la novela):</b><br>'+'<br>'.join(e(l) for l in it[1].split('\n'))+'</div>')
        elif k=='X': body.append(f'<p class="tr">{e(it[1])}</p>')
        elif k=='D':
            who,kd,par,txt=it[1:5]; extra=it[5] if len(it)>5 else {}
            if txt.startswith('('):
                body.append(f'<p class="act">{e(who)} {e(par.strip("()").upper())} <span class="note">(sonido de voz grabado, sin texto; va en la pista de voces)</span>.</p>')
            else:
                body.append(f'<div class="dl k{kd}"><p class="ch">{e(who)}{EXT.get(kd,"")}</p>'+(f'<p class="par">{e(par)}</p>' if par else '')+f'<p class="tx">{e(txt)}</p></div>')
            chk=check(txt)
            if extra.get('nota'): chk+=' · '+extra['nota']
            if chk.startswith('ERROR') or (chk.startswith('NO ESTÁ') and kd!='n'): problemas.append(f'Esc {sid} {who}: {chk} :: {txt}')
            lines.append(dict(sc=sid,toma=cur,who=who,kd=kd,kind=KIND[kd],txt=txt,chk=chk,cap=CH(sid),cuadro=ENCUADRE[kd],trat=extra.get('trat',TRAT[kd])))
    body.append('</div>')
    my=[l for l in lines if l['sc']==sid]
    # actuación
    a=ACT[sid]
    body.append('<h2>Actuación (storyboard)</h2><p class="quiere"><b>Qué quiere cada uno:</b> '+fx(a['quiere'])+'</p>')
    body.append('<table class="actt"><colgroup><col style="width:10%"><col style="width:18%"><col style="width:13%"><col style="width:27%"><col style="width:19%"><col style="width:13%"></colgroup><tr><th>Momento</th><th>Dice</th><th>Piensa (subtexto)</th><th>Lo que hace el cuerpo</th><th>Los que escuchan</th><th>Cámara</th></tr>'+''.join('<tr>'+''.join(f'<td>{fx(c)}</td>' for c in r)+'</tr>' for r in a['rows'])+'</table>')
    body.append('<p class="enh">Para el prompt de vídeo (EN):</p><ul class="enl">'+''.join(f'<li><b>{e(w)}:</b> <span class="en">{e(t)}</span></li>' for w,t in a['en'])+'</ul>')
    # desglose
    def lst(kinds):
        r=[f'{l["who"]}: «{l["txt"]}»' for l in my if l['kind'] in kinds and not l['txt'].startswith('(')]
        return '<br>'.join(e(x) for x in r) or '—'
    v=s['ve']
    regen=[f'{it[1]}: {it[2]}' for it in s['items'] if it[0]=='R']
    body.append('<h2>Desglose</h2><table class="bd"><tr><th colspan=2 class="hv">LO QUE SE VE</th></tr>'+
      ''.join(f'<tr><td class="lab">{a_}</td><td>{fx(v[b])}</td></tr>' for a_,b in [('Personajes y vestuario','personajes'),('Lugares y luz','lugares'),('Objetos','objetos'),('Efectos y texto en pantalla','efectos'),('Fotogramas que ya existen','existen')])+
      (f'<tr><td class="lab miss">Fotogramas que hay que regenerar</td><td class="miss">{e(" · ".join(regen))}</td></tr>' if regen else '')+
      f'<tr><td class="lab miss">Fotogramas que faltan</td><td class="miss">{fx(v["faltan"])}</td></tr>'+
      '<tr><th colspan=2 class="ho">LO QUE SE OYE</th></tr>'+
      f'<tr><td class="lab">Diálogos (boca en cuadro)</td><td>{lst(["Diálogo"])}</td></tr>'+
      f'<tr><td class="lab">Voces fuera de cuadro</td><td>{lst(["Fuera de cuadro (F.C.)"])}</td></tr>'+
      f'<tr><td class="lab">Pensamientos de Sunny</td><td>{lst(["Pensamiento (V.O.)"])}</td></tr>'+
      f'<tr><td class="lab">Hechizo y narrador</td><td>{lst(["Hechizo (V.O.)","Narrador (V.O.)"])}</td></tr>'+
      f'<tr><td class="lab">Ambiente</td><td>{fx(MUS[sid][0])}</td></tr><tr><td class="lab">Música</td><td>{fx(MUS[sid][1])}</td></tr><tr><td class="lab">Silencios</td><td>{fx(MUS[sid][2])}</td></tr></table>')
    body.append('<h3>Sonidos con su código (biblioteca/sonidos.md)</h3><table class="snd"><tr><th>Toma</th><th>Sonido o voz</th><th>Código</th><th>Cómo</th></tr>'+''.join(f'<tr><td>{e(t)}</td><td>{fx(so)}</td><td class="cod">{fx(c)}</td><td>{fx(n)}</td></tr>' for t,so,c,n in SND[sid])+'</table></section>')
    d=dur(s['items'])
    shots=[it[1] for it in s['items'] if it[0] in 'TR']; new=[it[1] for it in s['items'] if it[0]=='N']; rg=[it[1] for it in s['items'] if it[0]=='R']
    cnt=lambda *ks: sum(1 for l in my if l['kd'] in ks and not l['txt'].startswith('('))
    summary.append((sid,s['title'],', '.join(shots),', '.join(rg) or '—',', '.join(new) or '—',cnt('d','fc'),cnt('p'),cnt('h','n'),d))
summary=[x[:8]+(int(x[8]),) for x in summary]  # total = suma de las cifras por escena que se muestran
tot=sum(x[8] for x in summary)
nl=[l for l in lines if not l['txt'].startswith('(')]
bytype={k:sum(1 for l in nl if l['kd']==k) for k in KIND}
nabrev=sum(1 for l in nl if l['chk'].startswith('abreviado')); nadapt=sum(1 for l in nl if l['chk'].startswith('NO'))

cover=f'''<section class="cover"><p class="k">SHADOW SLAVE · DRAX STUDIO · GUION v2</p><h1 class="big">La llegada</h1><p class="sub">Guion completo y desglose: lo que se ve, lo que se oye y cómo se actúa</p>
<p class="meta">Novela: capítulos 1 a 3 (<i>Shadow Slave</i>, de Guiltythree; traducción de LatamNovels) · 7 escenas · {len(nl)} líneas de voz ({bytype["d"]} diálogo, {bytype["fc"]} fuera de cuadro, {bytype["p"]} pensamiento, {bytype["h"]} Hechizo, {bytype["n"]} narrador) + {len(lines)-len(nl)} sonidos de voz sin texto · {nabrev} abreviadas · {nadapt} de adaptación · duración estimada {fmt(tot)} · v2 del 30 de noviembre de 2026, integra las revisiones de investigador-obra, director-arte, sonido-voz y storyboard</p>
<h2>Decisiones pendientes para Luis</h2><p class="note">Nada de esto se ha decidido en silencio: el guion lleva ya la opción que recomiendan los revisores; Luis la confirma o elige la otra.</p>
<table class="dec"><tr><th>#</th><th>Tema</th><th>Lo que lleva el guion (recomendado)</th><th>Alternativa</th><th>Propone</th></tr>'''+''.join(f'<tr><td>{i+1}</td><td><b>{fx(a)}</b></td><td>{fx(b)}</td><td>{fx(c)}</td><td>{e(d)}</td></tr>' for i,(a,b,c,d) in enumerate(DECIS))+'</table>'
cover+='''<p class="idx"><b>Índice:</b> '''+IDX+'''</p><h2>Cómo leer este documento</h2><ul>
<li><b>Guion:</b> formato profesional. Párrafo a todo el ancho = <b>lo que se ve</b>. Nombre centrado y texto en columna = <b>lo que se dice</b>.</li>
<li><b>Colores de las voces:</b> <span class="sw kd">diálogo</span> <span class="sw kfc">fuera de cuadro</span> <span class="sw kp">pensamiento de Sunny</span> <span class="sw kh">Hechizo (plata)</span> <span class="sw kn">narrador</span> · <span class="sw scrs">EN PANTALLA: runas (plata)</span></li>
<li><b>[C08]</b> = fotograma que ya existe · <b class="regc">[C21 · REGENERAR]</b> = existe pero hay que rehacerlo · <b class="newc">[N3 · FALTA]</b> = fotograma que hay que generar.</li>
<li><span class="ok">✓</span> = lo dice la novela · <span class="dz">◇</span> = decisión de diseño que no contradice la novela · [ficha] = biblioteca del estudio · los códigos de sonido nuevos y sus variantes (antes «prop.») los aprobó Luis el 30-nov-2026 (decisión 16).</li>
<li><b>Cada escena:</b> guion → actuación (tabla de storyboard y líneas en inglés para el prompt de vídeo) → desglose (lo que se ve / lo que se oye) → sonidos con código.</li>
<li><b>Anexo:</b> el guion de voz completo con las 5 comprobaciones de la norma. Cada línea marcada «literal» se ha comprobado por script contra el texto de la novela.</li></ul>
<h2>Resumen de escenas</h2><table class="sum"><tr><th>Esc.</th><th>Título</th><th>Fotogramas</th><th>Regenerar</th><th>Faltan</th><th>Diál.</th><th>Pens.</th><th>Hech./Narr.</th><th>Dura</th></tr>'''+''.join(f'<tr><td>{a}</td><td>{e(b)}</td><td>{e(c)}</td><td class="reg">{e(r)}</td><td class="miss">{e(dn)}</td><td>{f}</td><td>{g}</td><td>{hn}</td><td>{fmt(h)}</td></tr>' for a,b,c,r,dn,f,g,hn,h in summary)+f'<tr class="tot"><td></td><td>Total</td><td></td><td></td><td></td><td>{sum(x[5] for x in summary)}</td><td>{sum(x[6] for x in summary)}</td><td>{sum(x[7] for x in summary)}</td><td>{fmt(tot)}</td></tr></table></section>'

hech='<section class="scene"><h1>El Hechizo: cómo se ve y cómo suena</h1><p class="note">Fuentes: director-arte §2 (SS-FX-03, REF-78) y sonido-voz §2 (SS-SND-22 A, SS-SND-38, SS-SND-39). Sustituye al «azul claro» y al «eco» de la norma anterior.</p><h2>Cómo se ve</h2><table class="bd">'+''.join(f'<tr><td class="lab">{e(a)}</td><td>{fx(b)}</td></tr>' for a,b in HECH_VE)+'</table>'
hech+='<h2>Cómo suena: el Hechizo frente a los pensamientos de Sunny</h2><table class="snd"><tr><th></th><th>Hechizo · SS-SND-22 A, receta nueva (aprobada) (C07, C14)</th><th>Pensamiento · SS-SND-38 (aprobada) (todas las líneas V.O. de Sunny)</th></tr>'+''.join(f'<tr><td class="lab">{e(a)}</td><td>{fx(b)}</td><td>{fx(c)}</td></tr>' for a,b,c in HECH_OYE)+'</table>'
hech+='<p class="note">Runas: SS-SND-39 con la misma capa de brillo del Hechizo y sin voz: A · aparecen (C20, N2), un toque suave por grupo; B · se disipan (C21). En C07 no suena aunque haya runas al 20 %.</p></section>'

cast='<section class="scene"><h1>Reparto de voces</h1><table class="snd"><tr><th>Personaje</th><th>Líneas</th><th>Escenas</th><th>Perfil de voz</th><th>Voz asignada</th></tr>'
for p,_,sc_,perf,voz in CAST:
    key=p.split(' (')[0].replace(' del vestíbulo','')
    n=[l for l in nl if l['who']==key]
    nn=f'{len(n)} ('+', '.join(f'{sum(1 for l in n if l["kd"]==k)} {k}' for k in KIND if any(l['kd']==k for l in n))+')' if n else '—'
    cast+=f'<tr><td><b>{e(p)}</b></td><td>{nn}</td><td>{e(sc_)}</td><td>{fx(perf)}</td><td class="{"miss" if "por asignar" in voz else ""}">{e(voz)}</td></tr>'
cast+='</table><p class="note">Ninguna voz se repite entre personajes que hablan en la misma escena. Antes de gastar caracteres de ElevenLabs: guion de voz con las cinco comprobaciones aprobado por Luis.</p>'
fichas='<section class="scene"><h1>Anexo. Correcciones a las fichas de actuación del piloto (para storyboard)</h1><table class="snd"><tr><th>Ficha</th><th>Corrección (investigador-obra)</th><th>Fila</th></tr>'+''.join(f'<tr><td><b>{e(a)}</b></td><td>{fx(b)}</td><td>{e(c)}</td></tr>' for a,b,c in FICHAS)+'</table></section>'
cast+='</section>'

frames='<section class="scene"><h1>Anexo. Fotogramas: los que hay, los que hay que rehacer y los que faltan</h1>'
frames+='<h2 class="regc">Hay que regenerar</h2><table class="snd"><tr><th>Toma</th><th>Por qué y cómo</th></tr>'+''.join(f'<tr><td class="cod reg">{e(a)}</td><td>{fx(b)}</td></tr>' for a,b in FRAMES_REGEN)+'</table>'
frames+='<h2 class="newc">Faltan</h2><table class="snd"><tr><th>Toma</th><th>¿Hace falta?</th><th>Qué tiene que salir</th></tr>'+''.join(f'<tr><td class="cod miss">{e(a)}</td><td>{e(b)}</td><td>{fx(c)}</td></tr>' for a,b,c in FRAMES_NEW)+'</table>'
frames+='<h2>Existen y valen (con su ajuste de montaje o etalonaje)</h2><table class="snd"><tr><th>Toma</th><th>Estado</th></tr>'+''.join(f'<tr><td class="cod">{e(a)}</td><td>{fx(b)}</td></tr>' for a,b in FRAMES_OK)+'</table></section>'

ann='<section class="scene"><h1>Anexo. Guion de voz con las 5 comprobaciones</h1><p>1 Quién lo dice (comprobado en la novela) · 2 Texto (literal, abreviado con su original, o adaptación) · 3 Capítulo · 4 Tipo de voz · 5 Toma y si el que habla está en cuadro. Tratamiento según «El Hechizo: cómo suena».</p><table class="vz"><colgroup><col style="width:3%"><col style="width:5%"><col style="width:10%"><col style="width:9%"><col style="width:35%"><col style="width:3%"><col style="width:10%"><col style="width:25%"></colgroup><tr><th>#</th><th>Toma</th><th>Quién</th><th>Tipo</th><th>Texto</th><th>Cap.</th><th>En cuadro</th><th>Texto vs. novela</th></tr>'+''.join(f'<tr class="{"warn" if l["chk"].startswith(("NO","ERROR")) else ("ab" if l["chk"].startswith("abrev") else "")}"><td>{i+1}</td><td>{e(l["toma"] or "")}</td><td>{e(l["who"])}</td><td>{e(l["kind"])}</td><td>{e(l["txt"])}</td><td>{l["cap"]}</td><td>{e(l["cuadro"])}</td><td>{fx(l["chk"])}{("<br><i>Tratamiento: "+e(l["trat"])+"</i>") if l["trat"]!=TRAT[l["kd"]] else ""}</td></tr>' for i,l in enumerate(lines))+'</table></section>'

css=open('s.css').read()
open('llegada.html','w').write(f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>La llegada - guion completo y desglose v2</title><style>{css}</style></head><body>{cover}{hech}{cast}{"".join(body)}{ann}{frames}{fichas}</body></html>')
with open('VOZ-LA-LLEGADA.tsv','w',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n'); w.writerow(['n','escena','toma','quien','tipo','texto','capitulo','comprobacion','en_cuadro','tratamiento'])
    for i,l in enumerate(lines): w.writerow([i+1,l['sc'],l['toma'],l['who'],l['kind'],l['txt'],l['cap'],l['chk'],l['cuadro'],l['trat']])
print('lineas',len(lines),'con texto',len(nl),bytype,'abreviadas',nabrev,'adaptacion',nadapt,'duracion',fmt(tot),[(x[0],fmt(x[8])) for x in summary])
print('literales comprobadas:',sum(1 for l in nl if l['chk'].startswith('literal')))
for p in problemas: print('PROBLEMA:',p)
if problemas: sys.exit(1)
