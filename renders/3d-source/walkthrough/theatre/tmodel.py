sh_=open(MD+'/shell.py').read()
def subin(s,a,b): assert s.count(a)==1,a; return s.replace(a,b)
def sub(a,b): global sh_; sh_=subin(sh_,a,b)
# theatre: no store or washing area walls, a new wall that closes the old washing area off the balcony
sub('(12.75,13.13,40.5,55.38)','(12.75,13.13,44.88,55.38)'); sub('(12.75,13.13,37.75,40.5,8.2),','')
sub('(-3.63,-3.25,35.75,37.75),(-3.63,-3.25,41.0,51.75),(-11.62,-3.63,45.75,46.12),','(-11.25,-3.63,51.75,52.13),'); sub('(-3.63,-3.25,37.75,41.0,DH+.15),','')
sub("('y',37.75,41.0,-3.63,-3.25),",''); sub('(-3.47,-3.38),',''); sub("ROOM[0]='store'; leaf_(-3.55,40.74,2.75,-90,-180,'Store door')\n",'')
# open plan: no Bedroom-1 walls, so no door there
sub('(-.38,0,0,15.5),(-.38,13.13,19.0,19.38),',''); sub('(-.38,0,15.5,19.0,DH+.15),',''); sub("('y',15.5,19.0,-.38,0),",''); sub('(-.25,-.16),','')
sub("ROOM[0]='bed1'; leaf_(-.08,18.74,3.0,-90,0,'Master bedroom door')\n",'')
# version 3: the wall between the living room and the theatre stays, but its door moves 10'6" east, to x 7'3" to 10'9",
# because the living room's back sofa stands where the old door was. The viewer moves the Bedroom-2 door to match on this floor.
sub('(-11.62,-3.25,35.38,35.75),(.25,11.38,35.38,35.75),','(-11.62,7.25,35.38,35.75),(10.75,11.38,35.38,35.75),'); sub('(-3.25,.25,35.38,35.75,DH+.15),','(7.25,10.75,35.38,35.75,DH+.15),')
sub("('x',-3.25,.25,35.38,35.75),","('x',7.25,10.75,35.38,35.75),"); sub("leaf_(-3.0,35.67,3.0,0,90,'Bedroom-2 door')","leaf_(7.5,35.67,3.0,0,90,'Bedroom-2 door')")
# one onyx floor from the kitchen through the lounge and the living room
sub("(0,13.5,0,19.0,'floor')","(-.38,13.5,0,19.38,'onyx')"); sub("(-.38,0,15.5,19.0,'floor'),",'')
for f in('lib.py','lib2.py'): exec(compile(open(MD+'/'+f).read(),f,'exec'))
exec(compile(sh_,'shell.py','exec'))
# living room: the TV wall was on Bedroom-1's wall, which is gone; the panelled wall moves along to sit centred behind the back sofa, clear of the theatre door
# version 3: no chandelier (it goes over the dining table in the lounge), one fan over the seating, and the seating and dining in hall4.py
s_=open(MD+'/living.py').read(); s_=s_[:s_.index('# --- TV wall')]+s_[s_.index('# --- right wall gallery'):s_.index('# --- seating')]
s_=subin(s_,"P=[.35,2.2,4.05,5.9,7.75,9.6,11.3]","P=[-6.05,-4.2,-2.35,-.5,1.35,3.2,5.05]")
s_=subin(s_,"mouldy(y,-8.0,-3.9,.9,8.4,-1); skirty(y,-11,-3.3,-1)","mouldy(y,-10.95,-6.7,.9,8.4,-1); skirty(y,-11.62,7.25,-1); skirty(y,10.75,11.38,-1)")
s_=subin(s_,"fan(5.56,28.6); fan(-1.3,24.6); ac(2.2,29.6)\nchandelier(-7.1,27.07,7.2,1.35,e=70)\n","fan(-.5,28.25); ac(6.9,31.2)\n"); exec(compile(s_,'living.py','exec'))
# kitchen: the right-hand counter is now a peninsula, so no wall cupboards or microwave on it and only a low splash
s_=open(MD+'/kitchen.py').read()
s_=subin(s_,"upper(KX0,1,14.1,17.3,2,glass=(1,)); upper(KX1,-1,.2,12.0,8,glass=(2,5))","upper(KX0,1,14.1,17.3,2,glass=(1,))")
s_=subin(s_,"box('ks',a,b,y0,y1,2.9,4.75,'marble')","box('ks',a,b,y0,y1,2.9,4.75 if s>0 else 3.4,'marble')")
s_=subin(s_,"box('mw',-1.6,-.45,6.6,8.3,2.9,3.85,'dgrey',.02); box('mwg',-1.63,-1.6,6.7,7.85,3.0,3.75,'tv'); ",'')
exec(compile(s_,'kitchen.py','exec'))
# dressing room 1 and both toilets as on the other floors; dressing room 2 is part of the theatre
s_=subin(open(MD+'/wet.py').read(),"dress('dress2',13.13,20.13,37.38,44.88,18.12,40.5,False)\n",''); exec(compile(s_,'wet.py','exec'))
s_=open(MD+'/service.py').read(); exec(s_[s_.index('# ================= STAIRS'):])
# the theatre as on version 1: eleven recliners on two steps, star ceiling, fabric walls, snack bar. With its door moved east,
# the walkway wall's panels, posters and sconces are spaced along again from the screen end to just short of the door.
s_=open(D+'/theatre.py').read()
s_=subin(s_,"skin('y',Y0,1,.28,11.13); skin('y',Y0,1,X0,-3.28); skin('y',Y0,1,-3.28,.28,DH+.15,DC); ","skin('y',Y0,1,X0,7.22); skin('y',Y0,1,10.78,11.13); skin('y',Y0,1,7.22,10.78,DH+.15,DC); ")
s_=subin(s_,"a=.75+i*2.06;","a=-3.52+i*2.06;"); s_=subin(s_,"('artbw','artbl','art')[i//2]","('artbw','art','artbl')[i//2]")
s_=subin(s_,"for i in range(6): x=(-9.70,-7.64,.75,2.81,4.87,6.93)[i]+1.89;","for i in range(7): x=(-9.70,-7.64,-5.58,-3.52,-1.46,.60,2.66)[i]+1.89;")
exec(compile(s_,'theatre.py','exec'))
# the living room's new seating and the dining for 10 in the lounge (version 3)
exec(compile(open(D+'/hall4.py').read(),'hall4.py','exec'))
TAGS['theatre']+=TAGS.pop('bed2')
exec(compile(open(D+'/open4.py').read(),'open4.py','exec'))
