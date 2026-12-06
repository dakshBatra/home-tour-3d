// picker with its panel, "Back to the building" animation and the building by day: node e4.mjs [phone]
import {open} from './t.mjs';
const ph=process.argv[2]=='phone',pre=ph?'pp':'pd';const o=await open(ph?{q:'?fixed&hold&phone',phone:1}:{q:'?fixed&hold',w:1440,h:810});const p=o.p,S=o.S;
await p.evaluate(()=>{HOUSE.opening();HOUSE.picking();document.getElementById('welcome').remove();window.requestAnimationFrame=()=>0});
const run=(s)=>p.evaluate(s=>{const n=Math.round(s*30);for(let i=0;i<n;i++){HOUSE.step(1/30);HOUSE.draw(1/30)}return HOUSE.S.mode+' '+HOUSE.X.ph+' '+HOUSE.X.t.toFixed(2)},s);
const sh=async n=>{await p.waitForTimeout(700);await p.screenshot({path:S+'/shots/'+pre+n+'.jpg',quality:88,type:'jpeg'})};
await run(2);if(!ph){await p.evaluate(()=>HOUSE.hover(0));await run(.5)}await sh(0);
await p.evaluate(()=>HOUSE.chooseFloor(3));await run(8);await sh(1);
await p.evaluate(()=>HOUSE.toBuilding());let t=0;for(const u of[.6,1.6,2.4,3.4,4.6]){console.log(await run(u-t));t=u;if(u<4)await sh('x'+u)}await sh(2);
await p.evaluate(()=>HOUSE.setTime(12));await run(3);await sh(3);await p.evaluate(()=>HOUSE.setTime(16.6));await run(3);await sh(4);
console.log(await p.evaluate(()=>[HOUSE.S.calls,HOUSE.S.tris,HOUSE.S.exp].join()));console.log(o.log.slice(0,8).join('\n'));await o.b.close();
