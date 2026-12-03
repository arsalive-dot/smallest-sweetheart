import json,os,re
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda s:[w for w in W(s)if w!='I'and w[0].isupper()]
I=os.environ.get('MAKEFUN_INPUT_DIR','/input')
O=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
f=sorted(x for x in os.listdir(I)if x.endswith('.in'))[0]
c=json.load(open(f'{I}/{f}',encoding='utf-8'))
m=c['message'];n=c['name'];h=c['history']
U=[x[6:]for x in h if x.startswith('user: ')]
C=[x[11:]for x in h if x.startswith('companion: ')]
g={w.lower()for w in W(m)if len(w)>2}
R=[]
for u in[u for u in U if any(len(w)>2 and w.lower()in g for w in W(u))]:
 for w in N(u):
  if w not in R:R.append(w)
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'woohoo','lonely':'company','bored':'game'}[c['mood']]
r=f'Oh {n}, {M}!'
r+=f" I remember {', '.join(R)}."if R else[' Tell me more.',' I am here.',' How lovely.'][(len(m)+len(h))%3]
if C and[x.lower()for x in W(r)]==[x.lower()for x in W(C[-1])]:r+=' again'
open(f'{O}/{f[:-3]}.out','w',encoding='utf-8').write(json.dumps({'reply':r,'remember':[f'noted {x}'for x in N(m)][:10]},ensure_ascii=False)+'\n')
