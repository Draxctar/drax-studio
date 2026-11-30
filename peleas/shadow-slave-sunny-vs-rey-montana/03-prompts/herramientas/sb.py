import re, os
t=open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '01-guion', 'pelea.md')).read()
SB={}
for line in t.splitlines():
    m=re.match(r'^\| (\d+) \| `sunny-rey-([A-Z0-9]+-P\d+)` \| ([\d,]+) s \|(.*)$', line)
    if m:
        cols=[c.strip() for c in m.group(4).split('|')]
        SB[m.group(2)]=dict(n=int(m.group(1)),dur=float(m.group(3).replace(',','.')),cols=cols)
