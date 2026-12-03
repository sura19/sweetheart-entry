import json,glob,re,os
E=os.getenv
I=E('MAKEFUN_INPUT_DIR','/input');O=E('MAKEFUN_OUTPUT_DIR','/output')
D={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
W=lambda t:re.findall(r'\w+',t)
N=lambda t:[w for w in W(t)if w!='I'and w[0].isupper()]
f=glob.glob(I+'/*.in')[0]
n,m,h,s=json.load(open(f)).values()
w={x.lower()for x in W(s)if len(x)>2}
U=[x[6:]for x in h if x[:6]=='user: ']
r=list(dict.fromkeys(z for l in U if any(y.lower()in w for y in W(l)if len(y)>2)for z in N(l)))
t='noted '+' '.join(r)+'.'if r else'tell me more.'
open(O+'/'+f[len(I)+1:-3]+'.out','w').write(json.dumps({'reply':f'{n}, {D[m]}! {t}','remember':list(dict.fromkeys(N(s)))}))
