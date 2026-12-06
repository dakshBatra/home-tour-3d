import {open} from './t.mjs';
const o=await open({q:'?fixed&hold',w:1440,h:810});console.log(o.r,o.ms);const p=o.p,S=o.S;
if(o.r!='true'){console.log(o.log.join('\n'));await o.b.close();process.exit()}
const st=(n)=>p.evaluate(n=>{for(let i=0;i<n;i++){HOUSE.step(1/30);HOUSE.draw(1/30)}return 1},n);
await p.evaluate(()=>{HOUSE.S.force=false;HOUSE.opening()});await p.waitForTimeout(1700);
await p.evaluate(()=>{window.__raf=window.requestAnimationFrame;window.requestAnimationFrame=()=>0});
for(const[n,t]of[['a0',.05],['a1',3.0],['a2',4.2]]){await p.evaluate(t=>{HOUSE.X.t=t;HOUSE.draw(.03)},t);await st(3);await p.screenshot({path:S+'/shots/e_'+n+'.jpg',quality:88,type:'jpeg'})}
await p.evaluate(()=>{HOUSE.picking();for(let i=0;i<60;i++){HOUSE.step(1/30);HOUSE.draw(1/30)}HOUSE.hover(3);for(let i=0;i<30;i++){HOUSE.step(1/30);HOUSE.draw(1/30)}});await p.screenshot({path:S+'/shots/e_b.jpg',quality:88,type:'jpeg'});
console.log(await p.evaluate(()=>[HOUSE.S.calls,HOUSE.S.tris,HOUSE.S.time,HOUSE.S.alt,HOUSE.S.exp].join()));
console.log(o.log.slice(0,12).join('\n'));await o.b.close();
