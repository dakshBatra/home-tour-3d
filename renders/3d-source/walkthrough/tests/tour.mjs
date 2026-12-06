// runs the guided tour of one floor at high speed: node tour.mjs 3   (0 = ground floor)
import {open} from './t.mjs';const F=+(process.argv[2]??1);
const {p,b,log,S}=await open({w:960,h:540,q:'?fixed&hold'});await p.evaluate(F=>{HOUSE.enter(()=>HOUSE.startTour(),F);const r=()=>0;window.requestAnimationFrame=r},F);
let last=-1,seen=[],mn=9;for(let k=0;k<3000;k++){const s=await p.evaluate(()=>{for(let i=0;i<30;i++)HOUSE.step(1/30);const s=HOUSE.S,t=HOUSE.tour();return{m:s.mode,x:s.x,y:s.y,r:s.room,i:t?.i,ph:t?.ph,d:HOUSE.dist(s.x,s.y)}});
 if(s.ph=='go')mn=Math.min(mn,s.d);if(s.i!==undefined&&s.i!=last&&s.ph=='look'){last=s.i;await p.evaluate(()=>{for(let i=0;i<4;i++)HOUSE.draw(.05)});seen.push(s.i+'@'+s.x.toFixed(1)+','+s.y.toFixed(1));await p.waitForTimeout(80);await p.screenshot({path:`${S}/shots/tr${F}_${String(s.i).padStart(2,'0')}.jpg`,type:'jpeg',quality:85})}if(s.m=='doll')break;await p.waitForTimeout(8)}
console.log('floor',F,'stops',seen.length,seen.join(' | '),'min clearance',mn.toFixed(2),'end',await p.evaluate(()=>HOUSE.S.mode));console.log([...new Set(log)].slice(0,8).join('\n'));await b.close();process.exit(0)
