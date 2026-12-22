// Is every graphics program asked for at the start (viewer/src/programs.js)? One made later freezes the page on a first visit.
import {open} from './t.mjs';
const {p,b,log}=await open({w:1000,h:700,q:'?fixed'});const w=t=>p.waitForTimeout(t),names=()=>p.evaluate(()=>HOUSE.R().info.programs.map(q=>q.cacheKey));
const asked=await names();
await p.evaluate(()=>{HOUSE.picking();HOUSE.chooseFloor(4)});await p.waitForFunction("HOUSE.S.mode=='doll'",null,{timeout:60000});await p.evaluate(()=>HOUSE.dive('theatre'));await p.waitForFunction("HOUSE.S.mode=='walk'",null,{timeout:60000});
for(const [f,r] of [[4,'living'],[0,'gyard'],[0,'groom'],[2,'toilet1'],[1,'fbal']]){await p.evaluate(([f,r])=>{HOUSE.setFloor(f,true);HOUSE.jump(r)},[f,r]);await w(700)}
await p.evaluate(()=>HOUSE.savedView('living_1'));await w(500);await p.evaluate(()=>{HOUSE.leaveView();HOUSE.setFloor(0,true);HOUSE.doll()});await w(500);
const late=(await names()).filter(k=>!asked.includes(k)),small=asked.filter(k=>k.includes('highp')).length,want=26+small;
console.log(late.length?'BAD':'ok ','nothing new was needed during a visit',late.join(' | '));console.log(asked.length==want?'ok ':'BAD','the start used only what was asked for:',asked.length,'programs,',small,'of them three.js\'s own for reflections');
if(log.length)console.log('log',log.slice(0,4).join('\n'));await b.close();process.exit(0)
