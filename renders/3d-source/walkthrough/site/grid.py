import sys,subprocess
d,out,w,c=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); fs=sys.argv[5:]; n=len(fs); h=int(sys.argv[0] and w*9/16)
f=';'.join(f'[{i}]scale={w}:{h}:force_original_aspect_ratio=decrease,pad={w}:{h}[v{i}]' for i in range(n)); l='|'.join(f'{i%c*w}_{i//c*h}' for i in range(n))
a=['ffmpeg','-v','error','-y']
for q in fs: a+=['-i',f'{d}/{q}']
a+=['-filter_complex',(f+';'+''.join(f'[v{i}]' for i in range(n))+f'xstack=inputs={n}:layout={l}:fill=black') if n>1 else f.replace('[v0]','')]; subprocess.run(a+['-frames:v','1',f'{d}/{out}'],check=True)
