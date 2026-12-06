import {open} from './t.mjs';
const {p,b,log,S}=await open({w:1100,h:620,q:'?fixed&hold'});
for(const [f,x,y,tx,ty,pt,n] of [[1,8,-3.4,8,-20,-.45,'fbal_down'],[3,0,-3.6,14,-30,-.2,'fbal3'],[4,2,53.4,20,60,-.1,'rbal4']]){
 await p.evaluate(([f,x,y,tx,ty,pt])=>{HOUSE.enter(null,f);HOUSE.lookTo(x,y,tx,ty,pt);for(let i=0;i<8;i++)HOUSE.draw(.05)},[f,x,y,tx,ty,pt]);await p.waitForTimeout(500);await p.evaluate(()=>{for(let i=0;i<4;i++)HOUSE.draw(.05)});await p.screenshot({path:`${S}/shots/pn_${n}.jpg`,type:'jpeg',quality:85})}
console.log(log.slice(0,4).join('\n'));await b.close();process.exit(0)
