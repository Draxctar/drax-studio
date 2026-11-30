import re, glob, os
HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.normpath(os.path.join(HERE, '..', '..', '..', '..'))  # raíz del repositorio
def blocks(path):
    # Entre la etiqueta y el ``` puede haber avisos (> …), líneas en blanco o indicaciones; nunca otra etiqueta **…**
    t=open(path).read()
    out={}
    for m in re.finditer(r'^\*\*([^*\n]+)\*\*[^\n]*\n(?:(?!```|\*\*)[^\n]*\n)*```\n(.*?)\n```', t, re.M|re.S):
        out[m.group(1).strip()]=m.group(2).strip()
    return out
def moves(path):
    t=open(path).read()
    out={}
    for m in re.finditer(r'^### ([A-Z\-]+-[GP]\d+) · [^\n]*\n(.*?)(?=^### |^## )', t, re.M|re.S):
        p=re.search(r'\*\*Prompt:\*\* `(.+?)`', m.group(2))
        if p: out[m.group(1)]=p.group(1)
    return out
def fx():
    t=open(R+'/biblioteca/efectos.md').read()
    out={}
    for m in re.finditer(r'^\| ((?:SS-)?FX-\d+) \| ([^|]+) \|[^|]*\| `([^`]+)`', t, re.M):
        out[m.group(1)]=(m.group(2).strip(), m.group(3))
    return out
