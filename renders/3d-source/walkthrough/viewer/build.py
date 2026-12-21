# joins everything into one index.html
import sys,base64,json,re,os
D=os.path.dirname(os.path.abspath(__file__)); DATA,EX,THREE,OUT=sys.argv[1:5]
t=open(THREE).read(); i=t.rindex('export{'); ex=t[i+7:t.rindex('}')]; pairs=[p.split(' as ') if ' as ' in p else [p,p] for p in ex.split(',')]
three='var THREE=(()=>{'+t[:i]+';return{'+','.join(f'{b.strip()}:{a.strip()}' for a,b in pairs)+'}})();'
assert 'import.meta' not in three and not re.search(r'\bimport\s*[{*"\']',three); three=three.replace('</script','<\\/script')
h=json.load(open(DATA+'/head.json')); e=json.load(open(EX)); h.update(caps=e['caps'],walls=e['walls'])
def r(o): return round(o,5) if isinstance(o,float) else [r(x) for x in o] if isinstance(o,list) else {k:r(v) for k,v in o.items()} if isinstance(o,dict) else o
s=['<script type="text/plain" id="d-head">'+json.dumps(r(h),separators=(',',':')).replace('</','<\\/')+'</script>']
for k in('s_head','t_head'): s.append(f'<script type="text/plain" id="d-{k}">'+json.dumps(r(json.load(open(f'{DATA}/{k}.json'))),separators=(',',':')).replace('</','<\\/')+'</script>')
for f in sorted(os.listdir(DATA)):
    n,x=os.path.splitext(f)
    if x in('.webp','.bin'): s.append(f'<script type="text/plain" id="d-{n}">'+base64.b64encode(open(DATA+'/'+f,'rb').read()).decode()+'</script>')
# after each block of data, a one-line script tells the loading screen how much of the page has arrived (DL in shell.html)
tot=sum(map(len,s));done=0;sp=[]
for b in s: done+=len(b);sp+=[b,f'<script>DL({done/tot:.3f})</script>']
s=sp
app='\n'.join(open(D+'/'+f).read() for f in('gfx.js','app.js','site.js','ui.js'))
o=open(D+'/shell.html').read().replace('<!--DATA-->','\n'.join(s)).replace('/*THREE*/',three.replace('\\','\\')).replace('/*APP*/',app)
open(OUT,'w').write(o); print(OUT,round(len(o)/1e6,1),'MB')
