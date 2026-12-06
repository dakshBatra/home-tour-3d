import numpy as np,pickle,json,sys
A=sys.argv[sys.argv.index('--')+1:]; OUT=A[0]; ch=pickle.load(open(OUT+'/charts.pkl','rb')); L=np.load(OUT+'/lamp_lm0.npy')[...,:3].astype('f4').max(2); S=np.load(OUT+'/sky_lm0.npy')[...,:3].astype('f4').max(2); dead=[];ar=0;tot=0
for i,(r,mv,ins,rm) in enumerate(ch):
    x,y,w,h,_=r; tot+=w*h
    if mv or ins: continue
    a=L[y:y+h,x:x+w]; b=S[y:y+h,x:x+w]
    if np.percentile(np.maximum(a,b),98)<.004: dead.append(i); ar+=w*h
print(len(dead),'of',len(ch),'area',ar/tot,'sky mean',S.mean()); json.dump(dead,open(A[1],'w'))
