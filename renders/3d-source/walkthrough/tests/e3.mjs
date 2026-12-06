import {open} from './t.mjs';
const L=(process.argv[2]||'gyard,xev,xuv,hycross,crysta,lobby,seat,stairs,gate,street,ryard').split(','),T=process.argv[3],pre=process.argv[4]||'h_',F=+(process.argv[5]||0);
const o=await open({q:'?fixed&hold',w:1440,h:810});console.log(o.r,o.ms);const p=o.p,S=o.S;
if(o.r!='true'){console.log(o.log.join('\n'));await o.b.close();process.exit()}
await p.evaluate(([F,T])=>{window.requestAnimationFrame=()=>0;HOUSE.enter(null,F);if(T)HOUSE.setTime(+T)},[F,T]);await p.waitForTimeout(500);
for(const k of L){const r=await p.evaluate(k=>{const H=HOUSE,S=H.S;if(k.includes(':')){const[x,y,a,b,q]=k.split(':').map(Number);H.useGrid(0);H.lookTo(x,y,a,b,q||0);S.z=S.sz=H.ground(x,y,0)}else{const j=(S.floor?H.JUMP:H.GJ)[k];H.useGrid(S.floor?1:0);H.lookTo(...j);if(!S.floor)S.z=S.sz=H.ground(S.x,S.y,0)}S.room='';S.exp=0;S.force=true;for(let i=0;i<4;i++){H.step(.02);H.draw(.02)}S.force=false;for(let i=0;i<20;i++){H.step(.05);H.draw(.05)}return[S.room,S.x.toFixed(1),S.y.toFixed(1),S.z.toFixed(2),H.dist(S.x,S.y).toFixed(2),S.calls,S.tris,S.exp.toFixed(2)].join(' ')},k);console.log(k,r);await p.waitForTimeout(60);await p.screenshot({path:S+'/shots/'+pre+k.replace(/:/g,'_')+'.jpg',quality:88,type:'jpeg'})}
console.log(o.log.slice(0,8).join('\n'));await o.b.close();
