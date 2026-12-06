# the floor model without Bedroom-2, its dressing room, the store and the washing area, with theatre.py in their place
sh_=open(MD+'/shell.py').read()
def sub(a,b):
    global sh_
    assert sh_.count(a)==1,a; sh_=sh_.replace(a,b)
sub('(12.75,13.13,40.5,55.38)','(12.75,13.13,44.88,55.38)'); sub('(12.75,13.13,37.75,40.5,8.2),','')
# no store or washing area on the 4th floor: their walls and the store door go, and a wall closes the old washing area off from the rear balcony
sub('(-3.63,-3.25,35.75,37.75),(-3.63,-3.25,41.0,51.75),(-11.62,-3.63,45.75,46.12),','(-11.25,-3.63,51.75,52.13),'); sub('(-3.63,-3.25,37.75,41.0,DH+.15),','')
sub("('y',37.75,41.0,-3.63,-3.25),",''); sub('(-3.47,-3.38),',''); sub("ROOM[0]='store'; leaf_(-3.55,40.74,2.75,-90,-180,'Store door')\n",'')
for f in('lib.py','lib2.py'): exec(compile(open(MD+'/'+f).read(),f,'exec'))
exec(compile(sh_,'shell.py','exec')); s_=open(MD+'/service.py').read(); exec(s_[s_.index('# ================= STAIRS'):s_.index('# ================= FRONT BALCONY')])
exec(compile(open(D+'/theatre.py').read(),'theatre.py','exec'))
TAGS['theatre']+=TAGS.pop('bed2')          # slider and door of the old bedroom
