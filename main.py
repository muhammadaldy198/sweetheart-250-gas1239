import json,re,glob
W=lambda s:re.findall(r'\w+',s)
N=lambda w:[x for x in w if x[0].isupper()]
L=lambda w:{x.lower()for x in w if x[2:]}
for f in glob.glob('/input/*.in'):
 a,b,c,e=json.load(open(f)).values();m=W(e);R=sum((N(w)for h in c if h>'d'and L(m)&L(w:=W(h[6:]))),[])
 open('/output/'+f[7:-3]+'.out','w').write(json.dumps({'reply':f"{a} {'yay,nap,visit calm,vent,hype game hug'.split()[ord(b[0])%4]} {' '.join(R)}",'remember':N(m)}))
