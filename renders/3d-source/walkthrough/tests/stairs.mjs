// walks the stairs from the street door of the ground floor up to the 4th floor and back down, then rides the lift to every level
import {open} from './t.mjs';
const {p,b,log,S}=await open({w:1280,h:720,q:'?fixed&hold'});
const out=await p.evaluate(()=>{window.requestAnimationFrame=()=>0;const H=HOUSE,S=H.S,R=[];H.enter(null,0);
  const go=(x,y,tag,max=12)=>{let t=0;const keys=S.keys;while(t<max){const dx=x-S.x,dy=y-S.y;if(Math.hypot(dx,dy)<.45)break;S.yaw=Math.atan2(dy,dx);S.keys={w:1};H.step(1/60);t+=1/60}S.keys={};for(let i=0;i<20;i++)H.step(1/60);const ok=Math.hypot(x-S.x,y-S.y)<1.1;R.push(`${ok?'ok ':'BAD'} ${tag} floor ${S.floor} x${S.x.toFixed(1)} y${S.y.toFixed(1)} z${S.z.toFixed(2)} ${S.room}`);return ok};
  H.draw(.02);
  go(9.4,-2,'across the setback');go(8,4,'into the parking');go(8,12,'past the cars');go(7.4,25,'lobby door');const d=Object.values(H.MOV).find(m=>m.label=='Main door');H.toggle(d,1);for(let i=0;i<90;i++)H.step(1/60);go(10.5,25,'doorway');go(14.4,25,'inside lobby');
  for(let f=0;f<4;f++){go(14.0,26.3,'foot '+f);go(14.0,34.8,'landing '+f);go(18.2,34.8,'turn '+f);go(18.2,26.2,'top '+(f+1));H.draw(.02);go(18.2,25,'lobby '+(f+1));go(14.2,25,'lobby '+(f+1))}
  go(14.0,30,'up from 4 (must stop, terrace is closed)',3);R.push('at 4: floor '+S.floor+' z '+S.z.toFixed(2));go(14.2,24.6,'back');
  for(let f=4;f>0;f--){go(18.2,25.2,'down '+f);go(18.2,34.8,'landing');go(14,34.8,'turn');go(14,25.4,'foot '+(f-1));H.draw(.02)}
  go(12.4,25.1,'doorway');go(7.4,25,'out to the parking');go(8,4,'parking');go(3.0,-6,'setback');const sg=Object.values(H.MOV).find(m=>m.label=='Small gate');H.toggle(sg,1);for(let i=0;i<90;i++)H.step(1/60);go(1.5,-8.5,'to the small gate');go(1.5,-13,'through the small gate');go(1.5,-19,'out on the street');
  R.push('end floor '+S.floor+' z '+S.z.toFixed(2));return R});console.log(out.join('\n'));
await p.evaluate(()=>{HOUSE.S.mode='walk';HOUSE.goLift(2);for(let i=0;i<90;i++)HOUSE.step(1/60)});
await p.waitForTimeout(1000);console.log((await p.evaluate(()=>{const H=HOUSE,S=H.S,R=[];for(const f of[2,4,1,3,0]){H.goLift(f);for(let i=0;i<60*16&&(S.lift||i<30);i++)H.step(1/60);R.push('lift '+f+' -> '+S.floor+' z'+S.z.toFixed(1)+' '+S.x.toFixed(1)+','+S.y.toFixed(1))}return R})).join('\n'));
console.log([...new Set(log)].slice(0,8).join('\n'));await b.close();process.exit(0)
