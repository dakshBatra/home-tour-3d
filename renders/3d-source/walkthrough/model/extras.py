exec(open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/geo.py').read())
ZC=8.0; caps=[]
for o in OB:
    if o['ins'] or o['tag'] in('ceil','stairs_cp') or o['mat'] in TRANS: continue
    if not o['closed']: continue
    a=o['p'].min(0); b=o['p'].max(0)
    if a[2]<ZC-.01 and b[2]>ZC+.01 and len(o['ls'])<=60 and (b[0]-a[0])*(b[1]-a[1])>.02:
        R3=o['rot']/np.linalg.norm(o['rot'],axis=0); 
        if np.abs(np.abs(R3).max(0)-1).max()>.01: continue
        caps.append([round(float(q),3) for q in(a[0],b[0],a[1],b[1])]+[MID[o['mat']],1 if o['tag']=='shell' else 0,o['mv'] or ''])
walls=[list(map(float,q[:4])) for q in WALLS]+[list(map(float,q)) for q in COLS]
json.dump(dict(caps=caps,walls=walls,doors=DOORS),open(OUT+'/extras.json','w')); print('caps',len(caps))
