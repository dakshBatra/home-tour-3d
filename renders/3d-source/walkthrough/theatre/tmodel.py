sh_=open(MD+'/shell.py').read()
def subin(s,a,b): assert s.count(a)==1,a; return s.replace(a,b)
def sub(a,b): global sh_; sh_=subin(sh_,a,b)
# theatre: no store or washing area walls, a new wall that closes the old washing area off the balcony
sub('(12.75,13.13,40.5,55.38)','(12.75,13.13,44.88,55.38)'); sub('(12.75,13.13,37.75,40.5,8.2),','')
sub('(-3.63,-3.25,35.75,37.75),(-3.63,-3.25,41.0,51.75),(-11.62,-3.63,45.75,46.12),','(-11.25,-3.63,51.75,52.13),'); sub('(-3.63,-3.25,37.75,41.0,DH+.15),','')
sub("('y',37.75,41.0,-3.63,-3.25),",''); sub('(-3.47,-3.38),',''); sub("ROOM[0]='store'; leaf_(-3.55,40.74,2.75,-90,-180,'Store door')\n",'')
# open plan: no Bedroom-1 walls, no wall between the living room and the theatre, so no doors there either
sub('(-.38,0,0,15.5),(-.38,13.13,19.0,19.38),',''); sub('(-11.62,-3.25,35.38,35.75),(.25,11.38,35.38,35.75),','')
sub('(-.38,0,15.5,19.0,DH+.15),',''); sub('(-3.25,.25,35.38,35.75,DH+.15),','')
sub("('y',15.5,19.0,-.38,0),",''); sub("('x',-3.25,.25,35.38,35.75),",''); sub('(-.25,-.16),',''); sub('(35.50,35.59),','')
sub("ROOM[0]='bed1'; leaf_(-.08,18.74,3.0,-90,0,'Master bedroom door')\n",''); sub("ROOM[0]='bed2'; leaf_(-3.0,35.67,3.0,0,90,'Bedroom-2 door')\n",'')
# one onyx floor from the kitchen through the lounge and the living room to the theatre carpet
sub("(0,13.5,0,19.0,'floor')","(-.38,13.5,0,19.38,'onyx')"); sub("(-.38,0,15.5,19.0,'floor'),",'')
sub("(-11.62,12.12,19.38,35.38,'onyx')","(-11.62,12.12,19.38,35.75,'onyx')"); sub("(-3.25,11.2,35.38,37.75,'floor')","(-3.25,11.2,35.75,37.75,'floor')")
for f in('lib.py','lib2.py'): exec(compile(open(MD+'/'+f).read(),f,'exec'))
exec(compile(sh_,'shell.py','exec'))
# living room: the panelled wall behind the sofa and the TV wall were on the walls that are gone
s_=open(MD+'/living.py').read(); s_=s_[:s_.index('# --- panelled wall behind the sofa')]+s_[s_.index('# --- right wall gallery'):]; exec(compile(s_,'living.py','exec'))
# kitchen: the right-hand counter is now a peninsula, so no wall cupboards or microwave on it and only a low splash
s_=open(MD+'/kitchen.py').read()
s_=subin(s_,"upper(KX0,1,14.1,17.3,2,glass=(1,)); upper(KX1,-1,.2,12.0,8,glass=(2,5))","upper(KX0,1,14.1,17.3,2,glass=(1,))")
s_=subin(s_,"box('ks',a,b,y0,y1,2.9,4.75,'marble')","box('ks',a,b,y0,y1,2.9,4.75 if s>0 else 3.4,'marble')")
s_=subin(s_,"box('mw',-1.6,-.45,6.6,8.3,2.9,3.85,'dgrey',.02); box('mwg',-1.63,-1.6,6.7,7.85,3.0,3.75,'tv'); ",'')
exec(compile(s_,'kitchen.py','exec'))
# dressing room 1 and both toilets as on the other floors; dressing room 2 is part of the theatre
s_=subin(open(MD+'/wet.py').read(),"dress('dress2',13.13,20.13,37.38,44.88,18.12,40.5,False)\n",''); exec(compile(s_,'wet.py','exec'))
s_=open(MD+'/service.py').read(); exec(s_[s_.index('# ================= STAIRS'):])
# theatre: open to the living room, so nothing hangs on the side where the wall was
s_=open(D+'/theatre.py').read()
s_=subin(s_,"skin('y',Y0,1,.28,11.13); skin('y',Y0,1,X0,-3.28); skin('y',Y0,1,-3.28,.28,DH+.15,DC); ",'')
a_=s_.index('for i in range(5):\n'); s_=s_[:a_]+s_[s_.index('for i,a in enumerate((-9.70'):]
s_=subin(s_,"for yw,s in((Y0+.03,1),(Y1-.03,-1)):","for yw,s in((Y1-.03,-1),):")
s_=subin(s_,"frameart('y',Y0+.15,-7.64+.26,-7.64+1.46,4.1,6.1,1,'artbl'); ",'')
a_=s_.index('for i in range(6): x=(-9.70'); s_=s_[:a_]+s_[s_.index('\n',a_)+1:]
exec(compile(s_,'theatre.py','exec'))
TAGS['theatre']+=TAGS.pop('bed2')
exec(compile(open(D+'/open4.py').read(),'open4.py','exec'))
