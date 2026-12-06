import sys,os,math
D=os.path.dirname(os.path.abspath(__file__)); A=sys.argv[sys.argv.index('--')+1:]
OUT,W,SMP,WANT=A[0],int(A[1]),int(A[2]),A[3].split(',')
for f in('lib.py','lib2.py','shell.py','living.py','kitchen.py','bed1.py','bed2.py','wet.py','service.py','views.py'):
    if os.path.exists(D+'/'+f): exec(compile(open(D+'/'+f).read(),f,'exec'))
