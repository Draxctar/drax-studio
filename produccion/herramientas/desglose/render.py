import subprocess,json,re
def run():
    subprocess.run(['python3','build.py'],check=True)
    subprocess.run('google-chrome --headless --no-sandbox --disable-gpu --no-pdf-header-footer --print-to-pdf=out.pdf llegada.html',shell=True,stderr=subprocess.DEVNULL,check=True)
    n=int(re.search(r'Pages:\s+(\d+)',subprocess.run(['pdfinfo','out.pdf'],capture_output=True,text=True).stdout).group(1))
    pages=[subprocess.run(['pdftotext','-f',str(i),'-l',str(i),'out.pdf','-'],capture_output=True,text=True).stdout for i in range(1,n+1)]
    keys=['Decisiones pendientes para Luis','El Hechizo: cómo se ve y cómo suena','Reparto de voces']+[f'Escena {i}.' for i in range(1,8)]+['Anexo. Guion de voz','Anexo. Fotogramas','Anexo. Correcciones']
    pag={k:next(i+1 for i,p in enumerate(pages) if k in p and (i>0 or k.startswith('Decisiones'))) for k in keys}
    return n,pag
for it in range(3):
    n,pag=run(); old=json.load(open('paginas.json')) if __import__('os').path.exists('paginas.json') else None
    json.dump(pag,open('paginas.json','w'))
    print(n,pag)
    if pag==old: break
