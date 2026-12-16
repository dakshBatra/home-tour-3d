# Moves the 4th floor's colour indices onto another packed street (its palette sits between the house's and the theatre's),
# so the theatre needs no new bake when the street changes.
# python3 tremap.py <packed> <packed street folder>   writes t_geo.bin and t_head.json into the street folder
import sys,json,zlib,numpy as np
PK,NS=sys.argv[1:3]
H0=json.load(open(PK+'/head.json')); HT=json.load(open(PK+'/t_head.json')); SO=json.load(open(PK+'/s_head.json')); SN=json.load(open(NS+'/s_head.json'))
n0=len(H0['pal']); ob=HT['base']; assert ob==n0+len(SO['pal']),'packed/ is out of step already'
nb=n0+len(SN['pal']); NI={}
for i,p in enumerate(SN['pal']): NI.setdefault(p['n'],n0+i)
pal=list(HT['pal']); mp=np.arange(256)
for i in range(n0,ob):                       # colours the theatre took from the old street
    p=SO['pal'][i-n0]
    if p['n'] in NI: mp[i]=NI[p['n']]
    else: mp[i]=-1; pal.append(p)            # not in the new street: the theatre keeps its own copy
for i in range(ob,ob+len(HT['pal'])): mp[i]=i-ob+nb
k=len(HT['pal'])
for i in range(n0,ob):
    if mp[i]==-1: mp[i]=nb+k; k+=1
assert nb+len(pal)<=256
b=np.frombuffer(zlib.decompress(open(PK+'/t_geo.bin','rb').read()),'u1').copy(); used=set()
for g in HT['groups']:
    n,nI,off=g[2],g[3],g[4]; s=off+3*nI+12*n; a=b[s:s+n]; used|=set(np.unique(a).tolist()); b[s:s+n]=mp[a]
open(NS+'/t_geo.bin','wb').write(zlib.compress(b.tobytes(),9)); HT['pal']=pal; HT['base']=nb
json.dump(HT,open(NS+'/t_head.json','w'),separators=(',',':'))
print('base',ob,'->',nb,'theatre colours',len(pal),'indices used',min(used),'..',max(used))
