# the house's geo.py, run on the 4th floor model: only faces of the theatre and the open living area (living room, kitchen, lounge) are kept
import os
D=os.path.dirname(os.path.abspath(__file__)); MD=D+'/../model'; src=open(MD+'/geo.py').read()
def sub(a,b,n=1):
    global src
    assert src.count(a)==n,(a,src.count(a)); src=src.replace(a,b)
sub("D=os.path.dirname(os.path.abspath(__file__));","D='%s'; MD='%s';"%(D,MD))
sub("for f in('lib.py','lib2.py','shell.py','living.py','kitchen.py','bed1.py','bed2.py','wet.py','service.py','views.py'): exec(compile(open(D+'/'+f).read(),f,'exec'))",
    "exec(compile(open(D+'/tmodel.py').read(),'tmodel.py','exec')); D=MD; exec(compile(open(MD+'/views.py').read(),'views.py','exec')); D='%s'"%D)
sub("ROOMS=list(RECT)+['ext']","ROOMS=['theatre','living','kitchen','bed1','stairs']")
sub("        if k==0: break\n    return best[0]","        if k==0: break\n    return {'bed2':'theatre','dress2':'theatre','store':'theatre','wash':'theatre'}.get(best[0],best[0])")
sub("def room_at(p,n):\n","def room_at(p,n):\n    if -11.3<p[0]<-3.6 and abs(p[1]-52.13)<.03 and n[1]>.9: return 'theatre'      # balcony side of the new wall that closes off the old washing area\n")
sub("        else: rm=tg\n","        else: rm=tg\n        if rm not in('theatre','living','kitchen','bed1') or o['mv']: continue\n")
sub("if os.path.exists(D+'/dead.json'):","if os.path.exists(D+'/dead.json') and not os.environ.get('NODEAD'):")
sub("RES=4096","RES=int(os.environ.get('TRES','2048'))")
sub("    r=c['rm']; k=1.0","    r=c['rm']; k=1.0; n=c['f'][0]['wn']\n    if n[2]>.9 and c['sz'].min()>8: k=.7")
exec(compile(src,'geo.py','exec'))
