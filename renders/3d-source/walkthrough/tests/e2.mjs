import {open} from './t.mjs';
const F=+(process.argv[2]||2),K=process.argv[3]||'bed1',pre=process.argv[4]||'f',ph=process.argv[5]=='phone';
const o=await open(ph?{q:'?fixed&hold&phone',phone:1}:{q:'?fixed&hold',w:1440,h:810});console.log(o.r,o.ms);const p=o.p,S=o.S;
if(o.r!='true'){console.log(o.log.join('\n'));await o.b.close();process.exit()}
await p.evaluate(()=>{HOUSE.opening();HOUSE.picking();document.getElementById('welcome').remove()});await p.waitForTimeout(800);
await p.evaluate(()=>{window.requestAnimationFrame=()=>0});
const run=(s)=>p.evaluate(s=>{const n=Math.round(s*30);for(let i=0;i<n;i++){HOUSE.step(1/30);HOUSE.draw(1/30)}return HOUSE.S.mode+' '+HOUSE.X.ph+' '+HOUSE.X.t.toFixed(2)},s);
const sh=async n=>{await p.waitForTimeout(120);await p.screenshot({path:S+'/shots/'+pre+n+'.jpg',quality:88,type:'jpeg'})};
await run(1.5);if(ph)await sh('0');await p.evaluate(f=>HOUSE.chooseFloor(f),F);
let t=0;for(const[n,u]of[['1',1.0],['2',1.9],['3',2.7],['4',3.3],['5',4.2],['6',5.3],['7',8.2]]){console.log(n,await run(u-t));t=u;await sh(n)}
console.log(await p.evaluate(()=>[HOUSE.S.calls,HOUSE.S.tris,HOUSE.S.exp,HOUSE.U.uExp.value].join()));
await p.evaluate(k=>HOUSE.dive(k),K);t=0;for(const[n,u]of[['8',1.2],['9',1.9],['a',2.5],['b',4.5]]){console.log(n,await run(u-t),await p.evaluate(()=>HOUSE.cam().position.z.toFixed(2)));t=u;await sh(n)}
console.log(await p.evaluate(()=>[HOUSE.S.calls,HOUSE.S.tris,HOUSE.S.room,HOUSE.S.floor,HOUSE.S.exp].join()));
console.log(o.log.slice(0,12).join('\n'));await o.b.close();
